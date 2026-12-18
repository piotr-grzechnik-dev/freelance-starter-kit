"""Render business placeholders safely; never publishes or connects to a service."""

import argparse
import json
import re
from pathlib import Path

TOKEN = re.compile(r"\{\{([A-Z][A-Z0-9_]+)\}\}")


def replace(value, values):
    if isinstance(value, dict):
        return {k: replace(v, values) for k, v in value.items()}
    if isinstance(value, list):
        return [replace(v, values) for v in value]
    if not isinstance(value, str):
        return value
    match = TOKEN.fullmatch(value)
    if match:
        name = match[1]
        if name not in values:
            raise ValueError(f"Missing placeholder: {name}")
        replacement = values[name]
        if not isinstance(replacement, str) or not replacement.strip() or TOKEN.search(replacement):
            raise ValueError(f"Provide a non-empty resolved string: {name}")
        return replacement
    if value.lstrip().startswith(("{", "[")):
        try:
            nested = json.loads(value)
        except json.JSONDecodeError:
            pass
        else:
            return json.dumps(replace(nested, values), ensure_ascii=False)
    if TOKEN.search(value):
        raise ValueError("Embedded placeholder requires manual configuration")
    return value


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workflow", type=Path)
    p.add_argument("values", type=Path)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    try:
        values = json.loads(args.values.read_text())
        if not isinstance(values, dict):
            raise ValueError("Values must be a JSON object keyed by placeholder name")
        flow = replace(json.loads(args.workflow.read_text()), values)
        assert flow["active"] is False
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with args.out.open("x") as out:
            json.dump(flow, out, ensure_ascii=False, indent=2)
            out.write("\n")
        args.out.chmod(0o600)
        print(f"Prepared inactive workflow: {args.out}")
    except (ValueError, OSError, AssertionError) as error:
        p.exit(2, f"Configuration error: {error}\n")


if __name__ == "__main__":
    main()
