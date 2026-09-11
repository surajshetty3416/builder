---
title: "How Builder thinks"
slug: "concepts"
sidebar_position: 4
description: "The ideas behind every guide: pages and routes, blocks and nesting, how styles cascade across breakpoints and states, design tokens, components and instances, data scripts and page data, collections, versions."
---

After this page you can name the eight ideas every guide in these docs relies on, and say which one a given setting in Frappe Builder belongs to.

## Page and route

A page is one route on the site: the address after the domain, such as `about`, that the page answers at once it is published. A page you create gets a generated route like `pages/page-a1b2c3d4`; rename it in [page settings](../pages-and-publishing/page-settings.md) before you publish. A page keeps a draft, which autosaves as you work, and a live version, which visitors see; [publishing](../pages-and-publishing/preview-and-publish.md) makes the draft the live version. A [dynamic route](../dynamic-content/dynamic-routes.md) such as `blog/:slug` lets one page serve many records.

## Block and nesting

Everything on a page is a [block](../canvas-and-blocks/block-types.md): a container, a text, an image, a link, a button, a video, an input, a form or an HTML block. Blocks [nest](../canvas-and-blocks/arranging-blocks.md). A container holds children and lays them out as a stack or a grid, and the root is the outermost container, which cannot be moved or deleted. The [Layers](../canvas-and-blocks/layers.md) tab shows the tree; the canvas shows the same tree rendered.

![Bureau's home page with the Layers tree beside the canvas and its hero section selected](images/concepts-1.webp)

*Layers names a block once, whatever breakpoint the canvas shows. The purple rows are component instances.*

## How styles cascade

A block stores its styles in three tiers. Desktop is the base. Tablet holds only the properties you changed while the tablet view was active, and sits over desktop. Mobile holds its own changes and sits over both, so a tablet override reaches mobile until mobile sets its own value, and nothing set on a narrow breakpoint ever travels up. A state such as On Hover is a further tier on top of whichever breakpoint applies. A block placed from a component reads the component's styles as its base and keeps only its overrides. A style that references a design token stores the reference, not the color, so the block follows the token. [Responsive design](../styling/responsive.md) and [States and transitions](../styling/states-and-transitions.md) go deeper.

## Design tokens

A design token is a named color, font or dimension defined once for the whole site, with a light value and an optional dark value. A property that uses one shows the token's name instead of a literal. On the published page every token becomes a CSS custom property in a shared stylesheet, with the dark value under the dark color scheme, so changing a token restyles every page without a publish, and dark mode needs no second set of styles. See [Design tokens](../styling/design-tokens.md) and [Light and dark mode](../styling/dark-mode.md).

## Component and instance

A component is a block, with everything nested inside it, saved under a name. An instance is one placement of it on a page: it records which component it shows and renders that component's blocks, rather than holding a copy. An edit to the component reaches every instance once each is updated; a change made on one instance is an override that stays on that instance. Props let each instance differ on purpose. See [Components](../components/overview.md).

## Data script and page data

A data script is Python that runs on the server before the page renders. Whatever it assigns to `data` becomes page data, and any block property can bind to a key of it through the Data Key section. The script sees the route variables and the query string, so a dynamic route and a data script together make a detail page. See [Data scripts](../dynamic-content/data-script.md) and [Binding data](../dynamic-content/binding-data.md).

## Collection

A collection is a container that repeats its children once per record of a list in page data. You design one item and bind its blocks to the record's fields; the canvas then shows as many copies as the list has records. Repeat Block wraps a block in a new collection, Convert to Collection turns the selected container into one. See [Collections](../dynamic-content/collections.md).

## Version

A version is a saved copy of a page's blocks and data script. Builder records one on every publish, you can save one by hand at any time, and Bob saves one before each edit it makes. Restoring a version replaces the draft, not the live page, so you can look before you publish. See [Version history](../pages-and-publishing/version-history.md).

## Where to go next

[Build your first site](first-site.md) touches every one of these ideas in twenty minutes. After that, the [Canvas and blocks](../canvas-and-blocks/index.md) section covers blocks and nesting in full, [Styling](../styling/index.md) covers the cascade and tokens, and [Dynamic content](../dynamic-content/index.md) covers data scripts and collections.
