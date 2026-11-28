# Sakuga Motion Craft Plugin

Multi-host plugin (**Claude Code**, **Antigravity**, **Codex**) for physics-driven UI controls, mascots, and SVG stories across any cultural aesthetic.

## Contents

- **Manifests**: `plugin.json` (Antigravity), `.claude-plugin/plugin.json` (Claude), `.codex-plugin/plugin.json` (Codex)
- **CLI (`bin/cli.js` / `sakuga-craft`)**: `drivers`, `physics`, `scaffold`, `audit`
- **MCP Server (`mcp/server.js`)**: `sakuga_list_drivers`, `sakuga_compute_ballistics`, `sakuga_scaffold_component`, `sakuga_audit_motion`
- **Drivers (`drivers/`)**: `anime`, `arabic-geo`, `retro-arcade`, `pop-comic`
- **Sub-agent (`agents/motion-director/AGENT.md`)**: Motion Director specialist
- **Rules & Hooks (`rules/AGENTS.md`, `hooks/motion-guard.js`)**: enforces `later()`, shrink-not-fade, nested transform owners
- **Skills (`skills/sakuga-motion-craft`)**: symlinked to `~/.agents/skills/sakuga-motion-craft`

## Quick Test

```sh
bun test
bun run bin/cli.js drivers
bun run bin/cli.js physics 80 0.8
```
