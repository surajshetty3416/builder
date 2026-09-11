---
title: "Components, explained"
slug: "overview"
sidebar_position: 1
description: "What a component is, instances versus the source, versions, and when to use one instead of a block template."
---

After this page you can say what a component is, how an instance differs from it, what a version pins, and when a block template is the better tool.

## A component is a block saved once

A component is a block, with everything nested inside it, stored under a name so it can be placed on any page. Mono ships two: the navbar and the footer sit on all four of its pages, yet each exists only once. You make one with **Save as Component** on a block's context menu, and the **Components** tab in the left panel lists every component the current page may use. A component saved with **Global Component** unticked is listed on the page it was made on and nowhere else; tick it and every page sees it.

Along with its blocks a component can carry three things of its own: [props](props.md), a [client script with scoped CSS](scripts-and-css.md), and a [data script](component-data.md).

## Instances follow the component

Dragging a component from the **Components** tab onto the canvas places an instance. An instance is not a copy of the blocks. It records which component it shows, and the canvas and the published page render the component's blocks in its place. Layers paints instances and everything inside them purple, and the blocks inside cannot be deleted, renamed or turned into a [collection](../dynamic-content/collections.md).

![Mono's Work page with the Mono Navbar instance selected in Layers](images/overview-1.webp)

*The purple layers belong to the component; the sections below are ordinary blocks.*

What you can change on an instance is an override: a style, a text, an HTML attribute or a prop value set on that one instance. Overrides are stored on the instance and merged over the component when it renders, so the component stays untouched and other instances keep their look. Reset Changes takes overrides off one block; Reset Component takes them all off; Detach Component turns the instance into plain blocks that no longer follow anything.

## Versions pin what a page shows

Every save of a component records a version, and Builder keeps the last 50. An instance placed from the editor is pinned to the version current at that moment. When the component is saved again, the instance keeps rendering its pinned version until you update it, so a change to a shared navbar never rewrites a page behind your back. The editor tells you a newer version exists with the arrow badge in the toolbar, **Component updates available**, and updating an instance re-pins it while keeping its overrides.

A version in [Version History](../pages-and-publishing/version-history.md) records the pinned component versions too, so restoring an old page brings back the components as they were then.

## Component or block template?

A block template from the Insert tab is a starting point: Builder copies its blocks into the page and forgets where they came from, so you can reshape them freely. A component stays linked, so an edit lands on every page that uses it. Choose a component for anything that must stay identical across the site, a navbar, a footer, a pricing card, a signup box. Choose a block template for a layout you will customize differently each time.

## Where to go next

[Create and reuse a component](create-component.md) walks through saving, placing, editing, updating and detaching. [Component props](props.md) makes instances differ on purpose, and [Block templates](../canvas-and-blocks/block-templates.md) covers the other kind of reuse.
