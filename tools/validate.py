"""Offline export and documentation checks. Not an n8n runtime emulator."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDER = re.compile(r"\{\{([A-Z][A-Z0-9_]+)\}\}")
VERSIONS = {
    "webhook": 2.3,
    "respondToWebhook": 1.5,
    "set": 3.5,
    "if": 2.4,
    "googleSheets": 4.7,
    "httpRequest": 4.5,
    "emailSend": 2.1,
    "emailReadImap": 2.2,
    "scheduleTrigger": 1.4,
    "splitOut": 1.1,
    "aggregate": 1,
    "filter": 2.4,
    "rssFeedRead": 1.2,
}


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)


def validate(path):
    raw = path.read_text()
    flow = json.loads(raw)
    nodes = flow["nodes"]
    names = {n["name"] for n in nodes}
    assert len(names) == len(nodes), f"{path}: duplicate node names"
    assert len({n["id"] for n in nodes}) == len(nodes)
    assert flow["active"] is False
    assert flow["settings"]["timezone"] == "Europe/Warsaw"
    assert flow["settings"]["executionOrder"] == "v1"
    incoming = set()
    for node in nodes:
        kind = node["type"].removeprefix("n8n-nodes-base.")
        assert node["type"].startswith("n8n-nodes-base.") and kind in VERSIONS, kind
        assert node["typeVersion"] == VERSIONS[kind], (kind, node["typeVersion"])
        assert len(node["position"]) == 2
        assert not node.get("continueOnFail") and not node.get("retryOnFail")
        for value in strings(node.get("credentials", {})):
            assert PLACEHOLDER.fullmatch(value), "Credential must be a placeholder"
        for value in strings(node["parameters"]):
            assert not re.search(r"https?://", value), "Literal operational URL"
            for referenced in re.findall(r"\$\(['\"]([^'\"]+)['\"]\)", value):
                assert referenced in names, (node["name"], referenced)
        if kind == "httpRequest":
            assert (
                node["parameters"].get("authentication") == "genericCredentialType"
                or node["parameters"].get("method") == "GET"
            )
            assert node["parameters"]["options"]["timeout"] > 0
        if kind == "googleSheets" and node["parameters"]["operation"] != "read":
            assert node["parameters"]["options"]["cellFormat"] == "RAW"
        if kind == "emailSend" and node["parameters"]["operation"] == "sendAndWait":
            assert node["parameters"]["responseType"] == "customForm"
            assert "limitWaitTime" in node["parameters"]["options"]
    for source, channels in flow["connections"].items():
        assert source in names
        for groups in channels.values():
            for group in groups:
                for edge in group:
                    assert edge["node"] in names and edge["type"] == "main" and edge["index"] == 0
                    incoming.add(edge["node"])
    for n in nodes:
        kind = n["type"].split(".")[-1]
        if kind not in {"webhook", "scheduleTrigger", "emailReadImap"}:
            assert n["name"] in incoming, ("unreachable root", n["name"])
    for filename in ["WDROZENIE.md", "KARTA_SPRZEDAZOWA.md"]:
        assert (path.parent / filename).is_file(), filename
    assert list((path.parent / "dane_testowe").glob("*"))
    sale = (path.parent / "KARTA_SPRZEDAZOWA.md").read_text()
    assert not re.search(r"\b(webhook|API|LLM|SMTP|JSON|OAuth)\b", sale, re.IGNORECASE)
    return len(nodes), set(PLACEHOLDER.findall(raw))


def main():
    workflows = sorted(ROOT.glob("*/workflow.json"))
    assert workflows, "No workflows"
    all_tokens = set()
    for p in workflows:
        count, tokens = validate(p)
        all_tokens |= tokens
        print(f"PASS {p.parent.name}: {count} nodes, {len(tokens)} placeholders")
    table = ROOT / "CENNIK_PLACEHOLDEROW.md"
    if table.exists():
        missing = all_tokens - set(PLACEHOLDER.findall(table.read_text()))
        assert not missing, missing
    print(f"PASS {len(workflows)} workflows; {len(all_tokens)} distinct placeholders")
    print("Scope: JSON, graph, known node versions, references and local documentation only.")


if __name__ == "__main__":
    main()
