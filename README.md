<p align="center">
  <img src="./docs/social-preview.svg" alt="Drop — Forward anything from Telegram and watch it become durable, searchable memory." width="100%"/>
</p>

<p align="center">
  <a href="https://lemma.work"><img alt="Built with Lemma" src="https://img.shields.io/badge/built%20with-Lemma-111318?style=flat-square"></a>
  <img alt="Human in the loop" src="https://img.shields.io/badge/agents-in%20the%20loop-7c3aed?style=flat-square">
  <img alt="Durable state" src="https://img.shields.io/badge/state-durable-111318?style=flat-square">
</p>

<p align="center">
  <strong>Forward anything from Telegram and watch it become durable, searchable memory.</strong><br/>
  <sub>A capture stream with a background curator that titles, summarizes, tags, and files what you send.</sub>
</p>



## The product loop

<table>
  <tr>
    <td align="center" width="25%">
      <strong>01</strong><br/>
      Drop from Telegram or app
    </td>
    <td align="center" width="25%">
      <strong>02</strong><br/>
      Persist raw capture
    </td>
    <td align="center" width="25%">
      <strong>03</strong><br/>
      Curate in background
    </td>
    <td align="center" width="25%">
      <strong>04</strong><br/>
      Search, pin, or archive
    </td>
  </tr>
</table>

```mermaid
flowchart LR
  A["Telegram / app"] --> B["Raw durable capture"]
  B --> C["Background curator"]
  C --> D["Title + summary + tags"]
  D --> E["Searchable memory stream"]
```

## Why this is a Lemma pod

<table>
<tr>
    <td width="50%" valign="top">
      <h3>Zero-friction intake</h3>
      <p>Send a note, link, photo, or voice capture before deciding where it belongs.</p>
    </td>
    <td width="50%" valign="top">
      <h3>Durable first</h3>
      <p>The raw item and capture event are written before background interpretation begins.</p>
    </td>
  </tr>
<tr>
    <td width="50%" valign="top">
      <h3>Visible curation</h3>
      <p>Watch a capture move from raw to titled, summarized, tagged, and filed.</p>
    </td>
    <td width="50%" valign="top">
      <h3>Searchable memory</h3>
      <p>Native files and structured records make the collection useful from app or agent.</p>
    </td>
  </tr>
</table>

This repository is a complete Lemma pod bundle: state, agent instructions, deterministic functions, workflows or schedules, permissions, application metadata, and the interface people actually use. The useful unit is the running system—not an isolated prompt or demo page.

## What is inside

| Layer | Role |
| --- | --- |
| **App** | The calm, purpose-built surface people operate |
| **Agents** | Judgment, research, drafting, or review with explicit instructions |
| **Tables** | Durable state that survives every conversation and run |
| **Functions** | Deterministic writes and guarded side effects |
| **Workflows / schedules** | The continuing loop that notices and acts |
| **Files** | Native knowledge and artifacts when the pod needs them |

## Run it

### Import the pod

```bash
git clone https://github.com/deepak-jha-kgp/drop.git
cd drop

lemma pods import . --dry-run
lemma pods import .
```

Connector accounts, credentials, member IDs, live records, and uploaded file bytes are intentionally not stored in this repository. Configure those in your own Lemma environment after import.

## Repository map

```text
.
├── pod.json                 # pod identity
├── tables/                  # durable state
├── functions/               # deterministic operations
├── agents/                  # specialist instructions + permissions
├── workflows/               # multi-step processes, when used
├── schedules/               # time/event triggers, when used
├── apps/                    # deployed application bundle
├── docs/                    # visuals + implementation notes
└── README.md
```

Not every pod needs every resource type. The bundle only includes the machinery required by this product loop.

## Trust boundary

- Agent work lands in durable, inspectable state.
- Sensitive outside actions remain guarded by application or approval logic.
- Credentials and connected accounts never belong in the repository.
- Human decisions are part of the system, not an exception path.

## Go deeper

- [Implementation notes](./docs/implementation-notes.md)
- [Social card source](./docs/social-preview.svg)
- [Build on Lemma](https://lemma.work)

## Share

<p>
  <a href="https://twitter.com/intent/tweet?text=Drop%20%E2%80%94%20Forward%20anything%20from%20Telegram%20and%20watch%20it%20become%20durable%2C%20searchable%20memory.&url=https%3A%2F%2Fgithub.com%2Fdeepak-jha-kgp%2Fdrop"><img alt="Share on X" src="https://img.shields.io/badge/Share_on_X-111318?style=for-the-badge&logo=x"></a>
  <a href="https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fgithub.com%2Fdeepak-jha-kgp%2Fdrop"><img alt="Share on LinkedIn" src="https://img.shields.io/badge/Share_on_LinkedIn-0A66C2?style=for-the-badge&logo=linkedin"></a>
  <a href="https://bsky.app/intent/compose?text=Drop%20%E2%80%94%20Forward%20anything%20from%20Telegram%20and%20watch%20it%20become%20durable%2C%20searchable%20memory.%20https%3A%2F%2Fgithub.com%2Fdeepak-jha-kgp%2Fdrop"><img alt="Share on Bluesky" src="https://img.shields.io/badge/Share_on_Bluesky-1185FE?style=for-the-badge&logo=bluesky&logoColor=white"></a>
</p>

---

<p align="center">
  <sub>People use the app. Agents work through the system. The result stays.</sub>
</p>
