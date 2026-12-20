---
title: Hello, world
date: 2026-12-20
description: A first post to start the blog, and a quick look at how posts are formatted here.
---

This is the first post on the blog. It lives in one Markdown file, `blog/posts/hello-world.md`, and the file name becomes its address: **/blog/hello-world/**.

## What I'll write about

Mostly the things I spend my days on:

- Geospatial science, and what changes when maps meet machine learning
- Agentic AI, and building systems that do real work
- Leadership, and what I'm learning about building teams

> Writing is how I find out what I actually think.

## How a post is put together

Headings, lists, quotes, links like [my GitHub](https://github.com/brandonjgeo) and code all come straight from Markdown:

```python
import geopandas as gpd

parcels = gpd.read_file("parcels.geojson")
print(parcels.area.describe())
```

---

That's it for now. More soon.
