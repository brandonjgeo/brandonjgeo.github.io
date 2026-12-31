#!/usr/bin/env python3
"""Build the static blog and the stories section.

Reads every Markdown file in blog/posts/ and writes:
  blog/index.html            the list of posts
  blog/<slug>/index.html     one page per post  ->  /blog/<slug>/
  blog/feed.xml              an RSS feed

and does the same for stories/posts/ into stories/  ->  /stories/<slug>/,
and for portfolio/projects/ into portfolio/  ->  /portfolio/<slug>/ (a grid
of project tiles, no feed). All sections share one set of templates and
blog/assets/blog.css.

Run from anywhere:  python3 blog/_build/build.py
Needs one package:  python3 -m pip install markdown
"""

from __future__ import annotations

import datetime as dt
import html
import math
import random
import re
import shutil
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

import markdown

# ---------------------------------------------------------------- settings
SITE_URL = "https://brandonjgeo.github.io"
AUTHOR = "Brandon George"
BLOG_TITLE = "Blog"
# Not shown on the page; used for search results, link previews and the RSS feed.
BLOG_LEDE = "Notes on geospatial science, agentic AI and leadership."
# "dark" opens every reader on the navy page until they flip the toggle.
# "light" opens on the white page instead, and "system" follows the reader's
# device setting. A reader who has flipped the toggle keeps their own choice.
THEME_DEFAULT = "dark"
# The theme written into the page itself, for readers with JavaScript off.
STATIC_THEME = "light" if THEME_DEFAULT == "system" else THEME_DEFAULT
WORDS_PER_MINUTE = 230
# A post dated in the future stays off the site until that day starts here.
# The Build blog Action also runs on a schedule so it goes live by itself.
TIME_ZONE = "America/Los_Angeles"

STORIES_TITLE = "Stories"
STORIES_LEDE = "Short fiction by Brandon George."

PORTFOLIO_TITLE = "Portfolio"
PORTFOLIO_LEDE = "Projects by Brandon George."

BLOG_DIR = Path(__file__).resolve().parent.parent
SITE_DIR = BLOG_DIR.parent
GENERATOR = "brandonjgeo-blog"
RESERVED = {"assets", "posts", "projects", "images", "_build"}
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
IMAGE_RE = re.compile(r"^images/[A-Za-z0-9._/-]+$")

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Fraunces:ital,opsz,wght@0,9..144,300..800;1,9..144,300..800"
    "&family=Source+Serif+4:ital,opsz,wght@0,8..60,300..700;1,8..60,300..700"
    "&family=Inter:wght@300..700"
    "&family=JetBrains+Mono:wght@400..700&display=swap"
)

ICON_MOON = (
    '<svg class="i-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 14.3A8.5 8.5 0 0 1 9.7 3.5 '
    '8.5 8.5 0 1 0 20.5 14.3Z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>'
)
ICON_SUN = (
    '<svg class="i-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" '
    'stroke="currentColor" stroke-width="1.6"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6'
    'M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" stroke="currentColor" stroke-width="1.6" '
    'stroke-linecap="round"/></svg>'
)


# ---------------------------------------------------------------- sections
class Section:
    """One list of pages built from a folder of Markdown files."""

    def __init__(self, *, name: str, title: str, lede: str, item: str, assets: str,
                 sources: str = "posts", feed: bool = True):
        self.name = name            # folder and URL: /<name>/
        self.title = title
        self.lede = lede
        self.item = item            # "post", "story" or "project", used in labels
        self.assets = assets        # path from this section's index to blog/assets/
        self.feed = feed            # whether it gets an RSS feed
        self.dir = SITE_DIR / name
        self.sources = self.dir / sources
        self.url = f"{SITE_URL}/{name}/"


BLOG = Section(name="blog", title=BLOG_TITLE, lede=BLOG_LEDE, item="post",
               assets="assets/")
STORIES = Section(name="stories", title=STORIES_TITLE, lede=STORIES_LEDE, item="story",
                  assets="../blog/assets/")
PORTFOLIO = Section(name="portfolio", title=PORTFOLIO_TITLE, lede=PORTFOLIO_LEDE, item="project",
                    assets="../blog/assets/", sources="projects", feed=False)
SECTIONS = [BLOG, STORIES, PORTFOLIO]


# ---------------------------------------------------------------- parsing
class Post:
    def __init__(self, path: Path, section: Section):
        text = path.read_text(encoding="utf-8")
        meta, body = split_front_matter(text, path)
        self.source = path
        self.section = section
        self.slug = meta.get("slug") or path.stem
        if not SLUG_RE.match(self.slug) or self.slug in RESERVED:
            fail(path, f"'{self.slug}' can't be a {section.item} URL. Use lowercase letters, numbers and dashes.")
        self.title = meta.get("title") or fail(path, "needs a title in its front matter.")
        self.description = meta.get("description", "")
        try:
            self.date = dt.date.fromisoformat(meta.get("date", ""))
        except ValueError:
            fail(path, "needs a date like 2026-12-20 in its front matter.")
        self.draft = meta.get("draft", "").lower() in {"true", "yes", "1"}
        # Project fields (portfolio only; ignored elsewhere).
        self.tags = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
        self.year = meta.get("year") or str(self.date.year)
        self.image = meta.get("image", "")
        self.image_alt = meta.get("image_alt", "")
        # The picture at the top of the project page: the tile's image unless
        # hero names another one, or "none" for no picture there.
        self.hero = meta.get("hero", self.image)
        self.hero_alt = meta.get("hero_alt", self.image_alt if self.hero == self.image else "")
        if self.hero == "none":
            self.hero = ""
        for key, value in (("image", self.image), ("hero", self.hero)):
            if value and not (value.startswith("https://") or IMAGE_RE.match(value)):
                fail(path, f"{key} should be a file in portfolio/images/ (like images/map.png) or an https:// address.")
        self.links = []
        for key, label in (("post", "Read the story"), ("link", meta.get("link_label") or "Visit"),
                           ("paper", "Paper"), ("code", "Code")):
            href = meta.get(key, "")
            if href:
                if not href.startswith(("https://", "http://")):
                    fail(path, f"{key} should be a full address starting with https://")
                self.links.append((label, href))
        md = markdown.Markdown(
            extensions=["extra", "smarty", "sane_lists"],
            output_format="html",
        )
        self.html = md.convert(body)
        # Count only the words a reader sees: skip code inside <script>,
        # <style> and <svg> so a chart doesn't inflate the reading time.
        visible = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", self.html, flags=re.S | re.I)
        words = len(re.sub(r"<[^>]+>", " ", visible).split())
        self.minutes = max(1, math.ceil(words / WORDS_PER_MINUTE))
        self.url = f"{section.url}{self.slug}/"


def split_front_matter(text: str, path: Path) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        fail(path, "needs front matter between two --- lines at the top.")
    parts = text.split("\n---", 1)
    if len(parts) != 2:
        fail(path, "front matter isn't closed with a --- line.")
    head, body = parts[0][3:], parts[1].split("\n", 1)[-1] if "\n" in parts[1] else ""
    meta: dict[str, str] = {}
    for line in head.strip().splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            fail(path, f"can't read the front matter line: {line!r}")
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        meta[key.strip().lower()] = value
    return meta, body


def fail(path: Path, message: str):
    sys.exit(f"{path.name}: {message}")


# ---------------------------------------------------------------- templates
def esc(value: str) -> str:
    return html.escape(value, quote=True)


def nice_date(d: dt.date) -> str:
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def theme_boot() -> str:
    # Runs before the first paint so the page never flashes the wrong theme.
    return (
        "<script>(function(){var d=" + repr(THEME_DEFAULT) + ",t;"
        "try{t=localStorage.getItem('blog-theme')}catch(e){}"
        "if(t!=='light'&&t!=='dark'){t=d==='system'?(window.matchMedia&&"
        "matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'):d}"
        "document.documentElement.setAttribute('data-theme',t)})();</script>"
    )


def page(*, section: Section, title: str, description: str, canonical: str, root: str, body: str,
         og_type: str = "website") -> str:
    """root is the relative path from this page back to the section's index (/blog/ or /stories/)."""
    assets = root + section.assets
    # Footer: every other section, then this section's feed if it has one.
    links = "".join(f'<a href="{root}../{s.name}/">{s.title}</a>' for s in SECTIONS if s is not section)
    if section.feed:
        links += f'<a href="{root}feed.xml">RSS</a>'
    feed_link = (f'<link rel="alternate" type="application/rss+xml" title="{esc(AUTHOR)} · {esc(section.title)}" '
                 f'href="{root}feed.xml">\n') if section.feed else ""
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="{STATIC_THEME}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="generator" content="{GENERATOR}">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="{'#08111e' if STATIC_THEME == 'dark' else '#ffffff'}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(canonical)}">
<link rel="canonical" href="{esc(canonical)}">
{feed_link}<link rel="icon" type="image/png" sizes="32x32" href="{root}../favicons/favicon-32x32.png">
<link rel="apple-touch-icon" href="{root}../favicons/apple-touch-icon.png">
{theme_boot()}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="{assets}blog.css">
<script src="{assets}theme.js" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="bar">
    <a class="brand" href="{root}">{esc(AUTHOR)}</a>
    <button class="theme-toggle" type="button" aria-label="Switch to {'light' if STATIC_THEME == 'dark' else 'dark'} mode" aria-pressed="{'true' if STATIC_THEME == 'dark' else 'false'}">{ICON_MOON}{ICON_SUN}</button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="bar">
    <span>© {dt.date.today().year} {esc(AUTHOR)}</span>
    <span class="links">{links}<a href="https://github.com/brandonjgeo">GitHub</a><a href="https://linkedin.com/in/brandonjgeo">LinkedIn</a></span>
  </div>
</footer>
</body>
</html>
"""


def meta_line(post: Post) -> str:
    return (
        f'<time datetime="{post.date.isoformat()}">{nice_date(post.date)}</time>'
        f'<span class="dot" aria-hidden="true">·</span>'
        f"<span>{post.minutes} min read</span>"
    )


def render_story(post: Post) -> str:
    # A story reads like a page in a book, not an article: the title, an
    # optional subtitle, then the text. No byline, date or reading time.
    sub = f'\n    <p class="story-sub">{esc(post.description)}</p>' if post.description else ""
    body = f"""<article class="post story">
  <header class="story-header">
    <h1 class="post-title">{esc(post.title)}</h1>{sub}
  </header>
  <div class="prose prose-story">
{post.html}
  </div>
  <footer class="post-end">
    <a class="back" href="../">← All stories</a>
  </footer>
</article>"""
    return page(
        section=post.section,
        title=f"{post.title} · {AUTHOR}",
        description=post.description or post.section.lede,
        canonical=post.url,
        root="../",
        body=body,
        og_type="article",
    )


def contour_art(seed: str) -> str:
    # The picture on a tile that has no image: gold contour lines, like a
    # topographic map, shaped by the project's slug so each tile differs.
    rnd = random.Random(seed).random
    w, ht = 320, 200
    cx, cy = 70 + rnd() * 180, 50 + rnd() * 100
    phases = [rnd() * math.tau for _ in range(3)]
    amps = [0.10 + rnd() * 0.10, 0.05 + rnd() * 0.08, 0.03 + rnd() * 0.05]
    paths = []
    for ring in range(1, 10):
        r0 = ring * 22
        pts = []
        for k in range(48):
            a = k / 48 * math.tau
            wob = 1 + sum(amp * math.sin((i + 2) * a + ph + ring * 0.35)
                          for i, (amp, ph) in enumerate(zip(amps, phases)))
            pts.append(f"{cx + math.cos(a) * r0 * wob * 1.25:.1f},{cy + math.sin(a) * r0 * wob:.1f}")
        paths.append(f'<polygon points="{" ".join(pts)}"/>')
    return (f'<svg class="tile-art" viewBox="0 0 {w} {ht}" preserveAspectRatio="xMidYMid slice" '
            f'aria-hidden="true" focusable="false"><g>{"".join(paths)}</g></svg>')


def project_meta(post: Post) -> str:
    parts = [f"<span>{esc(post.year)}</span>"] + [f"<span>{esc(t)}</span>" for t in post.tags]
    return '<span class="dot" aria-hidden="true">·</span>'.join(parts)


def project_image(post: Post, prefix: str, cls: str, *, tile: bool) -> str:
    image = post.image if tile else post.hero
    src = image if image.startswith("https://") else prefix + image
    # On a tile the title says what the project is, so the picture is decoration.
    alt = "" if tile else post.hero_alt
    loading = ' loading="lazy"' if tile else ""
    return f'<img class="{cls}" src="{esc(src)}" alt="{esc(alt)}"{loading} decoding="async">'


def render_project(post: Post) -> str:
    dek = f'\n    <p class="post-dek">{esc(post.description)}</p>' if post.description else ""
    actions = ""
    if post.links:
        buttons = "".join(
            f'<a class="project-link" href="{esc(href)}" rel="noopener">{label} <span aria-hidden="true">↗</span></a>'
            for label, href in post.links
        )
        actions = f'\n    <p class="project-links">{buttons}</p>'
    hero = f"\n  <figure class=\"project-hero\">{project_image(post, '../', 'project-img', tile=False)}</figure>" if post.hero else ""
    body = f"""<article class="post project">
  <header class="post-header">
    <h1 class="post-title">{esc(post.title)}</h1>{dek}
    <div class="post-meta">
      <span class="when">{project_meta(post)}</span>
    </div>{actions}
  </header>{hero}
  <div class="prose">
{post.html}
  </div>
  <footer class="post-end">
    <a class="back" href="../">← All projects</a>
  </footer>
</article>"""
    return page(
        section=post.section,
        title=f"{post.title} · {AUTHOR}",
        description=post.description or post.section.lede,
        canonical=post.url,
        root="../",
        body=body,
        og_type="article",
    )


def render_project_grid(section: Section, posts: list[Post]) -> str:
    # A grid of tiles: picture, year and tags, title, one-line summary.
    if posts:
        tiles = []
        for p in posts:
            art = project_image(p, "", "tile-img", tile=True) if p.image else contour_art(p.slug)
            dek = f'\n          <p class="tile-dek">{esc(p.description)}</p>' if p.description else ""
            tiles.append(f"""    <li class="tile">
      <a href="{p.slug}/">
        <div class="tile-media">{art}</div>
        <div class="tile-body">
          <p class="tile-meta">{project_meta(p)}</p>
          <h2 class="tile-title">{esc(p.title)}</h2>{dek}
        </div>
      </a>
    </li>""")
        listing = '<ul class="tiles">\n' + "\n".join(tiles) + "\n  </ul>"
    else:
        listing = f'<p class="empty">The first {section.item} is on its way.</p>'
    body = f"""<section class="index portfolio-index">
  <h1 class="works-title">{esc(section.title)}</h1>
  {listing}
</section>"""
    return page(
        section=section,
        title=f"{section.title} · {AUTHOR}",
        description=section.lede,
        canonical=section.url,
        root="",
        body=body,
    )


def render_post(post: Post) -> str:
    if post.section is STORIES:
        return render_story(post)
    if post.section is PORTFOLIO:
        return render_project(post)
    section = post.section
    dek = f'\n    <p class="post-dek">{esc(post.description)}</p>' if post.description else ""
    body = f"""<article class="post">
  <header class="post-header">
    <h1 class="post-title">{esc(post.title)}</h1>{dek}
    <div class="post-meta">
      <span class="byline">{esc(AUTHOR)}</span>
      <span class="when">{meta_line(post)}</span>
    </div>
  </header>
  <div class="prose">
{post.html}
  </div>
  <footer class="post-end">
    <a class="back" href="../">← All posts</a>
  </footer>
</article>"""
    return page(
        title=f"{post.title} · {AUTHOR}",
        section=section,
        description=post.description or section.lede,
        canonical=post.url,
        root="../",
        body=body,
        og_type="article",
    )


def render_story_list(section: Section, posts: list[Post]) -> str:
    # An author's list of works: just the titles, newest first.
    if posts:
        items = "\n".join(f'    <li><a href="{p.slug}/">{esc(p.title)}</a></li>' for p in posts)
        listing = f'<ul class="works">\n{items}\n  </ul>'
    else:
        listing = f'<p class="empty">The first {section.item} is on its way.</p>'
    body = f"""<section class="index works-index">
  <h1 class="works-title">{esc(section.title)}</h1>
  {listing}
</section>"""
    return page(
        section=section,
        title=f"{section.title} · {AUTHOR}",
        description=section.lede,
        canonical=section.url,
        root="",
        body=body,
    )


def render_index(section: Section, posts: list[Post]) -> str:
    if section is STORIES:
        return render_story_list(section, posts)
    if section is PORTFOLIO:
        return render_project_grid(section, posts)
    if posts:
        items = "\n".join(
            f"""    <li class="entry">
      <a href="{p.slug}/">
        <p class="entry-meta">{meta_line(p)}</p>
        <h2 class="entry-title">{esc(p.title)}</h2>
        {f'<p class="entry-dek">{esc(p.description)}</p>' if p.description else ''}
      </a>
    </li>"""
            for p in posts
        )
        listing = f'<ol class="entries" reversed>\n{items}\n  </ol>'
    else:
        listing = f'<p class="empty">The first {section.item} is on its way.</p>'
    body = f"""<section class="index">
  <h1 class="visually-hidden">{esc(section.title)}</h1>
  {listing}
</section>"""
    return page(
        section=section,
        title=f"{section.title} · {AUTHOR}",
        description=section.lede,
        canonical=section.url,
        root="",
        body=body,
    )


def render_feed(section: Section, posts: list[Post]) -> str:
    def rfc822(d: dt.date) -> str:
        return dt.datetime(d.year, d.month, d.day, 12, tzinfo=dt.timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")

    items = "\n".join(
        f"""  <item>
    <title>{esc(p.title)}</title>
    <link>{p.url}</link>
    <guid isPermaLink="true">{p.url}</guid>
    <pubDate>{rfc822(p.date)}</pubDate>
    <description>{esc(p.description or p.title)}</description>
  </item>"""
        for p in posts[:20]
    )
    return f"""<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0">
<channel>
  <title>{esc(AUTHOR)} · {esc(section.title)}</title>
  <link>{section.url}</link>
  <description>{esc(section.lede)}</description>
  <language>en</language>
{items}
</channel>
</rss>
"""


# ---------------------------------------------------------------- build
def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path.relative_to(SITE_DIR)}")


def build(section: Section) -> None:
    posts = [Post(p, section) for p in sorted(section.sources.glob("*.md"))]
    seen: dict[str, Path] = {}
    for p in posts:
        if p.slug in seen:
            fail(p.source, f"uses the same URL as {seen[p.slug].name}.")
        seen[p.slug] = p.source
    today = dt.datetime.now(ZoneInfo(TIME_ZONE)).date()
    live = sorted((p for p in posts if not p.draft and p.date <= today),
                  key=lambda p: (p.date, p.title), reverse=True)

    # Remove pages for posts that were deleted, renamed, turned into drafts
    # or moved to a later date.
    # Only folders this script made are touched.
    keep = {p.slug for p in live}
    section.dir.mkdir(exist_ok=True)
    for child in section.dir.iterdir():
        index = child / "index.html"
        if child.is_dir() and child.name not in keep and child.name not in RESERVED and index.exists():
            if f'name="generator" content="{GENERATOR}"' in index.read_text(encoding="utf-8"):
                shutil.rmtree(child)
                print(f"removed {section.name}/{child.name}/")

    for p in live:
        write(section.dir / p.slug / "index.html", render_post(p))
    write(section.dir / "index.html", render_index(section, live))
    if section.feed:
        write(section.dir / "feed.xml", render_feed(section, live))
    drafts = sum(p.draft for p in posts)
    later = sorted(p.date.isoformat() for p in posts if not p.draft and p.date > today)
    word = {"post": "posts", "story": "stories", "project": "projects"}[section.item]
    print(f"{section.name}: {len(live)} {word} published"
          + (f", {drafts} draft(s) skipped" if drafts else "")
          + (f", {len(later)} waiting for {', '.join(later)}" if later else ""))


def main() -> None:
    for section in SECTIONS:
        build(section)


if __name__ == "__main__":
    main()
