<p align="center">
  <img src="./docs/social-preview.jpg" alt="Drop — send it once, find it later, keep the context." width="100%"/>
</p>

<p align="center">
  <a href="https://lemma.work/import/github/deepak-jha-kgp/drop"><img alt="Run on Lemma" src="https://img.shields.io/badge/Run_on_Lemma-111111?style=for-the-badge"></a>
  <a href="https://github.com/deepak-jha-kgp/drop/fork"><img alt="Fork and make it yours" src="https://img.shields.io/badge/Fork_and_make_it_yours-F4F1EA?style=for-the-badge&amp;logo=github&amp;logoColor=111111"></a>
</p>

<p align="center">A Telegram capture box that cleans up what you send and makes it possible to find again.</p>

## Why it exists

People send themselves links, screenshots, voice notes, and half-finished thoughts because capture has to be fast. The problem comes later: the saved pile has no useful title, no context, and no reliable way to search it.

Drop keeps Telegram as the quick front door, then gives the saved material a quiet place to live.

## What it does

- Accept links, notes, and other captures from Telegram.
- Save the original item before any background work begins.
- Create a useful title, summary, tags, and filing information.
- Keep an event trail for what happened to the item.
- Browse and search the collection from the Drop app.

## What a normal use looks like

You forward a long article from your phone with the note “use this for onboarding.” Drop saves the link immediately, adds a clear title and summary, and files it with the onboarding material. Weeks later, the note and the article are still together.

## How it is built on Lemma

This repository contains the pod itself, not just a screenshot or a prompt. The interface and the parts that do the work are installed together.

- `surfaces/telegram/` — The fast capture entrance.
- `tables/` — Saved items and the events that happened to them.
- `agents/` — One agent helps retrieve the collection; the curator cleans up and files new captures.
- `functions/` — Save the original item first, then finalize the title, summary, and filing details.
- `schedules/` — Start curation when a new capture appears.
- `apps/drop/` — The searchable collection people return to later.

The files in this repo contain the structure and instructions. Your private records, connected accounts, credentials, and deployed URLs are added after import.

## Run it on Lemma

<p>
  <a href="https://lemma.work/import/github/deepak-jha-kgp/drop"><img alt="Run on Lemma" src="https://img.shields.io/badge/Run_on_Lemma-111111?style=for-the-badge"></a>
</p>

The button opens Lemma's import flow for this exact GitHub repository:

`https://lemma.work/import/github/deepak-jha-kgp/drop`

Connect your own Telegram bot, send one item, and confirm that it appears in the app. The repo contains no bot token or personal captures.

<details>
<summary>Import from the command line</summary>

```bash
git clone https://github.com/deepak-jha-kgp/drop.git
cd drop

lemma pods import . --dry-run
lemma pods import .
```

</details>

## Make it yours

You do not need to keep this pod exactly as it is.

1. [Fork the repository](https://github.com/deepak-jha-kgp/drop/fork).
2. Change the instructions, app, tables, or rules for the way you work.
3. Import your fork with `https://lemma.work/import/github/<your-github-name>/<your-repo>`.
4. When it is useful, [show your version here](https://github.com/deepak-jha-kgp/drop/issues/new?template=show-your-version.yml&title=%5BRemix%5D+) with one screenshot and a short note about what changed.

If this pod saved you from rebuilding the same thing, star the repo so the useful versions are easier to find.

## Repository guide

- [Implementation notes](./docs/implementation-notes.md)
- [Social preview](./docs/social-preview.jpg)
- [Contributing](./CONTRIBUTING.md)
- [Security](./SECURITY.md)

## Share

<p>
  <a href="https://twitter.com/intent/tweet?text=Drop%3A%20A%20Telegram%20capture%20box%20that%20cleans%20up%20what%20you%20send%20and%20makes%20it%20possible%20to%20find%20again.&amp;url=https%3A%2F%2Fgithub.com%2Fdeepak-jha-kgp%2Fdrop"><img alt="Share on X" src="https://img.shields.io/badge/Share_on_X-111111?style=for-the-badge&amp;logo=x"></a>
  <a href="https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fgithub.com%2Fdeepak-jha-kgp%2Fdrop"><img alt="Share on LinkedIn" src="https://img.shields.io/badge/Share_on_LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin"></a>
  <a href="https://bsky.app/intent/compose?text=Drop%3A%20A%20Telegram%20capture%20box%20that%20cleans%20up%20what%20you%20send%20and%20makes%20it%20possible%20to%20find%20again.%20https%3A%2F%2Fgithub.com%2Fdeepak-jha-kgp%2Fdrop"><img alt="Share on Bluesky" src="https://img.shields.io/badge/Share_on_Bluesky-1185FE?style=for-the-badge&amp;logo=bluesky&amp;logoColor=white"></a>
</p>
