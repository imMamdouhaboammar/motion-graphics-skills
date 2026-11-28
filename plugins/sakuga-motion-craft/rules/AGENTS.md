# Sakuga Motion Craft Plugin Rules

- **Deterministic Clock**: Always use `later(ms, fn)` on the shared `SakugaFX` clock; never use `setTimeout` inside Sakuga components.
- **Shrink, Never Fade**: Canvas effects leave by shrinking or thinning, never by fading opacity.
- **One Transform Owner**: Nest `translateX -> translateY -> rotate -> scale` rather than mixing transforms on one group.
- **Volume-Preserving Squash**: Use `preserve ≈ 0.55` for organic mascots and `0.2` for rigid/pixel geometry.
- **Accessible & Reduced-Motion Safe**: Keep native interactive elements (`<button>`, `<input>`) inside Shadow DOM and ensure state transitions work when `prefers-reduced-motion: reduce` is active.
- **Visual Verification**: Inspect key frames with `look.mjs` before marking any component done.
