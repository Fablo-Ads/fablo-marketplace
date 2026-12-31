# Fablo: AI Video Ads, UGC Ads & Ad Creatives

Fablo is an AI ad agent. Ask your AI assistant for an ad and Fablo plans, produces and checks it: UGC-style video ads with AI creators, animated ads, product videos, AI presenter videos and static ads for Meta, with script, voiceover and word-timed captions. It can remake a Meta Ad Library ad for your product, make hook variations of a winning ad and build a video sales letter.

This repository holds the Fablo plugin for Claude, Claude Code, Codex, ChatGPT and Cursor: the remote MCP server plus one skill per workflow.

- MCP server: `https://fabloads.com/mcp` (Streamable HTTP, OAuth sign-in with your Fablo account, no API key)
- Setup for every client: https://fabloads.com/how-to-connect/
- Developer docs: https://fabloads.com/developers.md · Pricing: https://fabloads.com/pricing.md

## Install

**Claude (web):** in Customize → Connectors, choose **Add custom connector**, enter `https://fabloads.com/mcp` and sign in to Fablo. This is a custom connection, not a Claude Directory listing.

**Claude Code:**

```sh
claude plugin marketplace add Fablo-Ads/fablo-marketplace
claude plugin install fablo@fablo-marketplace
```

Then run `/mcp`, pick fablo and choose Authenticate. Connector only: `claude mcp add --transport http --scope user fabloads https://fabloads.com/mcp`.

**Codex:** `codex plugin marketplace add Fablo-Ads/fablo-marketplace`, then `codex plugin add fablo@fablo-marketplace`. Connector only: `codex mcp add fabloads --url https://fabloads.com/mcp` and `codex mcp login fabloads`.

**Cursor:** add `"fabloads": { "url": "https://fabloads.com/mcp" }` under `mcpServers` in `~/.cursor/mcp.json`, then Connect.

**Any MCP client:** add `https://fabloads.com/mcp` as a remote MCP server and choose OAuth sign-in.

## Personal agent workflows

- [Grok Bot: Buyer Question to Shot List](grok-bot/README.md) — turn a buyer's question into a continuous product demonstration. Start from pasted examples without signing in to Fablo.
- [OpenClaw: Fablo Product Ad](openclaw/README.md) — plan a shot, find an existing cut without reordering it, or hand off a separately approved brief. Includes setup and no-spend checks.

These are standalone instructions, not marketplace approvals or extra skills in the plugin ZIP.

## Skills

| Skill | Makes |
|---|---|
| `fablo-setup` | First run: connection, brand, first ad |
| `fablo-ugc-ad` | UGC-style video ad with an AI creator |
| `fablo-static-ads` | A set of static image ads for Facebook and Instagram |
| `fablo-hook-variations` | New hooks on a winning ad |
| `fablo-competitor-ad-remake` | An original ad modelled on a Meta Ad Library ad |
| `fablo-animated-ad` | Animated ad in a chosen style |
| `fablo-product-video` | Product video from product photos or footage |
| `fablo-ai-presenter` | Presenter-led explainer ad |
| `fablo-vsl` | Long-form video sales letter |
| `fablo-edit-ad` | Changes to an ad Fablo made |

## Tools

`send_message`, `get_chat_updates`, `stop_chat`, `list_chats`, `list_brands`, `list_templates`, `create_upload`, `list_files`, `get_download_link`, `get_credits`. Only `send_message` can start paid work; Fablo's agent states the expected cost in its first reply.

## Cost

Pay as you go from $5, no subscription; top-up credits never expire. Monthly plans add bonus credits. You pay for finished ads, not single generations: Fablo is built for ad work, checks each ad before delivery and learns your brand from your feedback, so you get a usable ad in fewer attempts. See https://fabloads.com/pricing/.

## Maintainers

Edit packaged skills and manifests in `scripts/build.py`, then run `python3 scripts/build.py`. `dist/` holds the OpenAI upload ZIP and a Claude skill ZIP. The standalone `grok-bot/` and `openclaw/` workflows are maintained separately. Submissions: `SUBMISSIONS.md`.

Support: hello@fabloads.com · Privacy: https://fabloads.com/privacy · Terms: https://fabloads.com/terms
