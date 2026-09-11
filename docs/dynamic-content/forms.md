---
title: "Forms and inputs"
slug: "forms"
sidebar_position: 6
description: "Form and input blocks, submitting to a doctype, validation and success states."
---

Learn how to put a form on a page with form and input blocks, and how to send what a visitor types to your site. Builder renders the form; what happens on submit is a client script you write, so the second half of this page is JavaScript.

## Add a form

1. Open the **Insert** tab (Ctrl+Shift+I) and scroll to **Basic Forms**.
2. Drag **Form 1** onto the canvas. It is a form block holding a name input, an email input, a message area and a submit button.
3. Select an input and open **Input Options** to set its **Type** and **Placeholder**.
4. Open [**HTML Attributes**](../styling/custom-css.md) on an input to check its `name`, which Form 1 already sets along with `required`.
5. For a plain browser submit, select the form block from the **Layers** tab and add `action` and `method` under **HTML Attributes**.

Any container becomes a form block by setting **Tag** to `form` under **Accessibility**, and a container becomes an input by setting **Tag** to `input` or `textarea`. **Form parts** in the Insert tab adds a **Label**. On the canvas inputs are read only; type into them in the preview.

## Input types

**Type** offers text, number, email, password, date, time, search, tel, url, color and radio. A radio input adds **Name**, the group that makes radios exclusive, **Value**, what the group submits when this one is picked, and **Checked** for the default. The browser validates `email`, `url` and `number` before submit, and a `required` attribute under **HTML Attributes** stops an empty submit.

## Handle the submit

Builder does not process a submission itself. Add a [page script](../code/page-scripts.md) that reads the fields and calls a whitelisted method of your app:

```javascript
const form = document.querySelector("form");
const message = form.querySelector("[data-role='message']");

form.addEventListener("submit", async (event) => {
	event.preventDefault();
	const body = Object.fromEntries(new FormData(form));
	const response = await fetch("/api/method/my_app.api.save_enquiry", {
		method: "POST",
		headers: { "Content-Type": "application/json" },
		body: JSON.stringify(body),
	});
	message.textContent = response.ok ? "Thanks, we will reply soon." : "Something went wrong.";
	if (response.ok) form.reset();
});
```

The server side is a whitelisted function in your app that creates the record, marked `allow_guest=True` so visitors who are not logged in can call it. Frappe requires the CSRF token on a POST from a logged-in session; a guest submit needs none. See [Whitelisted methods](https://docs.frappe.io/framework/user/en/api/rest) in the framework documentation.

Give the message block a `data-role` attribute under **HTML Attributes** so the script can find it, and hide it until there is something to say. Keep a submit disabled state simple: set `form.querySelector("button").disabled = true` before the fetch and false after.

## Frequently asked questions

**Can a form create a record without any code?** Not in Builder. A plain `action` and `method` on the form posts to whatever address you name. For an enquiry form, Frappe's own contact endpoint stores each message with no server code; [Add a contact form](../recipes/contact-form.md) has the script.

**Where do I put the script, the page or the block?** Either. A page script runs once per page load and can find the form with a selector. A [block client script](../components/scripts-and-css.md) on the form block receives the element as `this`, which is handier when the form is a [component](../components/overview.md) placed on many pages.

**How do I prefill an input from page data?** Bind its `value` attribute: open **Data Key**, set **Type** to `attribute`, **Property** to `value` and **Key** to the field, or use **Set Dynamic Value** on the attribute row. See [Binding blocks to data](binding-data.md).

**Can I show a different form to logged-in visitors?** Put `data.is_guest = frappe.session.user == "Guest"` in the data script and use it as the **Condition** on the blocks that should differ. See [Protected pages and login](protected-pages.md).
