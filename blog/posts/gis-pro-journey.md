---
title: Map the world you want
date: 2026-12-30
draft: true
description: How GIS Pro grew from a custom GPT into a skill for ChatGPT, Gemini and Claude, and where it goes next as a desktop and enterprise GIS.
---

A few years ago, in a job interview, I was asked what my contributions to the field were. I gave an answer about the projects I'd worked on and the teams I'd been part of. But the question stayed with me long after the interview ended, because the honest answer was that my contributions to GIS as a field were very small, maybe none at all. I had used the tools well. I hadn't given much back to the people who use them.

GIS Pro is the closest thing I have to a better answer. This is the story of how it got here.

## It started as a custom GPT

In late 2023, OpenAI made it possible for anyone to build a custom GPT: a set of instructions with a name, shared with anyone who wanted to use it. I built one for the people I work alongside every day, GIS analysts and anyone else trying to get more out of their maps.

I called it GIS Pro. It helps with everything from a first map to advanced spatial analysis, and it writes, explains and debugs the Python that so much GIS work depends on, from ArcPy to GDAL and GeoPandas. When a question is unclear, it asks before it answers.

People used it. GIS Pro has been part of more than 50,000 conversations and has over 500 reviews, averaging 4.3 stars. Almost every update since then came from what users told me:

- **More to work with:** support for more Python libraries and clearer conversation starters.
- **Fewer errors:** fixes to error handling that users reported.
- **Shorter answers:** less text after each reply, after users said the extra text got in the way.

I even hid a small easter egg in it, which I'll leave for you to find.

## A custom GPT was really a skill

What I didn't see at the time was that the valuable part of GIS Pro was never ChatGPT itself. It was the instructions: how to think through a GIS problem, which tool fits which job, and what good ArcPy, PyQGIS and GDAL code looks like. Today we call that a skill, and there is now an open format for skills that many AI assistants can read.

So GIS Pro grew past one app. The same instructions now run as:

- **A custom GPT** in ChatGPT, where it started.
- **A gem** in the Gemini app.
- **A plugin** for Claude and Claude Code.

It is one GIS Pro, wherever you already work. This week I also made it open source under the GPL 3.0 license, so anyone can read it, change it and share it.

<!-- Later: install links for each platform, and any numbers from Gemini and Claude once there are some. -->

## From an assistant to a GIS

A skill can tell you how to run an analysis. It can't run it for you. That gap is what comes next.

GIS Pro Desktop is an AI-first desktop GIS for the everyday work people do today in ArcGIS Pro and QGIS: loading data, mapping it, editing it, analyzing it and sharing it. It is built so that the assistant works alongside you, with a few rules I won't bend on:

- **You approve every change.** The assistant can read your project freely, but it asks before it changes or deletes anything.
- **Every step can be undone,** whether you took it or the assistant did.
- **Every result can be rerun.** Each step is saved as Python you can run again outside the app.
- **Your data stays with you.** Only what you allow is sent to a model, and the app tells you what that is.
- **It runs where you do:** Windows, macOS and Linux.

The way I think about it, the skill is GIS Pro's knowledge, the desktop engine gives it hands to do real work on your own machine, and the app gives it eyes, with a map and a table where you can see and approve what it does.

<!-- Later: screenshots, the first tools, and how to download it once the desktop repo is published. -->

GIS Pro Enterprise brings the same approach to teams and organizations, including networks that can't send their data to an outside AI service.

<!-- Later: what Enterprise includes, who it's for, and how to get it, once that is public. -->

## Map the world you want

There's a line inside the program that sums up why I built it:

<figure class="pull-quote">
<blockquote><p>Map the world you want.</p></blockquote>
<figcaption>GIS Pro</figcaption>
</figure>

Maps have always been a way to understand the world, but they are also a way to change it. A map can show where a fire station should go, which trees are storing the most carbon or which neighborhoods a new bus line would reach. The hard part has rarely been the idea. It has been the software, the scripts and the hours in between. GIS Pro is my attempt to shrink that distance, so more people can make the maps they have in mind.

I still think back to that interview question. I don't think GIS Pro makes my contribution to the field a big one. But 50,000 conversations means a lot of people got unstuck on a script, finished an analysis or learned something new about their data. If the honest answer used to be "very small to none," I hope it's now a little bit bigger. And with the desktop and enterprise work ahead, I hope it keeps growing.

---

GIS Pro is on [GitHub](https://github.com/brandonjgeo/GIS-Pro), and the original custom GPT is still in the [GPT Store](https://chat.openai.com/g/g-rBNN9ZZSy-gis-pro). The project page is in my [portfolio](../../portfolio/gis-pro/).
