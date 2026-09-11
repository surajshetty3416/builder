---
title: "Binding blocks to data"
slug: "binding-data"
sidebar_position: 3
description: "The Data key section, binding text, attributes and styles to page data or query parameters, visibility conditions."
---

Learn how to bind a block's text, an attribute or a style to a value in page data, so the block shows what the data script fetched instead of what you typed. You need a page with a data script; start with [Data script](data-script.md) if you have none.

## Bind a text block

1. Select the text block on the canvas.
2. In the properties panel, open **Data Key**. It is collapsed until a key is set.
3. Type the name of a page data value into **Key**, for example `heading`.
4. Leave **Type** as `key` and **Property** as `innerHTML`. The canvas now prints the value from the **Data Preview**.

![The Data Key section on a heading bound to heading](images/binding-data-1.webp)

*Type and Property fill in on their own the first time you set a key: text blocks get innerHTML, images get src, links get href.*

Keys use dots to reach into a nested value, `country.name`. The block keeps its designed text when the key is missing or `None`, so an empty result never prints a blank.

## Bind an attribute

A block can replace one of its HTML attributes with a value. There are two ways to set it.

1. Open **Data Key**, set **Key** to the value, **Type** to `attribute` and **Property** to the attribute name, `src`, `href`, `alt` or `title`.
2. Or click the plus icon next to a property that supports it, **Image URL**, **Alt Text**, **Link To**, the video URL, the HTML editor or a row under **HTML Attributes**, and choose **Set Dynamic Value**. Pick the key from the list; the field turns violet and shows the key, and the cross next to it clears it.

A block can hold several bound attributes at once, one per property.

## Bind a style

1. Open **Data Key** and set **Type** to `style`.
2. Set **Property** to the CSS property in camel case, `backgroundColor`, `color` or `width`.
3. Set **Key** to a value that holds a valid CSS value, such as `"#0f172a"` or `"320px"`.

**Background** also offers **Set Dynamic Value** from its plus icon. A bound style falls back to the value you set in the panel when the key is empty.

## Show a block only when a value is truthy

1. Select the block and open **Options**.
2. Pick a key under **Condition**. The list offers every value in page data; inside a [collection](collections.md) it offers the fields of one record.
3. The block dims on the canvas when the value is falsy and is left out of the rendered page entirely.

Use it for an empty-state message bound to `not_found`, or a badge bound to `is_featured`. The condition takes a key, not a comparison, so compute the boolean in the data script.

## Bind to a query parameter

Blocks only bind to page data, so pass a query parameter through the script first:

```python
data.query = frappe.form_dict.get("q") or ""
data.results = frappe.db.get_all(
    "Country",
    filters={"name": ["like", "%" + data.query + "%"]},
    fields=["name", "code"],
    limit_page_length=20,
)
```

Then bind a heading to `query` and a collection to `results`. A visit to `/search?q=ind` renders the matches; a visit without `q` renders the full list.

## Frequently asked questions

**Why does the canvas show my placeholder text instead of the value?** The **Data Preview** has no such key. Open the **Code** tab and check the key's spelling and the shape of the data; a key inside a collection is relative to one record, so use `name`, not `countries.name`.

**Can one block bind text and an attribute?** Yes. The **Data Key** section holds one data key, and **Set Dynamic Value** on a property adds more. A link can print `title` and point at `route` at the same time.

**Does a bound value accept HTML?** Yes. The value replaces the block's inner HTML as it is, so sanitize anything that comes from visitors before you put it in page data.

**Can I bind a component's prop instead of page data?** Yes. The same lists show a component's props with a different icon, and a component can carry its own data script. See [Props](../components/props.md) and [Components with their own data](../components/component-data.md).
