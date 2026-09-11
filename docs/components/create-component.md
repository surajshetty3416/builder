---
title: "Create and reuse a component"
slug: "create-component"
sidebar_position: 2
description: "Convert a selection, edit the source, sync instances, detach, and version history."
---

Learn how to save a block as a component, place it on other pages, edit it once for every instance, bring instances up to date, and take an instance back to plain blocks.

## Save a block as a component

1. Select the block that should become the component, usually a container with everything inside it, on the canvas or in the Layers tab.
2. Right-click it and choose **Save as Component**.
3. Enter a **Component Name**; it starts as the block's name from Layers.
4. Tick **Global Component** to list it on every page, or leave it off to list it on this page only.
5. Click **Save**. The block on the canvas becomes the first instance.

![The New Component dialog](images/create-component-1.webp)

*Position values are dropped from the saved component so it can sit anywhere.*

## Place an instance

1. Open the **Components** tab (Ctrl+Shift+A).
2. Drag a component onto the canvas and drop it where it belongs. Hold Shift while dropping to replace the container you drop on.

![The Components tab listing Mono Navbar and Mono Footer among other groups' components](images/create-component-2.webp)

*Hover an entry to reveal its delete icon; a search box appears once there are more than 10.*

[Layers](../canvas-and-blocks/layers.md) shows the instance and its blocks in purple. Restyle any of them, double-click a text to change it, or set a [prop](props.md): each change is an override on this instance alone. Inside an instance you cannot delete, rename or repeat a block.

## Edit the component

1. Right-click an instance and choose **Edit Component**, or double-click the component in the **Components** tab.
2. The canvas now shows the component by itself; the bar above it reads **Page**, the component's name, and how many pages use it.
3. Change the blocks as on any page, then click **Save Component**.

![The canvas in component editing mode](images/create-component-3.webp)

*The Code tab in this mode holds the component's props, client script and data script.*

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/components/clips/create-component-1.mp4" controls muted loop playsinline></video>

*Saving leaves pinned instances unchanged; the clip then uses Update all, which re-pins both and keeps the second card's title override.*

The toast that confirms the save offers **Sync in all pages**, which adds any block the component gained to every instance on every page, draft and live.

## Update the instances

Instances placed from the editor are pinned to the version they were placed with, so saving the component does not change them yet. The toolbar shows an arrow badge with a count, **Component updates available**, on every page that has an instance behind.

1. Click the badge to open **Component updates**.
2. Click **Update** next to a component, or **Update all**.

![The Component updates popover](images/create-component-4.webp)

*Hover an entry to highlight its first instance on the canvas.*

An update re-pins the instance to the latest version, rebuilds its blocks from it, and keeps your overrides where the block still exists. It changes the draft, so publish afterwards. To update a single instance, right-click it and choose **Update to Latest Component**.

## Reset, sync and detach

The context menu of an instance holds the rest.

![The context menu of an instance in Layers](images/create-component-5.webp)

*Reset Overrides, shown on tablet and mobile only, clears breakpoint styles and is not a component action.*

- **Reset Changes** removes the overrides of the selected block, and asks whether to include the blocks inside it.
- **Reset Component** rebuilds the whole instance from its component and drops every override.
- **Sync Component** adds any block of the component that the instance lacks, keeping your overrides.
- **Detach Component** turns the instance into plain blocks. Styles and text are flattened into them, prop values become fixed values, and the blocks no longer follow the component.

## Delete a component

Hover the component in the **Components** tab and click the delete icon. Builder refuses while the current page uses it; detach or delete those instances first. Instances on other pages lose their content: the canvas shows a Component Missing placeholder, the published page renders nothing for them, and restoring a [version](../pages-and-publishing/version-history.md) that used the component warns you.

## Frequently asked questions

**Why is Save as Component missing on my block?** The block is already an instance or sits inside one. Detach it first, or edit the component instead.

**Does saving a component change my published pages?** Not by itself. Pinned instances stay on their version until you update them, and an update only changes the draft, so the live page moves when you click **Publish Changes**.

**Can a component contain another component?** Yes. Place an instance inside the block before you save it, and every instance of the outer component renders the inner one.

**Where does a component live outside Builder?** In a Builder Component record on the site; a [standard page](../code/standard-pages.md) exports the components it uses with it.
