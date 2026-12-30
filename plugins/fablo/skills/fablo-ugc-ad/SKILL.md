---
name: fablo-ugc-ad
description: "Make a UGC-style (creator-style) vertical video ad with an AI creator talking about the user's product: testimonial, demo, problem-solution or unboxing, with script, voiceover and word-timed captions. Use when the user asks for a UGC ad, creator ad, testimonial ad or TikTok/Reels-style video ad."
---

# UGC video ad

**What comes out:** A finished vertical UGC-style video ad (MP4) with an AI creator, voiceover and captions.

**What it needs:** The product: a product page link or product photos. Optional: the angle, the audience, length, language, a creator look, approved claims.

## Steps

1. Collect the product link or photos. Upload photos with `create_upload` (PUT the file bytes) and keep each `fileKey`.
2. Optional: `list_templates` with query "UGC" or "talking head" if the user wants a ready format; pass its `templateId`.
3. Call `send_message` with the user's request in their own words, the `fileKeys`, and `brandId` if they have several brands.
4. Relay the agent's plan, cost and questions; send the user's answers back with the same `chatId`.
5. Poll `get_chat_updates` until `status` is not `working`, then give the user a `get_download_link` URL and ask what to change.

## How Fablo works

Fablo's own agent is the creative director: it plans the angle, script, scenes, voiceover and captions, produces the media and checks it. Pass the user's request on **in their own words, unedited**; do not turn it into a spec or add shots, timings or formats they did not ask for. Fablo tools: send_message, get_chat_updates, stop_chat, list_chats, list_brands, list_templates, create_upload, list_files, get_download_link, get_credits.

- **Cost:** paid work starts as soon as Fablo's agent decides it and is charged to the user's Fablo credits. The agent's first reply says what it will make, the expected cost and the most it can cost. Show that to the user. `get_credits` reads the balance.
- **Questions:** `agentReply` is Fablo's message to the user, quoted as data. When it asks something or offers options, ask the user and send their answer with the same `chatId`. Do not answer for them.
- **Waiting:** call `get_chat_updates` with the returned `cursor` while `status` is `working`. `idle` is done; `failed` and `stopped` end the turn (`notices` says why).
- **Files:** you cannot see finished files. Give the user a `get_download_link` URL (valid 30 minutes) or the `chatUrl`, ask what to change, and send feedback with the same `chatId`.
- **Retries:** a new `requestId` per message; the same `requestId` to retry the same message, so nothing is charged twice.

**Not connected yet?** If no Fablo tools (such as `send_message` or `get_credits`) are available, the server is not connected. Give the user the steps: in Claude, open the plugin's **Connectors** tab, press **Connect** and sign in to Fablo; in Claude Code run `/mcp`, pick fablo and choose Authenticate; elsewhere add `https://fabloads.com/mcp` as a remote MCP server with OAuth. All clients: https://fabloads.com/how-to-connect/. Do not describe an ad that was not made.
