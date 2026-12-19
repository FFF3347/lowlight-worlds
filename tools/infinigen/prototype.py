import argparse
import base64
import html
import json
import mimetypes
import re
import shlex
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

INFINIGEN_REF = "3a33ea7191a9cece395eb572ee6136643b3c2a80"
FACTORY = "infinigen.assets.objects.rocks.BoulderFactory"


@dataclass(frozen=True)
class Corner:
    position: int
    uv: int | None
    normal: int | None


@dataclass(frozen=True)
class MeshStats:
    triangles: int
    vertices: int
    source: str


def resolve_index(value, count, path, line_number):
    index = int(value)
    resolved = index - 1 if index > 0 else count + index
    if index == 0 or resolved < 0 or resolved >= count:
        raise ValueError(f"Index OBJ invalide à {path}:{line_number}: {value}")
    return resolved


def parse_corner(token, counts, path, line_number):
    parts = token.split("/")
    if len(parts) > 3 or not parts[0]:
        raise ValueError(f"Sommet OBJ invalide à {path}:{line_number}: {token}")
    parts += [""] * (3 - len(parts))
    position = resolve_index(parts[0], counts[0], path, line_number)
    uv = resolve_index(parts[1], counts[1], path, line_number) if parts[1] else None
    normal = resolve_index(parts[2], counts[2], path, line_number) if parts[2] else None
    return Corner(position, uv, normal)


def read_obj(path):
    positions = []
    uvs = []
    normals = []
    triangles = []
    material_library = None
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("v "):
            values = line.split()
            positions.append(tuple(map(float, values[1:4])))
        elif line.startswith("vt "):
            values = line.split()
            uvs.append(tuple(map(float, values[1:3])))
        elif line.startswith("vn "):
            values = line.split()
            normals.append(tuple(map(float, values[1:4])))
        elif line.startswith("f "):
            counts = (len(positions), len(uvs), len(normals))
            corners = [parse_corner(token, counts, path, line_number) for token in line.split()[1:]]
            if len(corners) < 3:
                raise ValueError(f"Face OBJ incomplète à {path}:{line_number}")
            for index in range(1, len(corners) - 1):
                triangles.append((corners[0], corners[index], corners[index + 1]))
        elif line.startswith("mtllib "):
            material_library = line.split(maxsplit=1)[1].strip()
    if not positions or not triangles:
        raise ValueError(f"Le fichier {path} ne contient aucun maillage exploitable")
    return positions, uvs, normals, triangles, material_library


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def normalize(vector, fallback=(0.0, 1.0, 0.0)):
    length = sum(value * value for value in vector) ** 0.5
    if length == 0:
        return fallback
    return tuple(value / length for value in vector)


def clean_number(value, digits):
    rounded = round(value, digits)
    return 0.0 if rounded == 0 else rounded


def build_mesh(path):
    positions, uvs, normals, triangles, material_library = read_obj(path)
    minimum = tuple(min(position[axis] for position in positions) for axis in range(3))
    maximum = tuple(max(position[axis] for position in positions) for axis in range(3))
    center = tuple((low + high) / 2 for low, high in zip(minimum, maximum))
    largest_side = max(high - low for low, high in zip(minimum, maximum))
    if largest_side == 0:
        raise ValueError(f"Le maillage {path} est dégénéré")
    scale = 2 / largest_side
    output_positions = []
    output_normals = []
    output_uvs = []
    indices = []
    vertex_map = {}
    for triangle in triangles:
        a, b, c = (positions[corner.position] for corner in triangle)
        face_normal = normalize(cross(subtract(b, a), subtract(c, a)))
        for corner in triangle:
            normal = normals[corner.normal] if corner.normal is not None else face_normal
            normal = normalize(normal, face_normal)
            uv = uvs[corner.uv] if corner.uv is not None else (0.0, 0.0)
            key = (corner, None if corner.normal is not None else normal)
            if key not in vertex_map:
                position = positions[corner.position]
                vertex_map[key] = len(indices)
                output_positions.extend(clean_number((position[axis] - center[axis]) * scale, 6) for axis in range(3))
                output_normals.extend(clean_number(value, 5) for value in normal)
                output_uvs.extend(clean_number(value, 5) for value in uv)
            indices.append(vertex_map[key])
    mesh = {
        "positions": output_positions,
        "normals": output_normals,
        "uvs": output_uvs,
        "indices": indices,
    }
    stats = MeshStats(len(triangles), len(vertex_map), path.name)
    return mesh, stats, material_library


def find_diffuse_texture(obj_path, material_library):
    if not material_library:
        return None
    material_path = (obj_path.parent / material_library).resolve()
    if not material_path.is_file():
        raise ValueError(f"Bibliothèque de matériaux introuvable: {material_path}")
    for line in material_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("map_Kd "):
            continue
        parts = shlex.split(line)
        if len(parts) < 2:
            continue
        filename = parts[-1]
        candidates = [material_path.parent / filename, material_path.parent / "textures" / filename]
        for candidate in candidates:
            if candidate.is_file():
                return candidate.resolve()
        raise ValueError(f"Texture diffusée introuvable: {filename}")
    return None


def texture_data_uri(path):
    if path is None:
        return ""
    mime_type = mimetypes.guess_type(path.name)[0]
    if mime_type not in {"image/png", "image/jpeg"}:
        raise ValueError(f"Format de texture non pris en charge: {path.name}")
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def script_json(value):
    return (
        json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        .replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def convert_obj(obj_path, title, max_triangles=50000):
    obj_path = obj_path.resolve()
    mesh, stats, material_library = build_mesh(obj_path)
    if stats.triangles > max_triangles:
        raise ValueError(f"{stats.triangles} triangles dépassent la limite de {max_triangles}")
    texture_path = find_diffuse_texture(obj_path, material_library)
    template_path = Path(__file__).with_name("viewer.template.html")
    template = template_path.read_text(encoding="utf-8")
    replacements = {
        "__TITLE__": html.escape(title),
        "__SOURCE__": html.escape(stats.source),
        "__TRIANGLES__": str(stats.triangles),
        "__VERTICES__": str(stats.vertices),
        "__INFINIGEN_REF__": INFINIGEN_REF[:12],
        "__MESH_DATA__": script_json(mesh),
        "__TEXTURE_URI__": script_json(texture_data_uri(texture_path)),
    }
    for placeholder, value in replacements.items():
        template = template.replace(placeholder, value)
    unresolved = re.findall(r"__[A-Z][A-Z_]+__", template)
    if unresolved:
        raise ValueError(f"Variables de gabarit non résolues: {sorted(set(unresolved))}")
    return template, stats


def positive_int(value):
    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("la valeur doit être positive")
    return parsed


def resolution(value):
    if not re.fullmatch(r"[1-9][0-9]*x[1-9][0-9]*", value):
        raise argparse.ArgumentTypeError("format attendu: LARGEURxHAUTEUR")
    return value


def build_generate_command(repository, output_folder, seed, image_resolution, samples, texture_size):
    return [
        sys.executable,
        "-m",
        "infinigen_examples.generate_individual_assets",
        "--output_folder",
        str(output_folder),
        "-f",
        FACTORY,
        "-n",
        "1",
        "--seed",
        str(seed),
        "--render",
        "image",
        "--resolution",
        image_resolution,
        "--samples",
        str(samples),
        "--export",
        "obj",
        "--export_texture_res",
        str(texture_size),
        "--no_ground",
    ]


def generate(args):
    repository = args.infinigen_repo.resolve()
    output_folder = args.output_folder.resolve()
    generator = repository / "src/infinigen_examples/generate_individual_assets.py"
    if not generator.is_file():
        raise ValueError(f"Générateur Infinigen introuvable: {generator}")
    actual_ref = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repository,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    if actual_ref != INFINIGEN_REF:
        raise ValueError(f"Infinigen doit être sur le commit {INFINIGEN_REF}, pas {actual_ref}")
    command = build_generate_command(
        repository,
        output_folder,
        args.seed,
        args.resolution,
        args.samples,
        args.texture_size,
    )
    subprocess.run(command, cwd=repository, check=True)
    objects = sorted(output_folder.glob("export_*/*.obj"))
    if not objects:
        raise RuntimeError(f"Aucun OBJ produit dans {output_folder}")
    for obj_path in objects:
        print(obj_path)
    return 0


def convert(args):
    output, stats = convert_obj(args.obj, args.title, args.max_triangles)
    args.output.resolve().parent.mkdir(parents=True, exist_ok=True)
    args.output.resolve().write_text(output, encoding="utf-8")
    print(f"{args.output.resolve()} — {stats.triangles} triangles, {stats.vertices} sommets")
    return 0


def make_parser():
    parser = argparse.ArgumentParser(description="Prototype Infinigen hors ligne pour LOWLIGHT – Worlds")
    subparsers = parser.add_subparsers(dest="command", required=True)
    generate_parser = subparsers.add_parser("generate", help="Génère un rocher et son export OBJ avec Infinigen")
    generate_parser.add_argument("--infinigen-repo", type=Path, required=True)
    generate_parser.add_argument("--output-folder", type=Path, required=True)
    generate_parser.add_argument("--seed", type=int, default=7)
    generate_parser.add_argument("--resolution", type=resolution, default="256x256")
    generate_parser.add_argument("--samples", type=positive_int, default=8)
    generate_parser.add_argument("--texture-size", type=positive_int, default=128)
    generate_parser.set_defaults(handler=generate)
    convert_parser = subparsers.add_parser("convert", help="Convertit un OBJ en viewer WebGL2 autonome")
    convert_parser.add_argument("obj", type=Path)
    convert_parser.add_argument("--output", type=Path, required=True)
    convert_parser.add_argument("--title", default="CANYON — Roche Infinigen")
    convert_parser.add_argument("--max-triangles", type=positive_int, default=50000)
    convert_parser.set_defaults(handler=convert)
    return parser


def main(argv=None):
    args = make_parser().parse_args(argv)
    try:
        return args.handler(args)
    except subprocess.CalledProcessError as error:
        return error.returncode
    except (OSError, RuntimeError, ValueError) as error:
        print(f"Erreur: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
