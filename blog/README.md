# Blog

A static Markdown blog served at <https://brandonjgeo.github.io/blog/>. No tracking, no analytics, no framework. It lives entirely in this `blog/` folder, so the landing page (`/index.html`) is never touched.

## Add a post

1. Make a new file in `blog/posts/`, named for the address you want. `blog/posts/mapping-with-agents.md` is published at `/blog/mapping-with-agents/`. Use lowercase letters, numbers and dashes.
2. Start it with front matter, then write in Markdown:

   ```markdown
   ---
   title: Mapping with agents
   date: 2027-01-10
   description: One or two sentences shown under the title and on the blog index.
   ---

   Your post starts here.
   ```

3. Commit it to `main`. The **Build blog** GitHub Action turns the Markdown into HTML and commits the result, and GitHub Pages publishes it a minute or two later.

That works from the GitHub website too: open `blog/posts/`, choose **Add file → Create new file**, paste, and commit.

### Optional front matter

| Field         | What it does                                                      |
| ------------- | ----------------------------------------------------------------- |
| `draft: true` | Keeps the post off the site until you remove the line.            |
| future `date` | Holds the post back until that day starts in Los Angeles time.    |
| `slug: name`  | Sets the address yourself instead of using the file name.         |

### Images

Put images in `blog/assets/images/` and link them from a post with a relative path:

```markdown
![A short description of the image](../assets/images/my-map.png)
```

### Charts and custom HTML

A post can hold raw HTML, inline SVG and `<script>` tags. They pass through the build untouched. Three rules keep them working:

- Start the HTML at the beginning of a line, with a blank line before and after it.
- Markdown isn't read inside an HTML block, so write HTML there (`<strong>`, not `**`).
- Code inside `<script>`, `<style>` and `<svg>` doesn't count toward the reading time.

A fixed chart drawn as SVG. `currentColor` makes the line follow the light or dark theme:

```html
<figure>
<svg viewBox="0 0 400 160" role="img" aria-label="Closing price, Jan to Jun">
  <polyline points="0,120 80,90 160,100 240,60 320,70 400,30"
            fill="none" stroke="currentColor" stroke-width="2"/>
</svg>
<figcaption>Closing price, January to June</figcaption>
</figure>
```

A chart drawn by a library, here [Chart.js](https://www.chartjs.org/) from a CDN:

```html
<figure>
<canvas id="price-chart" aria-label="Closing price" role="img"></canvas>
<figcaption>Closing price, January to June</figcaption>
</figure>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
new Chart(document.getElementById("price-chart"), {
  type: "line",
  data: {
    labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    datasets: [{ label: "Close", data: [112, 118, 115, 126, 124, 133] }]
  }
});
</script>
```

Give each chart its own `id` when a post has more than one. Figures, SVGs and canvases shrink to fit the column on a phone.

### Charts with live data

[S&P 500 vs Nasdaq-100](https://brandonjgeo.github.io/blog/sp500-vs-nasdaq100/) is a worked example. The **Refresh index data** GitHub Action (`.github/workflows/index-data.yml`) runs `blog/_build/fetch_indexes.py` each weekday morning, writes `blog/assets/data/sp500-vs-nasdaq100.json` and commits it when the numbers change. The post loads that file from this site and `blog/assets/charts/index-compare.js` draws it, so readers' browsers never call an outside service. You can also run the Action by hand from the **Actions** tab.

## Stories

Short fiction lives at <https://brandonjgeo.github.io/stories/>, built by the same script with the same look. Add a story the same way as a post, but in `stories/posts/`: `stories/posts/the-long-walk.md` is published at `/stories/the-long-walk/`. Front matter is the same (`title`, `date`, and optionally `description`, `draft` and `slug`). The `date` only sets the order, newest first; it isn't shown.

The stories page is a plain list of titles, like an author's list of works, with no dates, summaries or reading times. A story page is set like a book: the title is centered, `description` (if you give one) appears under it as an italic subtitle, paragraphs run on with an indent instead of a blank gap, and a line with `* * *` (or `---`) marks a scene break. Stories have their own RSS feed at `/stories/feed.xml`.

`stories/posts/the-surveyor.md` is a placeholder. Replace it with your first story, or add `draft: true` to hide it.

## Portfolio

Projects live at <https://brandonjgeo.github.io/portfolio/>, built by the same script with the same look. The page is a grid of tiles: one column on a phone, two on a tablet and three on a wide screen. Each tile opens a project page.

Add a project as a Markdown file in `portfolio/projects/`: `portfolio/projects/field-mapper.md` is published at `/portfolio/field-mapper/`. The page itself is written like a blog post, with headings, images, charts and code.

```markdown
---
title: Field mapper
date: 2026-11-01
description: One line shown on the tile and under the title.
tags: Geospatial, Agentic AI
image: images/field-mapper.png
image_alt: A map of the survey area with routes drawn in gold
link: https://example.com/field-mapper
code: https://github.com/brandonjgeo/field-mapper
---

What the project was, what you built and what came of it.
```

| Field         | What it does                                                                 |
| ------------- | ---------------------------------------------------------------------------- |
| `title`, `date` | Needed. `date` sets the order, newest first.                               |
| `description` | The one-line summary on the tile and under the title.                         |
| `tags`        | Comma-separated topics, shown on the tile and the project page.              |
| `year`        | What the tile shows as the year, like `2024 to 2025`. Defaults to the year of `date`. |
| `image`       | A picture in `portfolio/images/`, or an `https://` address. Shown on the tile (cropped to 16:10) and at the top of the project page. Without one, the tile gets gold contour lines drawn from the project's address. |
| `image_alt`   | A short description of the picture, for screen readers.                       |
| `hero`, `hero_alt` | A different picture for the top of the project page, or `hero: none` for none there. |
| `post`        | Adds a **Read the story** button, for a blog post about the project. Use its full address, like `https://brandonjgeo.github.io/blog/my-post/`. |
| `link`        | Adds a **Visit** button to the live project.                                  |
| `link_label`  | Renames the **Visit** button, like `View story map`.                          |
| `paper`       | Adds a **Paper** button, for a paper or report about the project.             |
| `code`        | Adds a **Code** button to its source.                                          |
| `draft: true`, `slug` | Same as for posts.                                                     |

The portfolio has no RSS feed. The footer on every page links the blog, stories and portfolio to each other.

## Build it yourself (optional)

```sh
python3 -m pip install markdown
python3 blog/_build/build.py
```

Then open `blog/index.html` in a browser, or run `python3 -m http.server` at the repo root and visit <http://localhost:8000/blog/>.

## How it fits together

| Path                       | What it is                                           |
| -------------------------- | ---------------------------------------------------- |
| `blog/posts/*.md`          | Your posts. The only files you need to edit.         |
| `stories/posts/*.md`       | Your stories.                                        |
| `portfolio/projects/*.md`  | Your projects. Pictures go in `portfolio/images/`.   |
| `blog/_build/build.py`     | Turns posts into pages. Settings are at the top.     |
| `blog/assets/`             | Styles (`blog.css`) and the light/dark toggle.       |
| `blog/assets/data/`        | Data files for charts, refreshed by an Action.       |
| `blog/index.html`, `blog/<slug>/`, `blog/feed.xml` | Generated. Don't edit by hand. |
| `stories/index.html`, `stories/<slug>/`, `stories/feed.xml` | Generated. Don't edit by hand. |
| `portfolio/index.html`, `portfolio/<slug>/` | Generated. Don't edit by hand. |

The blog, stories and portfolio open in dark mode. A reader's light/dark choice is kept in their own browser. To open on the white page instead, set `THEME_DEFAULT = "light"` in `build.py`, or `"system"` to follow the reader's device setting.
