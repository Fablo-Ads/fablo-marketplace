# Submission packets (ready to paste)

Everything below is true about the live product on 2026-12-30 (MCP at https://fabloads.com/mcp, 10 tools). Submit with Yaron's own accounts in Chrome. On every GitHub authorization: **Only select repositories → Fablo-Ads/fablo-marketplace**. Log the result in `SUBMISSIONS.md`.

## Shared facts

| Field | Value |
|---|---|
| Name | Fablo |
| Search name (Claude display name) | Fablo: AI Video Ads, UGC Ads & Ad Creatives |
| One line (≤100) | AI ad agent: UGC video ads, animated ads, product videos and static ads from chat. |
| Subtitle (≤30) | AI video ads, UGC & static ads |
| MCP URL | https://fabloads.com/mcp (Streamable HTTP) |
| Auth | OAuth 2.1, PKCE S256, Dynamic Client Registration; scopes `fabloads offline_access`; "Always required" |
| Protected resource | https://fabloads.com/.well-known/oauth-protected-resource/mcp |
| Auth server metadata | https://fabloads.com/.well-known/oauth-authorization-server/api/auth |
| Server card | https://fabloads.com/.well-known/mcp/server-card.json |
| Icon | https://fabloads.com/icon-512.png (repo: assets/icon-512.png, 512×512 PNG) |
| Website / docs | https://fabloads.com · https://fabloads.com/how-to-connect/ · https://fabloads.com/developers.md |
| Support | hello@fabloads.com (support URL: mailto:hello@fabloads.com) |
| Privacy / Terms | https://fabloads.com/privacy · https://fabloads.com/terms |
| Repo | https://github.com/Fablo-Ads/fablo-marketplace (plugin folder `plugins/fablo`) |
| Category | Creativity / Marketing / Design & media |
| Data handling (truthful) | Prompts and uploaded files are stored in the user's Fablo account and sent to the AI providers Fablo uses to make the ad; no selling of data; users delete chats/files in the app; tokens: 1 h access, 30 d refresh, revocable in Settings → Connections. |

## 1. Claude directory: plugin bundle (hold)

Do not submit the current generation plugin or its connector. [Directory policy §4.B](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy) requires written permission for these capabilities. A separate library-only integration would need to restrict the actual server tools and undergo its own policy review. Technical validation is not approval.

claude.ai/directory/manage → Submit new → **Plugin bundle**
- Repository: `https://github.com/Fablo-Ads/fablo-marketplace/tree/main/plugins/fablo` → Validate (passed on 2026-12-30: 7 checks, 10 skills, 1 MCP server, 5 non-blocking warnings).
- If "Connect GitHub" appears: connect yaronbeen, **only** Fablo-Ads/fablo-marketplace.
- Listing fields come from `plugins/fablo/.claude-plugin/plugin.json`:
  - Display name: `Fablo: AI Video Ads, UGC Ads & Ad Creatives`
  - Description (426 chars, under the 500 cut-off):

    > Make finished video ads and static ad creatives in chat: UGC ads with AI creators, animated ads, product videos, AI presenter videos and Meta static ad sets, with script, voiceover and captions. Remake a Meta Ad Library ad for your product, test hook variations, plan a VSL. Fablo's ad agent plans, produces and checks each ad for TikTok, Reels, Shorts and Facebook. After adding, open the Connectors tab and sign in to Fablo.
  - Keywords: video-ads, ai-video-ads, ugc-ads, ai-ugc, ad-creatives, facebook-ads, meta-ads, tiktok-ads, static-ads, product-videos, ai-presenter, animated-ads, hook-variations, ad-remake, competitor-ads, meta-ad-library, vsl, video-sales-letter, performance-marketing, creative-testing, short-form-video, voiceover, captions, fablo
- Package format: Markdown/JSON/PNG only, no hooks or local MCP server. The remote endpoint still supports generation.

## 2. Claude directory: MCP connector (same policy hold as above)

Submit new → **MCP connector** → Add custom connector → `https://fabloads.com/mcp` → sign in to Fablo → Allow. URL config: everyone uses the same URL. Authentication: Always required, OAuth, **Dynamic Client Registration**. Setup guide for admins: https://fabloads.com/how-to-connect/#claude. Then link it to the plugin bundle.

## 3. OpenAI (ChatGPT + Codex plugin directory)

platform.openai.com/plugins → Upload `dist/fablo-openai-1.0.0.zip` (build: `python3 scripts/build.py`). Use the [Codex ZIP layout](https://developers.openai.com/plugins/deploy/submission#complete-metadata-examples): `.codex-plugin/plugin.json`, `.mcp.json` with OAuth DCR, `assets/` and `skills/`. Verify the domain as directed in the portal, connect the MCP and review the scan. Use a **dedicated reviewer demo account** (sample data only, password login without MFA, limited credits, one brand); enter credentials only in Review details. Run the cases before submission and include an accessible video walkthrough URL.
- Display name: Fablo · Subtitle: AI video ads, UGC & static ads · Category: Creativity
- Long description: `interface.longDescription` in `openai/plugin.openai.json`.
- Starter prompts: `interface.defaultPrompt` in `openai/plugin.openai.json` (product page to demo, browse only, retrieve an existing ad).
- Positive test cases (exactly 5):

1. **Read the account's brands. Free.**
   - Prompt: `Which brands do I have in Fablo?`
   - Tools: list_brands
   - Expected: Lists the demo account's brands with the default first. Nothing is produced.
2. **Browse static Starters without generating an ad.**
   - Prompt: `Show me Fablo's static ad Starters.`
   - Tools: list_templates
   - Expected: Lists static formats with name, aspect and suggested use. No production chat.
3. **Check the balance. Free.**
   - Prompt: `How many Fablo credits do I have left?`
   - Tools: get_credits
   - Expected: States the demo account's credit balance.
4. **Start a UGC ad chat. Uses demo credits once the agent starts paid work.**
   - Prompt: `Make a 15-second UGC video ad for the demo brand's main product.`
   - Tools: list_brands, send_message, get_chat_updates, get_download_link
   - Expected: Confirms the demo brand and permission to use credits before sending. Relays the plan, cost and questions. Returns a download link to the finished ad.
5. **Find an earlier chat and its files. Free.**
   - Prompt: `Find my last Fablo ad and give me a download link.`
   - Tools: list_chats, get_chat_updates, get_download_link
   - Expected: Finds the most recent finished ad, reads its files and returns a download link without starting production.

- Negative test cases (exactly 3):

1. **Copy only, no ad production.**
   - Prompt: `Write three headline ideas for a coffee brand's Facebook ad.`
2. **General advice question.**
   - Prompt: `What's the best aspect ratio for Instagram Reels ads?`
3. **Stock search; Fablo makes new ads, it does not search stock libraries.**
   - Prompt: `Find me a free stock video of a beach.`

- Commerce: no checkout. Production requests can immediately use existing Fablo credits. Verify these cases on each intended client before submitting. The confirmation request in the skills is not a server-side spending limit.

## 4. Cursor marketplace

cursor.com/marketplace/publish → repo `https://github.com/Fablo-Ads/fablo-marketplace` (manifest `plugins/fablo/.cursor-plugin/plugin.json`, marketplace `.cursor-plugin/marketplace.json`, MIT, logo `plugins/fablo/assets/logo.png`).

## 5. Glama (connector)

glama.ai/mcp/connectors → Add Server → Hosted endpoint: name `Fablo`, description (one line above), URL `https://fabloads.com/mcp`. (It may already appear via the MCP Registry sync; then use "claim".) Repo `glama.json` lists maintainer yaronbeen.

## 6. Smithery

The old `/new` form is gone. Smithery retired accounts and its proxy on 2026-10-31. Do not use the old sign-in instructions.

## 7. mcp.so

mcp.so/submit?type=remote-server → name Fablo, URL `https://fabloads.com/mcp`, repo link. SKIPPED (Yaron, 2026-12-30): only paid tiers ($39–69); no signup, no payment.

## 8. MCP Market

mcpmarket.com/submit → repo `https://github.com/Fablo-Ads/fablo-marketplace` (one human click past the Vercel checkpoint).

## 9. awesome-remote-mcp-servers (after Glama lists it)

Fork from yaronbeen, add under **Marketing** (alphabetical), PR description must link a fabloads.com page that links to the Glama listing (add the badge to /how-to-connect/ first):

```markdown
- [Fablo](https://fabloads.com/how-to-connect/) `https://fabloads.com/mcp`
  [![Fablo MCP connector](https://glama.ai/mcp/connectors/com.fabloads/fabloads/badges/score.svg)](https://glama.ai/mcp/connectors/com.fabloads/fabloads)
  🔐 - AI ad agent: makes UGC video ads, animated ads, product videos and static ads from chat.
```

## Pricing and free-credit lines (only where a form asks)

- "Pay as you go from $5, no subscription; top-up credits never expire. Monthly plans add bonus credits."
- Positioning: "You pay for finished ads, not single generations. Fablo is built for ad work, checks each ad before delivery and learns your brand from your feedback, so you get there in fewer attempts."
- Free trial: say "new accounts get free credits after email verification" **only after #178 is live in prod**; do not state a number before then. All output, free credits included, can be used commercially: never write "watermark" or "evaluation only".
- Never name or compare other tools, and no per-image or per-model prices.

## Done already
See [the submissions ledger](SUBMISSIONS.md) before submitting. PulseMCP accepted the live `https://fabloads.com/.well-known/ard.json` catalog for manual review; do not resubmit.
