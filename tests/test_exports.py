"""Local artifact, gating and configuration regressions; no service access."""

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("configure", ROOT / "tools/configure.py")
configure = importlib.util.module_from_spec(spec)
spec.loader.exec_module(configure)


def load(slug):
    return json.loads((ROOT / slug / "workflow.json").read_text())


def reachable(flow, start, branch=None):
    seen = set()
    queue = [start]
    if branch is not None:
        queue = [e["node"] for e in flow["connections"].get(start, {}).get("main", [])[branch]]
    while queue:
        node = queue.pop()
        if node in seen:
            continue
        seen.add(node)
        for group in flow["connections"].get(node, {}).get("main", []):
            queue.extend(e["node"] for e in group)
    return seen


class ExportTests(unittest.TestCase):
    def test_exactly_five_inactive_templates(self):
        files = list(ROOT.glob("*/workflow.json"))
        self.assertEqual(len(files), 5)
        self.assertTrue(all(not json.loads(p.read_text())["active"] for p in files))

    def test_rejection_cannot_send_offer(self):
        self.assertNotIn("Send client offer", reachable(load("lead-to-offer"), "Approved", 1))

    def test_rejection_cannot_send_newsletter(self):
        self.assertNotIn(
            "Send newsletter",
            reachable(load("newsletter-automat"), "Edition approved", 1),
        )

    def test_get_booking_link_does_not_mutate_booking(self):
        self.assertNotIn(
            "Save response", reachable(load("rezerwacje-przypomnienia"), "Booking link")
        )

    def test_bad_token_cannot_mutate_booking(self):
        f = load("rezerwacje-przypomnienia")
        self.assertNotIn("Save response", reachable(f, "Authorized response", 1))

    def test_attachment_binary_survives_set(self):
        f = load("faktury-ocr")
        node = next(n for n in f["nodes"] if n["name"] == "Attachment")
        self.assertTrue(node["parameters"]["includeOtherFields"])
        self.assertFalse(node["parameters"]["options"]["stripBinary"])

    def test_nested_config_quotes_and_newlines_preserved(self):
        value = 'First line\n"Quoted" and apostrophe\'s text'
        out = configure.replace(
            {"jsonOutput": '{"template":"{{OFFER_TEMPLATE}}"}'},
            {"OFFER_TEMPLATE": value},
        )
        self.assertEqual(json.loads(out["jsonOutput"])["template"], value)

    def test_missing_placeholder_fails(self):
        with self.assertRaises(ValueError):
            configure.replace("{{OWNER_EMAIL}}", {})

    def test_unresolved_replacement_fails(self):
        with self.assertRaises(ValueError):
            configure.replace("{{OWNER_EMAIL}}", {"OWNER_EMAIL": "{{MISSING}}"})

    def test_expressions_are_untouched(self):
        value = "={{ $json.email }}"
        self.assertEqual(configure.replace(value, {}), value)

    def test_export_columns_exist_in_csv(self):
        import csv

        for path in ROOT.glob("*/workflow.json"):
            for node in json.loads(path.read_text())["nodes"]:
                if node["type"] != "n8n-nodes-base.googleSheets":
                    continue
                p = node["parameters"]
                tab = p["sheetName"]["value"]
                with (path.parent / "dane_testowe" / f"{tab}.csv").open() as stream:
                    headers = next(csv.reader(stream))
                for key in p.get("columns", {}).get("value", {}):
                    self.assertIn(key, headers, (path, key))
                for item in p.get("filtersUI", {}).get("values", []):
                    self.assertIn(item["lookupColumn"], headers)

    def test_known_types_match_pinned_inventory(self):
        registry = json.loads((ROOT / "validation/node_types.json").read_text())
        versions = {n["type"]: n["typeVersion"] for n in registry["nodes"]}
        for p in ROOT.glob("*/workflow.json"):
            for node in json.loads(p.read_text())["nodes"]:
                self.assertEqual(versions[node["type"]], node["typeVersion"])


if __name__ == "__main__":
    unittest.main()
