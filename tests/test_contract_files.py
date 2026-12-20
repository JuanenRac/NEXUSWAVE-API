"""NEXUSWAVE-API - the contract files are consistent.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from nexuswave_api.refs import refs, resolves

FILES = sorted((ROOT / "openapi").glob("*.json")) + sorted((ROOT / "asyncapi").glob("*.json"))


class ContractFilesTest(unittest.TestCase):
    def test_versions_and_references(self):
        version = json.loads((ROOT / "nexuswave.project.json").read_text(encoding="utf-8"))["version"]
        self.assertEqual(len(FILES), 3)
        for path in FILES:
            document = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(document["info"]["version"], version, path.name)
            for ref in refs(document):
                self.assertTrue(resolves(document, path, ref), f"{path.name}: {ref}")

    def test_schema_copy_matches_core(self):
        core = ROOT.parent / "NEXUSWAVE-CORE" / "src" / "nexuswave_core" / "schemas" / "envelope.schema.json"
        if not core.is_file():
            self.skipTest("NEXUSWAVE-CORE is not next to this repository")
        ours = ROOT / "schemas" / "envelope.schema.json"
        self.assertEqual(json.loads(ours.read_text(encoding="utf-8")), json.loads(core.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
