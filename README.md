# LOWLIGHT – WORLDS

A single-file, offline-playable WebGL browser game with **13 themed worlds** and procedural synthesizer audio.

**[Play the game](https://fff3347.github.io/lowlight-worlds/)** (available after GitHub Pages is enabled and this version is merged into `main`).

## Worlds

Moon (Lune), Mars, Europa, Neon, Io, Titan, Venus, Pandora, Cybercity, Deep Space, Polar, Abyss, Canyon.

## Modes

Child (Enfant), Normal, Expert, Free Exploration (Exploration libre).

## Controls

- Arrow keys: steer
- Space: boost
- M: mute/unmute music
- P: pause
- F: fullscreen
- Escape: menu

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

- `main`: published stable game.
- `feature/worlds-2.0`: proposed update, reviewed through a pull request.
- `index.html`: standalone game.
- [`tools/infinigen/`](tools/infinigen/README.md): single-asset Infinigen → OBJ → standalone WebGL2 prototype; not integrated into the game renderer.
- [Open the Infinigen CANYON demo](https://fff3347.github.io/lowlight-worlds/infinigen-canyon.html): generated standalone viewer, 5.98 MB.

Note: JavaScript syntax checks do not replace full visual, audio, controller and browser testing.

---

# Français

LOWLIGHT – WORLDS propose 13 univers et quatre modes de jeu dans un fichier HTML autonome, utilisable hors connexion.

**Commandes :** flèches (pilotage), espace (boost), M (son), P (pause), F (plein écran), Échap (menu).

Ce projet est une adaptation de [LOWLIGHT, créé par Kevin Ngo](https://github.com/kevintngo/lowlight), distribué sous licence MIT. Le fichier d'origine est conservé dans `original/index.html`.

## LOWLIGHT – Fan Projects

Retrouvez les trois déclinaisons de LOWLIGHT :

- **[LOWLIGHT – WORLDS](https://github.com/FFF3347/lowlight-worlds)** : 13 univers de vol et 4 modes de jeu (ce dépôt).
- **[LOWLIGHT – ASTEROID BELT 3D](https://github.com/FFF3347/LOWLIGHT-ASTEROID-BELT-3D)** : pilotage spatial 3D, six secteurs et musique générative.
- **[LOWLIGHT – SQUADRON : Mission Mars](https://github.com/FFF3347/SQUADRON-Mission-Mars)** : prototype de combat spatial arcade avec lasers, ennemis et boss.

Ces projets sont des adaptations non officielles conservées dans des dépôts indépendants ; ils ne sont ni affiliés à Kevin Ngo ni approuvés par lui. Les crédits et la licence du jeu original sont conservés.

