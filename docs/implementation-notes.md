# Drop implementation notes

# Drop

Forward anything from Telegram and watch a background curator turn it into a durable,
searchable memory. Telegram is the capture surface; the live single-page app is the
memory stream; the datastore-triggered curator keeps working after the chat ends.

## Architecture

```text
Telegram DM / app composer
          │
          ▼
vault-agent ──▶ save_item ──▶ /inbox + vault_items + captured event
                                  │ INSERT
                                  ▼
                         curate-on-capture
                                  │
                                  ▼
                        vault-curator-agent
                                  │
                                  ▼
                         finalize_item
                                  │
                                  ├──▶ vault_items: filed / needs_review
                                  └──▶ vault_events: classification trail

drop app ◀── live WebSocket changes ── vault_items + vault_events
```

The app also supports direct media capture:

- **Photo** → browser image picker/camera → original file under `/inbox` →
  `capture_kind: photo` item → curator.
- **Voice** → browser `MediaRecorder` + live transcript when available → original
  audio under `/inbox` → `capture_kind: audio` item → curator. The stored
  `content_type` remains `document` for compatibility with the existing table
  enum; `capture_kind` is the user-facing media discriminator.

| Resource | Name | Purpose |
| --- | --- | --- |
| Table | `vault_items` | Durable source, lifecycle, summary, tags, and classification |
| Table | `vault_events` | Append-only capture, curation, pin, and archive history |
| Folders | `/inbox`, `/vault` | Searchable markdown captures and forwarded pod files |
| Function | `save_item` | Coordinated file + item + capture-event write |
| Function | `finalize_item` | Coordinated classification update + audit-event write |
| Agent | `vault-agent` | Fast Telegram capture and retrieval |
| Agent | `vault-curator-agent` | Orthogonal background classification pass |
| Schedule | `curate-on-capture` | Active DATASTORE INSERT trigger on `vault_items` |
| Surface | `telegram` | Custom Telegram bot routed to `vault-agent` |
| App | `drop` | Live editorial memory stream and capture composer |

The product and app scenarios are recorded in [DESIGN.md](DESIGN.md).

## Import on cloud

The live pod shell already exists as `verb-save-vault`.

```bash
lemma --server cloud pods import ./verb-save-vault --pod verb-save-vault --dry-run
lemma --server cloud pods import ./verb-save-vault --pod verb-save-vault
lemma --server cloud --pod verb-save-vault describe
```

Import is partial and non-transactional, so inspect tables, functions, agents,
schedules, surfaces, and the app separately after every import.

## Seed

The seed script captures three intentionally unclassified items. Each insert should
start `vault-curator-agent`.

```bash
bash verb-save-vault/seed/seed.sh
# Override when needed:
# SERVER=dev POD=verb-save-vault bash verb-save-vault/seed/seed.sh
```

## Telegram

The bundled surface uses `credential_mode: CUSTOM`, but deliberately contains no
account id or token. Connector accounts are environment-specific and do not travel
in pod bundles.

The cloud installation is connected to `@lemma_drop_bot`. To reproduce the setup in
another environment, create a Telegram bot, connect its token to the org's
`telegram` auth config, then bind the returned account id:

```bash
lemma --server <server> connectors accounts create \
  --auth-config telegram --credentials-file <protected-credentials.json>
lemma --server <server> --pod verb-save-vault surfaces upsert TELEGRAM \
  --agent vault-agent --account <telegram-account-id> \
  --credential-mode CUSTOM --enabled
```

DM the returned bot a note or link. Expected immediate reply: a capture receipt with
the item id. The background curator then updates the row independently.

## Bottom-up smoke test

```bash
# Capture function: creates item + markdown + event
lemma --server cloud --pod verb-save-vault functions run save_item \
  --file verb-save-vault/payloads/save_item.telegram-text.json

# Replace the sample item id, then verify deterministic finalization
lemma --server cloud --pod verb-save-vault functions run finalize_item \
  --file verb-save-vault/payloads/finalize_item.sample.json

# Agent paths
lemma --server cloud --pod verb-save-vault agents run vault-agent \
  "Save this note: agents should leave durable, visible state."
lemma --server cloud --pod verb-save-vault agents run vault-curator-agent \
  "Curate the newest inbox item that has not been classified."

# Durable state
lemma --server cloud --pod verb-save-vault query run \
  "select title,status,tags,last_classified_at from vault_items order by created_at desc limit 10"
lemma --server cloud --pod verb-save-vault records list vault_events --limit 20
lemma --server cloud --pod verb-save-vault files ls /inbox

# Interface readiness
lemma --server cloud --pod verb-save-vault schedules get curate-on-capture
lemma --server cloud --pod verb-save-vault surfaces get telegram
lemma --server cloud --pod verb-save-vault apps get drop
```

## App deployment and verification

```bash
lemma --server cloud --pod verb-save-vault apps deploy drop \
  verb-save-vault/apps/drop/html.html --yes
lemma --server cloud --pod verb-save-vault apps get drop
lemma --server cloud --pod verb-save-vault apps open drop
```

`apps get drop` must report `READY`. In the rendered app:

1. Submit a note in the composer.
2. Confirm it appears immediately with `Curating`.
3. Confirm the same selected row changes to `Filed` or `Needs review` without a
   page refresh.
4. Search for one of the curator's tags.
5. Pin and archive the row; confirm each action appears in its activity timeline.

## Success criterion

Send an unstructured link or note through Telegram → `save_item` writes a searchable
capture and `captured` event → the INSERT schedule starts the curator → the curator
calls `finalize_item` → the app changes live from raw capture to titled, summarized,
tagged memory → the full journey remains visible in `vault_events`.

## Operational notes

- The current demo table is shared (`enable_rls: false`) because this pod began as a
  team Postbox. A consumer installation should create `vault_items` and
  `vault_events` with RLS enabled from its first import rather than attempting to
  change tenancy after records exist.
- The trigger listens only to `INSERT`. Curator updates do not re-trigger it.
- The Telegram surface handles conversational replies. Background curation is visible
  in the app; truly proactive asynchronous Telegram delivery still requires a
  separate platform send primitive.
- File contents and existing records do not round-trip through bundle import.
