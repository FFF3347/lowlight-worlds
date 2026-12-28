# Changelog

## 2.4.1 — soutien PayPal (draft PR, awaiting Fred's validation en mobilité; not merged)

- Discreet **♥ Soutenir via PayPal** link at the bottom of the pause menu's Sortie tab (below Reprendre / Recommencer / Retour aux mondes), with the note « Facultatif. Le jeu reste gratuit. » Opens https://www.paypal.com/qrcodes/managed/1e6bf19e-b7ea-45c5-89d6-62e0c1f92a93?utm_source=consweb_more in a new tab (`target="_blank"`, `rel="noopener noreferrer"`); the game stays paused behind it.
- Reachable by touch, keyboard (visible focus ring) and gamepad navigation (focusables now include the link, A validates).
- Badge V2.4.1 · ♥ SOUTIEN PAYPAL on the menu, V2.4.1 · ♥ SOUTIEN in the pause header, so the preview is unmistakable. No gameplay change.

## 2.4.1 — 2026-12-28 (merged into `main`, PR #7)

- Gamepad Start/Menu button (standard mapping index 9) opens and closes the full-screen pause menu in flight. Polled inside the game iframe where the pad is already read for steering, rising-edge only, so it works both flying and with the menu open; the parent UI is notified on open and on resume (resume notification added).
- Full gamepad navigation of the pause menu: D-pad / left stick move focus (visible green focus ring), A validates, B resumes, LB/RB switch tabs (Monde / Contrôles / Réglages / Sortie), left/right adjusts sliders in Réglages.
- Wording: « Tactile · En mobilité » and « plus fluide en mobilité » replace device-specific mentions, per Fred's rule for all productions.
- Badge V2.4.1 · MENU PAUSE START MANETTE on the menu.

## 2.4.0 — 2026-12-28 (merged into `main` with PR #7)

- Full-screen pause menu over the frozen scene (structure inspired by Shift Riot, original LOWLIGHT design/texts; nothing copied): dark translucent overlay with backdrop blur, tabs Monde / Contrôles / Réglages / Sortie, and a permanent bottom action bar with Reprendre highlighted, plus Recommencer and Mondes.
- Monde tab: current world, material, flight mode, live session summary (score, gates, streak/best streak, flight time, oxygen, boost, state, record) and the constellation closest to the current view direction (Pau sky, unmirrored).
- Réglages tab, applied live and persisted in localStorage: music volume (lunar/martian bus), sound-effects volume (engine wind/oscillator and gate/impact chimes), steering sensitivity 50–150 % (100 % = the validated 2.0.2 setting, touch/keyboard/pointer/gamepad) and image quality Auto / Fluidité / Beauté (internal pixel budget + adaptive factor).
- Opening: touch Ⅱ button, P or Escape in game, or the Ⅱ Pause button; P/Escape or Reprendre resumes. The engine's existing pause flag freezes the scene (dt=0) and suspends audio; touch controls hide while paused. Escape no longer exits straight to the world menu — Sortie tab / Mondes button does.
- Large V2.4.0 · MENU PAUSE badge on the menu. Sharp ship, organic materials and readable constellations untouched; zero extra texture fetches.

## 2.3.0 — 2026-12-27 (merged into `main`, PR #6)

- Lot E finition, idée Vivier MapSynth : organic materials are no longer one generic recipe for all 13 worlds. Each world now has its own preset — seed (pattern offset), bark / soil / mud / rock dark-aplat tints, strata band count, bark frequency, mud altitude and blend weight (Moon ash bark, Mars rust mud, Europa blue ice, Io sulfur, Titan methane mud, Pandora violet-teal, Canyon orange strata, …). The material is blended over the world's own colour instead of overwriting it, so each destination keeps its identity under the dark aplats.
- New dark vein/root lines on slopes and soil, posterized grain kept; stylized procedural shading only, no photos, no external assets, nothing copied from MapSynth (principles only).
- Performance budget unchanged: the GLSL reuses the already-computed noise fields (f, t, s) — zero extra texture fetches, same post-processing. Sharp ship (no temporal smear on ship pixels, 2.0.4) and readable Pau-sky constellations (2.2.1, unmirrored) untouched.
- Menu: large V2.3.0 · MATIÈRES ORGANIQUES badge, and each world card names its material (« Matière : … ») so the preset is checkable before takeoff.

## 2.2.1 — 2026-12-26 (merged into `main`, PR #5 stacked on PR #4 / 2.1.0 aplats sombres)

- Constellations made recognizable after Fred's doubt en mobilité (points only, no readable shapes): the 2.2.0 shapes were mirrored (x/z reflection in the RA/Dec conversion) and the celestial pole sat at the zenith, so figures were reversed and mostly overhead.
- Fixed handedness of all 80 stars / 74 lines / 12 centres, and oriented the celestial sphere like the real sky over Pau (latitude 43.3°) on a 26 December evening: Grande Ourse north-east, Cassiopée north-west high, Orion south-east, Taureau near the zenith, Lion rising east-north-east; Scorpion and Croix du Sud below the horizon, as in reality. Angular scale stays real.
- Lines are now clearly visible (valid smoothstep order, wider cyan core + halo, stronger output), constellation stars are brighter with a halo, and procedural background stars are dimmed (star^3) so the figures stand out.
- Names are projected onto the sky in flight (small ✦ pills following each constellation centre, hidden below the horizon or off-screen); the static bottom legend that overlapped the joystick/boost is replaced by a compact top-centre orientation hint.
- Large V2.2.1 · CONSTELLATIONS LISIBLES badge on the menu.
- Validated by Fred en mobilité and merged into `main` on 2026-12-26 (PR #5, after PR #4), together with the documentation update; published on GitHub Pages.

## 2.2.0 — 2026-12-26 (intermediate step, superseded the same day by 2.2.1; merged with PR #5)

- Real constellations in the sky of all 13 worlds: 12 constellations, 80 bright stars and 74 connecting lines placed from real J2000 right-ascension/declination coordinates (Grande Ourse, Cassiopée, Orion, Cygne, Lyre, Aigle, Taureau et Pléiades, Gémeaux, Lion, Pégase, Scorpion, Croix du Sud). Star brightness follows apparent magnitude; lines fade near the sun direction so bright/day worlds stay readable.
- Names listed in the menu footer and in an on-screen legend during flight (the raymarched shader has no text HUD, so labels are not projected onto the sky).
- Implementation: unrolled GLSL injected through the existing orbitalWorldCode edits (no dynamic array indexing, Safari-safe), per-constellation bounding-cone early-out, zero extra texture fetches, about 11 KB added. DATA.base patch offsets untouched.
- 2.1.0 dark aplats, 2.0.4 sharp ship, -10% sensitivity and iOS audio preserved.
- Large V2.2.0 · CONSTELLATIONS badge on the menu (replaced by the V2.2.1 badge).

## 2.1.0 — 2026-12-26 (merged into `main`, PR #4, based on main after PR #3 merge / 2.0.4)

- Lot A visible: organic materials in dark flat aplats across all 13 worlds — bark striations on steep slopes, dark forest-floor soil with leaf-litter flecks on flat low ground, deep forest shadow patches, wet mud at low altitude, and posterized dark rock strata. Stylized procedural shading only: no photos, no external assets, no embedded engine (MapSynth-inspired principles only, MPL-2.0; nothing copied).
- Reuses the existing noise fields and masks: zero extra texture fetches, about 1.2 KB added.
- Post-processing untouched: ship stays sharp (no temporal history on ship pixels), -10% steering sensitivity and iOS audio unlock from 2.0.4 preserved. Vignette/grain/visor-rain deferred.
- Large green V2.1.0 · APLATS SOMBRES badge on the menu so the tested version is unmistakable (superseded by the V2.2.1 badge).
- Merged into `main` on 2026-12-26 (PR #4, before PR #5) on Fred's go-ahead for all of the evening's changes.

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
