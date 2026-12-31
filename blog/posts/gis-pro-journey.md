---
title: Map the world you want
date: 2026-12-30
draft: true
description: How GIS Pro grew from a custom GPT into a skill for ChatGPT, Gemini and Claude, and then into GIS Pro Desktop and GIS Pro Enterprise.
---

A few years ago, in a job interview, I was asked what my contributions to the field were. I gave an answer about the projects I'd worked on and the teams I'd been part of. But the question stayed with me long after the interview ended, because the honest answer was that my contributions to GIS as a field were very small, maybe none at all. I had used the tools well. I hadn't given much back to the people who use them.

GIS Pro is the closest thing I have to a better answer. This is the story of how it got here.

## It started as a custom GPT

At the start of 2024, I released GIS Pro as a custom GPT in ChatGPT: a set of instructions with a name, shared with anyone who wanted to use it. I built it for the people I work alongside every day, GIS analysts and anyone else trying to get more out of their maps.

GIS Pro helps with everything from a first map to advanced spatial analysis, and it writes, explains and debugs the Python that so much GIS work depends on, from ArcPy to GDAL and GeoPandas. When a question is unclear, it asks before it answers.

People used it. GIS Pro has been part of more than 50,000 conversations and has over 500 reviews, averaging 4.3 stars. Almost every update through 2024 came from what users told me:

- **More to work with:** support for more Python libraries and clearer conversation starters.
- **Fewer errors:** fixes to error handling that users reported.
- **Shorter answers:** less text after each reply, after users said the extra text got in the way.

I even hid a small easter egg in it, which I'll leave for you to find.

## A custom GPT was really a skill

What I didn't see at the time was that the valuable part of GIS Pro was never ChatGPT itself. It was the instructions: how to think through a GIS problem, which tool fits which job, and what good ArcPy, PyQGIS and GDAL code looks like. Today we call that a skill, and there is now an open format for skills that many AI assistants can read.

So this month GIS Pro grew past one app. The same instructions ran as:

- **A custom GPT** in ChatGPT, where it started.
- **A gem** in the Gemini app.
- **A plugin** for Claude and Claude Code.

That was one GIS Pro, wherever you already worked. But a skill can only tell you how to run an analysis. It can't run it for you, and closing that gap is what came next.

## GIS Pro Desktop

[GIS Pro Desktop](https://github.com/brandonjgeo/GIS-Pro) is a desktop GIS for the everyday work people do in ArcGIS Pro and QGIS. Version 0.1.0 came out this week as a working prototype for Windows 10 and 11, and a build for Apple Silicon Macs is on the way.

It already covers a lot of ground. It opens almost any vector, raster, lidar or database format, has more than a hundred geoprocessing tools, edits features (including COGO from survey bearings and distances), designs print layouts, and works in 2D, 3D or on a globe. It also has GeoAI tools for classifying imagery and finding clusters and outliers.

What makes it different is the agent built into it. You describe the work you need, and the agent plans the steps with GIS Pro's own tools, runs them and reports back with charts and tables. It doesn't stop at the analysis: it can symbolize and label the layers, set the basemap and lay out a map ready to print. It can also clean up data and make it follow your standards, and turn a repeatable job into a pipeline that runs on a schedule.

I built it around a few rules I won't bend on:

- **You stay in charge.** By default, every plan waits for you to press Run plan, and the agent always asks before steps that change existing data.
- **Nothing is overwritten.** Results arrive as new layers, and Undo takes any step back, whoever took it.
- **Every step can be rerun.** Each one lands in History as Python, so a whole session can be saved as a script.
- **You choose the model, or none.** Nothing leaves your computer until you pick a provider: Claude, OpenAI, Gemini and many others, a model running on your own machine, or a built-in planner that works fully offline.

The skill didn't go away. It lives on inside the desktop app as the agent's GIS expertise. The same tools are also offered to other AI assistants through the Model Context Protocol, and to Python through gpropy, a library that can run every tool in the app.

## GIS Pro Enterprise

A map is only useful if people can see it. [GIS Pro Enterprise](https://github.com/brandonjgeo/GIS-Pro/blob/main/enterprise/README.md) is the web side of GIS Pro, for sharing work with a team or the public. It makes web maps, stories, dashboards, portfolios and field apps for collecting data on a phone, and every page works on phones and tablets.

It runs in two ways. A free GitHub Pages site makes a public site from a GitHub repository, published straight from the desktop app. A portal server, which can run on your own computer, keeps content private to people with accounts, with Viewer, Creator and Administrator roles and teams that share projects. Teams can also share a project through a OneDrive, SharePoint, Dropbox or Google Drive folder, with no server at all.

Both are open source under the Apache 2.0 license, free to use with no licences or seats.

## Map the world you want

There's a line inside the program that sums up why I built it:

<figure class="pull-quote">
<blockquote><p>Map the world you want.</p></blockquote>
<figcaption>GIS Pro</figcaption>
</figure>

Maps have always been a way to understand the world, but they are also a way to change it. A map can show where a fire station should go, which trees are storing the most carbon or which neighborhoods a new bus line would reach. The hard part has rarely been the idea. It has been the software, the scripts and the hours in between. GIS Pro is my attempt to shrink that distance, so more people can make the maps they have in mind.

I still think back to that interview question. I don't think GIS Pro makes my contribution to the field a big one. But 50,000 conversations means a lot of people got unstuck on a script, finished an analysis or learned something new about their data. Now anyone can download a full GIS, with an agent that does the work alongside them, for free. If the honest answer used to be "very small to none," I hope it's now a little bit bigger.

---

GIS Pro Desktop and Enterprise are on [GitHub](https://github.com/brandonjgeo/GIS-Pro), with the installers under [Releases](https://github.com/brandonjgeo/GIS-Pro/releases). The original custom GPT is still in the [GPT Store](https://chat.openai.com/g/g-rBNN9ZZSy-gis-pro). The project page is in my [portfolio](../../portfolio/gis-pro/).
