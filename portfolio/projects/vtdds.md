---
title: Vault Technologies Disaster Defense Simulation
date: 2026-12-28
year: 2026
draft: true
description: My 2018 C++ text adventure, rebuilt as a browser game about escaping a vault in the middle of a disaster.
tags: Game, JavaScript, C++
image: images/vtdds-tile.svg
hero: none
link: https://brandonjgeo.github.io/VTDDS/
link_label: Play it
code: https://github.com/brandonjgeo/VTDDS
---

The vault has been breached and creatures are flooding in. Your goal is to get out alive, room by room, with as many supplies as you can carry.

I first wrote this as a C++ console text adventure for my CISP360 final project in December 2018. This version rebuilds it for the browser, on a green phosphor terminal with a live map, and it works on phones and desktops.

## How a run works

Every run simulates one vault disaster, picked at random: a door breach, an electrical fire, a burst water main, a reactor failure, an air system failure, a contamination leak or a structural collapse. Each one changes the rooms, the hazards and what you have to do to escape.

- **Fights** are turn-based. You get 6 action points a round to attack, aim, close in, back off, brace, patch up or flee, while the disaster keeps moving.
- **Terminals** in each vault can fight the disaster, once you crack a four-letter access code.
- **Perks** come after every fight you win, and weapons and events turn up along the way, from a jammed door to a wounded survivor.
- **Modes:** a new generated vault each run, a daily vault that everyone plays the same day, or the original 2018 layout.

## From the 2018 version

The six rooms, their descriptions, the escape story and the turn-by-turn play all carry over from the C++ original. The rebuild also fixes three bugs from 2018: walking into a wall used to drop you at the exit, the toughest enemies could never be beaten because of a mistake in the win check, and the old map didn't match how the rooms connect.

It's plain HTML, CSS and JavaScript with no build step, served by GitHub Pages.
