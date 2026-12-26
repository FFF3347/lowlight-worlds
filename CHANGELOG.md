# Changelog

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
