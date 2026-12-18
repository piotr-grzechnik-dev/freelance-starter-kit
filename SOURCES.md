# Public reference sources

Checked 17 December 2026. These are documentation/source links, not operational
customer endpoints. No credentials were used to read them.

- [n8n stable version](https://docs.n8n.io/changelog): 3.6.6 at verification.
- [Tagged n8n source](https://github.com/n8n-io/n8n/tree/n8n%403.6.6/packages/nodes-base/nodes): exact node definitions. Per-node file hashes and links are in `validation/node_types.json`.
- [SMTP send and wait](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.sendemail/): mail and human response capabilities. Templates use a submitted custom form.
- [IMAP trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.emailimap/): resolved attachments and mailbox behavior.
- [Sheets operations](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlesheets/sheet-operations/): read filters, explicit mappings and RAW input.
- [Server CLI](https://docs.n8n.io/deploy/host-n8n/configure-n8n/use-the-command-line.md): isolated import command.
- [Concurrency](https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/control-concurrency.md): production limit and exclusions.
- [OCR.space request and response format](https://ocr.space/ocrapi): multipart file, API-key header and parsed text fields.
- [Chat Completions](https://developers.openai.com/api/reference/resources/chat): request messages, JSON Object and completion metadata. Select a model supporting these parameters.
- [Twilio Messages](https://www.twilio.com/docs/messaging/api/message-resource): form-encoded message creation and acceptance versus delivery state.

Only interface names and documented behavior were used. No third-party
implementation source is bundled. Workflows and authoring tools were written
independently. Source checks are not a substitute for import and account-level
acceptance tests on the customer's instance.
