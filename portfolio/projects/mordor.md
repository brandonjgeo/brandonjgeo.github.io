---
title: Mordor
date: 2026-12-29
year: 2026
description: A Windows desktop app for chatting with AI models on Palantir Foundry, with an agent mode that can query the ontology, run Foundry SQL and work with local files.
tags: Generative AI, Agents, Palantir Foundry, PowerShell
image: images/mordor-tile.svg
hero: none
link: https://brandonjgeo.github.io/mordor/
link_label: See the site
code: https://github.com/brandonjgeo/mordor
---

Mordor is an AI chat and agent workspace for Palantir Foundry that runs on your own Windows PC. You connect it to a Foundry enrollment with a personal access token, then talk to the models on Foundry's LLM gateway in a desktop window.

## Three modes

- **Chat** is plain questions and answers.
- **Plan** lets the model research with read-only tools and write up a plan before anything changes.
- **Agent** adds tools that can do the work: search and aggregate ontology objects, run Foundry SQL, call the Foundry REST API, read and write files in a folder you pick, search the web and run PowerShell.

Changes ask you first. Writes to files and to Foundry wait for your approval while **Confirm writes** is on, which it is by default, and PowerShell commands always do.

It works with the OpenAI, Anthropic and Gemini models that Foundry's gateway offers. A **Sync** button checks which of them your token can actually reach, and you can attach documents (Word, Excel, PowerPoint, PDF and more) so their text goes into the conversation.

## How it's built

There's nothing to install beyond what Windows already has, and it doesn't need admin rights. A small PowerShell web server runs on your own machine, listening only on 127.0.0.1, and a plain HTML and JavaScript front end opens in a Microsoft Edge app window.

- **Tokens** are encrypted with Windows DPAPI, so only your Windows account on that PC can read them, and the front end only ever sees a masked hint.
- **The local server** only answers requests from its own window, so ordinary websites in your browser can't drive it.
- **File tools** refuse any path outside the folder you chose.

It's open source under the Apache License 2.0.
