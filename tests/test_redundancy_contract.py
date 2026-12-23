"""NEXUSWAVE-API - the contract of the main and backup chains.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = json.loads((ROOT / "openapi" / "nexuswave-server.openapi.json").read_text(encoding="utf-8"))
CORE = ROOT.parent / "NEXUSWAVE-CORE" / "src" / "nexuswave_core" / "schemas"
ROUTES = {path: item for path, item in DOCUMENT["paths"].items() if path.startswith("/api/v1/redundancy")}
SCHEMAS = DOCUMENT["components"]["schemas"]


class RedundancyContractTest(unittest.TestCase):
    def test_reading_and_orders(self):
        self.assertEqual({path: sorted(item) for path, item in ROUTES.items()}, {
            "/api/v1/redundancy": ["get"], "/api/v1/redundancy/{chain_id}/events": ["get"],
            "/api/v1/redundancy/{chain_id}/override": ["post"], "/api/v1/redundancy/{chain_id}/release": ["post"],
            "/api/v1/redundancy/{chain_id}/unlock": ["post"]})

    def test_an_order_needs_an_account_that_may_operate(self):
        for path, item in ROUTES.items():
            if "post" in item:
                with self.subTest(path):
                    self.assertEqual(item["post"]["security"], [{"session": []}, {"adminToken": []}])
                    self.assertNotIn("observer", item["post"]["x-nexuswave-roles"])

    def test_no_order_reaches_a_transmitter(self):
        """The only thing an order can carry is which leg is selected."""
        for path, item in ROUTES.items():
            if "post" not in item:
                continue
            with self.subTest(path):
                body = item["post"].get("requestBody")
                if path.endswith("/override"):
                    schema = body["content"]["application/json"]["schema"]
                    self.assertEqual(list(schema["properties"]), ["leg"])
                    self.assertFalse(schema["additionalProperties"])
                else:
                    self.assertIsNone(body)
                self.assertIn("RF is never switched on", item["post"]["description"])

    def test_an_unknown_chain_has_an_answer_its_schema_allows(self):
        for path, item in ROUTES.items():
            for operation in item.values():
                if "{chain_id}" not in path:
                    continue
                with self.subTest(path):
                    name = operation["responses"]["404"]["content"]["application/json"]["schema"]["$ref"].rsplit("/", 1)[1]
                    error = SCHEMAS[name]["properties"]["error"]
                    self.assertIn("not_found", error.get("enum", ["not_found"]))

    def test_schemas_are_those_of_core(self):
        if not (CORE / "redundancy_status.schema.json").is_file():
            self.skipTest("NEXUSWAVE-CORE with the redundancy schemas is not next to this repository")
        status = json.loads((CORE / "redundancy_status.schema.json").read_text(encoding="utf-8"))["properties"]
        event = json.loads((CORE / "redundancy_event.schema.json").read_text(encoding="utf-8"))["properties"]
        ours = SCHEMAS["RedundancyStatus"]["properties"]
        self.assertEqual(sorted(ours), sorted(status))
        self.assertEqual({k: v for k, v in ours.items() if k != "legs"}, {k: v for k, v in status.items() if k != "legs"})
        self.assertEqual(SCHEMAS["RedundancyLeg"], status["legs"]["items"])
        self.assertEqual(SCHEMAS["RedundancyEvent"]["properties"], event)


if __name__ == "__main__":
    unittest.main()
