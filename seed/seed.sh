#!/usr/bin/env bash
set -euo pipefail

SERVER="${SERVER:-cloud}"
POD="${POD:-verb-save-vault}"

lemma --server "$SERVER" --pod "$POD" functions run save_item --data '{
  "title":"The durable agent-app pattern",
  "text":"People use the app; agents work through it. The product is the durable state, visible activity, and the decisions the agent advances after the conversation ends.",
  "source_type":"manual",
  "source_label":"Product notebook",
  "tags":[],
  "target":"inbox"
}'

lemma --server "$SERVER" --pod "$POD" functions run save_item --data '{
  "title":"Bengaluru weekend list",
  "text":"Try the early Lalbagh walk, the bookshop on Church Street, and a quiet breakfast nearby. Save this for a free Saturday.",
  "source_type":"telegram",
  "source_label":"Forwarded from Telegram",
  "tags":[],
  "target":"inbox"
}'

lemma --server "$SERVER" --pod "$POD" functions run save_item --data '{
  "url":"https://www.postgresql.org/docs/current/textsearch.html",
  "text":"PostgreSQL full text search reference. Compare this with hybrid retrieval for small personal archives.",
  "source_type":"web",
  "source_label":"Reading list",
  "tags":[],
  "target":"inbox"
}'

