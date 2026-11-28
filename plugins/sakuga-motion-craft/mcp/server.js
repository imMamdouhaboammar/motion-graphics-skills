#!/usr/bin/env bun
import { readFileSync } from 'node:fs';
import { loadDrivers, computeBallistics, auditMotionSource, scaffoldComponent } from '../bin/cli.js';

const TOOLS = [
  {
    name: 'sakuga_list_drivers',
    description: 'List available cultural and visual motion drivers (anime, arabic-geo, retro-arcade, pop-comic) with --sk-* CSS variables and SFX presets.',
    inputSchema: { type: 'object', properties: {} }
  },
  {
    name: 'sakuga_compute_ballistics',
    description: 'Compute gravity g = 8h/T^2, 9-point linear-sampled parabola keyframes, coupled contact shadow scale, and restitution bounce series.',
    inputSchema: {
      type: 'object',
      properties: {
        apex: { type: 'number', description: 'Jump apex height in SVG/CSS units' },
        airtime: { type: 'number', description: 'Total airtime in seconds' },
        restitution: { type: 'number', description: 'Coefficient of restitution (default 0.55)' }
      },
      required: ['apex', 'airtime']
    }
  },
  {
    name: 'sakuga_scaffold_component',
    description: 'Scaffold a standalone <sakuga-*> custom element with core.js stamped and a cultural driver applied.',
    inputSchema: {
      type: 'object',
      properties: {
        name: { type: 'string', description: 'Component slug (e.g. promo-badge)' },
        driver: { type: 'string', description: 'Driver id: anime | arabic-geo | retro-arcade | pop-comic' },
        outDir: { type: 'string', description: 'Target parent directory' }
      },
      required: ['name']
    }
  },
  {
    name: 'sakuga_audit_motion',
    description: 'Audit a Sakuga component JS file for motion anti-patterns (setTimeout, missing core markers).',
    inputSchema: {
      type: 'object',
      properties: {
        filePath: { type: 'string', description: 'Absolute path to component JS file' }
      },
      required: ['filePath']
    }
  }
];

function respond(id, result) {
  process.stdout.write(JSON.stringify({ jsonrpc: '2.0', id, result }) + '\n');
}

function respondError(id, code, message) {
  process.stdout.write(JSON.stringify({ jsonrpc: '2.0', id, error: { code, message } }) + '\n');
}

let buf = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => {
  buf += chunk;
  const lines = buf.split('\n');
  buf = lines.pop() ?? '';
  for (const line of lines) {
    if (!line.trim()) continue;
    let msg;
    try { msg = JSON.parse(line); } catch { continue; }
    const { id, method, params } = msg;
    if (method === 'initialize') {
      respond(id, {
        protocolVersion: '2024-11-05',
        capabilities: { tools: {} },
        serverInfo: { name: 'sakuga-motion-craft', version: '0.0.1' }
      });
    } else if (method === 'notifications/initialized') {
      // no-op
    } else if (method === 'tools/list') {
      respond(id, { tools: TOOLS });
    } else if (method === 'tools/call') {
      const name = params?.name;
      const args = params?.arguments || {};
      try {
        let out;
        if (name === 'sakuga_list_drivers') out = loadDrivers();
        else if (name === 'sakuga_compute_ballistics') out = computeBallistics(Number(args.apex), Number(args.airtime), args.restitution ?? 0.55);
        else if (name === 'sakuga_scaffold_component') out = scaffoldComponent(String(args.name), args.driver || 'anime', args.outDir || process.cwd());
        else if (name === 'sakuga_audit_motion') out = auditMotionSource(readFileSync(String(args.filePath), 'utf8'));
        else return respondError(id, -32601, `Unknown tool: ${name}`);
        respond(id, { content: [{ type: 'text', text: JSON.stringify(out, null, 2) }] });
      } catch (err) {
        respondError(id, -32000, err?.message || String(err));
      }
    } else if (id !== undefined) {
      respondError(id, -32601, `Method not found: ${method}`);
    }
  }
});
