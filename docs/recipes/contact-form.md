---
title: "Add a contact form"
slug: "contact-form"
sidebar_position: 8
description: "A form block whose inputs post to a whitelisted method or a Web Form, success and error states with a client script, spam protection notes."
---

Learn how to put an enquiry form on a page, post what the visitor types with a page script, and show a success or an error message. The example posts to the framework's own contact endpoint, which needs no code on the server; two other targets are covered below.

## Add the form

Form 1, described in [Forms and inputs](../dynamic-content/forms.md), already gives its inputs the `name` attributes the script reads, `full_name`, `email_id` and `message`, and marks them `required`.

1. Open **Insert** (Ctrl+Shift+I) and drag **Form 1** from **Basic Forms** onto the canvas.
2. Select the email input and change its **Placeholder** under **Input Options**, where **Type** is already `email`.
3. Add a text block below the form for the status message and give it two [HTML attributes](../styling/custom-css.md): `data-role` with the value `message`, and `hidden` with an empty value.

![The form on the canvas with the email input selected](images/contact-form-1.webp)

*Inputs are read only on the canvas, so type into them on the preview screen or the live page.*

![The Input Options section for the email input](images/contact-form-2.webp)

*The browser validates an email input before the submit event fires, so the script never sees an empty or malformed address.*

## Write the page script

1. Open **Code** (Ctrl+Shift+K), click **Client Script**, then **New Script** and **JavaScript** to add a [page script](../code/page-scripts.md).
2. Paste the script and click **Save**.

```javascript
const form = document.querySelector("form");
const message = document.querySelector("[data-role='message']");
const button = form.querySelector("button");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const fields = Object.fromEntries(new FormData(form));
  button.disabled = true;
  try {
    const response = await fetch("/api/method/frappe.www.contact.send_message", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "X-Frappe-CSRF-Token": window.frappe?.csrf_token || "",
      },
      body: JSON.stringify({
        sender: fields.email_id,
        subject: "Website enquiry from " + fields.full_name,
        message: fields.message,
      }),
    });
    if (!response.ok) throw new Error(response.statusText);
    form.reset();
    message.textContent = "Thanks, your message is on its way.";
  } catch (error) {
    message.textContent = "Something went wrong. Please try again.";
  }
  message.hidden = false;
  button.disabled = false;
});
```

3. Click **Publish**, open the live page, and send a message. The form clears and the success line appears.

`frappe.www.contact.send_message` accepts guests, allows 100 submissions an hour per visitor, and stores each one as a Communication you can read in the desk. It only answers while Contact Us Settings in the desk has its disabled flag off; the same record holds an address to forward messages to. The CSRF token is ignored for a guest and required for a logged-in visitor; every page that Builder serves to a session defines `frappe.csrf_token`.

## Other targets

- A whitelisted method in your own app, marked `allow_guest=True`, when you want your own doctype and validation. Replace the address and the JSON; the rest of the script stays.
- A published Frappe `Web Form`: post to `/api/method/frappe.website.doctype.web_form.web_form.accept` with `web_form` set to the form's name and `data` set to an object of its field values. Guests are allowed when the form does not require login.
- `frappe.client.insert` is not a target: it refuses guests, so it only suits a form on a [protected page](../dynamic-content/protected-pages.md).

:::tip[Spam]
The framework endpoints are rate limited. For more, add an extra text input hidden with CSS, and have the script drop the submission when that input has a value; visitors never fill it, bots usually do.
:::

## Frequently asked questions

**Why does nothing happen on the canvas?** Page scripts run on the preview screen and on the live page only. Click the play icon in the toolbar.

**How do I send the visitor to a thank-you page?** Replace the success line with `window.location.href = "/thanks"`.

**Can the form live in a component?** Yes. Wrap the form and its message in a container, save it as a component, and move the script into its block client script with `this.querySelector` in place of `document.querySelector`, so every instance handles its own form. See [Component scripts and scoped CSS](../components/scripts-and-css.md).

**The message block is invisible on the canvas. Is that right?** Yes. The `hidden` attribute applies there too; select it from the **Layers** tab when you need to edit it.
