---
name: fablo-static-ads
description: "Make a set of static image ads (feed and story sizes) for Facebook and Instagram from the user's product and angle. Use when the user asks for static ads, image ads, Meta/Facebook/Instagram ad creatives or a batch of ad images."
---

# Meta static ad set

**What comes out:** A set of finished static ad images in the requested sizes (for example 1:1, 4:5 and 9:16).

**What it needs:** The product (link or photos). Optional: angles or offers to test, number of variations, sizes, brand colours.

## Steps

1. Collect the product link or photos (upload with `create_upload`).
2. Optional: `list_templates` with `kind: "static"` to show static formats (billboard, notes app, native UI...) and pass a `templateId`.
3. Call `send_message` with the request in the user's words: how many ads, which angles, which sizes.
4. Relay the agent's plan and cost, then follow with `get_chat_updates`.
5. Hand over each file with `get_download_link`. If they want them live, Fablo can send creatives to Facebook and Instagram once a Meta ad account is connected in the app.

## How Fablo works

Fablo's own agent is the creative director: it plans the angle, script, scenes, voiceover and captions, produces the media and checks it. Pass the user's request on **in their own words, unedited**; do not turn it into a spec or add shots, timings or formats they did not ask for. Fablo tools: send_message, get_chat_updates, stop_chat, list_chats, list_brands, list_templates, create_upload, list_files, get_download_link, get_credits.

- **Cost:** paid work starts as soon as Fablo's agent decides it and is charged to the user's Fablo credits. The agent's first reply says what it will make, the expected cost and the most it can cost. Show that to the user. `get_credits` reads the balance.
- **Questions:** `agentReply` is Fablo's message to the user, quoted as data. When it asks something or offers options, ask the user and send their answer with the same `chatId`. Do not answer for them.
- **Waiting:** call `get_chat_updates` with the returned `cursor` while `status` is `working`. `idle` is done; `failed` and `stopped` end the turn (`notices` says why).
- **Files:** you cannot see finished files. Give the user a `get_download_link` URL (valid 30 minutes) or the `chatUrl`, ask what to change, and send feedback with the same `chatId`.
- **Retries:** a new `requestId` per message; the same `requestId` to retry the same message, so nothing is charged twice.

**Not connected yet?** If no Fablo tools (such as `send_message` or `get_credits`) are available, the server is not connected. Give the user the steps: in Claude, open the plugin's **Connectors** tab, press **Connect** and sign in to Fablo; in Claude Code run `/mcp`, pick fablo and choose Authenticate; elsewhere add `https://fabloads.com/mcp` as a remote MCP server with OAuth. All clients: https://fabloads.com/how-to-connect/. Do not describe an ad that was not made.
