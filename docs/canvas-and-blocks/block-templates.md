---
title: "Block templates"
slug: "block-templates"
sidebar_position: 4
description: "The shipped templates (hero, navbar, footer, forms, testimonial, grids) and saving your own selection as a template."
---

Learn how to build a page section from the block templates in the Insert tab, and how to save a block of your own as a template that every page on the site can reuse.

## The shipped templates

| Category | Block templates |
| --- | --- |
| Basic | Button, Theme Switcher |
| Structure | Navbar 1, Navbar 2, Hero 1, Hero 2, Quick Grid, Quick Stack, Testimonial 1, Footer 1 |
| Typography | Heading, Paragraph, Blockquote, Text Link |
| Basic Forms | Form 1, Form 2, Form 3 |
| Form parts | Label |
| Media | Video, YouTube |
| Advanced | Embed |

![The Structure category in the Insert tab](images/block-templates-1.webp)

*A block template is copied into the page. Once dropped, its blocks are ordinary blocks with no link back to the template.*

## Build a section from templates

1. Press Ctrl+Shift+I to open **Insert**, then drag **Hero 1** from **Structure** onto the page between two sections. The dashed line shows the slot.
2. Double-click its headline and paragraph to write your own copy, and select the buttons to change their text and **Link To**.
3. Drag **Navbar 1** to the top of the page and **Footer 1** to the bottom, then restyle them in the properties panel like any other block.

![Hero 1 dropped above the Selected work section and selected](images/block-templates-2.webp)

*Quick Grid and Quick Stack give you an empty grid or stack of containers to fill; Embed is an HTML block waiting for pasted markup.*

[Build a landing page from scratch](../recipes/landing-page.md) combines Hero 1 and Testimonial 1 with tokens into a full page.

## Save your own block template

1. Build the block, usually a container with everything inside it, and select it.
2. Right-click and choose **Save as Block Template**.
3. Enter a **Template Name**, pick a **Category**, click **Upload** to add a **Preview Image**, then click **Save**. The card appears in **Insert** under that category on every page of the site.

![The Save as Block Template dialog](images/block-templates-3.webp)

*The preview image is required; saving without one fails. Double-click a card in Insert to open the template on the canvas and edit it.*

:::caution[Developer mode only]
**Save as Block Template** and template editing only appear on a site with `developer_mode` set in its site config. A saved template is written into the Builder app's `builder_block_template` folder, next to the shipped ones, and reloaded on every migrate.
:::

## Frequently asked questions

**Why don't I see Save as Block Template?** The site is not in developer mode. Saving a template writes a file into the app's code, which is why the option is limited to development sites. Save the block as a component instead if you only need it on this site.

**What is the difference between a block template and a component?** A block template is copied: after the drop, editing the template changes nothing on the page. A component stays linked, so editing it updates every instance. See [Components](../components/overview.md).

**Can I change a shipped template?** Yes, on a site in developer mode: double-click its card in Insert, edit it on the canvas and click **Save Template**. The change is written to the same file the shipped version came from.

**Where do forms send their data?** The three Basic Forms templates give you the inputs and a submit button. How a form block submits is covered in [Forms](../dynamic-content/forms.md).
