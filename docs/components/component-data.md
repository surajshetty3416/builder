---
title: "Components with their own data"
slug: "component-data"
sidebar_position: 5
description: "A data script on a component, collections inside it, and headless embedding in a page."
---

Learn how to give a component a data script of its own, so every instance fetches records on the server from its prop values, repeat a block over the result, and place an instance in a page from code.

## Write the component data script

1. Right-click an instance and choose **Edit Component**.
2. Open the **Code** tab (Ctrl+Shift+K) and click **Data Script**.
3. Write the script in the **Component Data Script** dialog and click **Save**, then **Save Component**.

![The Component Data Script dialog with the Component Data Preview](images/component-data-1.webp)

*The preview runs the script with the default prop values; the same preview sits in the Code tab.*

The script sees two names. `props` holds the instance's values, falling back to each prop's default. `component` starts empty, and every key you set on it becomes component data.

```python
limit = int(props.limit or 4)
rows = frappe.db.get_all(
    "Country",
    fields=["name", "code"],
    order_by="name asc",
    limit_page_length=limit,
)
component.rows = rows
component.summary = str(len(rows)) + " countries"
component.component_data = {"count": len(rows)}
```

It runs on the server for every instance on every render, in the sandbox described in [Data script API](../dynamic-content/data-script-api.md). Coerce the props you read, as the preview passes them as typed. Only `component.component_data` reaches the client script; everything else is for the blocks.

## Bind blocks to component data

A single value binds like a prop: select the block, click the plus icon next to **Content**, choose **Set Dynamic Value**, and pick the key from the same list as the props.

A list becomes a [collection](../dynamic-content/collections.md):

1. Design one row inside the component, then right-click it and choose **Repeat Block**.
2. In the properties panel, open **Collection** and pick `rows` under **Key**. The list offers every list in component data, and every Array or Object prop.
3. Select the blocks inside the row and bind them to the fields of one record, `name` and `code`.

![An instance of the country list on the canvas](images/component-data-2.webp)

*Inside a collection over component data a block cannot reach the component's other keys, so put what a row needs on the row.*

Back on the page, the canvas fetches the data for each instance from its own props, so two instances with different **Rows** values render different lists.

## Place an instance from code

A page's blocks are JSON, and an instance is a block that names its component. Write it into the page's draft through the API and it renders like an instance dragged from the **Components** tab.

```json
{
  "blockId": "plans",
  "extendedFromComponent": "docs_components_card",
  "props": {},
  "children": []
}
```

`extendedFromComponent` is the component's ID from the Builder Component record. `props` holds the declarations you override, each with its `value` filled in. `children` must mirror the component's blocks, one entry per block with `referenceBlockId` set to that block's ID and `isChildOfComponent` set to the component ID; [**Sync Component**](create-component.md) on the instance fills them in. Without a `componentVersion` the instance is not pinned and always renders the latest save.

## Frequently asked questions

**Why is the preview empty?** The script raised an error, or it never set a key on `component`. The browser console holds the error.

**Can the data script read page data?** No. It sees `props` and `component` only, so a component works on every page. Pass what it needs through a prop; an instance can bind that prop to page data.

**Who does the script run as?** As the visitor, which on a published page is Guest. `frappe.db.get_all` skips access checks, so filter and limit explicitly and never expose fields a visitor should not see.

**Does a collection in a component need a data script?** No. It can repeat over an Array or Object prop instead, which is the right choice when the person placing the instance types the items.
