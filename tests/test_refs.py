"""NEXUSWAVE-API - the resolution of $ref values: JSON pointers, files and bad references.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from nexuswave_api.refs import refs, resolves

DOCUMENT = {
    "paths": {"/api/v1/chain": {"get": {}}},
    "list": [{"name": "first"}, {"name": "second"}],
    "a~b": 1,
    "a b": 2,
    "empty": None,
    "": {"x": 1},
}


class RefsTest(unittest.TestCase):
    def test_refs_are_found_at_any_depth_in_dicts_and_lists(self):
        document = {"a": {"$ref": "#/x"}, "b": [{"c": {"$ref": "#/y"}}, [{"$ref": "#/z"}]], "$ref": "#/top"}
        self.assertEqual(sorted(refs(document)), ["#/top", "#/x", "#/y", "#/z"])

    def test_scalars_and_documents_without_refs_give_nothing(self):
        for value in (1, "text", None, True, [], {}, {"a": [1, 2]}):
            self.assertEqual(list(refs(value)), [])

    def test_a_property_named_ref_is_looked_into_not_taken_as_a_reference(self):
        document = {"properties": {"$ref": {"type": "string", "x": {"$ref": "#/inner"}}}}
        self.assertEqual(list(refs(document)), ["#/inner"])

    def test_a_ref_that_is_not_text_is_reported_so_that_it_fails(self):
        for bad in (5, None, True):
            found = list(refs({"$ref": bad}))
            self.assertEqual(found, [bad])
            self.assertFalse(resolves(DOCUMENT, Path("x.json"), found[0]))


class PointerTest(unittest.TestCase):
    path = Path("x.json")

    def ok(self, ref):
        return resolves(DOCUMENT, self.path, ref)

    def test_plain_pointers(self):
        self.assertTrue(self.ok("#/paths"))
        self.assertTrue(self.ok("#/empty"))  # present, even if the value is null
        self.assertFalse(self.ok("#/missing"))
        self.assertFalse(self.ok("#/paths/missing"))

    def test_the_whole_document(self):
        self.assertTrue(self.ok("#"))

    def test_an_empty_key_is_a_key(self):
        self.assertTrue(self.ok("#/"))
        self.assertTrue(self.ok("#//x"))
        self.assertFalse(self.ok("#//y"))

    def test_escaped_slashes_and_tildes(self):
        self.assertTrue(self.ok("#/paths/~1api~1v1~1chain/get"))
        self.assertTrue(self.ok("#/a~0b"))
        self.assertFalse(self.ok("#/paths/~1api"))

    def test_percent_encoding(self):
        self.assertTrue(self.ok("#/a%20b"))
        self.assertTrue(self.ok("#/a%7E0b"))  # %7E is a tilde, then ~0 is the tilde of the key

    def test_array_indexes_are_strict(self):
        self.assertTrue(self.ok("#/list/0/name"))
        self.assertTrue(self.ok("#/list/1"))
        for bad in ("#/list/2", "#/list/-1", "#/list/01", "#/list/1.0", "#/list/x", "#/list/", "#/list/\u0661"):
            self.assertFalse(self.ok(bad), bad)

    def test_a_pointer_cannot_go_through_a_scalar(self):
        self.assertFalse(self.ok("#/a~0b/x"))
        self.assertFalse(self.ok("#/empty/x"))


class FileRefTest(unittest.TestCase):
    def test_relative_files_are_checked_next_to_the_document(self):
        with tempfile.TemporaryDirectory() as name:
            base = Path(name)
            (base / "schemas").mkdir()
            (base / "schemas" / "a.json").write_text("{}", encoding="utf-8")
            (base / "openapi").mkdir()
            path = base / "openapi" / "doc.json"
            self.assertTrue(resolves({}, path, "../schemas/a.json"))
            self.assertFalse(resolves({}, path, "../schemas/b.json"))
            self.assertFalse(resolves({}, path, "../schemas"))  # a folder is not a file
            self.assertTrue(resolves({}, path, "../schemas/a.json#/anything"))
            self.assertFalse(resolves({}, path, "../schemas/b.json#/anything"))


if __name__ == "__main__":
    unittest.main()
