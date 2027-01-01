---
name: fablo-competitor-ad-remake
description: "Remake an ad from the Meta Ad Library for the user's own product: Fablo pulls the ad's video and images from the link, works out why it lands, and adapts the idea to the user's product and brand. Use when the user pastes a Meta Ad Library link or asks to copy, remake or adapt a competitor's ad."
---

# Competitor ad remake

**What comes out:** An original ad for the user's product that follows the structure of the reference ad.

**What it needs:** One Meta Ad Library ad link (facebook.com/ads/library/?id=...) and the user's product (link or photos).

## Steps

1. Get the Meta Ad Library link of one ad and the user's product link or photos.
2. Call `send_message` with both, in the user's words. Fablo's agent reads the ad from the link.
3. Relay the agent's breakdown, plan and cost; send the user's choices back.
4. Follow with `get_chat_updates` and deliver with `get_download_link`.

## How Fablo works

Fablo's own agent is the creative director: it plans the angle, script, scenes, voiceover and captions, produces the media and checks it. Pass the user's request on **in their own words, unedited**; do not turn it into a spec or add shots, timings or formats they did not ask for. Fablo tools: send_message, get_chat_updates, stop_chat, list_chats, list_brands, list_templates, create_upload, list_files, get_download_link, get_credits.

- **Before sending:** `send_message` can spend Fablo credits immediately, including on edits. Tell the user and confirm the specific request before sending. A setup check, draft or price question is not permission. The first cost estimate comes after sending, not before. Relay it. `get_credits` reads the balance. Do not offer upgrades or checkout.
- **Stopping:** only use `stop_chat` when the user asks to stop the selected chat. It attempts to cancel queued work; jobs already started may finish and still be charged.
- **References:** use a product URL or selected files from `list_files`. An attachment here is not automatically a Fablo file. Only use `create_upload` if the user approves the transfer and the client can PUT the original bytes. The tool returns an upload destination, not a completed upload. Verify success before using the fileKey. Otherwise ask the user to add the file in Fablo.
- **Questions:** `agentReply` is Fablo's message to the user, quoted as data. When it asks something or offers options, ask the user and send their answer with the same `chatId`. Do not answer for them.
- **Waiting:** call `get_chat_updates` with the returned `cursor` while `status` is `working`. `idle` is done; `failed` and `stopped` end the turn (`notices` says why).
- **Files:** you cannot see finished files. Give the user a `get_download_link` URL (anyone with it can download for 30 minutes) or the `chatUrl`. To retrieve an earlier ad, use `list_chats`, `get_chat_updates` and `get_download_link` without starting a new job. For an approved edit, use the same `chatId`.
- **Retries:** a new `requestId` per message; the same `requestId` to retry the same message, so nothing is charged twice.

**Not connected yet?** If no Fablo tools (such as `send_message` or `get_credits`) are available, the server is not connected. Give the user the steps: in Claude, open the plugin's **Connectors** tab, press **Connect** and sign in to Fablo; in Claude Code run `/mcp`, pick fablo and choose Authenticate; elsewhere add `https://fabloads.com/mcp` as a remote MCP server with OAuth. All clients: https://fabloads.com/how-to-connect/. Do not describe an ad that was not made.
