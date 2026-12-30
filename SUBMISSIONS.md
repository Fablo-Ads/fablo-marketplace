# Directory submissions ledger

One row per directory. Status: `todo`, `submitted`, `in review`, `live`, `blocked (why)`. Screenshots in `submissions/screenshots/`.

| # | Directory | Submit URL | What is submitted | Account | Status | Date | Listing / evidence |
|---|---|---|---|---|---|---|---|
| 1 | GitHub marketplace repo | github.com/Fablo-Ads/fablo-marketplace | this repo (Claude/Codex/Cursor marketplace, skills) | yaronbeen (Fablo-Ads admin) | live (public) | 2026-12-30 | https://github.com/Fablo-Ads/fablo-marketplace |
| 2 | Official MCP Registry | `mcp-publisher publish` (registry.modelcontextprotocol.io) | registry/server.json, name com.fabloads/fabloads | domain auth: /.well-known/mcp-registry-auth on fabloads.com (Fablo-Ads/fablo#179) | blocked: waits for #179 to deploy, then `mcp-publisher login http --domain fabloads.com` with ~/.config/fablo-registry/key.pem. (gh OAuth token refused; GitHub device login can't publish to an org namespace) | 2026-12-30 | |
| 3 | Claude directory (plugin bundle) | claude.ai/directory/manage → Submit new → Plugin bundle | plugins/fablo | Yaron's claude.ai (Ultra), GitHub connected | blocked: validation PASSED (main @389e746, 7 checks, 10 skills, 1 MCP server, 5 warnings), but submit needs 'Connect GitHub' for the Claude org; github.com is not signed in in Chrome and the Playwright bridge detaches on github.com/login | 2026-12-30 | submissions/screenshots/claude-plugin-validate.png |
| 4 | Claude directory (MCP connector) | claude.ai/directory/manage → Submit new → MCP connector | https://fabloads.com/mcp | same | blocked: step 1 needs the connector added + Fablo OAuth sign-in; the bridge loses the tab when Claude opens the OAuth flow (tried 3 times) | 2026-12-30 | |
| 5 | OpenAI / ChatGPT + Codex plugin directory | platform.openai.com/plugins | dist/fablo-openai-1.0.0.zip | Yaron's OpenAI org (verified identity) | blocked: platform.openai.com not signed in in Chrome; also needs a reviewer demo account + video and verified org (human) | 2026-12-30 | |
| 6 | Cursor marketplace | cursor.com/marketplace/publish | repo link | Yaron's Cursor | blocked: cursor.com not signed in in Chrome | 2026-12-30 | |
| 7 | Glama (connector) | glama.ai/mcp/connectors → Add Server → Hosted endpoint | https://fabloads.com/mcp | Yaron's Glama | blocked: glama.ai not signed in (sign-in = Google/GitHub/Discord; bridge detaches on sign-in pages). Also auto-synced from the MCP Registry within an hour once #2 is done | 2026-12-30 | |
| 8 | Smithery | smithery.ai/new | https://fabloads.com/mcp (scanner reads /.well-known/mcp/server-card.json, live) | Yaron's Smithery | blocked: smithery.ai not signed in | 2026-12-30 | |
| 9 | mcp.so (remote server) | mcp.so/submit?type=remote-server | https://fabloads.com/mcp | Yaron's mcp.so | blocked: not signed in; only a paid listing ($39-$69) was visible, needs Yaron's OK to pay | 2026-12-30 | |
| 10 | PulseMCP | pulsemcp.com/submit | — | — | blocked: submissions paused (checked Dec 2026); it imports from the official MCP Registry when it reopens | 2026-12-30 | |
| 11 | MCP Market | mcpmarket.com/submit | repo URL | | todo | | |
| 12 | mcpservers.org | mcpservers.org/submit | repo URL | | todo | | |
| 13 | MCP.Directory | mcp.directory | repo URL | | todo | | |
| 14 | awesome-remote-mcp-servers | github.com/punkpeye/awesome-remote-mcp-servers (PR) | one line | yaronbeen | blocked: CONTRIBUTING requires a Glama connector badge and a page on our site linking to it; waits for #7 | 2026-12-30 | |
| 15 | Docker MCP Registry | github.com/docker/mcp-registry (PR) | servers/fablo/server.yaml (prepared) | yaronbeen | blocked: repo archived on 2026-12-16 (read-only), PR refused | 2026-12-30 | |

## Notes (2026-12-30)

- Chrome on the laptop is signed in to Claude, Google and the ad platforms, but NOT to github.com, glama.ai, smithery.ai, mcp.so, cursor.com or platform.openai.com.
- The OpenCode Playwright bridge (Chrome extension) detaches whenever a tab reaches a sign-in/OAuth page (github.com/login, claude.ai connector OAuth, glama.ai/sign-in), so sign-ins must be done by a human once; after that the bridge can fill the forms.
- GitHub app approvals: only 'Only select repositories' → Fablo-Ads/fablo-marketplace (owner rule).

## Listing copy (identical everywhere, truthful)

- Name: **Fablo: AI Video Ads, UGC Ads & Ad Creatives** (short: Fablo)
- Short (≤30): `AI video ads, UGC & static ads`
- One line (≤100): `AI ad agent: UGC video ads, animated ads, product videos and static ads from chat.`
- Claude description (≤500, 426 chars): see `plugins/fablo/.claude-plugin/plugin.json`
- Long (ChatGPT, ≤4000): see `openai/plugin.openai.json`
- MCP URL `https://fabloads.com/mcp`, OAuth 2.1 + PKCE + DCR, scopes `fabloads offline_access`
- Icon: `assets/icon-512.png` (also https://fabloads.com/icon-512.png after PR #161 deploys)
- Links: site https://fabloads.com, docs https://fabloads.com/how-to-connect/, support hello@fabloads.com, privacy https://fabloads.com/privacy, terms https://fabloads.com/terms
- Category: Creativity / Design & media / Marketing

## Lessons taken from CreativeClaw's listing history (git log of CreativeClawCo/creative-claw-marketplace)

- Claude cuts plugin descriptions at 500 characters on a word boundary (a290057): keep under 500.
- Lead the Claude description with the outcome and the search terms people type (video ads, UGC ads, TikTok/Reels/Shorts) (bfa0e7e, 8a910f5), end with the sign-in step.
- Search-friendly display name with the category words (074b76d).
- The directory scan reads "pass `field`" as a password-manager credential read (7d6ecbb): never write "pass `x`".
- Non-Verified orgs may ship only Markdown, text, JSON, YAML and images in a plugin (29b1eb7): no scripts inside `plugins/`.
- Plugin manifest needs icon, documentationUrl, supportUrl, privacyPolicyUrl, termsOfServiceUrl, license (d88e37a).
- OpenAI portal: no credit/charge wording and no third-party model names in the store text (510a5c8 and "Clear the OpenAI portal's listing" commit); exactly 5 positive + 3 negative review cases.
