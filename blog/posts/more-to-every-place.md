---
title: There's more to every place
date: 2027-01-01
featured: true
description: How Magis grew from a custom GPT into a free, open source GIS, and why I gave it the MIT License.
---

A few years ago, in a job interview, I was asked what my contributions to the field were. I talked about the projects I'd worked on and the teams I'd been part of. But the question stayed with me long after the interview ended, because the honest answer was that my contributions to GIS as a field were very small, maybe none at all. I had used the tools well. I hadn't given much back to the people who use them.

Today I released Magis 1.0.0, a free, open source GIS for the desktop and the web. It's the closest thing I have to a better answer, and this is how it got here.

## It started as a custom GPT

Magis began as GIS Pro, a custom GPT in ChatGPT: a set of instructions with a name, shared with anyone who wanted it. I built it for the people I work alongside every day, GIS analysts and anyone else trying to get more out of their maps. It helps with everything from a first map to advanced spatial analysis, and it writes and debugs the Python that so much GIS work depends on.

People used it. GIS Pro has been part of more than 50,000 conversations and has over 500 reviews, averaging 4.3 stars. Almost every update came from what users told me: more Python libraries, better error handling, friendlier conversation starters, and shorter answers when people said the extra text got in the way.

## A skill can only tell you how

What I didn't see at first was that the valuable part of GIS Pro was never ChatGPT itself. It was the expertise: how to think through a GIS problem, which tool fits which job, and what good ArcPy, PyQGIS and GDAL code looks like. In December 2026 I turned it into an open skill that ChatGPT, Claude, Claude Code, Gemini and other assistants can all read.

But a skill can only tell you how to run an analysis. It can't run it for you. Closing that gap meant building the GIS itself, so I started planning a desktop app with the skill inside it as the agent's GIS expertise.

For a short while it was called GIS Pro Desktop and GIS Pro Enterprise. But the software outgrew its origin name and deserved a name of its own: Magis.

## What Magis is

**Magis Desktop** is a full desktop GIS: 130 geoprocessing tools, almost any data format, editing and COGO, 2D, 3D and globe views, and print layouts. It maps Earth and 14 other worlds, from the Moon and Mars to Titan and Pluto.

Its agent is what makes it different. You describe the work, and the agent plans the steps, runs them, checks the results and finishes the map with symbology, labels and a layout. Every plan waits for you by default, results arrive as new layers, every step is saved as Python, and nothing leaves your computer until you choose a model, or none at all.

**Magis Enterprise** is the web side: web maps, stories, dashboards, portfolios and field apps, on a free GitHub Pages site or a portal server of your own.

## Why MIT

Magis didn't start out under the MIT License. I first chose the GPL, then Apache 2.0, and on December 30, 2026 I settled on MIT for both the app and the skill. Here's why.

MIT is the simplest permissive license there is. Anyone can use Magis, change it, sell it and build on it, in open or closed work, as long as they keep the copyright and license notice. That's the whole deal.

I wanted it that simple because of who I built it for. A county GIS office, a consultant with a small team, a student, a company that wants to build Magis into its own tools: none of them should need a lawyer, a license key or a seat count to start making maps. Companies can use Magis commercially and keep their own changes private, so there's no separate commercial license to buy and nothing to negotiate.

Permissive doesn't mean careless. Contributions come in under the same MIT License, and each commit is signed off under the Developer Certificate of Origin, so it's clear where every change came from. The great GPL projects in GIS, like QGIS and GRASS, have earned their place, and their code can't be copied into an MIT project. So Magis reads QGIS project files instead of borrowing QGIS code, and GRASS runs as a separate program, with the one file that talks to it kept under the GPL like GRASS itself.

GIS Pro, the skill, is under the MIT License too. The expertise that started all this is free to use anywhere.

## There's more to every place

That line is on the Magis splash screen, and it's the idea I keep coming back to. Every place has more in it than a first look shows: its history, the water under it, the trees on it, the people who live there and what they need next. A map is how you find that out. The hard part has rarely been the question. It has been the software, the scripts and the hours in between. Magis is my attempt to shrink that distance, so more people can ask the question and get to the answer.

I still think back to that interview. I don't think Magis makes my contribution to the field a big one. But 50,000 conversations means a lot of people got unstuck on a script or finished an analysis, and now anyone can download a full GIS, with an agent that does the work alongside them, for free. If the honest answer used to be "very small to none," I hope it's now a little bigger.

---

Magis is on [its own site](https://brandonjgeo.github.io/Magis/) and on [GitHub](https://github.com/brandonjgeo/Magis), with the Windows installer under [Releases](https://github.com/brandonjgeo/Magis/releases/latest). The project page is in my [portfolio](../../portfolio/magis/).
