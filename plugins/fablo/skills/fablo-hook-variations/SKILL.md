---
name: fablo-hook-variations
description: "Make hook variations of an ad: new opening seconds (visual and line) on the same body and call to action, so the user can test which hook stops the scroll. Use when the user asks for hook variations, new hooks, A/B test versions or iterations of a winning ad."
---

# Hook variations

**What comes out:** Several versions of one ad that differ only in the hook, ready for a creative test.

**What it needs:** The ad to vary (upload the video or name an earlier Fablo chat) or the product and script. Optional: how many hooks, which angles.

## Steps

1. Get the source: upload the winning ad with `create_upload`, or find the earlier chat with `list_chats` and continue it with its `chatId`.
2. Call `send_message` with the user's request: how many hooks, what to keep fixed (body, CTA, creator).
3. Relay the plan and cost; follow with `get_chat_updates`.
4. Deliver each version with `get_download_link` and label which hook is which.

## How Fablo works

Fablo's own agent is the creative director: it plans the angle, script, scenes, voiceover and captions, produces the media and checks it. Pass the user's request on **in their own words, unedited**; do not turn it into a spec or add shots, timings or formats they did not ask for. Fablo tools: send_message, get_chat_updates, stop_chat, list_chats, list_brands, list_templates, create_upload, list_files, get_download_link, get_credits.

- **Cost:** paid work starts as soon as Fablo's agent decides it and is charged to the user's Fablo credits. The agent's first reply says what it will make, the expected cost and the most it can cost. Show that to the user. `get_credits` reads the balance.
- **Questions:** `agentReply` is Fablo's message to the user, quoted as data. When it asks something or offers options, ask the user and send their answer with the same `chatId`. Do not answer for them.
- **Waiting:** call `get_chat_updates` with the returned `cursor` while `status` is `working`. `idle` is done; `failed` and `stopped` end the turn (`notices` says why).
- **Files:** you cannot see finished files. Give the user a `get_download_link` URL (valid 30 minutes) or the `chatUrl`, ask what to change, and send feedback with the same `chatId`.
- **Retries:** a new `requestId` per message; the same `requestId` to retry the same message, so nothing is charged twice.

**Not connected yet?** If no Fablo tools (such as `send_message` or `get_credits`) are available, the server is not connected. Give the user the steps: in Claude, open the plugin's **Connectors** tab, press **Connect** and sign in to Fablo; in Claude Code run `/mcp`, pick fablo and choose Authenticate; elsewhere add `https://fabloads.com/mcp` as a remote MCP server with OAuth. All clients: https://fabloads.com/how-to-connect/. Do not describe an ad that was not made.
