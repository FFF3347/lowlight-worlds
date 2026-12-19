# Prototype Infinigen — CANYON

Ce prototype valide une chaîne **génération Infinigen → export OBJ → viewer WebGL2 autonome** pour un rocher destiné à l’univers CANYON de LOWLIGHT – WORLDS.

Il ne modifie pas `index.html`. Le moteur actuel utilise du ray marching et des champs de distance signés dans ses shaders ; il ne sait pas charger les maillages produits par Infinigen. La page générée est donc un **viewer de validation**, pas encore un nouveau monde jouable.

**[Ouvrir le prototype dans le navigateur](https://fff3347.github.io/lowlight-worlds/infinigen-canyon.html)** — lien GitHub Pages actif après merge sur `main`.

![Rocher Infinigen pour CANYON, graine 7](../../docs/infinigen/canyon-boulder-seed-7.png)

## Résultat de référence

- Factory : `infinigen.assets.objects.rocks.BoulderFactory`.
- Graine : `7`.
- Version d’Infinigen de référence : commit `3a33ea7191a9cece395eb572ee6136643b3c2a80`.
- Rendu de contrôle : 256 × 256, 8 échantillons, CPU.
- Export : OBJ avec texture diffusée 128 × 128.
- Géométrie obtenue : 26 740 triangles ; OBJ d’environ 3 Mo.
- Le rocher est isolé, sans sol ni objets parasites, avec une teinte ocre compatible avec CANYON.

L’image ci-dessus est le rendu Blender généré pendant la validation. Les fichiers de travail OBJ/MTL/textures ne sont pas versionnés ; seule la page HTML de référence `infinigen-canyon.html` est publiée à la racine pour GitHub Pages.

### Contrôle dans le viewer WebGL

![Rocher Infinigen affiché dans le viewer WebGL2](../../docs/infinigen/canyon-webgl-seed-7.png)

La page générée pèse 5,98 Mo avec la géométrie et la texture incorporées. Elle a été ouverte depuis `file://` dans Chromium 161 avec WebGL2/SwiftShader, en 1000 × 760 : les 26 740 triangles et la texture sont visibles, sans erreur JavaScript ni requête réseau. Les boutons, le glisser, le zoom clavier et la réinitialisation ont été exercés. Une émulation mobile 390 × 844 avec `prefers-reduced-motion` a aussi validé la mise en page et la désactivation de la rotation automatique. Les performances sur un téléphone réel restent à mesurer.

## Contenu

- `prototype.py` : commande de génération Infinigen et convertisseur OBJ.
- `viewer.template.html` : viewer WebGL2 sans bibliothèque externe.
- `test_prototype.py` : tests du parseur, de la triangulation, des textures et de la génération HTML.

Le convertisseur utilise uniquement la bibliothèque standard Python. Il triangulise les faces, gère les index positifs et négatifs, calcule les normales absentes, centre et normalise le modèle, puis incorpore la géométrie et la texture diffusée dans une page HTML unique.

Le viewer fonctionne hors ligne avec WebGL2. Il propose une orbite à la souris ou au tactile, le zoom, la rotation automatique et des commandes clavier. Les textures de normale et de rugosité ne sont pas encore utilisées.

## Installation d’Infinigen

La génération requiert **Python 3.11**, les dépendances système décrites dans le [guide officiel](https://github.com/princeton-vl/infinigen/blob/main/docs/source/Installation.md) et un environnement capable d’exécuter Blender `bpy`.

```bash
git clone https://github.com/princeton-vl/infinigen.git
cd infinigen
git checkout 3a33ea7191a9cece395eb572ee6136643b3c2a80
uv venv --python 3.11 .venv
INFINIGEN_MINIMAL_INSTALL=True uv pip install --python .venv/bin/python -e '.[infinigen1]'
```

L’option minimale évite de compiler le terrain natif. L’extra `infinigen1` fournit les dépendances Python du générateur d’objets individuels. Le clone, les paquets Python et certaines extensions Blender peuvent nécessiter un accès réseau lors de la première installation. Le viewer HTML produit fonctionne ensuite sans réseau.

## Générer le rocher

Depuis la racine de `lowlight-worlds`, en adaptant les deux chemins :

```bash
/path/to/infinigen/.venv/bin/python tools/infinigen/prototype.py generate \
  --infinigen-repo /path/to/infinigen \
  --output-folder /tmp/lowlight-canyon \
  --seed 7 \
  --resolution 256x256 \
  --samples 8 \
  --texture-size 128
```

La commande affiche le chemin du ou des fichiers OBJ produits. Avec la graine 7, l’export se trouve dans `export_007/export_007.obj`.

## Convertir l’OBJ en page autonome

La conversion peut utiliser un Python 3.10 ou plus récent, sans installer Infinigen :

```bash
python3 tools/infinigen/prototype.py convert \
  /tmp/lowlight-canyon/export_007/export_007.obj \
  --output /tmp/lowlight-canyon/canyon.html \
  --title "CANYON — Roche Infinigen, graine 7"
```

Ouvrir ensuite `/tmp/lowlight-canyon/canyon.html` dans un navigateur récent. La limite par défaut est de 50 000 triangles ; elle peut être ajustée avec `--max-triangles`. Le dépassement de cette limite est refusé afin d’éviter de générer silencieusement une page trop lourde.

## Vérifications

```bash
python3 -m unittest discover -s tools/infinigen -p 'test_*.py'
python3 -m py_compile tools/infinigen/prototype.py tools/infinigen/test_prototype.py
```

Ces tests ne remplacent pas un contrôle visuel WebGL dans les navigateurs cibles.

## Limites et prochaine étape

- Le prototype génère **un objet individuel**, pas une scène Infinigen complète. Les scènes avec instancing doivent être exportées en USDC selon la documentation officielle ; elles ne doivent pas être réalisées en OBJ sans contrôle de leur poids.
- Seule la texture diffusée `map_Kd` est incorporée. Les matériaux procéduraux complexes, la transparence et les animations ne sont pas reproduits.
- Le viewer valide la géométrie et la texture, pas leur intégration au pilotage, aux collisions, au score ou au ray marching de LOWLIGHT.
- Pour obtenir un monde jouable, il faudra soit ajouter un renderer de maillages au jeu, soit convertir le relief en heightmap/SDF avec une perte de détail à mesurer. Ce choix d’architecture reste à faire séparément.
- Le code d’Infinigen est distribué sous licence BSD 3-Clause. Les documents consultés ne définissent pas une licence autonome évidente pour chaque asset généré ; il faut vérifier les conditions applicables avant toute redistribution commerciale.

## Références

- [Génération d’assets individuels](https://github.com/princeton-vl/infinigen/blob/main/docs/source/GeneratingIndividualAssets.md)
- [Export vers OBJ, FBX, USD et autres formats](https://github.com/princeton-vl/infinigen/blob/main/docs/source/ExportingToExternalFileFormats.md)
- [Licence Infinigen](https://github.com/princeton-vl/infinigen/blob/main/LICENSE)
