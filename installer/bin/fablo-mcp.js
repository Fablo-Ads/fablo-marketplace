#!/usr/bin/env node
'use strict';
// npx -y @fabloads/mcp install: adds the remote Fablo MCP (OAuth in the browser, no key) and the Fablo skills
// to every supported agent that is installed. Merges into existing configs, never overwrites another entry.
const fs = require('fs');
const path = require('path');
const os = require('os');

const URL = 'https://fabloads.com/mcp';
const KEY = 'fabloads';
const MARKER = '.fablo-managed';
const home = () => process.env.FABLO_HOME || os.homedir();
const exists = (p) => fs.existsSync(p);

// Each target: where the app keeps its user-level MCP config, how a remote server is written there, and how to tell it is installed.
const targets = () => {
  const h = home();
  return [
    { name: 'Claude Code', file: path.join(h, '.claude.json'), probe: [path.join(h, '.claude')], entry: { type: 'http', url: URL }, next: 'In Claude Code type /mcp, pick fabloads, choose Authenticate.' },
    { name: 'Cursor', file: path.join(h, '.cursor', 'mcp.json'), entry: { url: URL }, next: 'Restart Cursor, then sign in to Fablo when asked.' },
    { name: 'Google Antigravity', file: path.join(h, '.gemini', 'config', 'mcp_config.json'), probe: [path.join(h, '.gemini', 'config'), path.join(h, '.gemini', 'antigravity')], entry: { serverUrl: URL }, next: 'Refresh MCP Servers in Antigravity and click Authenticate next to fabloads.' },
    { name: 'Codex', file: path.join(h, '.codex', 'config.toml'), toml: true, next: 'Run codex mcp login fabloads (or start Codex and sign in when asked).' },
  ];
};

const skillDirs = () => {
  const h = home();
  return [
    { name: 'Claude Code skills', root: path.join(h, '.claude'), dir: path.join(h, '.claude', 'skills') },
    { name: 'Agents skills (Codex, Cursor)', root: path.join(h, '.agents'), dir: path.join(h, '.agents', 'skills') },
    { name: 'Antigravity skills', root: path.join(h, '.gemini', 'config'), dir: path.join(h, '.gemini', 'config', 'skills') },
  ];
};

function installed(t) {
  return [path.dirname(t.file), ...(t.probe || [])].filter((p) => p !== home()).some(exists) || exists(t.file);
}

function addJson(t, dry) {
  let cfg = {};
  if (exists(t.file)) {
    try { cfg = JSON.parse(fs.readFileSync(t.file, 'utf8').trim() || '{}'); } catch { return 'skipped: config is not valid JSON'; }
    if (!cfg || typeof cfg !== 'object' || Array.isArray(cfg)) return 'skipped: config is not a JSON object';
  }
  cfg.mcpServers = cfg.mcpServers || {};
  if (typeof cfg.mcpServers !== 'object' || Array.isArray(cfg.mcpServers)) return 'skipped: mcpServers is not an object';
  if (cfg.mcpServers[KEY]) return 'already set up';
  cfg.mcpServers[KEY] = t.entry;
  if (!dry) { fs.mkdirSync(path.dirname(t.file), { recursive: true }); fs.writeFileSync(t.file, `${JSON.stringify(cfg, null, 2)}\n`); }
  return 'configured';
}

function addToml(t, dry) {
  const text = exists(t.file) ? fs.readFileSync(t.file, 'utf8') : '';
  if (/^\[mcp_servers\.fabloads\]/m.test(text)) return 'already set up';
  const block = `${text && !text.endsWith('\n') ? '\n' : ''}${text ? '\n' : ''}[mcp_servers.${KEY}]\nurl = "${URL}"\n`;
  if (!dry) { fs.mkdirSync(path.dirname(t.file), { recursive: true }); fs.appendFileSync(t.file, block); }
  return 'configured';
}

function copySkills(s, dry) {
  if (!exists(s.root)) return 'not found';
  const src = path.join(__dirname, '..', 'skills');
  if (!exists(src)) return 'skills not bundled';
  const done = [];
  for (const name of fs.readdirSync(src)) {
    const to = path.join(s.dir, name);
    if (exists(to) && !exists(path.join(to, MARKER))) { done.push(`${name} kept (your own copy)`); continue; }
    if (!dry) {
      fs.rmSync(to, { recursive: true, force: true });
      fs.mkdirSync(s.dir, { recursive: true });
      fs.cpSync(path.join(src, name), to, { recursive: true });
      fs.writeFileSync(path.join(to, MARKER), 'Installed by @fabloads/mcp; reinstalling replaces this folder.\n');
    }
    done.push(name);
  }
  return `installed ${done.length}: ${done.join(', ')}`;
}

function removeAll(dry) {
  for (const t of targets()) {
    if (!exists(t.file)) continue;
    if (t.toml) {
      const text = fs.readFileSync(t.file, 'utf8');
      const out = text.replace(/\n?\[mcp_servers\.fabloads\]\n(?:(?!\[)[^\n]*\n?)*/m, '\n');
      if (out !== text) { if (!dry) fs.writeFileSync(t.file, out); console.log(`  - ${t.name}: removed`); }
      continue;
    }
    try {
      const cfg = JSON.parse(fs.readFileSync(t.file, 'utf8'));
      if (cfg.mcpServers && cfg.mcpServers[KEY]) { delete cfg.mcpServers[KEY]; if (!dry) fs.writeFileSync(t.file, `${JSON.stringify(cfg, null, 2)}\n`); console.log(`  - ${t.name}: removed`); }
    } catch {}
  }
  for (const s of skillDirs()) {
    if (!exists(s.dir)) continue;
    for (const name of fs.readdirSync(s.dir)) if (exists(path.join(s.dir, name, MARKER))) { if (!dry) fs.rmSync(path.join(s.dir, name), { recursive: true, force: true }); console.log(`  - ${s.name}: removed ${name}`); }
  }
}

function main(argv) {
  const cmd = argv.find((a) => !a.startsWith('-')) || 'help';
  const dry = argv.includes('--dry-run');
  if (cmd === 'install') {
    console.log(`Fablo MCP (${URL})${dry ? ' [dry run]' : ''}`);
    const next = [];
    for (const t of targets()) {
      const status = installed(t) ? (t.toml ? addToml(t, dry) : addJson(t, dry)) : 'not found';
      console.log(`  ${status === 'configured' ? '✓' : '·'} ${t.name}: ${status}`);
      if (status === 'configured' || status === 'already set up') next.push(`  ${t.name}: ${t.next}`);
    }
    console.log('Skills');
    for (const s of skillDirs()) console.log(`  · ${s.name}: ${copySkills(s, dry)}`);
    console.log(next.length ? `\nNext, sign in to Fablo once per app:\n${next.join('\n')}` : '\nNo supported app found. Setup for every client: https://fabloads.com/how-to-connect/');
    console.log('Claude (web/desktop) and ChatGPT: add the connector in the app, steps at https://fabloads.com/how-to-connect/');
    return 0;
  }
  if (cmd === 'uninstall') { removeAll(dry); return 0; }
  console.log('Usage: npx -y @fabloads/mcp install [--dry-run]\n       npx -y @fabloads/mcp uninstall');
  return cmd === 'help' ? 0 : 1;
}

if (require.main === module) process.exitCode = main(process.argv.slice(2));
module.exports = { main };
