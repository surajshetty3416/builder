---
title: "Light and dark mode"
slug: "dark-mode"
sidebar_position: 8
description: "Automatic system detection, the manual switch, per-token dark values, and the theme switcher block template."
---

Learn how a Builder site follows the visitor's dark mode, how to give tokens and images dark values, how to switch the automatic behavior off, and how to add a switch visitors can use.

## How dark mode works

A published page tells the browser it supports both schemes. Every design token is written with its light and dark value, so a block that uses tokens changes with the visitor's system setting and nothing else has to be done. A color typed as a plain hex value stays the same in both modes. Images without a dark file are dimmed slightly, so a bright photo does not glare on a dark page.

## Preview dark mode on the canvas

1. Click the moon icon at the left of the breakpoint bar, or press Ctrl+Shift+D.
2. Look for blocks that did not change: they use fixed colors instead of tokens.
3. Click the sun icon to return to light.

![The canvas in dark mode](images/dark-mode-1.webp)

*Lull needs almost no extra work: every color on it is a token except the cream label on its buttons, which stays fixed.*

## Give a token a dark value

1. Press Ctrl+Shift+V to open **Design Tokens** and stay on **Colors**.
2. Double-click a token's **Dark** cell and type a value, or click its color square to pick one.
3. Press Enter. The canvas updates at once if dark mode is on.

A token without a dark value uses its light value in both modes. See [Design tokens](design-tokens.md) for creating tokens and groups.

## Give an image a dark file

1. Select the image and open **Image Options**.
2. Click the plus icon in front of **Image URL** and choose **Dark Mode**.
3. Upload or paste the dark version in the new row.

The published page serves the right file to the visitor's scheme and skips the dimming for images that have a dark file.

## Turn automatic dark mode off

1. Click the gear in the toolbar to open **Settings**.
2. Under Global, open [**General**](../site/site-settings.md) and switch on **Disable Auto Dark Mode**.

![The Disable Auto Dark Mode switch](images/dark-mode-2.webp)

*The site then renders light for everyone, whatever their system says. A theme switcher on the page still works.*

## Add a switch for visitors

1. Open **Insert** (Ctrl+Shift+I) and drag the **Theme Switcher** [block template](../canvas-and-blocks/block-templates.md) from **Basic** onto the page, usually into the navbar.
2. Publish. The switch flips the page between light and dark and remembers the choice in the visitor's browser.

The Lull navbar already carries one, next to its button.

## Frequently asked questions

**Does the canvas toggle change what visitors see?** No. It is a preview. Visitors get dark mode from their system, or from a theme switcher on the page.

**Which mode does the theme switcher start in?** Light, until the visitor clicks it. After that the choice is kept in their browser and wins over the system setting.

**Can one block ignore dark mode?** Yes. Give it fixed colors instead of tokens; fixed values are the same in both modes.

**Do backgrounds get dimmed like images?** No. Only image blocks are dimmed; a background image keeps its brightness.
