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
| `slug: name`  | Sets the address yourself instead of using the file name.         |

### Images

Put images in `blog/assets/images/` and link them from a post with a relative path:

```markdown
![A short description of the image](../assets/images/my-map.png)
```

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
| `blog/_build/build.py`     | Turns posts into pages. Settings are at the top.     |
| `blog/assets/`             | Styles (`blog.css`) and the light/dark toggle.       |
| `blog/index.html`, `blog/<slug>/`, `blog/feed.xml` | Generated. Don't edit by hand. |

The light/dark choice is kept in the reader's own browser. To open the blog in the reader's system theme instead of white, set `THEME_DEFAULT = "system"` in `build.py`.
