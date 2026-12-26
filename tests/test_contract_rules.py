"""NEXUSWAVE-API - the rules of docs/VERSIONING.md, the roles and the rate limits, checked on the server contract.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = json.loads((ROOT / "openapi" / "nexuswave-server.openapi.json").read_text(encoding="utf-8"))
PUBLISHED = [line for line in (ROOT / "openapi" / "v1-operations.txt").read_text(encoding="utf-8").splitlines()
             if line and not line.startswith("#")]
ROLES = {"admin", "technician", "operator", "observer"}
METHODS = {"get", "put", "post", "patch", "delete"}
OPERATIONS = {f"{method.upper()} {path}": operation for path, item in DOCUMENT["paths"].items()
              for method, operation in item.items() if method in METHODS}


class VersioningTest(unittest.TestCase):
    def test_every_path_is_under_the_version_prefix(self):
        for path in DOCUMENT["paths"]:
            self.assertTrue(path == "/healthz" or path.startswith("/api/v1/"), path)

    def test_no_published_operation_disappears_and_new_ones_are_listed(self):
        self.assertEqual(sorted(set(PUBLISHED) - set(OPERATIONS)), [], "a published operation of v1 was removed")
        self.assertEqual(sorted(set(OPERATIONS) - set(PUBLISHED)), [], "add the new operation to v1-operations.txt")

    def test_a_deprecated_operation_says_since_when_and_what_replaces_it(self):
        for name, operation in OPERATIONS.items():
            notice = operation.get("x-nexuswave-deprecation")
            self.assertEqual(operation.get("deprecated", False), notice is not None, name)
            if notice is not None:
                self.assertRegex(notice["since"], r"^\d+\.\d+\.\d+$", name)
                self.assertTrue(notice["replaced_by"] == "none" or notice["replaced_by"] in OPERATIONS, name)


class AccessTest(unittest.TestCase):
    def test_every_operation_that_takes_a_session_names_its_roles(self):
        for name, operation in OPERATIONS.items():
            session = any("session" in requirement for requirement in operation.get("security", []))
            roles = operation.get("x-nexuswave-roles")
            self.assertEqual(session, roles is not None, name)
            if roles is None:
                continue
            self.assertTrue(set(roles) <= ROLES and "admin" in roles, name)
            if set(roles) != ROLES:
                self.assertIn("403", operation["responses"], name)

    def test_restarting_a_node_is_left_to_administrators_and_technicians(self):
        orders = OPERATIONS["POST /api/v1/nodes/{node_id}/commands"]
        self.assertEqual(orders["x-nexuswave-order-roles"], {"restart": ["admin", "technician"]})
        self.assertIn("operator", orders["x-nexuswave-roles"])
        self.assertIn("restart", orders["responses"]["403"]["description"])

    def test_the_administrator_token_is_only_on_operations_of_an_administrator(self):
        for name, operation in OPERATIONS.items():
            if any("adminToken" in requirement for requirement in operation.get("security", [])):
                self.assertIn("admin", operation["x-nexuswave-roles"], name)


class AnswerTest(unittest.TestCase):
    def test_every_answer_has_a_schema(self):
        for name, operation in OPERATIONS.items():
            for status, response in operation["responses"].items():
                content = response.get("content", {})
                # A sound is not JSON: it is a binary file with a schema of its own.
                kind = "audio/wav" if "audio/wav" in content else "application/json"
                self.assertIn("schema", content.get(kind, {}), f"{name} {status}")

    def test_every_operation_but_liveness_can_be_limited(self):
        for name, operation in OPERATIONS.items():
            if name == "GET /healthz":
                self.assertNotIn("429", operation["responses"])
                continue
            limited = operation["responses"]["429"]
            self.assertIn("rate_limited", limited["description"], name)
            self.assertIn("Retry-After", limited["headers"], name)

    def test_the_rate_limits_are_described(self):
        limits = DOCUMENT["x-nexuswave-rate-limits"]
        self.assertEqual(sorted(limits), ["failed_authentication", "password_checks_at_once", "requests", "update_apply"])
        self.assertEqual(limits["requests"]["default"], 300)
        for name, limit in limits.items():
            self.assertEqual(limit["status"], 429, name)
            self.assertTrue(limit["description"], name)


if __name__ == "__main__":
    unittest.main()
