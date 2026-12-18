# Freelance Starter Kit

[![CI](https://github.com/piotr-grzechnik-dev/freelance-starter-kit/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/piotr-grzechnik-dev/freelance-starter-kit/actions/workflows/ci.yml)

**Five focused n8n automation templates for small businesses.**

Each product includes an inactive workflow export, Polish deployment instructions,
a plain-language sales sheet and fictional test data. These are configurable
implementation starters, not preconnected services or guarantees of delivery.

| Template | What it does | Human decision |
| --- | --- | --- |
| [Lead to offer](lead-to-offer/WDROZENIE.md) | Validate a form, record a lead, draft an offer and send it | Owner approves the exact draft |
| [Invoice OCR](faktury-ocr/WDROZENIE.md) | Read invoice attachments, extract fields, record deadlines and send summaries | Staff verifies extracted values |
| [Newsletter](newsletter-automat/WDROZENIE.md) | Turn recent notes into a newsletter and log individual sends | Owner approves each edition |
| [FAQ reception](chat-recepcja/WDROZENIE.md) | Match questions to approved FAQ answers and escalate uncertainty | Staff handles escalations |
| [Booking reminders](rezerwacje-przypomnienia/WDROZENIE.md) | Send two reminder stages, accept confirmation/cancellation and email the daily schedule | Customer submits a decision |

## Why this exists

Small businesses need bounded improvements to everyday work, with clear
ownership and a practical handover. This kit turns five repeatable needs into
inspectable workflow templates, acceptance cases and plain-language sales material.

## Start here

1. Read the chosen `WDROZENIE.md`, [deployment checklist](CHECKLISTA_WDROZENIA.md)
   and [configuration inventory](CENNIK_PLACEHOLDEROW.md).
2. Import that folder's `workflow.json` into a **non-production, inactive** workflow.
3. Create the required spreadsheet tabs from the supplied CSV headers.
4. Replace business placeholders and select your own n8n credentials. Keep secret
   values in Credentials, not in workflow JSON or Git.
5. Run the documented acceptance cases using your own test inbox/phone and a copy
   of the spreadsheet. Publish only after reviewing results with the client.

Choose one template at a time. No custom nodes, external helper server or database
is required by the kit. The workflows use standard n8n nodes and bounded expressions.
They do require a functioning n8n instance and the listed third-party accounts.

## Compatibility and evidence

Reference release: **n8n 3.6.6**, identified as stable in the official changelog on
17 December 2026. Node types, versions and relevant parameter shapes were checked
against the source tag `n8n@3.6.6`, rather than the moving development branch.
See [sources](SOURCES.md) and [node inventory](validation/node_types.json).

**Local n8n import was not executed.** An isolated npm attempt failed because the
agent environment could not resolve the npm registry. The available verification
is structural JSON validation, graph/reference checks, public node definitions
and offline tests of the exported expressions. This is the fallback explicitly
allowed in the brief, not proof of end-to-end integrations.

Run the independent checks without installing n8n:

```bash
python3 tools/validate.py
node tests/check_expressions.cjs
python3 -m unittest discover -s tests -p 'test_*.py'
```

Python 3.11+ and Node.js 20+ are sufficient for these offline checks. The workflow
runtime has its own version requirements. No credentials or network calls are
used by these checks.

If n8n 3.6.6 is available locally, a disposable import check can be run with:

```bash
mkdir -p local/n8n-import
N8N_USER_FOLDER="$PWD/local/n8n-import" N8N_DIAGNOSTICS_ENABLED=false \
  npx --yes --package=n8n@3.6.6 n8n import:workflow \
  --input=lead-to-offer/workflow.json
```

Repeat the import for the other four folders. This downloads packages if needed
and writes only the specified isolated n8n configuration/database. It does not
publish workflows. Import alone does not test credentials, actual node execution,
provider limits or mail delivery. The kit has never sent a customer message.

## Decisions and boundaries

- **Human approval uses a submitted form**, not a GET link that mail scanners
  might follow. Expiration never counts as approval.
- **Google Sheets is a simple business register**, not a transactional lock.
  Serialize executions that reserve records; do not run concurrent manual copies.
  Concurrent multi-writer deduplication is outside this kit's guarantees.
- **Sending is not delivery.** A reserved `sending` record after a failure needs
  investigation at the provider before retry. SMTP has no exactly-once contract.
- **Inputs are data.** LLM requests cannot select recipients, execute tools or
  change credentials. FAQ responses are copied from approved entries.
- **No spreadsheet formulas from user text.** Writes use RAW cell input.
- **Minimal variants:** notes instead of RSS, SMTP instead of a mailing platform,
  a bookings spreadsheet instead of a calendar adapter. A working unsubscribe
  mechanism is supplied by the client's existing mailing setup.
- **No real endpoints or secrets** are embedded in exports. URLs in `SOURCES.md`
  and the node inventory are public reference documentation, not operational
  endpoints. Fictional addresses use the reserved `example.invalid` domain.

Business configuration can also be rendered into ignored local files:

```bash
python3 tools/configure.py lead-to-offer/workflow.json local/values.json \
  --out local/lead-to-offer.json
```

Supply a JSON object mapping placeholder names to values. This helper refuses
missing placeholders and existing output files. It does not activate anything.
Passwords/API keys still belong only in n8n Credentials.

## Contents

- `*/workflow.json`: importable-format workflow templates, inactive by default.
- `*/WDROZENIE.md`: Polish setup, mappings, tests and operational limitations.
- `*/KARTA_SPRZEDAZOWA.md`: Polish one-page product description.
- `*/dane_testowe/`: fictional requests, service responses and spreadsheet headers.
- [OFERTA.md](OFERTA.md): author-only packaging and proposed price guidance.
- [SUMMARY.md](SUMMARY.md): ordered milestone log and verification scope.
- `tools/`: reproducible export builder, documentation inventory and validators.

The builder regenerates all five exports with `python3 tools/build_workflows.py 3`.
`python3 tools/write_docs.py` refreshes per-template documentation. These scripts
are authoring tools, not runtime servers. Edit business configuration in a separate
local copy, since rebuilding replaces the committed template exports.

## License

[MIT](LICENSE), copyright © 2026 Piotr Grzechnik.

## About the author

**Piotr Grzechnik, AI Solutions Architect.**

[LinkedIn](https://github.com/piotr-grzechnik-dev)
