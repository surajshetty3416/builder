# Variant D: By feature

Top level is the feature area. Inside each one, the explainer comes first, then the guides, then that feature's reference. Framer's developer docs use this shape.

## Getting started
- **Introduction** (explanation, builder) [keep-url]: What Builder is, who it is for, and how these docs are laid out. Keeps the /builder/introduction URL.
- **Install and set up** (guide, admin): Frappe Cloud signup versus self-host, first login, and where Builder appears in the desk. Hosting detail stays a pointer.
- **A tour of the editor** (explanation, builder): Dashboard, canvas, toolbar, left panel tabs, properties panel, settings. One annotated screenshot per area.
- **Build your first site** (tutorial, builder): Twenty minutes from a template to a published page: edit text, swap an image, restyle a button, check mobile, publish.
- **Videos and learning resources** (guide, builder) [keep-url]: Crash course, streams, talks, the Figma plugin, community links. Existing page, re-curated.

## Pages and publishing
- **The dashboard** (guide, builder): Page list, search and sort, page cards, duplicate, move, delete, and the difference between a draft and a published page.
- **Organise pages with folders** (guide, builder): Create folders, move pages, and what a standard folder means.
- **Start from a template** (guide, builder): Browse template groups, preview, create a page from a template, and import a whole group.
- **Snapshots and version history** (guide, builder): Save a named snapshot, compare, restore, and how Bob's revert uses snapshots.
- **Preview and publish** (guide, builder): Preview in a new tab, publish, unpublish, and exactly what changes on the live site when you publish.
- **Page settings** (reference, builder): Every field on the page General tab: title, route, protected page, standard page, homepage, dynamic route syntax.
- **Meta and SEO** (guide, builder): Title, description, meta image, canonical URL, and per-page indexing. What search engines and link previews read.

## Canvas and blocks
- **Working on the canvas** (guide, builder): Select, marquee select, pan, zoom, snap guides, breakpoint switching, and the canvas dark-mode toggle.
- **Adding blocks** (guide, builder): Drag from the Blocks panel, draw with the container, text and image tools, paste, and the search-blocks shortcut.
- **Arranging and nesting blocks** (guide, builder): Drag to reorder, drop into a container, wrap in a container, and how flex versus grid parents change the drop rules.
- **Block templates** (guide, builder): The shipped templates (hero, navbar, footer, forms, testimonial, grids) and saving your own selection as a template.
- **Block types** (reference, builder): Container, Text, Image, Video, Button, Link, HTML, Input and Form, Repeater, and what each one's options section adds.
- **The Layers panel** (reference, builder): Tree view, expand and collapse all, rename, hide, lock, and selecting containers you cannot click on the canvas.
- **Keyboard shortcuts** (reference, builder) [generated]: The full shortcut table, generated from the command registry, matching the in-app shortcuts modal.
- **Command palette** (reference, builder) [generated]: Every command with its description, generated from the command registry.

## Styling
- **How the properties panel works** (explanation, builder): Sections, the property search, breakpoint overrides, state overrides, inherited values, and what a reset does.
- **Layout and spacing** (guide, builder): Flex and grid, direction, wrap, alignment, gap, padding and margin, with the spacing handles on the canvas.
- **Typography** (guide, builder): Font family, uploaded fonts, size, weight, line height, letter spacing, alignment, and text as a design token.
- **Backgrounds, borders and shadows** (guide, builder): Fills, gradients, images as backgrounds, border, radius, shadow, opacity, overflow.
- **Size and position** (guide, builder): Width and height, min and max, aspect ratio, position modes, offsets, z-index, sticky headers.
- **Hover, focus and transitions** (guide, builder): Style a block per interaction state without CSS, and animate the change with the Transition section.
- **Responsive design** (guide, builder): Desktop, tablet and mobile breakpoints, per-breakpoint overrides, hiding blocks per device, testing each view.
- **Light and dark mode** (guide, builder): Automatic system detection, the manual switch, per-token dark values, and the theme switcher block template.
- **Design tokens** (guide, builder): Colour, font and dimension tokens with light and dark values, the token manager, and retheming a site by editing tokens.
- **Images, video and assets** (guide, builder): The Assets panel, uploads, remote import, automatic WebP, image and video options, lazy loading.
- **Custom CSS and attributes** (guide, developer): More styles, raw CSS properties, class names, custom attributes, accessibility attributes.
- **Property reference** (reference, builder) [generated]: Every properties-panel section and control, generated from the section definitions in code.

## Dynamic content
- **Dynamic content, explained** (explanation, developer): How data scripts, data keys, repeaters and dynamic routes fit together to make a page render from your database.
- **Data script** (guide, developer) [keep-url]: Fetch from doctypes, dynamic routes, other sites and external APIs, process, redirect, and pass data to the browser. Keeps the /builder/data-script URL.
- **Binding blocks to data** (guide, developer): The Data key section, binding text, attributes and styles to page data or query parameters, visibility conditions.
- **Repeating content** (guide, developer): The Repeater block and Collection options: render a list from data, style the item once.
- **Dynamic routes** (guide, developer): Routes like /blog/:slug, reading the parameter in a data script, and building a list page plus a detail page.
- **Forms and inputs** (guide, developer) [verify]: Form and input blocks, submitting to a doctype, validation and success states. Verify against the form-support branch before writing.
- **Protected pages and login** (guide, developer): Require login, redirect guests from a data script, and show different content per role.
- **Data script API** (reference, developer) [generated]: The allowed modules, helpers and variables inside a data script, generated from the sandbox whitelist.

## Components
- **Components, explained** (explanation, builder): What a component is, instances versus the source, versions, and when to use one instead of a block template.
- **Create and reuse a component** (guide, builder): Convert a selection, edit the source, sync instances, detach, and version history.
- **Component props** (guide, developer): Typed props (text, number, boolean, colour, image, select, object, list), per-instance values, binding a prop to a block.
- **Component scripts and scoped CSS** (guide, developer): A client script that runs per instance, reading props, and CSS scoped to the component.
- **Components with their own data** (guide, developer): A data script on a component, repeaters inside it, and headless embedding in a page.

## Code
- **Scripting, explained** (explanation, developer): Global code, page code, block client scripts and data scripts: where each runs, in what order, and what it can reach.
- **Page scripts and styles** (guide, developer): The Code panel, page-level JavaScript and CSS, ordering, and the public URLs they publish to.
- **Global scripts and styles** (guide, developer): Site-wide JavaScript and CSS from Settings, and when to prefer a token or a component instead.
- **HTML blocks and embeds** (guide, developer): Raw HTML, third-party embeds, YouTube and video templates, sanitising rules, inline styles that must use var().
- **External editor** (guide, developer) [keep-url]: Edit scripts in VS Code or a fork through the Frappe Script Editor extension. Existing page, folded in.
- **Standard pages in your app** (guide, developer): Mark a page standard, export it into an app, keep it in sync, and ship pages with an app install.
- **Client script API** (reference, developer) [generated]: window.page_data, element and props access, helpers available to page and component scripts.
- **Developer settings** (reference, developer): External editor access, click emulation, and other switches on the Developer tab.

## Site
- **Site settings** (reference, admin): General: favicon, homepage, language, auto WebP, auto dark mode, view tracking, landing page.
- **Custom domains** (guide, admin): Add a domain on Frappe Cloud, DNS records, verification status, and primary domain.
- **Redirects** (guide, admin): Source and target, status codes, forwarding query parameters, and migrating old URLs.
- **Robots and indexing** (guide, admin): robots.txt, disable indexing per site or page, and what a protected page tells crawlers.
- **Users and invitations** (guide, admin): Invite a collaborator, roles Builder needs, pending invitations, and read-only sites.
- **Analytics** (guide, builder): Enable view tracking, page views, unique visitors, top referrers, top clicks and click-through rate, per page and overall.
- **Working with others** (guide, builder) [verify]: Who else is on the page, following a build, and the read-only notice. Verify the collaboration surface is stable before writing.

## Bob
- **Meet Bob** (explanation, builder) [verify]: What Bob can build and edit, how it grounds itself in your site, what it reads with your permissions, and what it asks before doing. Verify against convergence.
- **Set up an AI provider** (guide, admin): Providers and models, API keys, the setup wizard, ChatGPT sign-in, testing a key.
- **Build a page with Bob** (tutorial, builder) [verify]: Write a prompt, improve it, watch the build, keep a partial result, cancel, and review the result on the canvas.
- **Edit and extend with Bob** (guide, builder) [verify]: Change an existing page, match the site's style, reuse components and tokens, add related pages and dynamic routes, wire forms and data.
- **Approvals, sessions and revert** (guide, builder) [verify]: Confirm sensitive changes, switch and delete sessions, revert to any message, and what Bob remembers.
- **What Bob will not do** (explanation, builder) [verify]: Boundaries, known limits, and how to phrase requests it handles well.

## Help
- **Troubleshooting** (guide, developer): Data script attribute errors, build failures on install, the missing Request Access button, pages that will not publish.
- **Glossary** (reference, builder): Every term used in these docs, one line each, cross-linked.
