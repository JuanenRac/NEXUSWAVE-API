"""NEXUSWAVE-API - the list of operations matches the contract files.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import make_api_doc


class ApiDocumentTest(unittest.TestCase):
    def test_the_document_is_up_to_date(self):
        self.assertEqual(make_api_doc.main(["--check"]), 0)

    def test_how_access_is_written(self):
        self.assertEqual(make_api_doc.access({}), "none declared")
        self.assertEqual(make_api_doc.access({"security": [{}, {"readToken": []}]}), "none or read token")
        self.assertEqual(make_api_doc.access({"security": [{"session": []}, {"adminToken": []}]}),
                         "session or administrator token")

    def test_every_operation_has_a_summary(self):
        for _, name in make_api_doc.HTTP:
            for path, item in make_api_doc._load(name)["paths"].items():
                for method in make_api_doc.METHODS:
                    if method in item:
                        with self.subTest(f"{method} {path}"):
                            self.assertTrue(item[method].get("summary"))


class ErrorCodeTest(unittest.TestCase):
    def test_every_error_answer_names_its_code(self):
        for _, name in make_api_doc.HTTP:
            for operation, status, description in make_api_doc.error_answers(make_api_doc._load(name)):
                with self.subTest(f"{name} {operation} {status}"):
                    self.assertRegex(description, make_api_doc.CODES)

    def test_the_codes_are_gathered_with_their_statuses_and_operations(self):
        answer = {"description": "Refused (`busy`, `no_plan`); `confirm` is not one"}
        document = {"paths": {"/a": {"post": {"responses": {"202": {"description": "(`ok`)"}, "409": answer}}},
                              "/b": {"get": {"responses": {"503": {"description": "Off (`busy`)"}}}}}}
        self.assertEqual(make_api_doc.error_codes(document),
                         {"busy": (["409", "503"], 2), "no_plan": (["409"], 1)})


if __name__ == "__main__":
    unittest.main()
