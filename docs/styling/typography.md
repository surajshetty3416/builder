---
title: "Typography"
slug: "typography"
sidebar_position: 3
description: "Font family, uploaded fonts, size, weight, line height, letter spacing, alignment, and text as a design token."
---

Learn how to set the typeface, weight, size and spacing of text, bring in your own font files, and tie text to a font token so the whole site changes at once.

## Set the font

1. Select a text block, or a container to set a font that every text block inside it inherits.
2. In **Typography**, click **Family** and type to search. The list shows the site's font tokens under **Design tokens**, uploaded fonts under **Custom**, then the **Default** catalog of Google Fonts, each name drawn in its own typeface.
3. Pick a **Weight**. The list holds only the weights the chosen family provides.

![The Typography section for the Lull headline](images/typography-1.webp)

*Content edits the words without opening the block on the canvas; the root is a container too, so a font set there covers the whole page.*

## Size, spacing and alignment

1. Set **Size** in px, em or rem. Drag the label up or down to scrub the number.
2. Set **Height** for the line height, as a multiple of the size such as `1.4`, and **Letter** for the space between characters, such as `-0.02em`.
3. Pick a **Transform** to force **Uppercase**, **Lowercase** or **Capitalize** without retyping, and an **Align** of left, center, right or justify.

The color of text is not here: set **Text Color** in the **Style** section, where it can also take a token.

## Upload a font

1. Open the **Family** list and click **Upload Font**, or drop a `.woff`, `.woff2`, `.ttf`, `.otf` or `.eot` file anywhere on the canvas.
2. Find the font under **Custom** in every font list on the site. A file dropped on the canvas is applied to the selected block right away.
3. Publish. The page embeds the file with an `@font-face` rule; catalog fonts load from Google Fonts instead.

![The Family list with each font drawn in its own face](images/typography-2.webp)

*The field itself is a specimen: it renders in whatever family it holds, including the inherited one behind a placeholder.*

## Use a font token

1. Press Ctrl+Shift+V to open **Design Tokens**, switch to **Fonts** and click **Add Token**. Name it, for example `heading`, and pick a family.
2. Back in **Typography**, open **Family** and choose the token under **Design tokens**. The field shows the token's name instead of the family.
3. Change the token's family later and every block using it follows. See [Design tokens](design-tokens.md).

## Frequently asked questions

**Why is the family gray?** A gray value is inherited: from the desktop breakpoint while you edit tablet or mobile, or from the component an instance comes from. Type over it to store a value for this block, or leave it to keep following the source.

**Can I change the heading level?** Yes, but not here. Double-click the text and use the H1, H2, H3 toolbar, or change **Tag** in the [**Accessibility**](custom-css.md) section.

**How do I make one word bold?** Double-click the text, select the word and use the toolbar that appears. **Weight** applies to the whole block.

**Do uploaded fonts work on the published page?** Yes. Every uploaded font used on a page is written into its head as an `@font-face` rule with `font-display: swap`, so text shows in a fallback face until the file arrives. [Add a custom font](../recipes/custom-font.md) covers uploading one.
