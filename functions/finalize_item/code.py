#input_type_name: FinalizeItemInput
#output_type_name: FinalizeItemResult
#function_name: finalize_item

from datetime import datetime, timezone
import json
from typing import Any, Optional

from lemma_sdk import FunctionContext, Pod
from pydantic import BaseModel, Field


VALID_CONTENT_TYPES = {"text", "link", "document", "image", "mixed", "unknown"}


def _now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _normalize_entities(values: list[dict[str, Any]]) -> list[dict[str, str]]:
    normalized: list[dict[str, str]] = []
    for value in values[:20]:
        candidate: Any = value
        if isinstance(candidate, dict) and isinstance(candidate.get("$text"), str):
            try:
                candidate = json.loads(candidate["$text"])
            except json.JSONDecodeError:
                candidate = {"name": candidate["$text"], "type": "entity"}
        if not isinstance(candidate, dict):
            continue
        name = " ".join(str(candidate.get("name") or "").split()).strip()[:160]
        kind = " ".join(str(candidate.get("type") or "entity").split()).strip()[:80]
        if name:
            normalized.append({"name": name, "type": kind or "entity"})
    return normalized


class FinalizeItemInput(BaseModel):
    item_id: str
    title: str
    summary: str
    tags: list[str] = Field(default_factory=list)
    content_type: str = "unknown"
    confidence: float = 0.8
    rationale: str
    why_it_matters: Optional[str] = None
    entities: list[dict[str, Any]] = Field(default_factory=list)
    needs_review: bool = False


class FinalizeItemResult(BaseModel):
    item_id: str
    status: str
    title: str
    tags: list[str]
    event_id: str


async def finalize_item(ctx: FunctionContext, data: FinalizeItemInput) -> FinalizeItemResult:
    pod = Pod.from_env()
    items = pod.table("vault_items")
    events = pod.table("vault_events")
    current = items.get(data.item_id)

    if str(current.get("status") or "") == "archived":
        raise ValueError("Archived items cannot be finalized.")

    title = " ".join(data.title.split()).strip()[:240] or str(current.get("title") or "Saved item")
    summary = " ".join(data.summary.split()).strip()[:1200]
    tags = list(dict.fromkeys(t.strip().lower() for t in data.tags if t.strip()))[:6]
    confidence = max(0.0, min(1.0, float(data.confidence)))
    status = "needs_review" if data.needs_review or confidence < 0.55 else "filed"
    existing_content_type = str(current.get("content_type") or "unknown")
    content_type = data.content_type if data.content_type in VALID_CONTENT_TYPES else "unknown"
    if content_type == "unknown" and existing_content_type in VALID_CONTENT_TYPES:
        content_type = existing_content_type
    classification = {
        "rationale": data.rationale[:2000],
        "confidence": confidence,
        "why_it_matters": (data.why_it_matters or "")[:1200],
        "entities": _normalize_entities(data.entities),
        "classified_by": "vault-curator-agent",
    }

    updated = items.update(data.item_id, {
        "title": title,
        "summary": summary,
        "tags": tags,
        "content_type": content_type,
        "status": status,
        "classification": classification,
        "last_classified_at": _now(),
    })
    event = events.create({
        "item_id": data.item_id,
        "event_type": "needs_review" if status == "needs_review" else "classified",
        "actor": "curator_agent",
        "note": data.why_it_matters or data.rationale,
        "metadata": {
            "tags": tags,
            "confidence": confidence,
            "content_type": content_type,
        },
    })
    return FinalizeItemResult(
        item_id=data.item_id,
        status=status,
        title=str(updated.get("title") or title),
        tags=tags,
        event_id=str(event["id"]),
    )
