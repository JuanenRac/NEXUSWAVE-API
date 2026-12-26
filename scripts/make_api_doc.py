"""NEXUSWAVE-API - writes docs/API.md, the list of operations, from the contract files.

    python scripts/make_api_doc.py            write the document
    python scripts/make_api_doc.py --check    exit 1 when it is out of date

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Iterator

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT = ROOT / "docs" / "API.md"
HTTP = (("Server", "openapi/nexuswave-server.openapi.json"), ("Node", "openapi/nexuswave-node.openapi.json"))
EVENTS = "asyncapi/nexuswave-events.asyncapi.json"
METHODS = ("get", "put", "post", "patch", "delete")
CREDENTIALS = {"readToken": "read token", "ingestToken": "ingest token", "adminToken": "administrator token",
               "session": "session"}


def _load(name: str) -> dict[str, Any]:
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def access(operation: dict[str, Any]) -> str:
    """The credentials an operation declares; an empty requirement means that none is also accepted."""
    declared = operation.get("security")
    if not declared:
        return "none declared"
    names = [CREDENTIALS.get(name, name) for requirement in declared for name in requirement]
    if any(not requirement for requirement in declared):
        names.insert(0, "none")
    return " or ".join(names)


def roles(operation: dict[str, Any]) -> str:
    """The roles of an account that may call the operation; a dash when no account is involved."""
    declared = operation.get("x-nexuswave-roles")
    if not declared:
        return "-"
    return "any" if len(declared) == 4 else ", ".join(declared)


# The codes of an error answer are written in its description, in brackets: (`busy`, `no_plan`).
CODES = re.compile(r"\((`[a-z0-9_]+`(?:, `[a-z0-9_]+`)*)\)")


def error_answers(document: dict[str, Any]) -> Iterator[tuple[str, str, str]]:
    """(operation, status, description) of every 4xx and 5xx answer of a contract."""
    for path, item in document["paths"].items():
        for method in METHODS:
            for status, answer in item.get(method, {}).get("responses", {}).items():
                if status[0] in "45":
                    yield f"{method.upper()} {path}", status, answer.get("description", "")


def error_codes(document: dict[str, Any]) -> dict[str, tuple[list[str], int]]:
    """Each error code with the HTTP statuses that carry it and the number of operations that may answer it."""
    found: dict[str, tuple[set[str], set[str]]] = {}
    for operation, status, description in error_answers(document):
        for group in CODES.findall(description):
            for code in group.replace("`", "").split(", "):
                statuses, operations = found.setdefault(code, (set(), set()))
                statuses.add(status)
                operations.add(operation)
    return {code: (sorted(found[code][0]), len(found[code][1])) for code in sorted(found)}


def build() -> str:
    lines = ["# Operations", "",
             "Written by `python scripts/make_api_doc.py` from the contract files, which are the source. "
             "The access column is what the contract declares; a server may ask for less or more according to its settings.",
             ""]
    for title, name in HTTP:
        document = _load(name)
        lines += [f"## {title} (HTTP)", "", f"File: `{name}`.", "", "| Method | Path | Access | Roles | Summary |",
                  "|---|---|---|---|---|"]
        for path, item in document["paths"].items():
            for method in METHODS:
                if method in item:
                    operation = item[method]
                    lines.append(f"| {method.upper()} | `{path}` | {access(operation)} | "
                                 f"{roles(operation)} | {_cell(operation.get('summary', ''))} |")
        lines.append("")
        codes = error_codes(document)
        if codes:
            lines += [f"### {title} error codes", "",
                      "The `error` of an answer that is not a success. A client treats a code it does not know by its "
                      "HTTP status.", "", "| Code | Status | Operations |", "|---|---|---|"]
            lines += [f"| `{code}` | {', '.join(statuses)} | {count} |" for code, (statuses, count) in codes.items()]
            lines.append("")
        limits = document.get("x-nexuswave-rate-limits")
        if limits:
            lines += [f"### {title} rate limits", "", "| Limit | Answer | Default | Window | Setting | What it counts |",
                      "|---|---|---|---|---|---|"]
            for key, limit in limits.items():
                window = f"{limit['window_ms'] // 1000} s" if "window_ms" in limit else "-"
                setting = f"`{limit['setting']}`" if "setting" in limit else "-"
                lines.append(f"| {key.replace('_', ' ')} | {limit['status']} `{limit['error']}` | {limit['default']} | "
                             f"{window} | {setting} | {_cell(limit['description'])} |")
            lines.append("")
    lines += ["## Events", "", f"File: `{EVENTS}`.", "", "| Channel | Address | Description |", "|---|---|---|"]
    for name, channel in _load(EVENTS)["channels"].items():
        lines.append(f"| {name} | `{channel['address']}` | {_cell(channel.get('description', ''))} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    text = build()
    if "--check" in argv:
        current = DOCUMENT.read_text(encoding="utf-8") if DOCUMENT.is_file() else ""
        if current != text:
            print("docs/API.md is out of date: run python scripts/make_api_doc.py")
            return 1
        return 0
    DOCUMENT.write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
