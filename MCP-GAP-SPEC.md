# Fablo MCP: gap analysis against CreativeClaw and a spec for the next tools

Checked 2026-12-30. Sources: CreativeClaw's live server card (https://creativeclaw.co/.well-known/mcp.json, 56 tools listed; their docs say 57) and developers.md; Fablo's MCP code (`apps/web/src/lib/server/mcp/*-tools.ts`, 10 tools) and REST twin (`/api/v1`, OpenAPI 1.1.0).

**Everything in this file needs a developer** (apps/web MCP server, `@fablo/operations`, core). Nothing here is built.

## 1. The two designs

| | CreativeClaw | Fablo |
|---|---|---|
| Model | A media studio: the calling AI (Claude/ChatGPT) is the director and calls one generator per step (`generate_image`, `generate_video`, `trim_video`, `add_subtitles`, ...). | An ad agent: the calling AI hands the whole brief to Fablo's own agent (`send_message`), which plans, generates, checks and edits. |
| Tools | 56–57: generate (4), model discovery (4), HTML/templates (6), edit media (14), characters (5), film projects (5), brand themes (4), asset library (10), jobs/credits/feedback (5) | 10: chat (send, updates, stop), read (chats, brands, templates), files (upload, list, download), credits |
| Endpoints | `/mcp` and a ChatGPT-specific `/mcp/chatgpt` (native attachment import) | `/mcp` only |
| UI in chat | MCP Apps: media viewer, gallery, list viewer, theme editor, film preview, media picker | none (links to the chat and download links) |
| Async | job ids + `check_job` | cursor + `get_chat_updates` (long poll, 50 s) |
| Cost | `get_credits_balance` with an optional estimate, `purchase_credits`, `get_credits_link` | the agent states expected and max cost in its first reply; `get_credits` |

Copying the 57 tools would turn Fablo into a worse CreativeClaw. The gaps that matter are the ones that help an AI assistant **choose** Fablo, **trust** the cost, **show** the result and **steer** the agent without reading a long reply.

## 2. Gaps, ranked by adoption impact

| # | Gap | Why it matters for agents/directories | CreativeClaw equivalent | Proposal |
|---|---|---|---|---|
| 1 | No way to show results inside the chat | Claude/ChatGPT can't see Fablo's files; users must click out. Directory reviewers test "show me the ad". | MCP Apps media viewer, `show_media`, `load_image` | MCP App resource `ui://fablo/result.html` (video/image player for a chat's files) returned by `get_chat_updates` when files arrive; plus `get_preview` returning a small JPEG poster/frame as image content |
| 2 | No cost estimate before work starts | Agents and reviewers want "how much will this cost?" without spending. Today paid work starts at once. | `get_credits_balance` with estimate | `estimate_ad` (free): input = the same brief/templateId/length/format; output = expected credits, max credits, what it would make. Uses the planner without launching jobs. Owner said approve-before-spend flow is **not now**: ship the read-only estimate only. |
| 3 | No discovery of what Fablo can make | Assistants pick tools from names/descriptions; "list_templates" alone doesn't say formats, styles, lengths, languages. | `find_workflows`, `get_workflow`, `list_models` | `list_formats` (free): ad formats and styles (UGC, animated styles, product, presenter, static sizes), aspect ratios, max lengths, languages, what each needs as input, with a gallery/showcase URL each. Generated from the same catalog as templates. |
| 4 | No real example outputs for an agent to show | "Show me what Fablo made for others" sells; the site has showcases but no tool. | examples catalog via skill | `list_examples` (free): curated public example ads (title, format, video/poster URL, the brief that made it). Only real Fablo outputs with rights cleared; placeholder until a human curates them. |
| 5 | ChatGPT-specific endpoint | ChatGPT attachments arrive as file references, not uploadable bytes; CreativeClaw exposes `import_chatgpt_media` on `/mcp/chatgpt`. Today a ChatGPT user can't attach a product photo. | `/mcp/chatgpt` + `import_chatgpt_media` | `/mcp/chatgpt` (same tools + `import_attachment` taking the ChatGPT file id/URL, copying into the user's files and returning a fileKey). Check OpenAI's current file-param spec first. |
| 6 | Brand creation from a URL as a tool | "Make ads for example.com" is the first thing agents do; today it only works implicitly inside a chat. | brand themes tools | `create_brand` (free or cheap): website URL → starts brand research, returns brandId + status; `get_brand` returns the brand kit summary and `## Ad rules`. |
| 7 | Structured reply | Agents parse a long `agentReply`. Questions/options from Fablo's agent should be machine-readable. | elicitation via MCP Apps | add optional `question: {text, options[]}` and `plan: {items[], expectedCredits, maxCredits}` fields to send_message/get_chat_updates output (additive, safe for blue/green). |
| 8 | Feedback channel | Directory reviewers and agents report bad results. | `submit_feedback` | `submit_feedback` (free): chatId, rating, text → stored for the team. |
| 9 | Buy credits link | Agents hit 0 balance and have nothing to offer. | `get_credits_link`, `purchase_credits` | `get_credits` already says "Settings → Billing"; add a `topUpUrl` field (deep link to billing, user pays in the browser). No in-chat purchase. |
| 10 | Tool descriptions for discovery | Directory search and model routing read descriptions; ours are correct but don't say "video ad", "UGC", "Meta", "TikTok". | keyword-rich descriptions | Rewrite `send_message`'s description first line to name the outcomes ("Make finished video ads, UGC ads, animated ads, product videos and static ads for TikTok, Reels, Shorts and Meta..."), keep the rest. Server `instructions`: first 512 chars self-contained (Codex reads them). |

Not proposed (wrong fit for an ad agent): raw `generate_image`/`generate_video` with model choice, `upscale_*`, `trim_video` etc. as separate tools, film-project CRUD, voice cloning. Fablo's agent does those inside a chat; exposing them would bypass the planning and checks that are the product.

## 3. Specs (for the dev)

All tools follow the existing pattern: an `operation` in `@fablo/operations`, an MCP tool in `apps/web/src/lib/server/mcp/`, the same REST endpoint in `/api/v1` (the drift test `apps/web/test/unit/rest-mcp-drift.test.ts` enforces parity), annotations (readOnly/destructive/idempotent/openWorld). Outputs only gain optional fields (blue/green rule in AGENTS.md).

### estimate_ad (read-only, free)
- Input: `text` (the brief, same rules as send_message), optional `templateId`, `brandId`, `fileKeys`.
- Output: `{ makes: string[], expectedCredits: number, maxCredits: number, assumptions: string[], note }`.
- Behaviour: runs the planner/pricing (`media pricing` path) without creating a chat or jobs; never charges. If the planner needs a chat turn (LLM cost), cap it and say so; if it can't be done cheaply, return the template's typical range instead (from template metadata) and label it "typical".
- Limit: counts toward `mcp_call`, not `mcp_turn`.

### list_formats (read-only, free)
- Output: `{ formats: [{ id, name, kind: "video"|"static", styles: string[], aspects: string[], maxSeconds?: number, inputs: string[], exampleUrl?: string }], languagesNote, galleryUrl }`.
- Source: the template catalog families + a small hand-kept list in contracts; drift-tested against `apps/web/src/lib/templates/catalog.json`.

### list_examples (read-only, free)
- Output: `{ examples: [{ title, format, aspect, posterUrl, videoUrl?, brief, templateId? }] }` from a curated JSON in R2 (human uploads; rights cleared). Empty list until curated: never invented.

### get_preview (read-only)
- Input: `fileKey`. Output: image content (JPEG ≤ 200 KB): the poster frame of a video or a resized image, so the assistant can **see** the result and describe it. Uses the existing previews service.

### MCP App result viewer
- Resource `ui://fablo/result.html` (`text/html;profile=mcp-app`), declared via the MCP Apps extension (Claude supports MCP Apps per its Sept 2026 changelog). `get_chat_updates` adds `_meta.ui.resourceUri` when `files` is non-empty. The page plays short-lived download links. Needs CSP review.

### /mcp/chatgpt + import_attachment
- Same toolkit plus `import_attachment({ fileId | url, name })` → `{ fileKey }`. Size/type rules of `create_upload`. Only on the ChatGPT path.

### create_brand / get_brand
- `create_brand({ website, name? })` → `{ brandId, status: "researching" }` (starts the research subagent; cost: whatever brand research costs today, stated); `get_brand({ brandId })` → summary, products, `adRules[]`.

### submit_feedback (free)
- `{ chatId?, rating: 1-5, text }` → stored; rate-limited.

### Output additions (no new tool)
- `send_message` / `get_chat_updates`: optional `question`, optional `plan`; `get_credits`: optional `topUpUrl`.

## 4. Order

1. Tool descriptions + server instructions (#10): an hour, biggest discovery win, no new surface.
2. `list_formats` + `estimate_ad` (#3, #2): what reviewers and agents ask first.
3. `get_preview` + MCP App viewer (#1): makes results visible in Claude/ChatGPT.
4. `/mcp/chatgpt` + `import_attachment` (#5): before the ChatGPT directory review.
5. `create_brand`/`get_brand`, `submit_feedback`, structured fields, `list_examples` when examples are curated.

Update the agent files (apps/site/src/lib/agents/facts.ts `TOOLS`) with each new tool: the drift test fails until you do.
