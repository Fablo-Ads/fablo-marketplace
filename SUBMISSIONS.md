# Directory submissions ledger

One row per directory. Status: `todo`, `submitted`, `in review`, `live`, `blocked (why)`. Screenshots in `submissions/screenshots/`.

| # | Directory | Submit URL | What is submitted | Account | Status | Date | Listing / evidence |
|---|---|---|---|---|---|---|---|
| 1 | GitHub marketplace repo | github.com/Fablo-Ads/fablo-marketplace | this repo (Claude/Codex/Cursor marketplace, skills) | yaronbeen (Fablo-Ads admin) | live (public) | 2026-12-30 | https://github.com/Fablo-Ads/fablo-marketplace |
| 2 | Official MCP Registry | registry.modelcontextprotocol.io | com.fabloads/fabloads v1.0.0 | domain auth | live | 2026-12-30 | https://registry.modelcontextprotocol.io/v0.1/servers?search=com.fabloads&version=latest |
| 3 | Claude directory (plugin bundle) | claude.ai/directory/manage | plugins/fablo | Fablo | not submitted: packaging validation passed, but generation requires written permission | 2026-12-30 | [Policy §4.B](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy) |
| 4 | Claude directory (MCP connector) | claude.ai/directory/manage | https://fabloads.com/mcp | Fablo | not submitted: same policy as #3. A custom user connection is not a directory listing. | 2026-12-30 | Dashboard: 0 submissions |
| 5 | OpenAI / ChatGPT + Codex plugin directory | https://platform.openai.com/plugins | dist/fablo-openai-1.0.0.zip | publisher | Draft, not submitted. Domain verified, MCP authorized, all 10 skills passed. The scan found 10 tools and flagged the cancellation annotation on `stop_chat`. Pending: fix and rescan, dedicated reviewer account with sample data, test walkthrough and recording URL. | 2026-12-31 | Portal: Fablo 1.0.0 · Draft, MCP needs attention. Verification screenshot kept locally. |
| 6 | Cursor marketplace | https://cursor.com/marketplace/publish | repo link | publisher | not submitted: Cursor's publisher sign-in opens Grok Build. Publisher login required. | 2026-12-31 | |
| 7 | Glama (connector) | glama.ai/mcp/connectors | https://fabloads.com/mcp | official registry sync | live, unclaimed. Public page (2026-12-31): Status Unhealthy, uptime 0.0% over 24h, last tested 2026-12-30 19:23, "OAuth works in Glama"; Glama says failed checks on an auth-required server usually mean no test profile, which only the claimed owner can add. Claim offers domain proof at https://fabloads.com/mcp/.well-known/glama.json or /.well-known/glama.json (both 404) or DNS; see Dev handoff below | 2026-12-31 | https://glama.ai/mcp/connectors/com.fabloads/fabloads |
| 8 | Smithery | smithery.ai/new | — | — | old intake unavailable; accounts retired, public directory remains | 2026-12-30 | https://www.smithery.ai/ |
| 9 | mcp.so (remote server) | mcp.so/submit?type=remote-server | https://fabloads.com/mcp | Yaron's mcp.so | skipped: Yaron decided not to pay ($39-$69 listing only); no signup, no payment | 2026-12-30 | |
| 10 | PulseMCP | https://www.pulsemcp.com/submit | https://fabloads.com/.well-known/ard.json | no account | submitted, pending human review (receipt kept locally; do not resubmit) | 2026-12-30 | “We are reviewing your catalog” — a person reviews before anything is listed. |
| 11 | MCP Market | mcpmarket.com/submit | repo URL | | blocked: Vercel bot checkpoint (429) for scripts; the Chrome bridge detaches on the page — needs a human click | 2026-12-30 | |
| 12 | mcpservers.org | mcpservers.org/submit | name Fablo, Marketing, remote https://fabloads.com/mcp (OAuth), docs fabloads.com/how-to-connect/, free plan | hello@fabloads.com | submitted (free review within 2 weeks) | 2026-12-30 | submissions/screenshots/mcpservers-org.png |
| 13 | MCP.Directory | mcp.directory/submit | repo github.com/Fablo-Ads/fablo-marketplace, one-line description | hello@fabloads.com | submitted ("Server submitted for review!", publish within 24h) | 2026-12-30 | API answer {"ok":true} |
| 14 | awesome-remote-mcp-servers | https://github.com/punkpeye/awesome-remote-mcp-servers/pull/10915 | one line | yaronbeen | submitted (PR open as of 2026-12-31; CI labels endpoint-ok, has-connector; backlink https://fabloads.com/how-to-connect/ live via Fablo PR #184). Repo starred (required). Waits for maintainer merge | 2026-12-30 | entry under Marketing: Fablo, `https://fabloads.com/mcp`, OAuth, Glama badge com.fabloads/fabloads |
| 15 | Docker MCP Registry | github.com/docker/mcp-registry (PR) | servers/fablo/server.yaml (prepared) | yaronbeen | blocked: repo archived on 2026-12-16 (read-only), PR refused | 2026-12-30 | |
| 16 | LLMS.txt Hub | github.com/thedaviddias/llms-txt-hub | llms.txt + llms-full.txt | yaronbeen | merged 2026-12-31, directory publication not checked | 2027-01-01 | https://github.com/thedaviddias/llms-txt-hub/pull/4150 |
| 17 | Awesome Remote MCP Servers (jaw9c) | github.com/jaw9c/awesome-remote-mcp-servers | remote MCP, OAuth, custom connector | yaronbeen | submitted (PR open as of 2026-12-31) | 2026-12-30 | https://github.com/jaw9c/awesome-remote-mcp-servers/pull/5447 |
| 18 | Awesome MCP Servers (Sagargupta16) | github.com/Sagargupta16/awesome-mcp-servers | hosted server under Marketing & Analytics | yaronbeen | live: PR #2337 merged 2026-12-30 17:46 UTC; README lists Fablo under Marketing & Analytics (Remote), linking https://fabloads.com/developers.md | 2026-12-31 | https://github.com/Sagargupta16/awesome-mcp-servers#marketing--analytics |
| 19 | Awesome Agent-Native Services | https://github.com/haoruilee/awesome-agent-native-services/pull/671 | Tool Access & Integration | yaronbeen | live, inclusion PR merged | 2026-12-31 | https://theagentnative.com/services/fablo/ |
| 20 | Grok Build | github.com/xai-org/plugin-marketplace | remote plugin, pinned official source | yaronbeen | submitted for review; catalog and generated index validated locally | 2027-01-01 | https://github.com/xai-org/plugin-marketplace/pull/3127 |
| 21 | Perplexity | https://pplx.ai/connector-form-submission | connector proposal | publisher | not submitted: company details and attestation required | 2026-12-30 | |
| 22 | Botdirectory.ai | https://github.com/elie222/botdirectory.ai | Buyer Question to Shot List prompt | yaronbeen | merged 2026-12-31, no official share link claimed | 2027-01-01 | https://github.com/elie222/botdirectory.ai/pull/629 |
| 23 | Awesome Grok Bot | https://github.com/RongleCat/awesome-grok-bot | Tutorial in EN, ZH, JA catalog | yaronbeen | submitted for review | 2026-12-31 | https://github.com/RongleCat/awesome-grok-bot/pull/57 |
| 24 | Awesome Grokbot Playbooks | https://github.com/sit-in/awesome-grokbot-playbooks | Community tutorial | yaronbeen | submitted for review | 2026-12-31 | https://github.com/sit-in/awesome-grokbot-playbooks/pull/33 |
| 25 | Awesome OpenClaw | https://github.com/Anil-matcha/awesome-openclaw | MCP recovery tutorial | yaronbeen | submitted for review | 2026-12-31 | https://github.com/Anil-matcha/awesome-openclaw/pull/12 |
| 26 | Awesome Muse Connectors | https://github.com/Anil-matcha/awesome-muse-connectors | Ad Opening Review workflow template, not a connector | yaronbeen | submitted for review | 2026-12-31 | https://github.com/Anil-matcha/awesome-muse-connectors/pull/16 |
| 27 | Grok Bot | https://grok.com/marketplace/submit-a-plugin | Hosted MCP | publisher | not submitted: in-app testing and publisher terms required | 2026-12-31 | [Setup](https://fabloads.com/blog/grok-bot-video-ads/) |
| 28 | ClawHub | https://clawhub.ai/skills/publish | Fablo Product Ad | publisher | CLI dry run only, not published | 2026-12-31 | [Source](openclaw/fablo-product-ad/SKILL.md) |
| 29 | Muse Connector Platform | https://platform.muse.ai/ | Existing cut retrieval proposal | publisher | not submitted: scoped permissions, business verification and reviewer test required | 2026-12-31 | [Guidelines](https://platform.muse.ai/docs) |
| 30 | Instinct | https://platform.instinct.com/ | Developer portal | publisher | sign-in required to check eligibility; no public listing claimed | 2026-12-31 | |

## Priority (Yaron, 2026-12-30)

1. Complete the existing OpenAI draft; Claude requires a separate eligibility review.
2. Glama claim (needs public domain proof for fabloads.com) and connector health.
3. Check open submissions before sending anything new.

One-command installer for Claude Code, Cursor, Codex and Antigravity: `installer/` (`npx -y @fabloads/mcp install`), drafted, not on npm yet (needs a person with npm access, see installer/README.md).

## Dev handoff: Glama domain proof (only if Yaron decides to claim)

- Now: `https://fabloads.com/mcp/.well-known/glama.json` and `https://fabloads.com/.well-known/glama.json` return 404. Nothing to build until the owner starts the claim.
- When Yaron starts the claim in Glama (signed in), Glama shows the file content. He passes it to the dev privately; it never goes into this repo or a PR description.
- Dev serves that content as static JSON at one of the two paths (same pattern as the OpenAI proof, Fablo PR #190). `/mcp/...` sits under the MCP route, so `/.well-known/glama.json` on the site is likely the smaller change. DNS TXT is the alternative.
- After the claim: add a Glama test profile (a test account that can sign in via OAuth), so health checks pass and tools are discovered. Owner action, not dev.

## Notes (2026-12-30)

- Keep sign-in details, identity checks and private reviewer access out of this public repository.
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
