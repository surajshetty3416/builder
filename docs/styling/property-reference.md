---
title: "Property reference"
slug: "property-reference"
sidebar_position: 12
description: "Every properties-panel section and control, generated from the section definitions in code."
generated: true
---

This page lists every section of the properties panel in the panel's own order, and for each section every property with its control, the blocks it appears for, its options, and the CSS property or block field it writes.

## Component Options

Appears for: not while editing a component and block has props.

| Prop type | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| boolean | toggle | block has props |  | prop value |
| select | select | block has props |  | prop value |
| image | image upload | block has props |  | prop value |
| color | color | block has props |  | prop value |
| array | list editor | block has props |  | prop value |
| object | object editor | block has props |  | prop value |
| string (default) | text | block has props |  | prop value |

## Collection

Appears for: collection.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Key | autocomplete |  |  | dataKey.key, dataKey.comesFrom |

## Link

Appears for: single selection and not inside a link and not a non-SVG HTML block.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Link To | text |  |  | href attribute |
| Opens in | select | has a link | Same Tab, New Tab | target attribute |
| Track Clicks | switch |  |  | data-track attribute |

## Layout

Appears for: single selection and not HTML and not image and not SVG and not video and not input.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Type | toggle | not text | Stack, Grid | display |
|  | grid layout controls | grid container or child of a grid container |  | column-gap, gap, grid-auto-columns, grid-auto-flow, grid-auto-rows, grid-column, grid-column-end, grid-column-start, grid-row, grid-row-end, grid-row-start, grid-template, grid-template-areas, grid-template-columns, grid-template-rows, justify-items, place-content, place-items, place-self, row-gap |
|  | flex layout controls | flex container or child of a flex container |  | align-content, align-items, align-self, flex, flex-basis, flex-direction, flex-flow, flex-grow, flex-shrink, flex-wrap, gap, justify-content, justify-self, order |
| Gap | two-value input (V, H) | grid container, flex container, or a child of either |  | gap |

## Image Options

Appears for: image.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Image URL | image upload |  |  | src attribute, object-fit, object-position, object-view-box |
| Serve Locally / Convert to WebP | button | image is external or convertible to WebP |  | src attribute |
| Alt Text | text | image |  | alt attribute |

## HTML Options

Appears for: HTML or non-text block with inner HTML.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| HTML | code editor | HTML or non-text block with inner HTML |  | innerHTML |
| Convert to Image File (n KB) | button | oversized inline SVG |  |  |

## Video Options

Appears for: video.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Video URL | text |  |  | src attribute |
| Poster | image upload |  |  | poster attribute |
| Controls | toggle |  | Show, Hide | controls attribute |
| Autoplay | toggle |  | Yes, No | autoplay attribute |
| Muted | toggle |  | Yes, No | muted attribute |
| Loop | toggle |  | Yes, No | loop attribute |

## Input Options

Appears for: input.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Type | select |  | text, number, email, password, date, time, search, tel, url, color, radio | type attribute |
| Placeholder | text |  |  | placeholder attribute |
| Name | text | radio input |  | name attribute |
| Value | text | radio input |  | value attribute |
| Checked | toggle | radio input | Yes, No | checked attribute |

## Typography

Appears for: text or container or input.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Content | text | (text or button) and single selection |  | innerHTML |
| Family | font picker | text or container |  | font-family |
| Weight | autocomplete |  |  | font-weight |
| Size | number | text or input |  | font-size |
| Height | number | text |  | line-height |
| Letter | number | text |  | letter-spacing |
| Transform | select | text | Unset, Uppercase, Lowercase, Capitalize | text-transform |
| Align | toggle | text | Left, Center, Right, Justify | text-align |

## Style

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Opacity | slider | single selection and not root |  | opacity |
|  | background editor |  |  | background, background-attachment, background-blend-mode, background-clip, background-color, background-image, background-origin, background-position, background-repeat, background-size |
| Serve Locally / Convert to WebP | button | background image is external or convertible to WebP |  | background-image |
| Text Color | color |  |  | color |
| Border Color | color |  |  | border, border-color |
| Border Width | four-value input (T, R, B, L) | has a border |  | border-width |
| Border Style | select | has a border | Solid, Dashed, Dotted | border-style |
|  | shadow editor |  |  | box-shadow |
| Radius | four-value input (TL, TR, BR, BL) |  |  | border-bottom-left-radius, border-bottom-right-radius, border-radius, border-top-left-radius, border-top-right-radius |
| Z-Index | text | single selection and not root and positioned |  | z-index |
| Overflow X | select |  | Unset, Auto, Visible, Hidden, Scroll | overflow-x |
| Overflow Y | select |  | Unset, Auto, Visible, Hidden, Scroll | overflow-y |
| Cursor | select |  | Default, Pointer, Move, Text, Crosshair, Not Allowed | cursor |
| Rotation | number | single selection and not root |  | rotate |

## Dimension

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Width | autocomplete with units |  | Auto, Fit Content, Stretch | width |
| Min Width | autocomplete with units |  | Auto, Fit Content, Stretch | min-width |
| Max Width | autocomplete with units |  | Auto, Fit Content, Stretch | max-width |
| Height | autocomplete with units |  | Auto, Fit Content, Stretch | height |
| Min Height | autocomplete with units |  | Auto, Fit Content, Stretch | min-height |
| Max Height | autocomplete with units |  | Auto, Fit Content, Stretch | max-height |

## Spacing

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Margin | four-value input (T, R, B, L) | not root |  | margin, margin-bottom, margin-left, margin-right, margin-top |
| Padding | four-value input (T, R, B, L) |  |  | padding, padding-bottom, padding-left, padding-right, padding-top |

## Transition

Appears for: single selection. Collapsed by default.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Speed | select |  | None, Fast, Normal, Slow, Very Slow | transition-duration |
| Timing | select | has a transition speed | Smooth, Linear, Ease In, Ease Out, Ease In Out | transition-timing-function |
| Properties | select | has a transition speed | All Properties, Transform Only, Opacity Only, Background Only, Colors Only | transition-property |

## Options

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Class | text | single selection |  | classes |
| Condition | text | not root |  | visibilityCondition |

## Position

Appears for: single selection and not root.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
|  | position controls |  |  | bottom, left, position, right, top |

## Data Key

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Key | text |  |  | dataKey.key |
| Type | text | not collection |  | dataKey.type |
| Property | text | not collection |  | dataKey.property |

## Accessibility

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Tag | select | not root | aside, article, span, div, section, button, p, a, input, hr, form, textarea, nav, header, footer, label, select, option, blockquote, cite, canvas | element |
| Aria Label | text |  |  | aria-label attribute |
| Role | select |  | button, alert, link, navigation, banner, main, contentinfo, heading, form, list, table, text, alertdialog, tab, tabpanel, presentation, region | role attribute |
| Tab Index | number |  |  | tabindex attribute |

## HTML Attributes

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
|  | key and value editor |  |  | customAttributes |

## Editor Config

Appears for: single selection and while editing a component and developer mode. Collapsed by default.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
| Layer Icon | text |  |  | editorConfig.icon |
| Show Children | toggle |  | Show, Hide | editorConfig.showChildrenInEditor |

## More Styles

Appears for: single selection.

| Property | Control | Shown for | Options | Writes |
| --- | --- | --- | --- | --- |
|  | CSS property list |  |  |  |
