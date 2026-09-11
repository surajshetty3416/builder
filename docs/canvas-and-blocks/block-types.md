---
title: "Block types"
slug: "block-types"
sidebar_position: 5
description: "Container, Text, Image, Video, Button, Link, HTML, Input and Form, Collection, and what each one's options section adds."
---

This page lists every kind of block Builder places on a page, what each one renders, how to add it and which sections it adds to the properties panel.

## Sections every block gets

| Section | What it holds | Hidden for |
| --- | --- | --- |
| Link | Link To, Opens in, Track Clicks. Collapsed until the block is a link. | HTML blocks other than SVG, children of a link, multiple selection |
| Layout | Type (Stack or Grid) with the stack or grid controls, and the block's own place in its parent: Grow, Shrink and Order in a stack, Col Span and Row Span in a grid | Image, video, input, HTML, multiple selection |
| Typography | Family, Weight, Size and the text controls | Everything except text, container and input |
| Style | Opacity, Background, Text Color, Border Color, Border Width, Border Style, Radius, Shadow, Z-Index, Overflow X, Overflow Y, Cursor, Rotation | |
| Dimension | Width, Min Width, Max Width, Height, Min Height, Max Height | |
| Spacing | Margin, Padding | Margin is hidden for the root |
| Transition | Speed, then Timing and Properties once a speed is set | Multiple selection |
| Options | Class, and a visibility Condition that dims the block on the canvas and leaves it out of the rendered page | Condition is hidden for the root |
| Position | Position and the offsets | Root, multiple selection |
| Data Key | Key, Type, Property: the [page data](../dynamic-content/binding-data.md) value the block shows | Collections |
| Accessibility | Tag, Aria Label, Role, Tab Index | Tag is hidden for the root |
| HTML Attributes | Raw attributes set on the block's tag | |
| More Styles | Any CSS property by name | Multiple selection |

**Tag** under Accessibility changes the HTML tag a block renders, which is how a container becomes a `section`, `nav`, `header`, `footer` or `form`.

## Container

- Renders a `div` or `section` and holds other blocks. **Type** under Layout decides whether its children stack or fill a grid.
- Add it with the **Container** tool (C), with **Quick Stack** or **Quick Grid** from the [Insert tab](block-templates.md), or by selecting blocks and choosing **Wrap in Container**. Double-click an empty container to put a text block inside it.
- Adds nothing beyond the common sections, but it is the only kind whose Typography sets a **Family** and **Weight** that the text inside inherits, and the only kind the context menu offers **Convert to Collection** for.
- In the [Layers](layers.md) tab its icon shows its layout: columns for a row, rows for a column, a grid for a grid.

## Text

- Renders a `p`, a heading from `h1` to `h6`, a `span`, `label`, `li`, `blockquote`, `cite`, `strong` or `em`, with its words inside.
- Add it with the **Text** tool (T), with **Heading**, **Paragraph** or **Blockquote** from the Insert tab, or by double-clicking an empty container. Double-click the block to edit in place; the small toolbar changes the heading level.
- Adds **Content** to Typography, followed by **Size**, **Height**, **Letter**, **Transform** and **Align**. Layout keeps only the block's place in its parent; there is no Type toggle.
- Shows a single corner handle on the canvas, which resizes the font instead of the box, and no padding or margin handles.

## Image

- Renders an `img`.
- Add it with the **Image** tool (I), by dropping or pasting an image file onto the canvas, or by setting **Image URL** on a placeholder. Dropping a file on an existing image replaces its source, and double-clicking one opens the file picker.
- Adds **Image Options**: **Image URL** with **Upload**, a **Dark Mode** file, **Image Fit** (**Fit Inside**, **Fill & Crop**, **Stretch**, **Original Size**) and a focal point, plus **Alt Text**. A **Serve Locally** button appears for a remote image and **Convert to WebP** for a local JPEG or PNG; see [Assets](../styling/assets.md).
- Has no Layout or Typography section.

## Link

- Renders an `a`. A link wraps text of its own or, like a container, other blocks.
- Add it by setting **Link To** on any block, which turns that block into a link, or with **Text Link** or **Button** from the Insert tab: the Button card is a link styled as a button.
- Adds **Opens in** (**Same Tab** or **New Tab**) under Link once a target is set, and **Track Clicks** to record clicks on the published page. Clearing **Link To** turns the block back into what it was.
- A link with text edits in place like a text block; a link with children shows padding and margin handles like a container.

## Button

- Renders a `button` with its label inside.
- Add it by setting **Tag** to `button` on a container or text block, or with a **Basic Forms** template, which ends in a submit button.
- Adds **Content** to Typography and edits in place like text. Setting **Link To** on it converts it into a link.

## Video

- Renders a `video` with autoplay and muted set.
- Add it with **Video** from the Media category or by dropping a video file (`mp4`, `webm`, `ogg` or `mov`) onto the canvas. Dropping a file on an existing video replaces its source. **YouTube**, also under Media, embeds a player in an `iframe` instead.
- Adds **Video Options**: **Video URL**, **Poster**, **Controls**, **Autoplay**, **Muted** and **Loop**.
- Has no Layout section and no children.

## Input

- Renders an `input` or a `textarea`. On the canvas it is read only; type into it in the preview.
- Add it with a **Basic Forms** template, with **Label** from Form parts, or by setting **Tag** to `input` or `textarea`.
- Adds **Input Options**: **Type** (text, number, email, password, date, time, search, tel, url, color or radio) and **Placeholder**. A radio input also gets **Name**, **Value** and **Checked**.
- Keeps **Size** under Typography and has no Layout section.

## Form

- Renders a `form` around its inputs and submit button.
- Add it with **Form 1**, **Form 2** or **Form 3** from Basic Forms, or by setting **Tag** to `form` on a container.
- Adds no section of its own. It lays out its children like a container but has no Typography section. How a form submits is covered in [Forms](../dynamic-content/forms.md).

## HTML

- Renders whatever markup it holds; see [HTML blocks and embeds](../code/html-and-embeds.md). Any block whose content starts with a tag counts, so an inline SVG icon is an HTML block too.
- Add it with **Embed** from the Advanced category, or by pasting HTML or an SVG onto the canvas. Pasting HTML while an HTML block is selected replaces its content.
- Adds **HTML Options**: the **HTML** editor with an **Expand** button that opens it in a dialog, which double-clicking the block or choosing **Edit HTML** also opens. An inline SVG larger than the limit gets **Convert to Image File**, which uploads it and swaps in an image block.
- Has no Layout section, and a Link section only when it is an SVG. It shows no resize handles unless it is an SVG or an `iframe`.

## Collection

- Renders its children once for every record of a list in page data, component data or an array prop. The canvas shows every copy; the Layers tab shows the children once.
- Add it by right-clicking a block and choosing **Repeat Block**, which wraps the block in a new collection, or **Convert to Collection**, which turns the selected container itself into one. Both then ask you to pick the list.
- Adds **Collection** with a **Key** to choose the list, and hides Data Key on the collection itself. Blocks inside bind to the record's fields with their own Data Key.
- Choose **Remove Collection** from the context menu to turn it back into a plain container. See [Collections](../dynamic-content/collections.md) for the children's data keys.
