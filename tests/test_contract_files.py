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

    def test_message_errors_are_typed(self):
        document = json.loads((ROOT / "openapi" / "nexuswave-server.openapi.json").read_text(encoding="utf-8"))
        responses = document["paths"]["/api/v1/messages"]["post"]["responses"]
        self.assertEqual(sorted(responses), ["202", "400", "401", "413", "429", "503"])
        for status in ("400", "401", "413", "429", "503"):
            schema = responses[status]["content"]["application/json"]["schema"]
            self.assertEqual(schema["$ref"], "#/components/schemas/ErrorBody", status)
        codes = document["components"]["schemas"]["ErrorBody"]["properties"]["error"]["enum"]
        self.assertEqual(
            codes, ["ingest_disabled", "unauthorized", "rejected", "invalid_json", "payload_too_large", "too_many_attempts", "rate_limited"]
        )

    def test_read_login_is_optional_and_described(self):
        document = json.loads((ROOT / "openapi" / "nexuswave-server.openapi.json").read_text(encoding="utf-8"))
        self.assertEqual(document["components"]["securitySchemes"]["readToken"], {"type": "http", "scheme": "bearer"})
        for route in ("/api/v1/info", "/api/v1/nodes", "/api/v1/chain"):
            get = document["paths"][route]["get"]
            self.assertEqual(get["security"], [{}, {"readToken": []}, {"session": []}], route)
            self.assertEqual(sorted(get["responses"]), ["200", "401", "429"], route)
        self.assertNotIn("security", document["paths"]["/healthz"]["get"])

    def test_chain_topic_is_described(self):
        events = json.loads((ROOT / "asyncapi" / "nexuswave-events.asyncapi.json").read_text(encoding="utf-8"))
        channel = events["channels"]["chainStatus"]
        self.assertEqual(channel["address"], "nexuswave/{nodeId}/chain")
        self.assertEqual(channel["messages"]["chainNode"]["payload"]["$ref"], "#/components/schemas/ChainNode")
        period = channel["x-nexuswave-period-ms"]
        self.assertTrue(period["minimum"] <= period["default"] <= period["maximum"])
        self.assertGreater(channel["x-nexuswave-stale-after-ms"], period["default"])
        for name in ("publishChainStatus", "receiveChainStatus"):
            operation = events["operations"][name]
            self.assertEqual(operation["channel"]["$ref"], "#/channels/chainStatus")
            self.assertEqual(operation["bindings"]["mqtt"]["qos"], 1)
            self.assertIs(operation["bindings"]["mqtt"]["retain"], True)
        self.assertEqual(events["operations"]["publishChainStatus"]["action"], "send")
        self.assertEqual(events["operations"]["receiveChainStatus"]["action"], "receive")

    def test_chain_payload_is_the_same_as_the_node_of_the_server_answer(self):
        events = json.loads((ROOT / "asyncapi" / "nexuswave-events.asyncapi.json").read_text(encoding="utf-8"))
        server = json.loads((ROOT / "openapi" / "nexuswave-server.openapi.json").read_text(encoding="utf-8"))
        copied = events["components"]["schemas"]
        self.assertEqual(
            sorted(copied),
            ["ChainMeters", "ChainNode", "ChannelLevel", "InputMeters", "MpxMeters", "PeakLimiter", "RdsIdentity", "RtpCounters"],
        )
        for name, schema in copied.items():
            self.assertEqual(schema, server["components"]["schemas"][name], name)

    def test_the_meters_and_the_simulated_mark_are_optional_and_asked_for(self):
        document = json.loads((ROOT / "openapi" / "nexuswave-server.openapi.json").read_text(encoding="utf-8"))
        schemas = document["components"]["schemas"]
        for name in ("simulated", "meters"):
            self.assertIn(name, schemas["ChainNode"]["properties"])
            self.assertNotIn(name, schemas["ChainNode"]["required"])
        parameter = document["paths"]["/api/v1/chain"]["get"]["parameters"][0]
        self.assertEqual((parameter["name"], parameter["required"], parameter["schema"]["enum"]), ("detail", False, ["meters"]))
        self.assertEqual(sorted(schemas["InputMeters"]["required"]), ["clipped_samples", "left", "right", "silence"])
        # A value of the composite that could not be obtained is left out.
        self.assertEqual(schemas["MpxMeters"]["required"], [])

    def test_schema_copy_matches_core(self):
        core = ROOT.parent / "NEXUSWAVE-CORE" / "src" / "nexuswave_core" / "schemas" / "envelope.schema.json"
        if not core.is_file():
            self.skipTest("NEXUSWAVE-CORE is not next to this repository")
        ours = ROOT / "schemas" / "envelope.schema.json"
        self.assertEqual(json.loads(ours.read_text(encoding="utf-8")), json.loads(core.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
