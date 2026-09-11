---
title: "Set up an AI provider"
slug: "ai-provider"
sidebar_position: 2
description: "Providers and models, API keys, the setup wizard, ChatGPT sign-in, testing a key."
---

Learn how to connect an AI provider so the **Bob AI** tab can build pages, from picking the provider to choosing the models Bob offers. Bob counts as set up once a key is stored and at least one model is enabled.

## Before you start

You need an account with one of the providers below and a login that can change site settings. The setup flow opens from two places: click **Set up AI** in the **Bob AI** tab, or click the gear icon in the toolbar and choose **AI** under Global.

![The Bob AI tab before a provider is connected](images/ai-provider-1.webp)

*Until a provider is connected the tab offers only Set up AI; the rest of the editor is unaffected.*

## 1. Pick a provider

1. Click the card of the provider you have an account with.

| Provider | Best for |
| --- | --- |
| **OpenRouter** | One key that reaches Claude, GPT, Gemini and more; switch models without a new account. |
| **Anthropic** | Claude with your own Anthropic key. |
| **OpenAI** | GPT with your own OpenAI key. |
| **ChatGPT** | OpenAI's models through a ChatGPT Plus or Pro subscription, by signing in instead of pasting a key. |
| **Google Gemini** | Gemini with a Google AI Studio key. |
| **Custom** | Any endpoint that speaks the OpenAI API, such as a gateway of your own or Ollama on your machine. |

![The provider step of the setup flow](images/ai-provider-2.webp)

*A provider you connected earlier shows a Connected badge and can be reopened to change its models.*

## 2. Connect

1. Follow the numbered steps on the screen and click **Open key page** to create a key at the provider.
2. Paste the key into **API key**.
3. Click **Test connection**. Builder makes one small call to the provider and reports the result.
4. Click **Continue** when the key is accepted.

![The Connect step for OpenRouter](images/ai-provider-3.webp)

*For Custom you also fill in a name, the endpoint's base address and one model id per line.*

A rejected key answers "That key was rejected. Check you copied all of it, and that it hasn't been revoked." Fix it and click **Test again**, or click **Continue anyway** to keep it and sort it out later. A valid key on an account without credit is reported as such and lets you continue.

:::note[Signing in with ChatGPT]
The ChatGPT provider has no key. Click **Sign in with ChatGPT**, approve in the tab that opens, and the flow reports Connected on its own. If that tab ends on a localhost address that cannot load, paste the address into the field under the button and click **Connect**.
:::

## 3. Choose models

1. Tick the models Bob should offer. Recommended ones are already ticked.
2. Click **Finish**.

![The Models step with two recommended models ticked](images/ai-provider-4.webp)

*The ticked models appear in the model picker under Bob's prompt box; the Bob AI tab refetches them when Settings closes.*

## Manage providers and models

After setup the **AI** pane lists each provider with its models. The switch beside a model enables or disables it, and the trash icon removes it. Click a provider's name to change its **API Base** or **API Key**, check the stored key with **Test**, or ask an endpoint which models it serves with **Import models**. **Add provider** reopens the setup flow; **Add model** adds one by hand.

## Choose a model when you write

The picker under the prompt box lists every enabled model. A model with the eye icon accepts images, so you can paste or drop a design for Bob to follow. If the chosen model's provider has no key, the panel says so above the prompt box.

## Frequently asked questions

**Where is the key stored?** On the provider, as a password field. Builder never shows it again; reopening a connected provider leaves the key box blank, and leaving it blank keeps the stored key.

**Can I run a local model?** Yes. Pick **Custom**, name it, set the **Base URL** to your endpoint (for example Ollama at `http://localhost:11434/v1`), list the model ids, and continue. The API key is optional when the endpoint needs none.

**The setup screen says the site is missing Builder's AI tables.** Run `bench migrate` on the site and reopen the settings. The tables are created by the migration.
