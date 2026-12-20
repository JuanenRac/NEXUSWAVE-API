"""NEXUSWAVE-API - resolution of $ref values.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Iterator


def refs(value: Any) -> Iterator[str]:
    """Every $ref found anywhere in a document."""
    if isinstance(value, dict):
        for key, item in value.items():
            if key == "$ref":
                yield item
            else:
                yield from refs(item)
    elif isinstance(value, list):
        for item in value:
            yield from refs(item)


def resolves(document: dict[str, Any], path: Path, ref: str) -> bool:
    if not ref.startswith("#/"):
        return (path.parent / ref).is_file()
    node: Any = document
    for part in ref[2:].split("/"):
        if not isinstance(node, dict) or part not in node:
            return False
        node = node[part]
    return True
