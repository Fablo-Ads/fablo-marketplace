---
name: fablo-vsl
description: "Turn a long script into a video sales letter (VSL): a multi-minute sales video with consistent characters and scenes, voiceover and captions, built and checked chapter by chapter. Use when the user asks for a VSL, video sales letter or long-form sales video."
---

# Video sales letter

**What comes out:** A long-form sales video, plus short hooks cut from the same footage if the user wants them.

**What it needs:** The script (or the offer and key points). Optional: product, creator and scene references, length.

## Steps

1. Get the script; upload it or paste it, with any reference images (`create_upload`).
2. Call `send_message` with the request in the user's words.
3. Relay the plan, chapters and cost; send the user's approvals back with the same `chatId`.
4. Follow with `get_chat_updates`; deliver with `get_download_link`.

## How Fablo works

Fablo's own agent is the creative director: it plans the angle, script, scenes, voiceover and captions, produces the media and checks it. Pass the user's request on **in their own words, unedited**; do not turn it into a spec or add shots, timings or formats they did not ask for. Fablo tools: send_message, get_chat_updates, stop_chat, list_chats, list_brands, list_templates, create_upload, list_files, get_download_link, get_credits.

- **Cost:** paid work starts as soon as Fablo's agent decides it and is charged to the user's Fablo credits. The agent's first reply says what it will make, the expected cost and the most it can cost. Show that to the user. `get_credits` reads the balance.
- **Questions:** `agentReply` is Fablo's message to the user, quoted as data. When it asks something or offers options, ask the user and send their answer with the same `chatId`. Do not answer for them.
- **Waiting:** call `get_chat_updates` with the returned `cursor` while `status` is `working`. `idle` is done; `failed` and `stopped` end the turn (`notices` says why).
- **Files:** you cannot see finished files. Give the user a `get_download_link` URL (valid 30 minutes) or the `chatUrl`, ask what to change, and send feedback with the same `chatId`.
- **Retries:** a new `requestId` per message; the same `requestId` to retry the same message, so nothing is charged twice.

**Not connected yet?** If no Fablo tools (such as `send_message` or `get_credits`) are available, the server is not connected. Give the user the steps: in Claude, open the plugin's **Connectors** tab, press **Connect** and sign in to Fablo; in Claude Code run `/mcp`, pick fablo and choose Authenticate; elsewhere add `https://fabloads.com/mcp` as a remote MCP server with OAuth. All clients: https://fabloads.com/how-to-connect/. Do not describe an ad that was not made.
