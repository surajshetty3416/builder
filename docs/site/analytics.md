---
title: "Analytics"
slug: "analytics"
sidebar_position: 6
description: "Enable view tracking, page views, unique visitors, top referrers, top clicks and click-through rate, per page and overall."
---

Learn how to turn on Builder's built-in analytics and read what they show: views and unique visitors over time, where visitors came from, and what they clicked. Nothing is sent to a third party; the data stays on your site.

## Enable view tracking

1. Open **Settings** from the dashboard sidebar and click [**General**](site-settings.md).
2. Turn on **Enable View Tracking**. The **Analytics** pane offers the same switch as a button while tracking is off.

![The Analytics pane while tracking is off](images/analytics-1.webp)

*Tracking is off on a new site.*

From then on every visit to a [published](../pages-and-publishing/preview-and-publish.md) page records a view with its route, referrer, browser, time zone and any `source`, `medium` and `campaign` parameters in the address. Each visitor also gets an anonymous id, and a view counts as unique the first time that id is seen on the site. Previews are never counted. Records are folded into the analytics store every ten minutes, so the numbers lag a visit by up to that long.

## Track clicks

1. Select a block on the canvas, such as a button or link.
2. In the **Link** section of the properties panel, turn on **Track Clicks**.

![The Track Clicks switch in the Link section](images/analytics-3.webp)

*Any block can be tracked; the switch lives in the Link section whether or not the block has a link.*

Each click on the block records the block, its text and the visitor id, and a click counts as unique the first time that visitor clicks that block on that route.

## Read the site overview

![Site Analytics with no views yet](images/analytics-2.webp)

*This site has collected nothing yet, so the chart gives way to a hint.*

The **Analytics** pane of the **Global** group opens on **Overview**: **Unique Visitors** and **Total Pageviews** for the period, then a chart of both over time. Below it, **Top Pages** lists routes by views, and clicking a row opens the page. **Top Referrers** lists the domains visitors came from, with `direct` for visits without a referrer.

## Read one page

Open the page in the editor, click the gear icon and pick **Analytics** under **Current Page**. This pane starts filtered to the page's own route and adds two things: **Click-through Rate**, which is clicks on tracked blocks divided by views of the page, and **Top Clicks**, listing each tracked block with its clicks and its own rate. Clicking a row there closes the dialog and selects the block on the canvas.

## Filter

Both panes share the same controls. **Filter by route** limits the numbers to matching routes: on the site pane any route containing the text, on the page pane the exact route. The period select offers **Today**, **Last 7 Days**, **Last 30 Days**, **This Year** and **Custom**, which adds a date range picker. Click a point on the chart to zoom in: a month opens as days, a day as hours. The period you pick is remembered in your browser for both panes.

## Frequently asked questions

**Why are my own visits missing?** Only published pages are counted, and only outside the preview. Visits from the editor's preview never record a view.

**Where is the data stored?** In two doctypes on your site, Web Page View and Builder Page Click, plus an analytics store the dashboard reads from. No external service is involved.

**Does tracking need a cookie banner?** Tracking sets no cookie. The visitor id is derived from the browser, so check your own privacy obligations before turning it on.

**Can I export the numbers?** Not from the panes. The underlying Web Page View records can be exported from the desk like any other list.
