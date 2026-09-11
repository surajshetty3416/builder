---
title: "Repeating content"
slug: "collections"
sidebar_position: 4
description: "Collections: repeat a block for every record in page data and style the item once."
---

Learn how to repeat a block for every record of a list in page data and style the item once. You need a data script that sets a list, for example `data.listings = [{"name": "Casa Branca", "town": "Cascais"}, {"name": "Pátio 12", "town": "Alfama, Lisbon"}]`.

## Turn a block into a collection

1. Design one item on the canvas: a container with a title, a line of text and a link.
2. Right-click the item and choose **Repeat Block**. Builder wraps it in a new collection and selects the collection.
3. In the properties panel, open **Collection** and pick `listings` under **Key**. The list offers every list in page data, marked with a lightning icon.
4. Watch the canvas: the item now appears once per record.

![The canvas showing six repeated listing rows with the collection selected](images/collections-1.webp)

*The canvas renders up to 100 records; the Layers tab lists the child once, because there is only one design.*

**Convert to Collection**, on a container's context menu, turns the selected container itself into the collection instead of putting it inside a new one. Use it when the container already holds exactly one child that should repeat. Either way Builder asks you to pick a key, and the collection stays empty until you do.

## Bind the item's blocks

Inside a collection, a data key is relative to the current record, not to the whole of page data.

1. Select the title inside the item and open **Data Key**.
2. Set **Key** to `name`. Every copy now prints its own listing.
3. Select the link, open **Data Key**, and set **Key** to `route`, **Type** to `attribute` and **Property** to `href`.

<video src="https://raw.githubusercontent.com/frappe/builder/develop/docs/dynamic-content/clips/collections-1.mp4" controls muted loop playsinline></video>

*Here the listing's title, details, town, price and photo already had data keys, so every copy fills in the moment Convert to Collection gets its key.*

The lists under **Condition** and **Set Dynamic Value** already narrow to the fields of the first record, so you can pick instead of typing. A field that is itself a dict works with a dot, `address.city`.

## Style one item

Select the child, not the collection, and change it as usual: padding, border, typography, hover states. Every copy follows, because there is one block rendered many times. The collection itself is a container, so its **Layout** section decides how the copies flow: a column for a list, a row with wrap for cards, a grid for tiles. **Repeat Block** starts you with a column; **Convert to Collection** keeps the container's layout.

## Nest a collection

A record can hold a list of its own, such as the `roles` child table of a user. Place a second collection inside the item and pick that field under **Key**. Its children bind to the inner record: a text block bound to `role` inside a collection over `roles` inside a collection over `users`.

```python
data.users = frappe.db.get_all("User", fields=["name", "full_name"], limit_page_length=5)
for user in data.users:
    user.roles = frappe.db.get_all("Has Role", filters={"parent": user.name, "parenttype": "User"}, fields=["role"])
```

## Turn it back into a container

Right-click the collection and choose **Remove Collection**. The block becomes a plain container again, keeps its child, and forgets its key.

## Frequently asked questions

**Why is the collection empty on the canvas?** Either no key is chosen, or the key does not point at a list. Open the **Code** tab and check the **Data Preview**: the value must be a JSON array. A dict or a string shows nothing.

**Can I edit the second copy differently from the first?** No. Only the first copy is editable on the canvas; the others are previews of the same block. To vary copies, bind the difference to a field, such as a `color` value the data script sets per record.

**Does a collection work inside a component?** Yes. A collection in a component can repeat over page data, over the component's own data script, or over a prop whose type is an array or an object. See [Components with their own data](../components/component-data.md).

**Is there a limit on records?** The canvas stops at 100 so the editor stays responsive. The published page renders every record the data script returns, so cap the list with `limit_page_length` in the script, as [Create a blog listing and post pages](../recipes/blog.md) does.
