"""NEXUSWAVE-API - resolution of $ref values.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Iterator
from urllib.parse import unquote


def refs(value: Any) -> Iterator[str]:
    """Every $ref found anywhere in a document."""
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "$ref" and not isinstance(item, (dict, list)):
                yield item
            else:
                # a schema may have a property that is named "$ref": look inside it
                yield from refs(item)
    elif isinstance(value, list):
        for item in value:
            yield from refs(item)


def resolves(document: dict[str, Any], path: Path, ref: Any) -> bool:
    """Whether a reference points at something: the document itself, a JSON pointer or a file."""
    if not isinstance(ref, str):
        return False
    if ref == "#":
        return True
    if not ref.startswith("#/"):
        return (path.parent / unquote(ref.split("#", 1)[0])).is_file()
    node: Any = document
    for raw in ref[2:].split("/"):
        part = unquote(raw).replace("~1", "/").replace("~0", "~")
        if isinstance(node, dict) and part in node:
            node = node[part]
        elif isinstance(node, list) and re.fullmatch(r"0|[1-9][0-9]*", part) and int(part) < len(node):
            node = node[int(part)]
        else:
            return False
    return True
