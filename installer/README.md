# @fabloads/mcp (draft, not on npm yet)

One command adds Fablo to the AI coding tools on your computer:

```bash
npx -y @fabloads/mcp install
```

It finds Claude Code, Cursor, Codex and Google Antigravity, adds the remote Fablo MCP server
(`https://fabloads.com/mcp`, Streamable HTTP, sign-in with your Fablo account in the browser, no API key) to each one's
user config, and copies the 10 Fablo skills (UGC ad, animated ad, product video, AI presenter, static ads, ad remake,
hook variations, edit, VSL, setup) where each tool loads skills. Then sign in once per app.

| App | Config it edits | Entry |
|---|---|---|
| Claude Code | `~/.claude.json` | `mcpServers.fabloads = {type: "http", url}` |
| Cursor | `~/.cursor/mcp.json` | `mcpServers.fabloads = {url}` |
| Google Antigravity | `~/.gemini/config/mcp_config.json` | `mcpServers.fabloads = {serverUrl}` |
| Codex | `~/.codex/config.toml` | `[mcp_servers.fabloads] url = ...` |

Skills go to `~/.claude/skills`, `~/.agents/skills` (Codex, Cursor) and `~/.gemini/config/skills`.

- Only apps that are installed are touched; existing entries and other servers are kept; invalid JSON is skipped, not rewritten.
- A skill folder you made yourself with the same name is kept. Folders the installer wrote carry `.fablo-managed`.
- `--dry-run` prints what it would do. `npx -y @fabloads/mcp uninstall` removes only what it added.
- Claude (web and desktop) and ChatGPT use connectors instead: https://fabloads.com/how-to-connect/

## Release (needs a person with npm access)

1. Create the npm org/scope `fabloads` (or pick another free name; `@fablo/mcp`, `fablo-mcp`, `@fabloads/mcp` and `fabloads` were all unclaimed on 2026-12-30).
2. `cd installer && npm test && npm pack --dry-run` (prepack copies `../plugins/fablo/skills` and the LICENSE in).
3. `npm publish --access public` with 2FA.
4. Then add the command to https://fabloads.com/how-to-connect/ (`apps/site/src/lib/agents/facts.ts`, `CLIENTS`) and the listings.

Not tested against the real apps yet: the file formats follow each vendor's docs (checked 2026-12-30) and the tests run
against a temporary home folder.
