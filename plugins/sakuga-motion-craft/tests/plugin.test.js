import { describe, expect, test } from 'bun:test';
import { mkdtempSync, rmSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { loadDrivers, computeBallistics, auditMotionSource, scaffoldComponent } from '../bin/cli.js';

describe('sakuga-motion-craft-plugin', () => {
  test('loads all 4 cultural drivers', () => {
    const drivers = loadDrivers();
    expect(drivers.map((d) => d.id)).toEqual(['anime', 'arabic-geo', 'pop-comic', 'retro-arcade']);
  });

  test('computes ballistics gravity and 9 parabola samples', () => {
    const res = computeBallistics(80, 0.8, 0.5);
    expect(res.gravity).toBe(1000);
    expect(res.samples).toHaveLength(9);
    expect(res.samples[4].y).toBe(-80);
    expect(res.bounces[0].apex).toBe(20);
  });

  test('auditor flags setTimeout and passes clean sakuga code', () => {
    const bad = auditMotionSource('setTimeout(() => {}, 100); fx.define("sakuga-x", X);');
    expect(bad.ok).toBe(false);
    expect(bad.issues.length).toBeGreaterThanOrEqual(1);

    const good = auditMotionSource('// >>> sakuga core\n// <<< sakuga core\nlater(100, () => {});');
    expect(good.ok).toBe(true);
  });

  test('scaffolds a standalone component with arabic-geo driver', () => {
    const tmp = mkdtempSync(join(tmpdir(), 'skp-'));
    try {
      const out = scaffoldComponent('star-cta', 'arabic-geo', tmp);
      expect(out.tag).toBe('sakuga-star-cta');
      expect(existsSync(join(out.dir, 'star-cta.js'))).toBe(true);
      expect(existsSync(join(out.dir, 'index.html'))).toBe(true);
    } finally {
      rmSync(tmp, { recursive: true, force: true });
    }
  });
});
