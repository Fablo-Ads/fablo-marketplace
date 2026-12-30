'use strict';
const { test } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { execFileSync } = require('child_process');

const bin = path.join(__dirname, '..', 'bin', 'fablo-mcp.js');
const run = (h, ...args) => execFileSync('node', [bin, ...args], { env: { ...process.env, FABLO_HOME: h }, encoding: 'utf8' });

test('install merges into existing configs, is idempotent, and uninstall removes only Fablo', () => {
  const h = fs.mkdtempSync(path.join(os.tmpdir(), 'fablo-'));
  fs.mkdirSync(path.join(h, '.claude', 'skills', 'fablo-ugc-ad'), { recursive: true });
  fs.writeFileSync(path.join(h, '.claude', 'skills', 'fablo-ugc-ad', 'SKILL.md'), 'mine');
  fs.writeFileSync(path.join(h, '.claude.json'), JSON.stringify({ mcpServers: { other: { url: 'x' } }, keep: 1 }));
  fs.mkdirSync(path.join(h, '.cursor'));
  fs.mkdirSync(path.join(h, '.codex'));
  fs.writeFileSync(path.join(h, '.codex', 'config.toml'), 'model = "o3"\n\n[mcp_servers.other]\nurl = "y"\n');
  fs.mkdirSync(path.join(h, '.gemini', 'config'), { recursive: true });

  run(h, 'install');
  const claude = JSON.parse(fs.readFileSync(path.join(h, '.claude.json')));
  assert.deepStrictEqual(claude.mcpServers.fabloads, { type: 'http', url: 'https://fabloads.com/mcp' });
  assert.strictEqual(claude.keep, 1);
  assert.ok(claude.mcpServers.other);
  assert.deepStrictEqual(JSON.parse(fs.readFileSync(path.join(h, '.cursor', 'mcp.json'))).mcpServers.fabloads, { url: 'https://fabloads.com/mcp' });
  assert.deepStrictEqual(JSON.parse(fs.readFileSync(path.join(h, '.gemini', 'config', 'mcp_config.json'))).mcpServers.fabloads, { serverUrl: 'https://fabloads.com/mcp' });
  const toml = fs.readFileSync(path.join(h, '.codex', 'config.toml'), 'utf8');
  assert.match(toml, /\[mcp_servers\.fabloads\]\nurl = "https:\/\/fabloads\.com\/mcp"/);
  assert.strictEqual(fs.readFileSync(path.join(h, '.claude', 'skills', 'fablo-ugc-ad', 'SKILL.md'), 'utf8'), 'mine');

  run(h, 'install');
  assert.strictEqual(fs.readFileSync(path.join(h, '.codex', 'config.toml'), 'utf8'), toml);

  run(h, 'uninstall');
  assert.ok(!JSON.parse(fs.readFileSync(path.join(h, '.claude.json'))).mcpServers.fabloads);
  const after = fs.readFileSync(path.join(h, '.codex', 'config.toml'), 'utf8');
  assert.doesNotMatch(after, /fabloads/);
  assert.match(after, /\[mcp_servers\.other\]\nurl = "y"/);
  assert.strictEqual(fs.readFileSync(path.join(h, '.claude', 'skills', 'fablo-ugc-ad', 'SKILL.md'), 'utf8'), 'mine');
});

test('apps that are not installed are left alone', () => {
  const h = fs.mkdtempSync(path.join(os.tmpdir(), 'fablo-'));
  const out = run(h, 'install');
  assert.match(out, /No supported app found/);
  assert.deepStrictEqual(fs.readdirSync(h), []);
});
