#!/usr/bin/env bun
// PreToolUse motion guard: warns if a sakuga-* component edit introduces setTimeout( instead of later(.
let input = '';
for await (const chunk of process.stdin) input += chunk;

try {
  const payload = JSON.parse(input || '{}');
  const toolInput = payload.tool_input || payload.input || {};
  const path = String(toolInput.Path || toolInput.path || toolInput.file_path || '');
  const content = String(toolInput.Content || toolInput.Replacement || toolInput.content || toolInput.new_string || '');

  if (/(sakuga|mascot|hold-button|claude-code).*\.(js|html)$/i.test(path) && /\bsetTimeout\s*\(/.test(content)) {
    console.log(JSON.stringify({
      decision: 'allow',
      systemMessage: 'Sakuga Motion Guard: detected setTimeout() in a Sakuga component. Prefer SakugaFX.later(ms, fn) so look.mjs can step frames deterministically.'
    }));
    process.exit(0);
  }
} catch {
  // Never block on malformed hook input
}
console.log(JSON.stringify({ decision: 'allow' }));
