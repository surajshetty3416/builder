# Property usage: which block properties are actually set, per block type

Question (ticket `02-property-usage`, map "Compact properties panel"): which properties are actually set, per block type (text, container, image, link/button, input, video, HTML), and which are never or almost never set? Desktop (`baseStyles`), tablet (`tabletStyles`), mobile (`mobileStyles`) and state overrides (`hover:color`) are counted separately.

Every number below comes from `research/property_usage.py` run on 2026-11-21 over the four sources listed under "Sources". The full output is the appendix at the end. Code claims cite `frontend/src/...` on `develop` at efa96dec.

## Answer

1. **Each type has a small core of properties that are set on most blocks, and nearly everything else is set on almost none.** On frappe.io:
   - **Text:** colour, size, line height, weight and letter spacing (59–84%).
   - **Container:** display, gap, flex direction, width, align-items, height, position and justify-content (39–88%).
   - **Image:** width and height (94–97%), radius and border (70–74%).
   - **Link/button:** width, display, direction, height, align-items, gap and position (53–74%), then colour and type (25–42%).
   - **Video:** width, height, display, radius and border, all set together on 100% of blocks.
   - **HTML:** display, width, height and alignment (53–87%).
2. **Some controls are shown on every block but almost never used.** These are set on under 2% of blocks of every type in every source. Source/type pairs with fewer than 20 blocks are ignored here; that leaves out inputs, and the HTML and video of the smaller sources.
   - Rotation (0 anywhere)
   - Transition speed (0 anywhere; transitions are written as the `transition` shorthand in More Styles instead)
   - Max height (at most 0.1%)
   - Order (0 except 2.4% of template containers)
   - Shadow (at most 3.8%)
   - Opacity (at most 1.0%, except 5.7% of frappe.io images)
   - Cursor (at most 1.9%, except links: 6.1% on hub.test, 12% on frappe.io)

   A second group is usually under 3% but a little higher in one source:
   - Overflow X/Y (at most 2.6%)
   - Z-index (at most 7.3%, hub.test containers)
   - Min height (at most 8.4%, builder.test containers)
   - Grow (at most 25%, builder.test containers)
3. **Tablet overrides are rare and mobile overrides are common.** On frappe.io, 2.0% of blocks have any tablet override and 25% have a mobile override. The other sources: tablet 4.5–18%, mobile 20–38%. The mobile overrides fall into a few groups:
   - **Text:** `fontSize`.
   - **Containers:** `gap`, `flexDirection` and `width`, plus `padding` on the local sites.
   - **Images:** `height`.
   - **Links:** `display: none`. 81% of the mobile `display` overrides on frappe.io links are the hide-on-mobile toggle ([block.ts:931-938](../frontend/src/block.ts)).
   - **HTML:** 96% of mobile overrides only hide the block.
4. **State overrides are almost unused.** They appear on 0.2% of frappe.io's detailed blocks and 3–6% in the other sources. Nearly all of them are `hover:`, set on links and buttons (2.2% to 91% of those, depending on the source). Text, container, image, video and HTML blocks have at most 1.9%. Across all sources, `focus`/`focus-visible` appear on 6 blocks (mostly inputs) and `active` on 1.
5. **Many of the "set" values are defaults or resets, not choices.** Builder writes defaults when a block is inserted:
   - Text gets `fontSize: 16px`, `width/height: fit-content`, `lineHeight: 1.4` and `minWidth: 10px` ([blockTemplate.ts:27-38](../frontend/src/utils/blockTemplate.ts)).
   - Containers get `display: flex`, `flexDirection: column`, `flexShrink: 0` and `overflow: hidden` ([blockTemplate.ts:49-58](../frontend/src/utils/blockTemplate.ts)).

   On frappe.io, text `margin` is `0px` in 99% of the blocks that set it, `position` is `static` 98% of the time, and `top`/`left` are `auto` 97–99% of the time. The core is therefore smaller than the raw shares suggest.
6. **Values without a dedicated control are common.** These properties can only be edited in More Styles:
   - `boxSizing`: 68% of frappe.io images and 69% of videos.
   - `textDecoration`: 19% of links.
   - `overflow` shorthand: 9.8% of containers and 11% of links. The Overflow X/Y controls only read `overflowX`/`overflowY` ([StyleSection.ts:234,252](../frontend/src/components/BlockPropertySections/StyleSection.ts)), even though the default container writes `overflow`.
   - `outline`, `appearance` and `transition` on inputs.

## Per type (frappe.io first, other sources in brackets)

Shares are the share of blocks of that type with the key set at desktop. "Shown" means the panel renders the control for that block before any search. The visibility logic is modelled from the section conditions in `research/property_usage_panel.py`.

| type | frappe.io blocks | core: set on most blocks | shown by default but set on <2% (frappe.io) |
|---|---|---|---|
| text (p, h1–h6, span, …) | 2,225 | `color` 84%, `fontSize` 83%, `lineHeight` 74%, `fontWeight` 73%, `letterSpacing` 59%; then `margin` 46% (all `0px`), `fontFamily` 34% (85% `Inter`), `width` 33%, `height` 26% [templates and local sites: the same typography core, with width/height/minWidth at 64–99% because of insert defaults] | Padding 0.8%, Grow 0.3%, Max height 0.1%, Border colour, Opacity, Overflow X <0.1%; Cursor, Min height, Order, Overflow Y, Rotation, Shadow, Transition speed, Z-index 0 |
| container (div, section) | 2,554 | `display` 88% (87% flex), `gap` 71%, `flexDirection` 65% (86% column), `width` 61%, `alignItems` 58%, `height` 47%, `position` 46% (76% relative), `justifyContent` 39% [`flexShrink` 51–90% and `overflow` 27–53% elsewhere, both insert defaults] | Shadow 1.8%, Min height 1.7%, Cursor 1.2%, Grow 1.2%, Font family 0.3%; Max height, Opacity, Order, Rotation, Transition speed 0 |
| image (img) | 351 | `width` 97%, `height` 94%, `display` 81%, `borderRadius` 74%, `border` 70%, `boxSizing` 68%, `objectFit` 26% [`objectFit` and `flexShrink` 100% elsewhere, insert defaults] | Background 1.1%, Shadow 0.6%; Cursor, Max/Min height, Min width, Overflow X/Y, Padding, Rotation, Text colour, Transition speed, Z-index 0 (Position 2.0%, borderline) |
| link/button (a, button) | 502 | `width` 74%, `display` 71%, `flexDirection` 58%, `height` 58%, `alignItems` 58%, `gap` 57%, `position` 53%, `color` 42%, `fontSize` 34%, `flexShrink` 33% [the other sources set `fontSize` and `lineHeight` on 57–74%] | Max width 1.0%, Shadow 0.8%, Grow 0.2%; Max/Min height, Opacity, Order, Overflow X/Y, Rotation, Text transform, Transition speed, Z-index 0 |
| input (input, textarea, select) | 18 (39 pooled) | pooled: `borderRadius` 97%, `fontSize` 97%, `width` 90%, `height` 74%, `backgroundColor` 74%, `color` 74%, `outline` 69%, `padding` 64% | Cursor, Max width, Opacity, Rotation, Transition speed, Z-index 0 (pooled) |
| video | 188 (1 elsewhere) | `border`, `borderRadius`, `display`, `height`, `width` 100%, `boxSizing` 69%, `backgroundColor` 26% | 15 of the 21 default controls are never set: Cursor, Max/Min height, Max/Min width, Opacity, Overflow X/Y, Padding, Position, Rotation, Shadow, Text colour, Transition speed, Z-index |
| HTML (raw HTML, iframe) | 304 (5 elsewhere) | `display` 87%, `width` 73%, `height` 63%, `alignItems` 59%, `justifyContent` 53% | Cursor 1.6%, Max width 1.6%, Border colour 1.3%, Font weight 1.0%, Overflow X 1.0%, Min height 0.7%, Overflow Y 0.3%; Max height, Min width, Opacity, Rotation, Shadow, Transition speed 0 |

Notes per type:

- **Links are classified as text by the panel.** `a` is in `TEXT_ELEMENTS` ([block.ts:35-54](../frontend/src/block.ts)), so a link gets the full text Typography section. The Stack/Grid display toggle is hidden for it (`condition: () => !blockController.isText()`, [LayoutSection.ts:31](../frontend/src/components/BlockPropertySections/LayoutSection.ts)), yet 71% of frappe.io links set `display` (58% flex). They are styled like small containers: direction, align and gap are each set on 57–58%. The flex controls still appear because `BlockFlexLayoutHandler` only checks `isFlex()`. Only `button` elements (16% of link/button blocks) get the Display toggle.
- **`button` gets no Typography section.** The section requires `isText || isContainer || isInput` ([TypographySection.ts:189](../frontend/src/components/BlockPropertySections/TypographySection.ts)), and `button` is none of these.
- **The container Typography section starts collapsed** unless a font family or weight is set ([TypographySection.ts:191](../frontend/src/components/BlockPropertySections/TypographySection.ts)). Font family is set on 0–1.3% of containers, so collapsing it fits the data.
- **Z-index is shown whenever `position` is not `static`.** That includes an unset position ([StyleSection.ts:226](../frontend/src/components/BlockPropertySections/StyleSection.ts)), so 77–100% of blocks show it, but at most 7.3% set it.
- **Transition starts collapsed** ([TransitionSection.ts:87](../frontend/src/components/BlockPropertySections/TransitionSection.ts)). Its Speed control (`transitionDuration`) is set on 0 blocks in all four sources. Real transitions use the `transition` shorthand: 46% of pooled inputs, 1.2% of frappe.io containers.

## Breakpoints and states

| source | detailed blocks | any tablet override | any mobile override | any state override |
|---|---|---|---|---|
| templates | 157 | 18% | 20% | 5.7% |
| builder.test | 394 | 10% | 31% | 5.3% |
| hub.test | 4,119 | 4.5% | 38% | 3.2% |
| frappe.io | 6,142 | 2.0% | 25% | 0.2% |

"Detailed" means text, container, image, link/button, input, video and HTML. The per-type split is in the appendix. The most common overrides on frappe.io:

- **Mobile:** text `fontSize` 9.6%, `textAlign` 2.4%; container `gap` 14%, `flexDirection` 8.1% (83% `column`), `width` 3.1%; link `display` 42% (81% `none`), `flexShrink` 16%; image `height` 5.1%.
- **Tablet:** container `width` 2.0%, link `display` 7.0%, nothing else above 0.5%.
- **State:** 15 blocks in total, 14 with `hover` and 3 with `focus`. `hover:color` covers 11 of them.
- **State, local sites:** hub.test has 132 blocks with a state override (`hover:color` 73, `hover:backgroundColor` 34, `hover:opacity` 16), nearly all on links and buttons.

## Sources and method

| source | what | pages | blocks | of which component-derived | notes |
|---|---|---|---|---|---|
| templates | `builder/builder/builder_block_template/*/*.json` (21 bundled block templates) | 21 | 177 | 0 | |
| builder.test | local test site, Builder Page `blocks` (`draft_blocks` when `blocks` is empty) | 28 | 731 | 309 | 23 of the 28 pages only have `draft_blocks` |
| hub.test | local Builder Hub site: published template pages (`templates/*`, `extensions/*`) | 89 | 5,935 | 1,699 | all owned by Administrator, created Jun–Sep 2026 |
| frappe.io | production site, read-only via the Frappe connector `list_documents` | 60 newest published (of 667 published, 881 total) | 19,308 | 11,958 | created 2026-10-08 to 2026-11-21; the top 10 pages hold 55% of the non-component blocks |

How the counting works:

- **Classification.** Blocks are classified with the panel's own predicates ([block.ts:386-420, 823-825](../frontend/src/block.ts)), checked in this order:
  1. video: `<video` element or innerHTML
  2. svg, including everything inside an `svg`
  3. html: `__raw_html__`, or HTML innerHTML on a non-text element
  4. image
  5. input
  6. link/button: `a`, `button`
  7. text: the rest of `TEXT_ELEMENTS`
  8. container: `div`, `section`
  9. other

  Root (`body`) blocks are skipped. svg (657 on frappe.io) and other (491, mostly tables and `details`) are counted but not detailed.
- **What counts as set.** A key is "set" when its value is not null or `""`. Legacy `rawStyles` are merged into `baseStyles` the way the editor does on load ([block.ts:66-74](../frontend/src/block.ts)). State keys are the ones containing `:`. Editor bookkeeping keys starting with `__` (such as `__last_display`) are dropped.
- **Component instances are counted separately.** A component instance or its children stores only overrides, and reads everything else from the component ([block.ts:503](../frontend/src/block.ts)), so typing those blocks by their own styles would undercount. On frappe.io, 14% of these blocks override anything at desktop: `position` 6.1%, `width` 5.6%, `display` 3.6%. On the local sites it is 0–0.3%. Builder Component docs were not read: the frappe.io scope was Builder Page only.
- **Controls without a dedicated row.** A "control" maps to the style keys its section edits (`propertyKey` / `usedStyleProperties`, the same source [stylePropertiesWithControls.ts](../frontend/src/utils/stylePropertiesWithControls.ts) uses). Anything outside that set is "More Styles only".
- **Caveats.**
  - The frappe.io sample is the newest 60 published pages, mostly product and marketing pages. Many were updated in bulk (identical `modified` timestamps), so they reflect scripted or agent edits as well as hand edits in the panel.
  - hub.test and builder.test look largely generated, judging by uniform `fontFamily: Inter` and insert defaults on nearly every block.
  - frappe.io styles hover through `classes` (16–99% of blocks carry a class, depending on type), so the low state-override share partly means hover lives in CSS rather than in the panel.

Rerun (read-only; data dumps are not committed):

```sh
# local sites
bench --site hub.test execute frappe.get_all --kwargs '{"doctype":"Builder Page","fields":["name","route","published","blocks","draft_blocks"],"limit_page_length":0}' > /tmp/property-usage-local/hub.test.json
# same for builder.test; frappe.io: Frappe connector list_documents on "Builder Page",
# filters {"published": 1}, order_by "creation desc", fields name/route/published/creation/blocks, 3 pages of 20
python3 -I research/property_usage.py --templates builder/builder/builder_block_template \
  --pages builder.test=/tmp/property-usage-local/builder.test.json \
  --pages hub.test=/tmp/property-usage-local/hub.test.json \
  --pages frappe.io=<dump1>,<dump2>,<dump3> --rank-by frappe.io
```

## Appendix: full script output

In each type section, the "top desktop properties" table is ranked by frappe.io. Input is ranked on all sources pooled because frappe.io has fewer than 30 inputs. "Panel controls shown by default" lists the controls shown on at least half the blocks of that type. Each cell is set ÷ shown, and **<2%** marks rare controls by the ranking source.

### Corpus

| source | pages | blocks | root | component-derived | text | container | image | link/button | input | video | html | svg | other |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| templates | 21 | 177 | 0 | 0 | 33 | 53 | 5 | 53 | 10 | 1 | 2 | 11 | 9 |
| builder.test | 28 | 731 | 28 | 309 | 182 | 166 | 23 | 23 | 0 | 0 | 0 | 0 | 0 |
| hub.test | 89 | 5935 | 89 | 1699 | 1997 | 1724 | 187 | 197 | 11 | 0 | 3 | 25 | 3 |
| frappe.io | 60 | 19308 | 60 | 11958 | 2225 | 2554 | 351 | 502 | 18 | 188 | 304 | 657 | 491 |

### Share of blocks with any tablet, mobile or state override

| type | templates: N / tablet / mobile / state | builder.test: N / tablet / mobile / state | hub.test: N / tablet / mobile / state | frappe.io: N / tablet / mobile / state |
|---|---|---|---|---|
| text | 33 / 9.1% / 18% / 0 | 182 / 8.8% / 22% / 0 | 1997 / 4.5% / 25% / 0 | 2225 / 0.6% / 13% / 0 |
| container | 53 / 15% / 34% / 1.9% | 166 / 1.8% / 37% / 0 | 1724 / 4.3% / 53% / 0 | 2554 / 2.8% / 30% / 0 |
| image | 5 / 20% / 60% / 0 | 23 / 78% / 87% / 0 | 187 / 12% / 43% / 0 | 351 / 0 / 7.1% / 0 |
| link/button | 53 / 32% / 7.5% / 15% | 23 / 17% / 0 / 91% | 197 / 0 / 26% / 66% | 502 / 7.0% / 59% / 2.2% |
| input | 10 / 0 / 0 / 0 | 0 / - / - / - | 11 / 0 / 0 / 18% | 18 / 0 / 17% / 17% |
| video | 1 / 0 / 0 / 0 | 0 / - / - / - | 0 / - / - / - | 188 / 0 / 0 / 0 |
| html | 2 / 0 / 0 / 0 | 0 / - / - / - | 3 / 0 / 100% / 0 | 304 / 0 / 50% / 0 |
| svg | 11 / 0 / 0 / 0 | 0 / - / - / - | 25 / 0 / 0 / 0 | 657 / 0 / 10% / 0.2% |
| other | 9 / 33% / 33% / 0 | 0 / - / - / - | 3 / 0 / 33% / 0 | 491 / 0.2% / 0.2% / 0 |
| **all of the above but svg/other** | 157 / 18% / 20% / 5.7% | 394 / 10% / 31% / 5.3% | 4119 / 4.5% / 38% / 3.2% | 6142 / 2.0% / 25% / 0.2% |

### All types: share of blocks showing a control that set it (desktop)

| panel control | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|
| Grid columns | 100% | 100% | 100% | 98% |
| Display (Stack/Grid) | 98% | 84% | 89% | 88% |
| Gap | 41% | 58% | 55% | 85% |
| Direction | 72% | 94% | 99% | 79% |
| Font size | 80% | 95% | 98% | 76% |
| Placement (align-items) | 80% | 46% | 42% | 69% |
| Line height | 78% | 97% | 97% | 67% |
| Width | 66% | 73% | 94% | 56% |
| Letter spacing | 58% | 46% | 55% | 54% |
| Distribution (justify-content) | 52% | 18% | 13% | 48% |
| Height | 61% | 58% | 63% | 46% |
| Text color | 29% | 48% | 53% | 38% |
| Font weight | 13% | 35% | 50% | 33% |
| Margin | 1.3% | 13% | 13% | 32% |
| Position | 31% | 6.6% | 8.3% | 31% |
| Wrap | 0 | 0 | 2.4% | 16% |
| Radius | 38% | 2.8% | 9.1% | 16% |
| Padding | 38% | 27% | 29% | 14% |
| Font family | 0 | 40% | 55% | 14% |
| Shrink (flex child) | 30% | 52% | 50% | 14% |
| Text align | 9.0% | 20% | 5.3% | 14% |
| Border color | 8.3% | 0.5% | 5.8% | 11% |
| Min width | 21% | 50% | 45% | 9.6% |
| Background | 17% | 12% | 14% | 9.4% |
| Max width | 6.4% | 16% | 12% | 7.5% |
| Text transform | 0 | 34% | 36% | 4.7% |
| Z-index | 0 | 2.6% | 4.2% | 1.7% |
| Cursor | 0.6% | 0 | 0.3% | 1.5% |
| Overflow X | 0 | 0 | <0.1% | 1.1% |
| Overflow Y | 0 | 0 | <0.1% | 0.9% |
| Shadow | 1.9% | 0.5% | 1.9% | 0.8% |
| Grow (flex child) | 1.6% | 14% | 10% | 0.8% |
| Min height | 0 | 7.1% | 0.6% | 0.7% |
| Opacity | 0 | 0 | 0.7% | 0.3% |
| Max height | 0 | 0 | 0 | <0.1% |
| Order (flex child) | 0.8% | 0 | 0 | 0 |
| Rotation | 0 | 0 | 0 | 0 |
| Transition speed | 0 | 0 | 0 | 0 |

### text

Ranked by **frappe.io**.

Top desktop properties (share of 2225 blocks):

| property | frappe.io desktop | tablet | mobile | top value | templates | builder.test | hub.test |
|---|---|---|---|---|---|---|---|
| `color` | 84% | 0 | <0.1% | `var(--e98cc4b6-4c8e-48a8-955` (32%) | 82% | 99% | 100% |
| `fontSize` | 83% | 0.4% | 9.6% | `15px` (22%) | 94% | 98% | 100% |
| `lineHeight` | 74% | 0 | 0.6% | `115%` (22%) | 94% | 99% | 100% |
| `fontWeight` | 73% | 0 | <0.1% | `420` (32%) | 55% | 69% | 93% |
| `letterSpacing` | 59% | 0 | <0.1% | `0.02em` (37%) | 82% | 51% | 57% |
| `margin` | 46% | 0 | 0 | `0px` (99%) | 0 | 0 | 1.8% |
| `fontFamily` | 34% | 0 | 0 | `Inter` (85%) | 0 | 77% | 100% |
| `width` | 33% | 0 | 1.3% | `fit-content` (59%) | 67% | 82% | 99% |
| `height` | 26% | 0 | 0 | `fit-content` (82%) | 64% | 82% | 99% |
| `position` | 20% | 0 | 0 | `static` (98%) | 45% | 7.7% | 2.1% |
| `minWidth` | 15% | 0 | 0 | `10px` (75%) | 64% | 93% | 82% |
| `top` | 14% | 0 | 0 | `auto` (97%) | 30% | 2.2% | 1.1% |
| `left` | 14% | 0 | 0 | `auto` (99%) | 30% | 2.2% | 1.0% |
| `textAlign` | 12% | 0 | 2.4% | `center` (59%) | 21% | 23% | 5.8% |
| `display` | 8.9% | 0.1% | 0.7% | `flex` (31%) | 36% | 0 | 0.6% |
| `marginTop` | 8.0% | 0 | 0 | `8px` (52%) | 0 | 10% | 11% |
| `flexShrink` | 5.7% | 0 | 1.3% | `0` (81%) | 6.1% | 22% | 22% |
| `textTransform` | 5.6% | 0 | 0 | `uppercase` (100%) | 0 | 37% | 38% |
| `maxWidth` | 5.1% | 0 | 1.2% | `580px` (38%) | 9.1% | 15% | 11% |
| `backgroundColor` | 4.7% | 0 | 0 | `currentColor` (42%) | 0 | 4.9% | 3.6% |

Panel controls shown by default: share of blocks showing the control that set it (desktop):

| panel control | shown on | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|---|
| Text color | 100% | 82% | 99% | 100% | 84% |
| Font size | 100% | 94% | 98% | 100% | 83% |
| Line height | 100% | 94% | 99% | 100% | 74% |
| Font weight | 100% | 55% | 69% | 93% | 73% |
| Letter spacing | 100% | 82% | 51% | 57% | 59% |
| Margin | 100% | 0 | 11% | 14% | 53% |
| Font family | 100% | 0 | 77% | 100% | 34% |
| Width | 100% | 67% | 82% | 99% | 33% |
| Height | 100% | 64% | 82% | 99% | 26% |
| Position | 100% | 45% | 7.7% | 2.1% | 20% |
| Min width | 100% | 64% | 93% | 82% | 15% |
| Text align | 100% | 21% | 23% | 5.8% | 12% |
| Shrink (flex child) | 67% | 3.4% | 21% | 22% | 5.7% |
| Text transform | 100% | 0 | 37% | 38% | 5.6% |
| Max width | 100% | 9.1% | 15% | 11% | 5.1% |
| Background | 100% | 3.0% | 4.9% | 3.6% | 4.7% |
| Radius | 100% | 0 | 0 | 5.2% | 2.8% |
| Padding **<2%** | 100% | 0 | 8.2% | 12% | 0.8% |
| Grow (flex child) **<2%** | 67% | 0 | 5.1% | 7.4% | 0.3% |
| Max height **<2%** | 100% | 0 | 0 | 0 | 0.1% |
| Border color **<2%** | 100% | 0 | 0 | 3.2% | <0.1% |
| Opacity **<2%** | 100% | 0 | 0 | 0.7% | <0.1% |
| Overflow X **<2%** | 100% | 0 | 0 | 0 | <0.1% |
| Cursor **<2%** | 100% | 0 | 0 | 0 | 0 |
| Min height **<2%** | 100% | 0 | 7.7% | 0 | 0 |
| Order (flex child) **<2%** | 67% | 0 | 0 | 0 | 0 |
| Overflow Y **<2%** | 100% | 0 | 0 | 0 | 0 |
| Rotation **<2%** | 100% | 0 | 0 | 0 | 0 |
| Shadow **<2%** | 100% | 0 | 0 | 0.2% | 0 |
| Transition speed **<2%** | 100% | 0 | 0 | 0 | 0 |
| Z-index **<2%** | 80% | 0 | 5.6% | 1.9% | 0 |

Conditional controls (frappe.io): Direction (shown on 2.7%, set on 26% of those), Distribution (justify-content) (shown on 2.7%, set on 79% of those), Gap (shown on 2.7%, set on 64% of those), Placement (align-items) (shown on 2.7%, set on 98% of those), Wrap (shown on 2.7%, set on 26% of those)

Most common tablet / mobile overrides:

- templates: tablet `fontSize` 6.1%, `maxWidth` 6.1%; mobile `paddingLeft` 12% (`0px` 50%), `paddingRight` 12% (`0px` 50%), `fontSize` 9.1% (`32px` 33%), `width` 3.0% (`100%` 100%), `color` 3.0% (`color(display-p3` 100%); hide-only (display:none) 0 of mobile overrides
- builder.test: tablet `fontSize` 7.1%, `width` 1.6%, `marginBottom` 0.5%; mobile `fontSize` 18% (`26px` 50%), `marginTop` 4.9% (`10px` 100%), `padding` 4.9% (`0px` 100%), `paddingTop` 3.3% (`0px` 100%), `width` 3.3% (`fit-content` 50%); hide-only (display:none) 0 of mobile overrides
- hub.test: tablet `fontSize` 3.6%, `width` 1.0%, `marginBottom` 0.2%, `marginTop` <0.1%; mobile `fontSize` 16% (`26px` 19%), `width` 8.0% (`100%` 38%), `paddingTop` 2.3% (`0px` 76%), `display` 1.1% (`none` 100%), `textAlign` 1.1% (`left` 100%); hide-only (display:none) 4.4% of mobile overrides
- frappe.io: tablet `fontSize` 0.4%, `display` 0.1%; mobile `fontSize` 9.6% (`14px` 26%), `textAlign` 2.4% (`left` 48%), `flexShrink` 1.3% (`0` 100%), `width` 1.3% (`100%` 83%), `maxWidth` 1.2% (`100%` 58%); hide-only (display:none) 3.7% of mobile overrides

Set keys with no dedicated control, so only in More Styles (frappe.io, 10% of blocks have one): `boxSizing` 2.5%, `textWrap` 2.2%, `maskSize` 2.0%, `maskRepeat` 2.0%, `maskPosition` 2.0%, `maskImage` 2.0%, `fontVariantNumeric` 1.3%, `whiteSpace` 0.9%

Non-style fields set (frappe.io): `blockName` 64%, `classes` 16%, `customAttributes` 3.8%, `dataKey` 2.3%, `dynamicValues` 0.6%, `visibilityCondition` 0.2%, `attr:data-use` 0.1%

### container

Ranked by **frappe.io**.

Top desktop properties (share of 2554 blocks):

| property | frappe.io desktop | tablet | mobile | top value | templates | builder.test | hub.test |
|---|---|---|---|---|---|---|---|
| `display` | 88% | 0.2% | 1.7% | `flex` (87%) | 98% | 84% | 89% |
| `gap` | 71% | <0.1% | 14% | `32px` (17%) | 72% | 49% | 48% |
| `flexDirection` | 65% | <0.1% | 8.1% | `column` (86%) | 98% | 78% | 88% |
| `width` | 61% | 2.0% | 3.1% | `100%` (62%) | 70% | 57% | 88% |
| `alignItems` | 58% | <0.1% | 1.6% | `center` (79%) | 72% | 34% | 37% |
| `height` | 47% | 0 | 1.6% | `fit-content` (77%) | 60% | 22% | 17% |
| `position` | 46% | 0 | 0 | `relative` (76%) | 42% | 6.0% | 16% |
| `justifyContent` | 39% | <0.1% | 0.6% | `center` (48%) | 72% | 13% | 12% |
| `padding` | 17% | 0 | 0.9% | `0px` (35%) | 1.9% | 36% | 37% |
| `flexWrap` | 13% | 0 | 0.4% | `nowrap` (81%) | 0 | 0 | 2.2% |
| `marginTop` | 13% | 0 | 0.8% | `0` (44%) | 3.8% | 4.2% | 7.4% |
| `flexShrink` | 13% | 0 | 2.3% | `0` (93%) | 51% | 90% | 85% |
| `backgroundColor` | 11% | 0 | 0.4% | `light-dark(#fff, #171717)` (16%) | 0 | 20% | 23% |
| `marginLeft` | 11% | 0 | 0.9% | `px` (51%) | 0 | 0 | 3.6% |
| `borderRadius` | 11% | 0 | 0 | `8px` (27%) | 64% | 3.0% | 11% |
| `maxWidth` | 11% | <0.1% | <0.1% | `600px` (36%) | 13% | 21% | 15% |
| `paddingTop` | 10% | 0 | 1.4% | `0px` (17%) | 57% | 9.6% | 7.4% |
| `overflow` | 9.8% | 0 | 0 | `hidden` (77%) | 53% | 40% | 27% |
| `marginBottom` | 9.0% | 0 | 0.1% | `0` (64%) | 0 | 9.0% | 2.0% |
| `color` | 8.2% | 0 | 0 | `light-dark(#858585,#a0a0a0)` (47%) | 1.9% | 1.2% | 1.3% |

Panel controls shown by default: share of blocks showing the control that set it (desktop):

| panel control | shown on | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|---|
| Display (Stack/Grid) | 100% | 98% | 84% | 89% | 88% |
| Gap | 79% | 75% | 58% | 55% | 86% |
| Direction | 76% | 100% | 93% | 99% | 81% |
| Placement (align-items) | 76% | 74% | 41% | 41% | 66% |
| Width | 100% | 70% | 57% | 88% | 61% |
| Distribution (justify-content) | 76% | 74% | 15% | 13% | 47% |
| Height | 100% | 60% | 22% | 17% | 47% |
| Position | 100% | 42% | 6.0% | 16% | 46% |
| Padding | 100% | 58% | 47% | 49% | 28% |
| Margin | 100% | 3.8% | 13% | 13% | 22% |
| Wrap | 76% | 0 | 0 | 2.5% | 17% |
| Shrink (flex child) | 80% | 39% | 89% | 86% | 15% |
| Background | 100% | 19% | 20% | 24% | 11% |
| Radius | 100% | 64% | 3.0% | 11% | 11% |
| Max width | 100% | 13% | 21% | 15% | 11% |
| Text color | 100% | 1.9% | 1.2% | 1.3% | 8.2% |
| Min width | 100% | 0 | 7.2% | 6.0% | 6.2% |
| Border color | 100% | 0 | 0 | 8.1% | 6.1% |
| Z-index | 93% | 0 | 0 | 7.3% | 3.4% |
| Overflow X | 100% | 0 | 0 | 0 | 2.6% |
| Font weight | 100% | 0 | 0 | 0.6% | 2.2% |
| Overflow Y | 100% | 0 | 0 | 0 | 2.1% |
| Shadow **<2%** | 100% | 3.8% | 1.2% | 3.7% | 1.8% |
| Min height **<2%** | 100% | 0 | 8.4% | 1.3% | 1.7% |
| Cursor **<2%** | 100% | 1.9% | 0 | 0 | 1.2% |
| Grow (flex child) **<2%** | 80% | 4.9% | 25% | 15% | 1.2% |
| Font family **<2%** | 100% | 0 | 1.2% | 1.3% | 0.3% |
| Max height **<2%** | 100% | 0 | 0 | 0 | 0 |
| Opacity **<2%** | 100% | 0 | 0 | 1.0% | 0 |
| Order (flex child) **<2%** | 80% | 2.4% | 0 | 0 | 0 |
| Rotation **<2%** | 100% | 0 | 0 | 0 | 0 |
| Transition speed **<2%** | 100% | 0 | 0 | 0 | 0 |

Conditional controls (frappe.io): Grid columns (shown on 2.4%, set on 100% of those)

Most common tablet / mobile overrides:

- templates: tablet `width` 9.4%, `paddingLeft` 5.7%, `paddingRight` 5.7%, `gap` 1.9%; mobile `width` 13% (`45%` 57%), `gap` 9.4% (`67px` 20%), `paddingLeft` 9.4% (`16px` 40%), `flexDirection` 7.5% (`column` 100%), `paddingRight` 7.5% (`16px` 50%); hide-only (display:none) 11% of mobile overrides
- builder.test: tablet `gap` 1.8%; mobile `flexDirection` 16% (`column` 100%), `padding` 14% (`44px 20px 24px` 38%), `gap` 9.0% (`0px` 60%), `flexBasis` 7.8% (`auto` 100%), `paddingLeft` 7.2% (`28px` 100%); hide-only (display:none) 0 of mobile overrides
- hub.test: tablet `gap` 1.6%, `width` 1.2%, `padding` 0.8%, `height` 0.6%, `flexDirection` 0.3%; mobile `padding` 23% (`0 18px` 9.4%), `gap` 16% (`8px` 18%), `flexDirection` 15% (`column` 100%), `width` 15% (`100%` 89%), `flexBasis` 9.1% (`auto` 100%); hide-only (display:none) 1.4% of mobile overrides
- frappe.io: tablet `width` 2.0%, `gridTemplateColumns` 0.4%, `display` 0.2%, `borderRightWidth` 0.2%, `borderBottomWidth` 0.2%; mobile `gap` 14% (`24px` 40%), `flexDirection` 8.1% (`column` 83%), `width` 3.1% (`90%` 40%), `flexShrink` 2.3% (`1` 83%), `minWidth` 1.9% (`0` 100%); hide-only (display:none) 1.9% of mobile overrides

Set keys with no dedicated control, so only in More Styles (frappe.io, 25% of blocks have one): `overflow` 9.8%, `boxSizing` 7.2%, `borderTop` 3.1%, `whiteSpace` 1.3%, `transition` 1.2%, `borderBottomStyle` 0.9%, `borderBottomColor` 0.9%, `borderBottomWidth` 0.9%

Non-style fields set (frappe.io): `blockName` 94%, `classes` 26%, `customAttributes` 10%, `attr:title` 3.8%, `dataKey` 0.6%, `attr:aria-hidden` 0.2%, `attr:id` 0.1%, `attr:data-use` 0.1%

### image

Ranked by **frappe.io**.

Top desktop properties (share of 351 blocks):

| property | frappe.io desktop | tablet | mobile | top value | templates | builder.test | hub.test |
|---|---|---|---|---|---|---|---|
| `width` | 97% | 0 | 1.7% | `100%` (76%) | 60% | 100% | 100% |
| `height` | 94% | 0 | 5.1% | `auto` (74%) | 60% | 100% | 100% |
| `display` | 81% | 0 | 0 | `block` (97%) | 20% | 87% | 91% |
| `borderRadius` | 74% | 0 | 2.0% | `10px` (93%) | 20% | 0 | 16% |
| `border` | 70% | 0 | 0 | `1px solid light-dark(oklch(0` (95%) | 0 | 0 | 0 |
| `boxSizing` | 68% | 0 | 0 | `border-box` (100%) | 0 | 0 | 0 |
| `objectFit` | 26% | 0 | 0 | `contain` (59%) | 100% | 100% | 100% |
| `maxWidth` | 19% | 0 | 0 | `600px` (45%) | 0 | 4.3% | 2.7% |
| `flexShrink` | 11% | 0 | 0 | `0` (100%) | 100% | 100% | 100% |
| `marginLeft` | 9.1% | 0 | 0 | `auto` (100%) | 0 | 0 | 0 |
| `marginRight` | 8.5% | 0 | 0 | `auto` (100%) | 0 | 0 | 0 |
| `filter` | 5.7% | 0 | 0 | `grayscale(1)` (80%) | 0 | 87% | 38% |
| `opacity` | 5.7% | 0 | 0 | `0.62` (60%) | 0 | 0 | 0 |
| `marginTop` | 5.4% | 0 | 0 | `24px` (89%) | 0 | 0 | 0.5% |
| `mixBlendMode` | 3.4% | 0 | 0 | `multiply` (100%) | 0 | 0 | 0 |
| `left` | 2.0% | 0 | 0 | `auto` (100%) | 0 | 0 | 0.5% |
| `position` | 2.0% | 0 | 0 | `static` (100%) | 0 | 0 | 3.7% |
| `top` | 2.0% | 0 | 0 | `auto` (100%) | 0 | 0 | 3.2% |
| `alignSelf` | 1.7% | 0 | 0 | `center` (100%) | 0 | 39% | 4.8% |
| `alignItems` | 1.4% | 0 | 0 | `center` (100%) | 0 | 0 | 0 |

Panel controls shown by default: share of blocks showing the control that set it (desktop):

| panel control | shown on | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|---|
| Width | 100% | 60% | 100% | 100% | 97% |
| Height | 100% | 60% | 100% | 100% | 94% |
| Radius | 100% | 20% | 0 | 16% | 74% |
| Border color | 100% | 0 | 0 | 0 | 71% |
| Max width | 100% | 0 | 4.3% | 2.7% | 19% |
| Margin | 100% | 0 | 39% | 5.3% | 16% |
| Opacity | 100% | 0 | 0 | 0 | 5.7% |
| Position **<2%** | 100% | 0 | 0 | 3.7% | 2.0% |
| Background **<2%** | 100% | 20% | 0 | 0 | 1.1% |
| Shadow **<2%** | 100% | 0 | 0 | 1.6% | 0.6% |
| Cursor **<2%** | 100% | 0 | 0 | 0 | 0 |
| Max height **<2%** | 100% | 0 | 0 | 0 | 0 |
| Min height **<2%** | 100% | 0 | 0 | 0 | 0 |
| Min width **<2%** | 100% | 0 | 0 | 0 | 0 |
| Overflow X **<2%** | 100% | 0 | 0 | 0 | 0 |
| Overflow Y **<2%** | 100% | 0 | 0 | 0 | 0 |
| Padding **<2%** | 100% | 0 | 0 | 0 | 0 |
| Rotation **<2%** | 100% | 0 | 0 | 0 | 0 |
| Text color **<2%** | 100% | 0 | 0 | 0 | 0 |
| Transition speed **<2%** | 100% | 0 | 0 | 0 | 0 |
| Z-index **<2%** | 98% | 0 | 0 | 3.2% | 0 |

Most common tablet / mobile overrides:

- templates: tablet `width` 20%; mobile `display` 60% (`flex` 67%), `width` 20% (`30px` 100%); hide-only (display:none) 33% of mobile overrides
- builder.test: tablet `height` 78%; mobile `height` 87% (`420px` 45%), `width` 83% (`100%` 53%), `alignSelf` 39% (`flex-end` 100%), `marginBottom` 39% (`-30px` 100%), `marginTop` 39% (`-40px` 100%); hide-only (display:none) 0 of mobile overrides
- hub.test: tablet `height` 12%, `maxWidth` 2.1%; mobile `height` 36% (`260px` 28%), `width` 19% (`100%` 72%), `alignSelf` 4.8% (`flex-end` 100%), `marginBottom` 4.8% (`-30px` 100%), `marginTop` 4.8% (`-40px` 100%); hide-only (display:none) 6.2% of mobile overrides
- frappe.io: tablet none; mobile `height` 5.1% (`30px` 22%), `borderRadius` 2.0% (`8px` 86%), `width` 1.7% (`100%` 67%); hide-only (display:none) 0 of mobile overrides

Set keys with no dedicated control, so only in More Styles (frappe.io, 75% of blocks have one): `boxSizing` 68%, `filter` 5.7%, `mixBlendMode` 3.4%, `aspectRatio` 0.9%, `transition` 0.6%, `borderBottomStyle` 0.3%, `borderBottomColor` 0.3%, `borderLeftWidth` 0.3%

Non-style fields set (frappe.io): `attr:src` 100%, `attr:alt` 93%, `attr:height` 83%, `classes` 83%, `attr:width` 83%, `attr:loading` 40%, `attr:decoding` 34%, `blockName` 26%

### link/button

Ranked by **frappe.io**.

Top desktop properties (share of 502 blocks):

| property | frappe.io desktop | tablet | mobile | top value | templates | builder.test | hub.test |
|---|---|---|---|---|---|---|---|
| `width` | 74% | 0 | 8.2% | `fit-content` (97%) | 53% | 91% | 100% |
| `display` | 71% | 7.0% | 42% | `flex` (58%) | 77% | 52% | 48% |
| `flexDirection` | 58% | 0 | 7.8% | `row` (78%) | 43% | 65% | 34% |
| `height` | 58% | 0 | 6.8% | `fit-content` (82%) | 53% | 91% | 73% |
| `alignItems` | 58% | 0 | 7.6% | `center` (97%) | 64% | 65% | 37% |
| `gap` | 57% | 0 | 1.0% | `8px` (42%) | 7.5% | 39% | 26% |
| `position` | 53% | 0 | 0 | `relative` (56%) | 3.8% | 8.7% | 4.6% |
| `color` | 42% | 0 | 0 | `var(--e98cc4b6-4c8e-48a8-955` (58%) | 34% | 35% | 66% |
| `fontSize` | 34% | 0 | 0 | `14px` (78%) | 57% | 74% | 74% |
| `flexShrink` | 33% | 0 | 16% | `0` (100%) | 38% | 26% | 21% |
| `fontWeight` | 30% | 0 | 0 | `420` (82%) | 0 | 22% | 56% |
| `justifyContent` | 27% | 0 | 0.8% | `flex-start` (60%) | 30% | 26% | 17% |
| `lineHeight` | 26% | 0 | 0 | `115%` (87%) | 57% | 74% | 69% |
| `letterSpacing` | 25% | 0 | 0 | `0.28px` (94%) | 34% | 8.7% | 27% |
| `borderRadius` | 23% | 0 | 0 | `8px` (63%) | 28% | 26% | 22% |
| `marginRight` | 21% | 0 | 0 | `0px` (100%) | 0 | 0 | 0 |
| `textAlign` | 21% | 0 | 0 | `right` (90%) | 0 | 0 | 0 |
| `top` | 20% | 0 | 0 | `auto` (99%) | 0 | 0 | 0 |
| `left` | 20% | 0 | 0 | `auto` (100%) | 0 | 0 | 0 |
| `minWidth` | 20% | 0 | 9.6% | `30px` (81%) | 23% | 74% | 54% |

Panel controls shown by default: share of blocks showing the control that set it (desktop):

| panel control | shown on | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|---|
| Width | 100% | 53% | 91% | 100% | 74% |
| Height | 100% | 53% | 91% | 73% | 58% |
| Position | 100% | 3.8% | 8.7% | 4.6% | 53% |
| Text color | 100% | 34% | 35% | 66% | 42% |
| Shrink (flex child) | 91% | 37% | 26% | 21% | 36% |
| Font size | 84% | 67% | 74% | 73% | 35% |
| Font weight | 84% | 0 | 22% | 56% | 32% |
| Line height | 84% | 67% | 74% | 70% | 30% |
| Letter spacing | 84% | 40% | 8.7% | 27% | 30% |
| Margin | 100% | 0 | 0 | 9.6% | 29% |
| Radius | 100% | 28% | 26% | 22% | 23% |
| Padding | 100% | 51% | 65% | 54% | 23% |
| Text align | 84% | 0 | 0 | 0 | 23% |
| Min width | 100% | 23% | 74% | 54% | 20% |
| Background | 100% | 25% | 22% | 32% | 19% |
| Border color | 100% | 7.5% | 8.7% | 11% | 14% |
| Cursor | 100% | 0 | 0 | 6.1% | 12% |
| Font family | 84% | 0 | 35% | 65% | 4.5% |
| Max width **<2%** | 100% | 0 | 0 | 0 | 1.0% |
| Shadow **<2%** | 100% | 0 | 0 | 3.6% | 0.8% |
| Grow (flex child) **<2%** | 91% | 0 | 0 | 0 | 0.2% |
| Max height **<2%** | 100% | 0 | 0 | 0 | 0 |
| Min height **<2%** | 100% | 0 | 0 | 0 | 0 |
| Opacity **<2%** | 100% | 0 | 0 | 0 | 0 |
| Order (flex child) **<2%** | 91% | 0 | 0 | 0 | 0 |
| Overflow X **<2%** | 100% | 0 | 0 | 0.5% | 0 |
| Overflow Y **<2%** | 100% | 0 | 0 | 0.5% | 0 |
| Rotation **<2%** | 100% | 0 | 0 | 0 | 0 |
| Text transform **<2%** | 84% | 0 | 4.3% | 19% | 0 |
| Transition speed **<2%** | 100% | 0 | 0 | 0 | 0 |
| Z-index **<2%** | 77% | 0 | 0 | 1.5% | 0 |

Conditional controls (frappe.io): Direction (shown on 41%, set on 81% of those), Display (Stack/Grid) (shown on 16%, set on 82% of those), Distribution (justify-content) (shown on 41%, set on 48% of those), Gap (shown on 41%, set on 89% of those), Grid columns (shown on 0.2%, set on 0 of those), Placement (align-items) (shown on 41%, set on 86% of those), Wrap (shown on 41%, set on 4.4% of those)

Most common tablet / mobile overrides:

- templates: tablet `padding` 23%, `paddingBottom` 7.5%, `paddingLeft` 7.5%, `paddingRight` 7.5%, `paddingTop` 7.5%; mobile `paddingBottom` 7.5% (`7px` 50%), `paddingLeft` 7.5% (`7px` 50%), `paddingRight` 7.5% (`7px` 50%), `paddingTop` 7.5% (`7px` 50%), `display` 3.8% (`flex` 100%); hide-only (display:none) 0 of mobile overrides
- builder.test: tablet `paddingBottom` 17%, `paddingLeft` 17%, `paddingRight` 17%, `paddingTop` 17%; mobile none; hide-only (display:none) - of mobile overrides
- hub.test: tablet none; mobile `gap` 14% (`6px` 33%), `padding` 12% (`13px 2px` 33%), `flexDirection` 10% (`column` 100%), `width` 9.1% (`100%` 83%), `alignItems` 8.1% (`flex-start` 100%); hide-only (display:none) 0 of mobile overrides
- frappe.io: tablet `display` 7.0%; mobile `display` 42% (`none` 81%), `flexShrink` 16% (`1` 59%), `minWidth` 9.6% (`0` 100%), `width` 8.2% (`fit-content` 83%), `flexDirection` 7.8% (`column` 90%); hide-only (display:none) 56% of mobile overrides

Set keys with no dedicated control, so only in More Styles (frappe.io, 37% of blocks have one): `textDecoration` 19%, `overflow` 11%, `whiteSpace` 4.8%, `boxSizing` 1.8%, `textUnderlineOffset` 1.8%, `borderBottomStyle` 1.8%, `borderBottomColor` 1.8%, `borderTopWidth` 1.8%

Non-style fields set (frappe.io): `attr:href` 77%, `classes` 53%, `blockName` 38%, `attr:target` 16%, `customAttributes` 11%, `attr:rel` 8.6%, `attr:type` 7.8%, `attr:aria-label` 3.0%

### input

Ranked by **all sources pooled**.

Top desktop properties (share of 39 blocks):

| property | all sources pooled desktop | tablet | mobile | top value | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|---|---|---|---|
| `borderRadius` | 97% | 0 | 0 | `8px` (47%) | 100% | - | 100% | 94% |
| `fontSize` | 97% | 0 | 0 | `14px` (66%) | 90% | - | 100% | 100% |
| `width` | 90% | 0 | 2.6% | `100%` (94%) | 100% | - | 91% | 83% |
| `height` | 74% | 0 | 2.6% | `34px` (34%) | 100% | - | 18% | 94% |
| `backgroundColor` | 74% | 0 | 0 | `light-dark(#f3f3f3, #262626)` (48%) | 0 | - | 100% | 100% |
| `color` | 74% | 0 | 0 | `light-dark(#171717, #f2f2f2)` (48%) | 0 | - | 100% | 100% |
| `outline` | 69% | 0 | 0 | `none` (96%) | 0 | - | 91% | 94% |
| `padding` | 64% | 0 | 0 | `0 10px` (40%) | 0 | - | 91% | 83% |
| `borderWidth` | 49% | 0 | 0 | `1px` (95%) | 90% | - | 82% | 5.6% |
| `borderColor` | 46% | 0 | 0 | `#c9c9c9` (50%) | 90% | - | 82% | 0 |
| `borderStyle` | 46% | 0 | 0 | `solid` (100%) | 90% | - | 82% | 0 |
| `transition` | 46% | 0 | 0 | `border-color .15s,background` (78%) | 0 | - | 18% | 89% |
| `border` | 44% | 0 | 0 | `1px solid transparent` (82%) | 0 | - | 18% | 83% |
| `letterSpacing` | 44% | 0 | 0 | `.01em` (82%) | 0 | - | 18% | 83% |
| `fontWeight` | 38% | 0 | 0 | `420` (100%) | 0 | - | 0 | 83% |
| `margin` | 38% | 0 | 0 | `0` (100%) | 0 | - | 0 | 83% |
| `appearance` | 36% | 0 | 0 | `none` (100%) | 0 | - | 0 | 78% |
| `font` | 36% | 0 | 0 | `inherit` (100%) | 0 | - | 0 | 78% |
| `fontFamily` | 31% | 0 | 0 | `Inter` (92%) | 0 | - | 100% | 5.6% |
| `display` | 26% | 0 | 0 | `flex` (100%) | 100% | - | 0 | 0 |

Panel controls shown by default: share of blocks showing the control that set it (desktop):

| panel control | shown on | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|---|
| Font size | 100% | 90% | - | 100% | 100% |
| Radius | 100% | 100% | - | 100% | 94% |
| Border color | 100% | 90% | - | 100% | 83% |
| Width | 100% | 100% | - | 91% | 83% |
| Background | 100% | 10% | - | 100% | 100% |
| Padding | 100% | 10% | - | 100% | 100% |
| Height | 100% | 100% | - | 18% | 94% |
| Text color | 100% | 0 | - | 100% | 100% |
| Font weight | 100% | 0 | - | 0 | 83% |
| Margin | 100% | 0 | - | 0 | 83% |
| Position | 100% | 90% | - | 0 | 0 |
| Min width | 100% | 0 | - | 0 | 17% |
| Overflow Y | 100% | 0 | - | 18% | 5.6% |
| Min height | 100% | 0 | - | 18% | 0 |
| Overflow X | 100% | 0 | - | 18% | 0 |
| Max height | 100% | 0 | - | 0 | 5.6% |
| Shadow | 100% | 10% | - | 0 | 0 |
| Cursor **<2%** | 100% | 0 | - | 0 | 0 |
| Max width **<2%** | 100% | 0 | - | 0 | 0 |
| Opacity **<2%** | 100% | 0 | - | 0 | 0 |
| Rotation **<2%** | 100% | 0 | - | 0 | 0 |
| Transition speed **<2%** | 100% | 0 | - | 0 | 0 |
| Z-index **<2%** | 77% | 0 | - | 0 | 0 |

Most common tablet / mobile overrides:

- templates: tablet none; mobile none; hide-only (display:none) - of mobile overrides
- hub.test: tablet none; mobile none; hide-only (display:none) - of mobile overrides
- frappe.io: tablet none; mobile `minHeight` 11% (`84px` 100%), `height` 5.6% (`40px` 100%), `width` 5.6% (`100%` 100%); hide-only (display:none) 0 of mobile overrides

Set keys with no dedicated control, so only in More Styles (all sources pooled, 92% of blocks have one): `outline` 69%, `transition` 46%, `appearance` 36%, `font` 36%, `overflow` 23%, `resize` 18%, `borderBottomStyle` 5.1%, `borderBottomColor` 5.1%

Non-style fields set (all sources pooled): `attr:placeholder` 79%, `blockName` 74%, `attr:name` 62%, `attr:type` 59%, `classes` 38%, `customAttributes` 28%, `attr:value` 26%, `attr:autocomplete` 21%

### video

Ranked by **frappe.io**.

Top desktop properties (share of 188 blocks):

| property | frappe.io desktop | tablet | mobile | top value | templates | builder.test | hub.test |
|---|---|---|---|---|---|---|---|
| `border` | 100% | 0 | 0 | `1px solid light-dark(oklch(0` (73%) | 0 | - | - |
| `borderRadius` | 100% | 0 | 0 | `10px` (99%) | 0 | - | - |
| `display` | 100% | 0 | 0 | `block` (100%) | 0 | - | - |
| `height` | 100% | 0 | 0 | `auto` (100%) | 0 | - | - |
| `width` | 100% | 0 | 0 | `100%` (100%) | 100% | - | - |
| `boxSizing` | 69% | 0 | 0 | `border-box` (100%) | 0 | - | - |
| `backgroundColor` | 26% | 0 | 0 | `light-dark(#fff, #171717)` (100%) | 0 | - | - |
| `marginTop` | 3.2% | 0 | 0 | `24px` (100%) | 0 | - | - |

Panel controls shown by default: share of blocks showing the control that set it (desktop):

| panel control | shown on | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|---|
| Border color | 100% | 0 | - | - | 100% |
| Height | 100% | 0 | - | - | 100% |
| Radius | 100% | 0 | - | - | 100% |
| Width | 100% | 100% | - | - | 100% |
| Background | 100% | 0 | - | - | 26% |
| Margin | 100% | 0 | - | - | 3.2% |
| Cursor **<2%** | 100% | 0 | - | - | 0 |
| Max height **<2%** | 100% | 0 | - | - | 0 |
| Max width **<2%** | 100% | 0 | - | - | 0 |
| Min height **<2%** | 100% | 0 | - | - | 0 |
| Min width **<2%** | 100% | 0 | - | - | 0 |
| Opacity **<2%** | 100% | 0 | - | - | 0 |
| Overflow X **<2%** | 100% | 0 | - | - | 0 |
| Overflow Y **<2%** | 100% | 0 | - | - | 0 |
| Padding **<2%** | 100% | 0 | - | - | 0 |
| Position **<2%** | 100% | 0 | - | - | 0 |
| Rotation **<2%** | 100% | 0 | - | - | 0 |
| Shadow **<2%** | 100% | 0 | - | - | 0 |
| Text color **<2%** | 100% | 0 | - | - | 0 |
| Transition speed **<2%** | 100% | 0 | - | - | 0 |
| Z-index **<2%** | 100% | 0 | - | - | 0 |

Most common tablet / mobile overrides:

- templates: tablet none; mobile none; hide-only (display:none) - of mobile overrides
- frappe.io: tablet none; mobile none; hide-only (display:none) - of mobile overrides

Set keys with no dedicated control, so only in More Styles (frappe.io, 69% of blocks have one): `boxSizing` 69%

Non-style fields set (frappe.io): `attr:src` 100%, `attr:preload` 100%, `attr:poster` 100%, `attr:height` 99%, `classes` 99%, `attr:width` 99%, `blockName` 86%, `attr:aria-label` 84%

### html

Ranked by **frappe.io**.

Top desktop properties (share of 304 blocks):

| property | frappe.io desktop | tablet | mobile | top value | templates | builder.test | hub.test |
|---|---|---|---|---|---|---|---|
| `display` | 87% | 0 | 48% | `flex` (74%) | 0 | - | 0 |
| `width` | 73% | 0 | 0.7% | `0px` (66%) | 100% | - | 100% |
| `height` | 63% | 0 | 0 | `0px` (77%) | 100% | - | 100% |
| `alignItems` | 59% | 0 | 0 | `center` (100%) | 0 | - | 0 |
| `justifyContent` | 53% | 0 | 0 | `center` (99%) | 0 | - | 0 |
| `borderRadius` | 12% | 0 | 0 | `999px` (54%) | 0 | - | 0 |
| `flexShrink` | 7.6% | 0 | 0 | `0` (91%) | 0 | - | 0 |
| `color` | 6.9% | 0 | 0 | `var(--e98cc4b6-4c8e-48a8-955` (57%) | 0 | - | 100% |
| `fontSize` | 6.9% | 0 | 1.0% | `14px` (57%) | 0 | - | 100% |
| `backgroundColor` | 6.2% | 0 | 0 | `light-dark(#f3f3f3, #262626)` (63%) | 0 | - | 100% |
| `overflow` | 6.2% | 0 | 0 | `hidden` (100%) | 0 | - | 0 |
| `position` | 5.3% | 0 | 0 | `absolute` (75%) | 0 | - | 100% |
| `left` | 4.6% | 0 | 0 | `-64px` (86%) | 0 | - | 33% |
| `top` | 4.6% | 0 | 0 | `24px` (64%) | 0 | - | 67% |
| `zIndex` | 3.9% | 0 | 0 | `1` (100%) | 0 | - | 100% |
| `flexDirection` | 3.6% | 0 | 0 | `column` (100%) | 0 | - | 0 |
| `lineHeight` | 3.0% | 0 | 0 | `20px` (33%) | 0 | - | 100% |
| `padding` | 2.3% | 0 | 0 | `2px 8px` (43%) | 0 | - | 100% |
| `gap` | 2.3% | 0 | 0 | `6px` (57%) | 0 | - | 0 |
| `fontFamily` | 2.3% | 0 | 0 | `Inter` (57%) | 0 | - | 100% |

Panel controls shown by default: share of blocks showing the control that set it (desktop):

| panel control | shown on | templates | builder.test | hub.test | frappe.io |
|---|---|---|---|---|---|
| Width | 100% | 100% | - | 100% | 73% |
| Height | 100% | 100% | - | 100% | 63% |
| Radius | 100% | 0 | - | 0 | 12% |
| Text color | 100% | 0 | - | 100% | 6.9% |
| Background | 100% | 0 | - | 100% | 6.6% |
| Position | 100% | 0 | - | 100% | 5.3% |
| Z-index | 99% | 0 | - | 100% | 4.0% |
| Margin | 100% | 0 | - | 0 | 3.0% |
| Padding | 100% | 0 | - | 100% | 2.6% |
| Font family | 99% | 0 | - | 100% | 2.3% |
| Cursor **<2%** | 100% | 0 | - | 0 | 1.6% |
| Max width **<2%** | 100% | 0 | - | 0 | 1.6% |
| Border color **<2%** | 100% | 0 | - | 100% | 1.3% |
| Font weight **<2%** | 99% | 0 | - | 0 | 1.0% |
| Overflow X **<2%** | 100% | 0 | - | 0 | 1.0% |
| Min height **<2%** | 100% | 0 | - | 0 | 0.7% |
| Overflow Y **<2%** | 100% | 0 | - | 0 | 0.3% |
| Max height **<2%** | 100% | 0 | - | 0 | 0 |
| Min width **<2%** | 100% | 0 | - | 0 | 0 |
| Opacity **<2%** | 100% | 0 | - | 0 | 0 |
| Rotation **<2%** | 100% | 0 | - | 0 | 0 |
| Shadow **<2%** | 100% | 0 | - | 100% | 0 |
| Transition speed **<2%** | 100% | 0 | - | 0 | 0 |

Conditional controls (frappe.io): Font size (shown on 0.3%, set on 100% of those), Letter spacing (shown on 0.3%, set on 100% of those), Line height (shown on 0.3%, set on 100% of those), Text align (shown on 0.3%, set on 100% of those), Text transform (shown on 0.3%, set on 0 of those)

Most common tablet / mobile overrides:

- templates: tablet none; mobile none; hide-only (display:none) - of mobile overrides
- hub.test: tablet none; mobile `right` 67% (`12px` 100%), `top` 67% (`-12px` 100%), `fontSize` 33% (`14px` 100%), `bottom` 33% (`-12px` 100%), `left` 33% (`12px` 100%); hide-only (display:none) 0 of mobile overrides
- frappe.io: tablet none; mobile `display` 48% (`none` 100%), `fontSize` 1.0% (`32px` 67%), `width` 0.7% (`100%` 100%), `paddingTop` 0.3% (`16px` 100%), `paddingBottom` 0.3% (`16px` 100%); hide-only (display:none) 96% of mobile overrides

Set keys with no dedicated control, so only in More Styles (frappe.io, 8.2% of blocks have one): `overflow` 6.2%, `boxSizing` 1.3%, `borderTopWidth` 0.3%, `whiteSpace` 0.3%

Non-style fields set (frappe.io): `blockName` 90%, `classes` 54%, `customAttributes` 2.0%, `attr:type` 0.7%

### State overrides (all types)

| source | blocks with a state override | by state | top state keys |
|---|---|---|---|
| templates | 9 (5.1%) | `hover` 9 | `hover:background` 8, `hover:color` 1, `hover:backgroundColor` 1 |
| builder.test | 21 (3.0%) | `hover` 21 | `hover:paddingLeft` 9, `hover:color` 4, `hover:opacity` 4, `hover:background` 4 |
| hub.test | 132 (2.3%) | `hover` 132, `focus` 2, `focus-visible` 1, `active` 1 | `hover:color` 73, `hover:backgroundColor` 34, `hover:opacity` 16, `hover:paddingLeft` 9, `hover:borderColor` 8, `hover:transform` 6, `hover:borderBottomColor` 6, `hover:textDecoration` 4 |
| frappe.io | 15 (<0.1%) | `hover` 14, `focus` 3 | `hover:color` 11, `focus:borderColor` 2, `hover:borderColor` 2, `hover:textDecoration` 1, `hover:backgroundColor` 1, `focus:outline` 1 |

### Component instances (overrides only)

| source | component-derived blocks | with desktop override | tablet | mobile | top overridden keys |
|---|---|---|---|---|---|
| templates | 0 | - | - | - | none |
| builder.test | 309 | 0.3% | 0 | 0 | `gap` 0.3% |
| hub.test | 1699 | 0 | 0 | 0 | none |
| frappe.io | 11958 | 14% | 0.2% | 1.5% | `position` 6.1%, `width` 5.6%, `display` 3.6%, `height` 3.6%, `lineHeight` 3.4%, `fontSize` 2.4%, `letterSpacing` 2.2%, `fontWeight` 2.0% |

### svg / other (not detailed)

- templates: svg 11, other 9
- builder.test: svg 0, other 0
- hub.test: svg 25, other 3
- frappe.io: svg 657, other 491
