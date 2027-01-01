---
title: Magis
date: 2027-01-01
year: 2027
description: A free, open source GIS for the desktop and the web, with an AI agent that plans and runs the work. It grew out of GIS Pro.
tags: GIS, Agents, Generative AI, Open source
image: images/magis-tile.svg
hero: none
link: https://brandonjgeo.github.io/Magis/
link_label: See the site
code: https://github.com/brandonjgeo/Magis
---

There's more to every place. Magis is my free, open source GIS for making maps and doing spatial analysis. It has two parts: **Magis Desktop**, a full desktop GIS with an AI agent that plans and runs the work, and **Magis Enterprise**, which shares that work as web maps, stories, dashboards and field apps.

Version 1.0.0 came out on January 1, 2027, for Windows 10 and 11, with a build for Apple Silicon Macs in preview that hasn't been tested yet. The installers are on [GitHub](https://github.com/brandonjgeo/Magis/releases/latest).

## Magis Desktop

- **A full GIS:** 130 geoprocessing tools in one searchable Toolbox, covering overlay, proximity, rasters, networks, lidar, statistics, GeoAI and GRASS.
- **Any data:** GeoPackage, shapefile, file geodatabase, GeoTIFF, lidar, GeoParquet, CSV, PostGIS, SQL Server, OGC and ArcGIS REST services, and cloud storage.
- **Editing and COGO:** snapping, bearings and distances, curves, and traverses with compass-rule adjustment.
- **Maps to share:** 2D, 3D and globe views, symbology with live preview, and print layouts with map series.
- **Repeatable work:** pipelines that rerun tools on a schedule, and team projects that a team can share through a OneDrive, SharePoint, Dropbox or Google Drive folder.
- **Other worlds:** besides Earth, it maps 14 other worlds, from the Moon and Mars to Titan and Pluto, each with its own coordinate system and basemaps.

## An agent that does the work

You describe the job, and the agent plans the steps with Magis's own tools, runs them and checks the results. It doesn't stop at the analysis: it can symbolize and label the layers, set the basemap and lay out a map ready to print. It can also clean up data to your standards, and turn a repeatable job into a pipeline.

I built it around a few rules:

- **You stay in charge.** By default, every plan waits for you to press Run plan, and the agent asks before steps that change existing data.
- **Nothing is overwritten.** Results arrive as new layers, every step lands in History as Python, and Undo takes any step back.
- **You choose the model, or none.** Claude, OpenAI, Gemini, Bedrock and many others, a model on your own computer, or a built-in planner that works fully offline. Nothing leaves your computer until you pick one.
- **It's open to other tools.** The same tools work from Claude Code or any other MCP client, and from your own scripts through the `magis` Python library.

## Magis Enterprise

- **Web maps, stories, dashboards, portfolios and field apps,** published straight from the desktop app, and every page works on phones and tablets.
- **Two ways to run it:** a free public site on GitHub Pages, or a portal server on Windows, Linux or Docker, with Viewer, Creator and Administrator accounts and teams.
- **No secrets published:** every file is checked for tokens and keys before it goes out, and nothing is published if one turns up.

## Where it started

Magis began as GIS Pro, my GIS assistant plugin for ChatGPT, which people have used in over 50,000 conversations. In December 2026 GIS Pro became an open skill for ChatGPT, Claude, Gemini and other tools, and I started planning a desktop app around it. That app is Magis. I renamed it because "GIS Pro" was too close to ArcGIS Pro and to an existing mobile app.

The original skill lives on inside Magis as the agent's GIS expertise. Magis is open source under the MIT License, free to use with no licenses or seats.
