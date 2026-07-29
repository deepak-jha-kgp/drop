# Drop v4 — the bright pocket for everything worth keeping

## Job

Capture a thought, link, receipt, document, or Telegram forward in one move.
Drop's curator turns the raw fragment into a titled, tagged, searchable memory.

## World

Drop lives in the few seconds between “this matters” and “I do not have time to
organize it.” It should feel like a beautifully made pocket: bright, forgiving,
fast to open, and quietly intelligent after it closes.

Its visual world is crisp paper on soft lavender-grey, grounded by deep ink blue.
Electric periwinkle owns capture and navigation; warm apricot marks human input;
sky, mint, and lemon identify kinds of memory. Color is generous but disciplined:
one dominant family, a few purposeful accents, and no generic dashboard rainbow.

## Product promise

> Keep it now. Find it later.

- The first screen begins with capture, not analytics.
- Quick capture modes sit directly below the capture card.
- Raw content remains visible while the curator works.
- Agent enrichment updates the same record live.
- Delight belongs to durable filing, not a bare click.
- Labels, icons, controls, and memory copy remain readable at 375px.

## Page map

### Home

The first 30 seconds. Shows a large text/link capture card followed immediately
by three real capture tools: Photo opens the camera or image picker, Voice opens
an in-browser recorder, and Telegram opens the connected bot. A compact live-state
summary, items currently being filed, and the three most recently filed memories
follow.

Data: `vault_items`.

Actions: capture text/link through `save_item`; upload a photo to `/inbox`, add an
optional caption, and create its `vault_items` row; record audio, preserve its
browser transcript and duration, upload it to `/inbox`, and create its
`vault_items` row; open the Telegram bot; open a recent item or the full inbox.

### Inbox

The searchable memory stream. Shows `Everything`, `Filed`, `Needs review`, and
`Archived` filters. Every item exposes title, summary, source, age, status, and
tags at a readable size.

Data: `vault_items`.

Actions: search, filter, open detail, pin/unpin, archive/restore, copy durable
file path.

### Collections

A computed view of stable tags across active memories. Each collection has a
distinct color treatment, count, and recent titles. Selecting one opens the
Inbox filtered to that tag.

Data: `vault_items.tags`.

Actions: open a collection.

### Pinned

A quiet retrieval shelf containing only active pinned memories.

Data: `vault_items.pinned`.

Actions: open detail, unpin, archive, copy durable file path.

### Activity

The append-only history of capture, classification, review, pin, and archive
events, grouped as a readable timeline.

Data: `vault_events`.

Actions: open the related memory when it still exists.

## Signature scenario

1. Paste a URL into the Home capture card and tap `Save to Drop`, or capture a
   photo / voice note from the real media controls directly below it.
2. The card closes into a small drop-and-ripple moment.
3. The new row appears under `Being filed` with the raw URL intact.
4. The datastore trigger wakes `vault-curator-agent`.
5. The same row receives a specific title, summary, tags, entities, confidence,
   and `why_it_matters` without polling.
6. A local check bloom marks the durable transition to `Filed`.
7. The item appears in Recent and its tag collections become immediately useful.

## Mobile interaction rules

- Full-screen at 860px and below; centered 480px device preview on desktop.
- Bottom navigation has five aligned destinations, 23px icons, 10px labels, and
  no detached or duplicated center action.
- Page titles are 28px; primary row text is 14–16px; metadata never drops below
  10px; search and inputs are at least 14px.
- Every touch target is at least 44px.
- Photo, Voice, and Telegram sit directly beneath capture and each performs the
  labeled action; no button exists only to change a placeholder.
- Memory detail opens as a bottom sheet; no action is hover-only.

## Motion and delight

- Capture: the mark falls into a drawn ripple while the card compresses once.
- Curating: a narrow periwinkle line travels across only the unfinished item.
- Filed: an SVG check draws, the row settles, and three tiny color sparks bloom.
- Collection cards: abstract paper shapes drift by 2–4px, never enough to impede
  reading.
- Dedupe: the existing memory receives one warm highlight and opens.
- Reduced motion preserves every state and removes transforms.

## Designed states

- Loading: branded drop-and-ripple plus structured skeleton rows.
- Empty home: capture remains complete and primary.
- Empty filter/collection: clear copy and a route back to capture.
- Curating: raw content, source, and `Reading · Naming · Filing`.
- Filed: title, summary, tags, and curator detail.
- Needs review: lemon treatment plus the concrete rationale.
- Archived: quiet neutral treatment with Restore.
- Offline/reconnecting: existing content remains usable and the header exposes
  connection state.
- Error: draft is retained and the message is actionable.

## Realtime and API discipline

- Fetch `vault_items` and `vault_events` once after authentication.
- Subscribe with `datastore.watchChanges`; never poll.
- Reconcile changed item records by id and preserve local open/detail state.
- Run `save_item` for capture.
- Update `vault_items` and append `vault_events` for pin/archive actions.
