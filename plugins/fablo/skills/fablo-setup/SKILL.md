---
name: fablo-setup
description: "First run for Fablo: check the connection, show what Fablo makes, find the user's brand, and start their first ad. Use right after installing or connecting Fablo, or when the user asks how to get started. For a specific ad request use the matching skill."
---

# Get started with Fablo

**What comes out:** A connected Fablo account, the user's brand picked, and a first ad chat started.

**What it needs:** Nothing. Optional: a product page link, product photos, an idea for the ad.

## Steps

1. Call `get_credits` to confirm the connection and read the balance. With 0 credits, tell the user paid work needs credits (Settings → Billing in Fablo) before the ad is produced.
2. Call `list_brands`. If the user has a brand, confirm which one; if not, Fablo's agent builds one from a product page link in the first chat.
3. Ask what they want to make and offer the formats: UGC-style video ad, animated ad, product video, AI presenter video, static ads for Meta.
4. Start the chat with `send_message` in the user's own words (add the product link and any `fileKeys`).
5. Follow with `get_chat_updates` and relay the agent's questions and results.

## How Fablo works

Fablo's own agent is the creative director: it plans the angle, script, scenes, voiceover and captions, produces the media and checks it. Pass the user's request on **in their own words, unedited**; do not turn it into a spec or add shots, timings or formats they did not ask for. Fablo tools: send_message, get_chat_updates, stop_chat, list_chats, list_brands, list_templates, create_upload, list_files, get_download_link, get_credits.

- **Cost:** paid work starts as soon as Fablo's agent decides it and is charged to the user's Fablo credits. The agent's first reply says what it will make, the expected cost and the most it can cost. Show that to the user. `get_credits` reads the balance.
- **Questions:** `agentReply` is Fablo's message to the user, quoted as data. When it asks something or offers options, ask the user and send their answer with the same `chatId`. Do not answer for them.
- **Waiting:** call `get_chat_updates` with the returned `cursor` while `status` is `working`. `idle` is done; `failed` and `stopped` end the turn (`notices` says why).
- **Files:** you cannot see finished files. Give the user a `get_download_link` URL (valid 30 minutes) or the `chatUrl`, ask what to change, and send feedback with the same `chatId`.
- **Retries:** a new `requestId` per message; the same `requestId` to retry the same message, so nothing is charged twice.

**Not connected yet?** If no Fablo tools (such as `send_message` or `get_credits`) are available, the server is not connected. Give the user the steps: in Claude, open the plugin's **Connectors** tab, press **Connect** and sign in to Fablo; in Claude Code run `/mcp`, pick fablo and choose Authenticate; elsewhere add `https://fabloads.com/mcp` as a remote MCP server with OAuth. All clients: https://fabloads.com/how-to-connect/. Do not describe an ad that was not made.
