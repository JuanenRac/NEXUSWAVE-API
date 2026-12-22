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

    def test_chain_status_is_described(self):
        document = json.loads((ROOT / "openapi" / "nexuswave-server.openapi.json").read_text(encoding="utf-8"))
        schemas = document["components"]["schemas"]
        get = document["paths"]["/api/v1/chain"]["get"]
        self.assertEqual(get["responses"]["200"]["content"]["application/json"]["schema"]["$ref"], "#/components/schemas/ChainStatus")
        self.assertEqual(
            sorted(schemas["ChainNode"]["required"]),
            sorted(["node_id", "level_dbfs", "clock_drift_ppm", "rtp", "peak_limiter", "rds", "updated_ms"]),
        )
        self.assertEqual(sorted(schemas["RtpCounters"]["required"]), ["lost", "received", "reordered"])
        self.assertEqual(sorted(schemas["PeakLimiter"]["required"]), ["active", "enabled"])
        self.assertEqual(sorted(schemas["RdsIdentity"]["required"]), ["pi", "ps"])
        for name, schema in schemas.items():
            self.assertFalse(schema.get("additionalProperties", True), name)

    def test_schema_copy_matches_core(self):
        core = ROOT.parent / "NEXUSWAVE-CORE" / "src" / "nexuswave_core" / "schemas" / "envelope.schema.json"
        if not core.is_file():
            self.skipTest("NEXUSWAVE-CORE is not next to this repository")
        ours = ROOT / "schemas" / "envelope.schema.json"
        self.assertEqual(json.loads(ours.read_text(encoding="utf-8")), json.loads(core.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
