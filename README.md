# LOWLIGHT – WORLDS

A single-file, offline-playable WebGL browser game with **13 themed worlds** and procedural synthesizer audio.

**Current version on `main`: 2.4.1 — menu pause + gamepad Start + ♥ Soutenir via PayPal** (full-screen pause menu, Start opens/closes, full gamepad navigation, discreet optional PayPal support link in Pause > Sortie — « Facultatif. Le jeu reste gratuit. »), including matières organiques (2.3.0), readable constellations (2.2.1) and dark aplats (2.1.0). See [CHANGELOG.md](CHANGELOG.md) for the full history.

**[Play the game](https://fff3347.github.io/lowlight-worlds/)**

## Soutien PayPal

- Discreet **♥ Soutenir via PayPal** link at the bottom of the pause menu's Sortie tab, opening in a new tab, with the note « Facultatif. Le jeu reste gratuit. » Badge **V2.4.1 · ♥ SOUTIEN PAYPAL**. Reachable by touch, keyboard and gamepad navigation (A validates).

## What's new in 2.4.1

- **2.4.1 — Start manette:** the gamepad Start/Menu button opens and closes the pause menu in flight; D-pad/left stick navigate it, A validates, B resumes, LB/RB switch tabs, left/right adjusts sliders. Wording: « En mobilité » / « Tactile ».
- **2.4.1 — Soutien PayPal:** discreet optional **♥ Soutenir via PayPal** link (Pause > Sortie, new tab, game stays paused), reachable by touch, keyboard and gamepad. Badge **V2.4.1 · ♥ SOUTIEN PAYPAL**.

## What's new in 2.4.0

- **2.4.0 — Menu pause:** full-screen dark pause menu over the frozen scene — tabs Monde / Contrôles / Réglages / Sortie, permanent bottom actions with Reprendre highlighted, live session summary and constellation in view, and persisted settings (music, sound effects, steering sensitivity, image quality Auto/Fluidité/Beauté). Open with the gamepad Start button, the touch Ⅱ button, P or Escape; badge **V2.4.0 · MENU PAUSE** at release (superseded by the 2.4.1 badges).

## What's new in 2.3.0

- **2.3.0 — Matières organiques:** the 2.1.0 dark aplats become per-world presets — each of the 13 worlds has its own seed, bark/soil/mud/rock tints, strata bands and blend weight, blended over the world's own colour so its identity survives. Dark vein/root lines added. Procedural only, zero extra texture fetches; sharp ship and Pau-sky constellations untouched. Each menu card names its material; badge **V2.3.0 · MATIÈRES ORGANIQUES**.

## What's new in 2.2.1

- **2.1.0 — Aplats sombres (dark flat aplats):** organic materials in dark flat tones across all 13 worlds — bark striations on steep slopes, dark forest-floor soil with leaf-litter flecks on flat low ground, deep forest shadow patches, wet mud at low altitude and posterized dark rock strata. Stylized procedural shading only (no photos, no external assets), reusing the existing noise fields: zero extra texture fetches.
- **2.2.0 / 2.2.1 — Constellations lisibles:** 12 real constellations (Grande Ourse, Cassiopée, Orion, Cygne, Lyre, Aigle, Taureau et Pléiades, Gémeaux, Lion, Pégase, Scorpion, Croix du Sud), 80 bright stars and 74 connecting lines placed from real J2000 right-ascension/declination coordinates, with brightness following apparent magnitude. In 2.2.1 the figures were un-mirrored and the celestial sphere oriented like the real sky over Pau (latitude 43.3°) on a 26 December evening — Grande Ourse north-east, Cassiopée north-west high, Orion south-east, Taureau near the zenith, Lion rising east-north-east, Scorpion and Croix du Sud below the horizon — at real angular scale. Cyan lines (core + halo) and brighter haloed stars stand out against dimmed procedural background stars, and constellation names are projected onto the sky in flight (✦ pills following each centre, hidden below the horizon or off-screen), with a compact top-centre orientation hint.
- The sharp ship, −10% steering sensitivity and iOS audio unlock from 2.0.4 are preserved; the menu shows a large **V2.2.1 · CONSTELLATIONS LISIBLES** badge.

## Worlds

Moon (Lune), Mars, Europa, Neon, Io, Titan, Venus, Pandora, Cybercity, Deep Space, Polar, Abyss, Canyon.

## Modes

Child (Enfant), Normal, Expert, Free Exploration (Exploration libre).

## Controls

- Arrow keys: steer
- Space: boost
- M: mute/unmute music
- P, Escape or gamepad Start: pause menu (Monde / Contrôles / Réglages / Sortie); gamepad D-pad/stick + A/B + LB/RB navigate it
- F: fullscreen

Open `index.html` directly in a modern browser. No dependencies or online resources are required.

## Project history and attribution

This is a derivative of [LOWLIGHT by Kevin Ngo](https://github.com/kevintngo/lowlight). The unmodified upstream game is retained in [original/index.html](original/index.html).

Original game © 2026 Kevin Ngo. Released under the MIT License. The original license notice is preserved in [LICENSE](LICENSE).

LOWLIGHT – WORLDS adds selectable environments, game modes and sound variations. Some worlds share the original flight physics and terrain engine; world-specific geometry is not fully implemented.

## LOWLIGHT – Fan Projects

Discover the other independent games built around the LOWLIGHT concept:

| Project | Description | Repository |
| --- | --- | --- |
| **LOWLIGHT – WORLDS** | 13 themed flight environments and four game modes (this project). | [lowlight-worlds](https://github.com/FFF3347/lowlight-worlds) |
| **LOWLIGHT – ASTEROID BELT 3D** | 3D asteroid-field flying, six sectors and generative music. | [LOWLIGHT-ASTEROID-BELT-3D](https://github.com/FFF3347/LOWLIGHT-ASTEROID-BELT-3D) |
| **LOWLIGHT – SQUADRON: Mission Mars** | Arcade 3D space combat prototype, with lasers, enemies and a boss. | [SQUADRON-Mission-Mars](https://github.com/FFF3347/SQUADRON-Mission-Mars) |

These are separate repositories developed as unofficial adaptations. They are not affiliated with or endorsed by the original author, Kevin Ngo. The original project and MIT license are credited above.

## Development

- `main`: published stable game (GitHub Pages), currently 2.4.1 (menu pause, gamepad Start, ♥ Soutenir via PayPal).
- Feature branches are reviewed through pull requests and merged only after validation en mobilité, then deleted once merged.
- [CHANGELOG.md](CHANGELOG.md): version history (2.1.0 aplats sombres, 2.2.1 constellations lisibles, 2.3.0 matières organiques, 2.4.0 menu pause, 2.4.1 Start manette + soutien PayPal).
- `index.html`: standalone game.
- [`tools/infinigen/`](tools/infinigen/README.md): single-asset Infinigen → OBJ → standalone WebGL2 prototype; not integrated into the game renderer.
- [Open the Infinigen CANYON demo](https://fff3347.github.io/lowlight-worlds/infinigen-canyon.html): generated standalone viewer, 5.98 MB.

Note: JavaScript syntax checks do not replace full visual, audio, controller and browser testing.

---

# Français

LOWLIGHT – WORLDS propose 13 univers et quatre modes de jeu dans un fichier HTML autonome, utilisable hors connexion.

**Version actuelle sur `main` : 2.4.1 — menu pause plein écran (Monde / Contrôles / Réglages / Sortie, scène figée), bouton Start manette et navigation manette complète, lien discret et facultatif ♥ Soutenir via PayPal (Pause > Sortie, « Facultatif. Le jeu reste gratuit. »).** S'y ajoutent les matières organiques 2.3.0 (un preset écorce/sol/boue/roche par monde, graine propre, identité de chaque monde préservée), les aplats sombres 2.1.0 (écorce sur les pentes, sol de forêt sombre, boue humide en basse altitude, strates de roche posterisées, dans les 13 mondes, en ombrage procédural stylisé sans asset externe) et les constellations réelles 2.2.1 (12 constellations, 80 étoiles, 74 lignes d'après les coordonnées RA/Dec J2000, orientées comme le vrai ciel de Pau un soir de 26 décembre, lignes cyan et noms projetés dans le ciel en vol). Détail dans [CHANGELOG.md](CHANGELOG.md).

**Commandes :** flèches (pilotage), espace (boost), M (son), P / Échap / Start manette (menu pause, navigation manette croix/stick, A/B, LB/RB), F (plein écran).

Ce projet est une adaptation de [LOWLIGHT, créé par Kevin Ngo](https://github.com/kevintngo/lowlight), distribué sous licence MIT. Le fichier d'origine est conservé dans `original/index.html`.

## LOWLIGHT – Fan Projects

Retrouvez les trois déclinaisons de LOWLIGHT :

- **[LOWLIGHT – WORLDS](https://github.com/FFF3347/lowlight-worlds)** : 13 univers de vol et 4 modes de jeu (ce dépôt).
- **[LOWLIGHT – ASTEROID BELT 3D](https://github.com/FFF3347/LOWLIGHT-ASTEROID-BELT-3D)** : pilotage spatial 3D, six secteurs et musique générative.
- **[LOWLIGHT – SQUADRON : Mission Mars](https://github.com/FFF3347/SQUADRON-Mission-Mars)** : prototype de combat spatial arcade avec lasers, ennemis et boss.

Ces projets sont des adaptations non officielles conservées dans des dépôts indépendants ; ils ne sont ni affiliés à Kevin Ngo ni approuvés par lui. Les crédits et la licence du jeu original sont conservés.

