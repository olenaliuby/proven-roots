"""Checks a file against references/family.schema.json. Covers only the parts of JSON Schema used there."""
import json
import re
from pathlib import Path

SCHEMA = json.loads((Path(__file__).resolve().parent.parent / "references/family.schema.json").read_text(encoding="utf-8"))
KINDS = {"object": dict, "array": list, "string": str, "boolean": bool, "integer": int, "number": (int, float)}


def faults(value, rule=None, path=""):
    rule = SCHEMA if rule is None else rule
    if "$ref" in rule:
        rule = SCHEMA["$defs"][rule["$ref"].split("/")[-1]]
    if "anyOf" in rule:
        found = [list(faults(value, r, path)) for r in rule["anyOf"]]
        if all(found):
            yield from min(found, key=len)
        return
    kind = rule.get("type")
    if kind and (not isinstance(value, KINDS[kind]) or kind in ("integer", "number") and isinstance(value, bool)):
        yield f"{path or 'file'}: should be {kind}"
        return
    if "enum" in rule and value not in rule["enum"]:
        yield f"{path}: {value!r} is not one of {', '.join(map(str, rule['enum']))}"
    if "pattern" in rule and not re.search(rule["pattern"], value):
        yield f"{path}: {value!r} has an unexpected form"
    if isinstance(value, dict):
        for k in rule.get("required", []):
            if k not in value:
                yield f"{path or 'file'}: {k} is missing"
        known, other = rule.get("properties", {}), rule.get("additionalProperties", True)
        for k, v in value.items():
            at = f"{path}.{k}" if path else k
            if k in known:
                yield from faults(v, known[k], at)
            elif other is False:
                yield f"{at}: unknown field"
            elif isinstance(other, dict):
                yield from faults(v, other, at)
    if isinstance(value, list) and "items" in rule:
        for n, v in enumerate(value):
            yield from faults(v, rule["items"], f"{path}[{n}]")
