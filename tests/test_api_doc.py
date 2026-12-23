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


if __name__ == "__main__":
    unittest.main()
