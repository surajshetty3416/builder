# Reference panels: how Figma, Framer and Webflow keep property panels compact

Ticket: `.scratch/properties-panel/tickets/01-reference-panels.md` (map: compact properties panel).
Researched 2026-11-21 from each tool's own help centre, academy, changelog or blog. Every claim is tagged with a source id; the list is at the bottom.

**Question.** For a selected element, how does each tool decide which properties to show, how does it add a property that isn't set, how dense are its rows (paired inputs, icon labels, row height, section headers), and how does it show breakpoint and state overrides?

**What the docs do not cover.** None of the three publish row heights, panel widths or spacing in pixels. Density below is described from what the docs say about labels, pairing and disclosure. Measuring pixels would need screenshots, which is out of scope here.

## At a glance

| | Figma (Design + Sites) | Framer | Webflow |
|---|---|---|---|
| What shows | Sections depend on layer type and context, e.g. auto layout controls only on auto layout frames and their children [F4] | Core sections always there; optional styles appear only once added [R1] | The same 9 style sections for every element; a few controls are disabled when they don't apply [W1] |
| Adding an unset property | A "+" on list sections (Effects, Interactions) [F5][F9]; secondary fields sit in the main field's dropdown (Add min/max width) [F4] | A "+" under Styles opens a search for the property [R1] | Custom properties > Add, with autocomplete [W6]; a "+" on Effects lists (transforms, transitions, filters) [W7] |
| Labels | Unlabelled by default; a "Property labels" view option turns text labels on [F2][F3] | Split inputs carry their labels *below* the fields, and you can scrub them [R4] | Text labels whose colour shows where the value comes from [W1][W2] |
| Section headers | Grouped so related controls sit together [F3] | (not documented) | Collapsible; a coloured dot in a collapsed header means something inside is set; Focus mode keeps one section open [W1] |
| Breakpoint overrides | Breakpoints are side-by-side frames; overrides are tracked per property; reset is per object (right-click > Reset all changes) [F7] | Overridden properties are highlighted (purple); click the label > Reset Override [R5][R6] | Label colour: blue = set here, orange = inherited (e.g. from a larger breakpoint); click for the source or Reset [W1][W3] |
| State overrides | Hover/press are *interactions* added via "+", not a style mode [F8] | Hover/press are variants; overrides use the same purple highlight [R6] | A panel-wide state mode picked in the selector; a green state chip shows it; states that hold styles are marked blue [W4] |

## Figma

**Which properties show.**
- With nothing selected, the Design tab shows canvas-level controls: local styles and variables, canvas background, export page. With a layer selected it shows layer controls: alignment/rotation/position, frame size, corner radius, constraints, layout guides, component properties, instance, auto layout, text, fill, stroke, effects, export [F1].
- Which controls appear depends on the layer. Hug contents applies only to auto layout frames. Fill container applies only to children of auto layout frames. A layer set to "Ignore auto layout" loses the resizing and layout options [F4]. Text-only properties live in a Typography section [F6].
- UI3 reorganised the panel so related controls sit together, "reducing the need to jump between different sections". For auto layout, width and height sit with resizing, direction, alignment and spacing: "Everything for managing an auto layout frame lives together." Component details sit at the top of the panel [F3].

**How an unset property is added.**
- List-type properties start empty and are added with a plus: "Click the plus in the Effects section to add a new effect", then pick the type from a dropdown. Each effect's details open from an "Effect settings" icon, not inline [F5]. Figma Sites interactions work the same way: "Click the plus icon in the Interactions section and select an interaction from the dropdown menu" [F9].
- Min/max size lives in the main field's dropdown: "Open the Width dropdown to find Add min width and Add max width"; a new field appears. Once set, "its respective width or height icon will gain two lines". When you deselect and reselect the layer, "its min and max dimension fields will be hidden"; clicking the W/H icon shows them again. You remove them with "Remove min and max" in the same dropdown [F4].
- Typography splits common from rare. The section holds font, weight, size, line height, letter spacing and horizontal/vertical alignment. Everything else is in a "Type settings" panel opened from an icon, with Basics / Details (/ Variable) tabs and a hover preview [F6].

**Density.**
- Property labels are a view option: "You can enable Property labels to add additional context to settings in the right sidebar. If you're new to Figma, this can help" [F2]. The UI3 guide calls them useful while learning, and they can be turned off later [F3]. So the default is unlabelled, icon-marked inputs, with labels as an opt-in for learners.
- Paired inputs: width and height each have their own resizing dropdown on the X and Y axes ("the width and height dropdown menus in the right panel"). Hovering a resizing option previews the resize on the canvas [F4].

**Breakpoint overrides (Figma Sites, open beta).**
- Breakpoints are frames laid side by side on the canvas. Edits on the primary breakpoint cascade; edits on a secondary breakpoint apply only there. You can make any breakpoint primary, for mobile-first work [F7].
- Overrides are tracked per property: "If a specific property has been modified in a secondary breakpoint, an edit in the primary breakpoint will only apply in breakpoints where that property hasn't been modified" [F7].
- The help docs mention no per-property marker in the panel. Reset works per object: right-click > "Reset all changes". An "Always select matching layers" toggle at the top of the right sidebar controls whether selecting on the primary breakpoint also selects the matching layers elsewhere [F7].

**State overrides.**
- Figma Sites has no hover style mode. Hover effect ("Transform an object when a mouse or pointer hovers over it") and Press effect are interactions added from the Interaction tab. The docs suggest swapping hover for press on mobile breakpoints [F8].

## Framer

**Which properties show.**
- Optional styles are not listed until you add them. To add Pointer Events: "Click the **+** icon under **Styles** to add a new property. Search for and enable **Pointer Events**" [R1]. The styles Framer names are Blur, Filters, Blending, Z Index, Cursor, Pointer Events, User Select, Overscroll and Mask [R2].
- Some options depend on context. Width and height each take a sizing mode (Fixed, Relative, Fill, Fit Content, Viewport), and Fill "requires a Stack or grid" parent [R3]. Text layers get font, weight, size, line height, letter spacing, alignment and wrapping [R7].
- Effects are named slots in an Effects section: "click Effect next to Appear in the Effects section of the Properties panel" [R8].

**How an unset property is added.**
- Through "+ under Styles" with search [R1]. The June 2025 update added a "refreshed Linking UI with optional properties" [R9]. That changelog doesn't say how optional link properties are revealed.

**Density.**
- Split inputs (multi-value fields) have their labels underneath, and the labels scrub: "Added ability to scrub split inputs via the label below". The same update added a way to "zero-out" values in the property panel [R4].
- Row heights and section-header behaviour are not documented.

**Breakpoint overrides.**
- A new breakpoint is "another layout that inherits from the primary breakpoint". Each breakpoint "can override the properties it needs" [R10].
- "When selecting a Layer in a Breakpoint or Variant, you will notice a few properties get highlighted." These are values that differ from the primary and so no longer inherit. "You can reset the override by clicking on the label and hitting 'Reset Override'" [R5]. The highlight is purple [R6].

**State overrides.**
- "Hover and press states branch from a specific Variant and include their interaction automatically". Variant overrides use the same purple highlight and the same label-click reset [R6]. Breakpoints and states therefore share one marker and one reset gesture.
- For a single layer, hover/press are Effects that change "a small set of properties such as fill, scale, opacity, or shadow" [R11].

## Webflow

**Which properties show.**
- Every element gets the same Style panel sections: Layout, Spacing, Size, Position, Typography, Backgrounds, Borders, Effects, Custom properties [W1]. Non-style settings live in a separate Element settings panel, and those apply to every breakpoint [W3]. Some controls are disabled rather than hidden: "Some size settings may be disabled for container elements" [W1].
- Some sections hide their rarer options. Layout shows block / flex / grid / none and keeps the inline-* display values behind an arrow dropdown [W1]. Typography has a "More type options" sub-area (text stroke, text shadows, …) [W8].

**How an unset property is added.**
- For CSS with no native control: Custom properties > Add, type a property name with autocomplete (Cmd/Ctrl+number picks an item), press Tab after a value to start the next property, or paste several lines of CSS at once. Hover a row to delete it with the trash icon. Custom properties also take per-breakpoint values [W6].
- For stackable effects: "click the 'plus' icon" on Transitions, Filters, and 2D & 3D transforms; each layer can be hidden with an eye icon or deleted with a trash icon [W7].
- Font, size and colour inputs have a purple dot that binds a custom value or variable [W6].

**Density.**
- Spacing is a single box-model control for margin and padding. You drag a side or click it to type or pick a preset. Hold Alt to set opposite sides and Shift to set all sides. Each input has a unit menu. Alt-click the blue value to clear it [W5].
- Sections can be collapsed one at a time or all at once (Alt+S), and Focus mode keeps only one section open (Alt+Shift+S). The Focus-mode choice persists per site [W1].
- **Collapsed headers still show what's set:** "When you collapse a section in the Style panel, colored dots appear next to the section name if there are any local or inherited styles applied to any property within that section. When you expand a section … colored labels appear on any property names" [W1].

**Breakpoint overrides.**
- Styles cascade from the desktop base, down to tablet and mobile and up to 1280/1440/1920. Once you override a style, it stops inheriting [W3].
- The label colour shows where each value comes from [W1][W2]:
  - plain: not set;
  - orange (amber): inherited from a tag, a base class, a higher breakpoint or a parent's text style; clicking it shows the source;
  - blue: set on the current class, tag or breakpoint; click it and choose Reset;
  - pink: set only on the selected element at this breakpoint (e.g. grid-child settings), or an override of an inherited style on a smaller breakpoint.
  - The Style labels page [W2] gives a narrower meaning for pink (grid-child only) than the overview [W1].
- To find a value's origin, "click the blue or orange labels and icons next to any style property". Clearing a style that cascades clears it on every breakpoint it reaches [W3].

**State overrides.**
- A state is a mode for the whole panel. Pick it from Selector field > States dropdown. "A green state class (also called a pseudo-class) appears at the end of the Selector field", and every edit then targets that state. Esc returns to None [W4].
- All states inherit from None, and Pressed also inherits from Hover. "Once you've added styles to a state, the 'dropdown arrow' icon for the States dropdown menu turns blue. When you open the States dropdown menu, blue circles indicate local styles that were set on that state" [W4]. Resetting a value in a state uses the same blue-label Reset [W4].

## Builder today, for contrast

- States are per property, not per panel. A property label can carry a plus-circle dropdown that adds state variants not yet set, and `StylePropertyControl` enables `hover`, `active` and `focus` variants for each style property, each shown as its own row (`frontend/src/components/Controls/PropertyLabel.vue`, `BasePropertyControl.vue` `dropdownOptions`, `StylePropertyControl.vue`). Labels already drag-scrub (`enableSlider`, `cursor-ns-resize` in `PropertyLabel.vue`).
- The panel already has property search (`BlockProperties.vue`). Today search filters every property; it does not add one.

## Patterns worth trying in Builder

1. **Dot on a collapsed section header when anything inside is set** (Webflow [W1]). Sections can then default to collapsed without hiding what's set. Colour the dot by source: set here vs inherited.
2. **The label is the override marker, and clicking it gives "where from" plus Reset** (Webflow [W1][W3], Framer [R5]). One colour for "set at this breakpoint", another for "inherited from a larger breakpoint", plain for unset. Alt-click resets (Webflow [W3][W5]).
3. **One marker for breakpoint and state overrides** (Framer [R5][R6]). The same highlight and the same "Reset Override" on the label, whether the value differs at mobile or on hover.
4. **"+" next to a section opens a property search limited to unset properties** (Framer [R1]). Rare CSS (pointer-events, z-index, cursor, blend, filters) takes no rows until added. This reuses Builder's existing search instead of adding a second way to find things.
5. **Secondary fields live in the main field's dropdown and hide again once set** (Figma [F4]). For example, "Add min/max width" from the W dropdown, with a mark on the W/H icon when a limit is set. Builder could use this for min/max in the Dimension section and other rarely set pairs.
6. **Common row plus an "advanced" popover inside a section** (Figma Type settings [F6]; Webflow More type options [W8]). Typography keeps font, size, weight, line height, letter spacing and align visible; decoration, transform and the rest open in a popover.
7. **Icon-first rows with a "show labels" toggle** (Figma Property labels [F2][F3]). Dense rows for fast users, readable labels for new ones, with no second layout to maintain.
8. **Labels below paired inputs, and you can scrub them** (Framer [R4]). The label column goes away and two values share one row (W/H, X/Y, gap). Builder's scrub-on-label already exists to build on.
9. **A box-model spacing control with modifier keys** (Webflow [W5]). One widget for margin and padding: Alt sets opposite sides, Shift sets all sides, Alt-click clears.
10. **A panel-wide state mode to prototype against today's per-property state rows** (Webflow [W4]). A visible state chip at the top of the panel, with states that hold styles marked in the state menu. This puts the state off the rows, so rows don't multiply on hover, active and focus. It is a candidate for prototype A/B against current behaviour.
11. **Focus mode, one section open at a time, plus a collapse-all shortcut** (Webflow [W1]). A cheap way to stay dense that users opt into.
12. **Add rare properties from the keyboard: autocomplete, Tab to the next property, paste CSS** (Webflow Custom properties [W6]). This is the keyboard flow behind pattern 4.

## Sources

Figma
- [F1] Figma Help, "Design, prototype, and explore layer properties in the right sidebar": https://help.figma.com/hc/en-us/articles/360039832014
- [F2] Figma Help, "Adjust your zoom and view options" (Property labels): https://help.figma.com/hc/en-us/articles/360041065034
- [F3] Figma Blog, "Making the Move to UI3: A Guide to Figma's Next Chapter": https://www.figma.com/blog/making-the-move-to-ui3-a-guide-to-figmas-next-chapter/
- [F4] Figma Help, "Guide to auto layout in Figma" (resizing, min/max): https://help.figma.com/hc/en-us/articles/360040451373
- [F5] Figma Help, "Apply effects to layers": https://help.figma.com/hc/en-us/articles/360041488473
- [F6] Figma Help, "Explore text properties": https://help.figma.com/hc/en-us/articles/360039956634
- [F7] Figma Help, "Add, select, and edit objects across multiple breakpoints" (Figma Sites): https://help.figma.com/hc/en-us/articles/31242788601879 ; see also "Add or delete breakpoints in a webpage": https://help.figma.com/hc/en-us/articles/31242797809815
- [F8] Figma Help, "Add interactions to an element" (Figma Sites; hover/press effects): https://help.figma.com/hc/en-us/articles/31242843431575
- [F9] Figma Help, "Figma Sites collection: Add interactions to a website": https://help.figma.com/hc/en-us/articles/35895820755095

Framer
- [R1] Framer Help, "Disabling pointer events" ("+ under Styles", search): https://www.framer.com/help/articles/disable-pointer-events/
- [R2] Framer Help, "CSS styles support": https://www.framer.com/help/articles/css-styles-support/
- [R3] Framer Academy, "Build layouts that resize correctly in Framer" (sizing modes): https://www.framer.com/academy/lessons/sizing-modes
- [R4] Framer Updates, September 2024 (split-input labels below, scrub, zero-out): https://www.framer.com/updates/september-update-2024
- [R5] Framer Updates, February 2024 (highlighted overrides, Reset Override): https://www.framer.com/updates/february-update-2024
- [R6] Framer Academy, "How to use Component Variants in Framer" (purple highlight, hover/press states): https://www.framer.com/academy/lessons/component-variants-in-framer
- [R7] Framer Academy, "Configure text properties in Framer": https://www.framer.com/academy/lessons/framer-fundamentals-text-properties
- [R8] Framer Academy, "Animate layers into view with the Appear Effect": https://www.framer.com/academy/lessons/framer-animations-appear-effect
- [R9] Framer Updates, June 2025 (Linking UI with optional properties): https://www.framer.com/updates/june-update-2025
- [R10] Framer Academy, "Create responsive breakpoints in Framer": https://www.framer.com/academy/lessons/framer-fundamentals-breakpoints
- [R11] Framer Academy, "Use Hover and Press Effects in Framer": https://www.framer.com/academy/lessons/framer-animations-hover-and-press-effects

Webflow (Help Center, articles last updated Sep–Nov 2026)
- [W1] "Style panel overview": https://help.webflow.com/hc/en-us/articles/33961362040723
- [W2] "Style labels": https://help.webflow.com/hc/en-us/articles/33961332425875
- [W3] "Breakpoints overview": https://help.webflow.com/hc/en-us/articles/33961300305811
- [W4] "States": https://help.webflow.com/hc/en-us/articles/33961301727251
- [W5] "Spacing (margin and padding)": https://help.webflow.com/hc/en-us/articles/33961243177875
- [W6] "Custom CSS properties and values": https://help.webflow.com/hc/en-us/articles/33961265610259
- [W7] "Effects": https://help.webflow.com/hc/en-us/articles/33961245810451
- [W8] "Typography" (More type options): https://help.webflow.com/hc/en-us/articles/33961334261779

Caveats: the Framer Academy lessons note they predate Framer's June 2026 UI update ("Some UI may differ"). Figma Sites is in open beta. The two Webflow pages differ on what pink means.
