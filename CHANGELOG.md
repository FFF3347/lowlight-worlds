# Changelog

## 2.2.0 — 2026-12-26 (preview, stacked on PR #4 / 2.1.0 aplats sombres)

- Real constellations in the sky of all 13 worlds: 12 constellations, 80 bright stars and 74 connecting lines placed from real J2000 right-ascension/declination coordinates (Grande Ourse, Cassiopée, Orion, Cygne, Lyre, Aigle, Taureau et Pléiades, Gémeaux, Lion, Pégase, Scorpion, Croix du Sud). Star brightness follows apparent magnitude; lines fade near the sun direction so bright/day worlds stay readable.
- Names listed in the menu footer and in an on-screen legend during flight (the raymarched shader has no text HUD, so labels are not projected onto the sky).
- Implementation: unrolled GLSL injected through the existing orbitalWorldCode edits (no dynamic array indexing, Safari-safe), per-constellation bounding-cone early-out, zero extra texture fetches, about 11 KB added. DATA.base patch offsets untouched.
- 2.1.0 dark aplats, 2.0.4 sharp ship, -10% sensitivity and iOS audio preserved.
- Large V2.2.0 · CONSTELLATIONS badge on the menu.
- Draft preview only: no merge without Fred's iPhone validation.

## 2.1.0 — 2026-12-26 (preview, based on main after PR #3 merge / 2.0.4)

- Lot A visible: organic materials in dark flat aplats across all 13 worlds — bark striations on steep slopes, dark forest-floor soil with leaf-litter flecks on flat low ground, deep forest shadow patches, wet mud at low altitude, and posterized dark rock strata. Stylized procedural shading only: no photos, no external assets, no embedded engine (MapSynth-inspired principles only, MPL-2.0; nothing copied).
- Reuses the existing noise fields and masks: zero extra texture fetches, about 1.2 KB added.
- Post-processing untouched: ship stays sharp (no temporal history on ship pixels), -10% steering sensitivity and iOS audio unlock from 2.0.4 preserved. Vignette/grain/visor-rain deferred.
- Large green V2.1.0 · APLATS SOMBRES badge on the menu so the tested version is unmistakable.
- Draft preview only: no merge without Fred's iPhone validation.

## Unreleased

- Added an Infinigen single-rock prototype for CANYON, with OBJ conversion, a standalone WebGL2 viewer, tests, generated previews and a published demo page. The game renderer is unchanged.

## 2.0.4 — 2026-12-26

- Ship pixels no longer use the 90% temporal history mix that smeared the ship; background reprojection kept at 75%.
- Raised the internal render budget (1.3M to 1.9M pixels) and the adaptive quality floor (0.45 to 0.62) to reduce upscale blur.
- Stronger final sharpening, lighter bloom and vignette.
- Large visible V2.0.4 badge on the menu so the tested version is unmistakable.

## 2.0.3 — 2026-12-26

- Removed the full-screen radial motion blur and chromatic aberration so the ship stays sharp.
- Confined the remaining speed lines to the outer screen area, away from the ship.

## 2.0.2 — 2026-12-25

- Reduced steering sensitivity by 10% across touch, keyboard, pointer and gamepad controls.
- Fixed silent audio on iOS by resuming the AudioContext on user engagement, adding the WebKit fallback and an unlock buffer.
- Halved the motion blur, chromatic aberration and speed-line effects around the ship.

## 2.0.0 — 2026-11-29

- Consolidated 13 selectable universes into LOWLIGHT – WORLDS.
- Added Child, Normal, Expert and Free Exploration game modes.
- Procedural audio themes and per-world records.
- Kept the original game in `original/index.html`.
- Retained the upstream MIT license.

### Known limitations

Worlds currently share flight controls and a common topographic engine. CYBERCITY does not yet have dedicated buildings, DEEP SPACE is not yet a fully free-flight asteroid simulation, and ABYSS is not yet a submarine game. WebGL and music have not yet been validated in every browser.
