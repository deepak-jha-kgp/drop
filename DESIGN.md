# Drop — product design

## Promise

Forward a thought, link, screenshot, document, or voice-derived note from Telegram.
Drop captures it immediately, then keeps working after the chat ends: a curator agent
titles, summarizes, tags, and files it into a durable, searchable memory stream.

## Unit of work

One `vault_items` row is one drop. Its lifecycle is:

`inbox → filed | needs_review → archived`

`vault_events` is the append-only history of capture, classification, review, and
archive actions.

## Resources

- `vault_items`: the durable object and app feed.
- `vault_events`: append-only activity history for each item.
- `/inbox` and `/vault`: searchable markdown captures and forwarded pod files.
- `save_item`: deterministic capture; writes the file, item row, and capture event.
- `finalize_item`: deterministic finalization; updates the row and appends a
  classification event.
- `vault-agent`: Telegram-facing capture and retrieval agent.
- `vault-curator-agent`: datastore-triggered classification agent.
- `curate-on-capture`: active INSERT trigger on `vault_items`.
- `telegram`: system-bot DM surface routed to `vault-agent`.
- `drop`: no-build single-page app.

## First 30 seconds

The app opens on a live editorial stream, not a dashboard. The newest drop is
selected. Its source, summary, tags, classification rationale, and full event trail
are visible beside the feed. A compact capture composer lets a user drop text or a
URL without leaving the page.

## Core scenarios

1. Forward a link in Telegram → receive an immediate capture receipt → the item
   appears in the app as `inbox` → the curator changes it live to `filed`, with a
   useful title, summary, tags, and rationale.
2. Paste a note into the app → `save_item` captures it → the same datastore trigger
   curates it → the selected detail updates without polling.
3. Search by title, summary, tag, or source; open a result and inspect its event
   trail.
4. Pin or archive an item from the app; its state updates in place.

## Designed states

- Loading: quiet skeleton rows and detail blocks.
- Empty: one clear composer and an example Telegram prompt.
- Processing: `Inbox · curating` badge with visible capture event.
- Needs review: amber badge and the curator rationale.
- Error: inline retry-safe message; existing content remains readable.
- Mobile: the feed becomes the first screen and detail opens below the selection.

## Hero moment

Send an unstructured link or note in Telegram. Open Drop and watch the same row
change from a raw capture into a titled, summarized, tagged memory without a refresh.

