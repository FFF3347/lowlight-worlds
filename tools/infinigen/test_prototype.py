import base64
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

import prototype

TINY_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="
)


class PrototypeTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)

    def tearDown(self):
        self.temporary_directory.cleanup()

    def write_text(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def write_textured_quad(self):
        (self.root / "texture.png").write_bytes(TINY_PNG)
        self.write_text("material.mtl", "newmtl rock\nmap_Kd texture.png\n")
        return self.write_text(
            "rock.obj",
            """mtllib material.mtl
o Rock
v -1 -1 0
v 1 -1 0
v 1 1 0
v -1 1 0
vt 0 0
vt 1 0
vt 1 1
vt 0 1
vn 0 0 1
f 1/1/1 2/2/1 3/3/1 4/4/1
""",
        )

    def extract_mesh(self, document):
        match = re.search(r"const mesh=(.*?);\nconst textureUri=", document, re.S)
        self.assertIsNotNone(match)
        return json.loads(match.group(1))

    def test_textured_quad_becomes_standalone_webgl_document(self):
        obj_path = self.write_textured_quad()
        document, stats = prototype.convert_obj(obj_path, "Canyon <test>", 10)
        mesh = self.extract_mesh(document)
        self.assertEqual(stats.triangles, 2)
        self.assertEqual(stats.vertices, 4)
        self.assertEqual(len(mesh["indices"]), 6)
        self.assertEqual(len(mesh["positions"]), 12)
        self.assertIn("Canyon &lt;test&gt;", document)
        self.assertIn("data:image/png;base64,", document)
        self.assertNotIn(str(self.root), document)
        self.assertNotIn("https://", document)
        self.assertIn("connect-src 'none'", document)

    def test_negative_indices_and_missing_attributes_are_supported(self):
        obj_path = self.write_text(
            "triangle.obj",
            """v 0 0 0
v 1 0 0
v 0 1 0
f -3 -2 -1
""",
        )
        document, stats = prototype.convert_obj(obj_path, "Triangle", 10)
        mesh = self.extract_mesh(document)
        self.assertEqual(stats.triangles, 1)
        self.assertEqual(stats.vertices, 3)
        self.assertEqual(mesh["indices"], [0, 1, 2])
        self.assertEqual(mesh["normals"], [0.0, 0.0, 1.0] * 3)
        self.assertEqual(mesh["uvs"], [0.0, 0.0] * 3)

    def test_invalid_index_is_rejected(self):
        obj_path = self.write_text(
            "invalid.obj",
            """v 0 0 0
v 1 0 0
v 0 1 0
f 1 2 4
""",
        )
        with self.assertRaisesRegex(ValueError, "Index OBJ invalide"):
            prototype.convert_obj(obj_path, "Invalid", 10)

    def test_triangle_limit_is_enforced(self):
        obj_path = self.write_textured_quad()
        with self.assertRaisesRegex(ValueError, "limite de 1"):
            prototype.convert_obj(obj_path, "Quad", 1)

    def test_missing_diffuse_texture_is_rejected(self):
        obj_path = self.write_textured_quad()
        (self.root / "texture.png").unlink()
        with self.assertRaisesRegex(ValueError, "Texture diffusée introuvable"):
            prototype.convert_obj(obj_path, "Quad", 10)

    def test_script_data_cannot_close_the_script_element(self):
        obj_path = self.write_textured_quad()
        document, _ = prototype.convert_obj(obj_path, "Safe </script><script>alert(1)</script>", 10)
        self.assertIn("&lt;/script&gt;", document)
        self.assertNotIn("Safe </script><script>", document)
        self.assertEqual(prototype.script_json({"value": "</script>"}), '{"value":"<\\/script>"}')

    def test_generate_command_uses_pinned_single_asset_pipeline(self):
        command = prototype.build_generate_command(
            Path("/tmp/infinigen"),
            Path("/tmp/output"),
            7,
            "256x256",
            8,
            128,
        )
        self.assertEqual(command[0], sys.executable)
        self.assertIn(prototype.FACTORY, command)
        self.assertEqual(command[command.index("--seed") + 1], "7")
        self.assertEqual(command[command.index("--export") + 1], "obj")
        self.assertEqual(command[-1], "--no_ground")

    def test_resolution_validation(self):
        self.assertEqual(prototype.resolution("512x256"), "512x256")
        for value in ("256", "0x256", "256X256", "256x256x1"):
            with self.subTest(value=value), self.assertRaises(Exception):
                prototype.resolution(value)


if __name__ == "__main__":
    unittest.main()
