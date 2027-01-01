#!/usr/bin/env python3
"""Build the home page, the writing pages and the project pages.

Reads every Markdown file in blog/posts/, stories/posts/ and
portfolio/projects/ and writes:
  index.html                 the home page: the intro reel, the project tiles
                             and up to three featured pieces of writing,
                             filled into blog/_build/home.html
  blog/index.html            Writing: every post and story in one list,
                             with All, Posts and Stories filters
  blog/<slug>/index.html     one page per post     ->  /blog/<slug>/
  stories/<slug>/index.html  one page per story    ->  /stories/<slug>/
  portfolio/<slug>/index.html one page per project ->  /portfolio/<slug>/
  blog/feed.xml              an RSS feed of posts and stories
  stories/feed.xml           an RSS feed of stories only

/stories/ and /portfolio/ have no page of their own any more: they send the
reader to Writing and to the Portfolio section of the home page, so old links
keep working. All pages but the home page share one set of templates and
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
BLOG_TITLE = "Writing"
# Not shown on the page; used for search results, link previews and the RSS feed.
BLOG_LEDE = "Posts and short stories by Brandon George."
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

# The home page shows at most this many pieces of writing: the ones marked
# featured: true, newest first, or the newest ones when none are marked.
HOME_WRITING = 3

# Social links, drawn as icons on the right of every footer.
SOCIAL = [
    ('GitHub', 'https://github.com/brandonjgeo', '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.56-.29-5.25-1.28-5.25-5.69 0-1.26.45-2.29 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.8 1.19 1.83 1.19 3.09 0 4.42-2.69 5.39-5.26 5.68.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5Z"/></svg>'),
    ('LinkedIn', 'https://linkedin.com/in/brandonjgeo', '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13ZM7.12 20.45H3.56V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0Z"/></svg>'),
    ('X', 'https://x.com/brandonjgeo', '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.24 2.25h3.31l-7.23 8.26 8.5 11.24h-6.66l-5.21-6.82-5.97 6.82H1.67l7.73-8.84L1.25 2.25h6.83l4.71 6.23 5.45-6.23Zm-1.16 17.52h1.83L7.08 4.13H5.12l11.96 15.64Z"/></svg>'),
]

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
                 sources: str = "posts", feed: bool = True, label: str = ""):
        self.name = name            # folder and URL: /<name>/
        self.title = title
        self.lede = lede
        self.item = item            # "post", "story" or "project", used in labels
        self.assets = assets        # path from this section's index to blog/assets/
        self.feed = feed            # whether it gets an RSS feed
        self.label = label          # the word before the date in Writing: "Post" or "Story"
        self.dir = SITE_DIR / name
        self.sources = self.dir / sources
        self.url = f"{SITE_URL}/{name}/"


BLOG = Section(name="blog", title=BLOG_TITLE, lede=BLOG_LEDE, item="post",
               assets="assets/", label="Post")
STORIES = Section(name="stories", title=STORIES_TITLE, lede=STORIES_LEDE, item="story",
                  assets="../blog/assets/", label="Story")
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
        # Shown on the home page (posts and stories; see HOME_WRITING).
        self.featured = meta.get("featured", "").lower() in {"true", "yes", "1"}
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
        for key, label in (("link", meta.get("link_label") or "Visit"), ("paper", "Paper"), ("code", "Code")):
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


def social_links() -> str:
    return "".join(
        f'<a href="{esc(href)}" rel="noopener" aria-label="{esc(name)}" title="{esc(name)}">{svg}</a>'
        for name, href, svg in SOCIAL
    )


def footer_html(cls: str = "site-footer") -> str:
    # The same footer on every page: the name on the left, social icons on the right.
    attr = f' class="{cls}"' if cls else ""
    return f"""<footer{attr}>
  <div class="bar">
    <span>© {dt.date.today().year} {esc(AUTHOR)}</span>
    <span class="social" role="group" aria-label="Social links">{social_links()}</span>
  </div>
</footer>"""


def page(*, section: Section, title: str, description: str, canonical: str, root: str, body: str,
         og_type: str = "website", extra_head: str = "") -> str:
    """root is the relative path from this page back to the section's index (/blog/ or /stories/)."""
    assets = root + section.assets
    home = root + "../"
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
<script src="{assets}theme.js" defer></script>{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="bar">
    <a class="brand" href="{home}">{esc(AUTHOR)}</a>
    <button class="theme-toggle" type="button" aria-label="Switch to {'light' if STATIC_THEME == 'dark' else 'dark'} mode" aria-pressed="{'true' if STATIC_THEME == 'dark' else 'false'}">{ICON_MOON}{ICON_SUN}</button>
  </div>
</header>
<main id="main">
{body}
</main>
{footer_html()}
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
    <a class="back" href="../../blog/">← All writing</a>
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
    <a class="back" href="../../#work">← All projects</a>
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


def project_tiles(posts: list[Post], prefix: str) -> str:
    # A grid of tiles: picture, year and tags, title, one-line summary.
    # prefix is the path from the page that shows them to portfolio/.
    tiles = []
    for p in posts:
        art = project_image(p, prefix, "tile-img", tile=True) if p.image else contour_art(p.slug)
        dek = f'\n          <p class="tile-dek">{esc(p.description)}</p>' if p.description else ""
        tiles.append(f"""    <li class="tile">
      <a href="{prefix}{p.slug}/">
        <div class="tile-media">{art}</div>
        <div class="tile-body">
          <p class="tile-meta">{project_meta(p)}</p>
          <h2 class="tile-title">{esc(p.title)}</h2>{dek}
        </div>
      </a>
    </li>""")
    return '  <ul class="tiles">\n' + "\n".join(tiles) + "\n  </ul>"


def render_redirect(section: Section, target: str, where: str) -> str:
    # /stories/ and /portfolio/ now live elsewhere; this page sends old links on.
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="generator" content="{GENERATOR}">
<title>{esc(section.title)} · {esc(AUTHOR)}</title>
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{SITE_URL}/{where}">
<script>location.replace({target!r})</script>
</head>
<body>
<p><a href="{target}">{esc(section.title)} has moved. Continue</a></p>
</body>
</html>
"""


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
    <a class="back" href="../">← All writing</a>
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


def item_href(p: Post, from_section: Section) -> str:
    # The link to a post or story from a page in from_section's folder.
    return f"{p.slug}/" if p.section is from_section else f"../{p.section.name}/{p.slug}/"


def writing_meta(p: Post) -> str:
    return (f'<span class="kind">{p.section.label}</span><span class="dot" aria-hidden="true">·</span>'
            + meta_line(p))


def render_writing(section: Section, posts: list[Post]) -> str:
    # Writing: every post and story, newest first, each marked Post or Story,
    # with filters for one kind. #posts or #stories in the address picks one.
    items = "\n".join(
        f"""    <li class="entry" data-kind="{p.section.item}">
      <a href="{item_href(p, section)}">
        <p class="entry-meta">{writing_meta(p)}</p>
        <h2 class="entry-title">{esc(p.title)}</h2>
        {f'<p class="entry-dek">{esc(p.description)}</p>' if p.description else ''}
      </a>
    </li>"""
        for p in posts
    )
    listing = f'<ol class="entries" reversed>\n{items}\n  </ol>' if posts else ""
    kinds = [("post", "Posts"), ("story", "Stories")]
    # Shown when the chosen filter has nothing in it yet.
    empty = f'\n  <p class="empty" id="none"{"" if not posts else " hidden"}>The first post is on its way.</p>'
    buttons = '<button type="button" data-f="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" data-f="{k}" aria-pressed="false">{label}</button>' for k, label in kinds
    )
    script = """<script>
(function () {
  var buttons = [].slice.call(document.querySelectorAll(".filter button"));
  var items = [].slice.call(document.querySelectorAll(".entry"));
  var none = document.getElementById("none");
  function show(kind) {
    var count = 0;
    buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.f === kind)); });
    items.forEach(function (li) {
      var on = kind === "all" || li.dataset.kind === kind;
      li.hidden = !on;
      if (on) count++;
    });
    none.textContent = "The first " + (kind === "story" ? "story" : "post") + " is on its way.";
    none.hidden = count > 0;
  }
  buttons.forEach(function (b) { b.addEventListener("click", function () { show(b.dataset.f); }); });
  show(location.hash === "#stories" ? "story" : location.hash === "#posts" ? "post" : "all");
})();
</script>"""
    body = f"""<section class="index">
  <h1 class="works-title">{esc(section.title)}</h1>
  <div class="filter" role="group" aria-label="Show">{buttons}</div>
  {listing}{empty}
</section>
{script}"""
    return page(
        section=section,
        title=f"{section.title} · {AUTHOR}",
        description=section.lede,
        canonical=section.url,
        root="",
        body=body,
    )


def render_home(projects: list[Post], writing: list[Post]) -> str:
    # The home page: blog/_build/home.html with the project tiles, the
    # featured writing and the footer filled in.
    template = (Path(__file__).resolve().parent / "home.html").read_text(encoding="utf-8")
    featured = [p for p in writing if p.featured][:HOME_WRITING] or writing[:HOME_WRITING]
    rows = "".join(
        f'<a href="{p.section.name}/{p.slug}/"><span class="row"><b>{esc(p.title)}</b>'
        f'<time datetime="{p.date.isoformat()}">{p.section.label} · {nice_date(p.date)}</time></span>'
        + (f"<p>{esc(p.description)}</p>" if p.description else "") + "</a>"
        for p in featured
    )
    posts = f'<div class="posts">{rows}</div>' if featured else '<p class="empty">The first post is on its way.</p>'
    tiles = project_tiles(projects, "portfolio/") if projects else '<p class="empty">The first project is on its way.</p>'
    for mark, value in (("<!--@PORTFOLIO-->", tiles), ("<!--@WRITING-->", posts), ("<!--@FOOTER-->", footer_html(""))):
        if mark not in template:
            sys.exit(f"home.html: the {mark} marker is missing.")
        template = template.replace(mark, value)
    return template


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


def build(section: Section) -> list[Post]:
    """Write one page per live item in the section and return them, newest first."""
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
    drafts = sum(p.draft for p in posts)
    later = sorted(p.date.isoformat() for p in posts if not p.draft and p.date > today)
    word = {"post": "posts", "story": "stories", "project": "projects"}[section.item]
    print(f"{section.name}: {len(live)} {word} published"
          + (f", {drafts} draft(s) skipped" if drafts else "")
          + (f", {len(later)} waiting for {', '.join(later)}" if later else ""))
    return live


def newest_first(posts: list[Post]) -> list[Post]:
    return sorted(posts, key=lambda p: (p.date, p.title), reverse=True)


def main() -> None:
    posts, stories, projects = (build(s) for s in SECTIONS)
    writing = newest_first(posts + stories)
    write(BLOG.dir / "index.html", render_writing(BLOG, writing))
    write(BLOG.dir / "feed.xml", render_feed(BLOG, writing))
    write(STORIES.dir / "feed.xml", render_feed(STORIES, stories))
    write(STORIES.dir / "index.html", render_redirect(STORIES, "../blog/#stories", "blog/"))
    write(PORTFOLIO.dir / "index.html", render_redirect(PORTFOLIO, "../#work", ""))
    write(SITE_DIR / "index.html", render_home(projects, writing))


if __name__ == "__main__":
    main()
