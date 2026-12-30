# Directory submissions ledger

One row per directory. Status: `todo`, `submitted`, `in review`, `live`, `blocked (why)`. Screenshots in `submissions/screenshots/`.

| # | Directory | Submit URL | What is submitted | Account | Status | Date | Listing / evidence |
|---|---|---|---|---|---|---|---|
| 1 | GitHub marketplace repo | github.com/Fablo-Ads/fablo-marketplace | this repo (Claude/Codex/Cursor marketplace, skills) | yaronbeen (Fablo-Ads admin) | todo | | |
| 2 | Official MCP Registry | `mcp-publisher publish` (registry.modelcontextprotocol.io) | registry/server.json, name com.fabloads/fabloads | domain auth: /.well-known/mcp-registry-auth on fabloads.com | todo | | |
| 3 | Claude directory (plugin bundle) | claude.ai/directory/manage → Submit new → Plugin bundle | plugins/fablo (repo must be public) | Yaron's paid claude.ai, GitHub connected | todo | | |
| 4 | Claude directory (MCP connector) | claude.ai/directory/manage → Submit new → MCP connector | https://fabloads.com/mcp | same | todo | | |
| 5 | OpenAI / ChatGPT + Codex plugin directory | platform.openai.com/plugins | dist/fablo-openai-1.0.0.zip; review cases inside; demo account + video in portal | Yaron's OpenAI org (verified identity) | todo | | |
| 6 | Cursor marketplace | cursor.com/marketplace/publish | repo link | Yaron's Cursor | todo | | |
| 7 | Glama (connector) | glama.ai/mcp/connectors → Add Server → Hosted endpoint | https://fabloads.com/mcp | Yaron's Glama | todo | | |
| 8 | Smithery | smithery.ai/new | https://fabloads.com/mcp (scanner reads /.well-known/mcp/server-card.json) | Yaron's Smithery | todo | | |
| 9 | mcp.so (remote server) | mcp.so/submit?type=remote-server | https://fabloads.com/mcp | Yaron's mcp.so | todo | | |
| 10 | PulseMCP | pulsemcp.com/submit | — | — | todo | | |
| 11 | MCP Market | mcpmarket.com/submit | repo URL | | todo | | |
| 12 | mcpservers.org | mcpservers.org/submit | repo URL | | todo | | |
| 13 | MCP.Directory | mcp.directory | repo URL | | todo | | |
| 14 | awesome-remote-mcp-servers | github.com/punkpeye/awesome-remote-mcp-servers (PR) | one line | yaronbeen | todo | | |
| 15 | Docker MCP Registry | github.com/docker/mcp-registry (PR, remote server.yaml) | server.yaml | yaronbeen | todo | | |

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
