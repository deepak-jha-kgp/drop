#input_type_name: SaveItemInput
#output_type_name: SaveItemResult
#function_name: save_item

import re
from datetime import datetime, timezone
from typing import Any, Optional
from urllib.parse import urlparse

from pydantic import BaseModel, Field
from lemma_sdk import FunctionContext, Pod


SOURCE_TYPES = {"telegram", "manual", "email", "web", "file", "api", "other"}
CONTENT_TYPES = {"text", "link", "document", "image", "mixed", "unknown"}
CAPTURE_KINDS = {"text", "link", "photo", "audio", "document", "mixed", "unknown"}


class SaveItemInput(BaseModel):
    title: Optional[str] = None
    text: Optional[str] = None
    url: Optional[str] = None
    file_path: Optional[str] = None
    content_type: str = "unknown"
    capture_kind: str = "unknown"
    source_type: str = "manual"
    source_label: Optional[str] = None
    source_uri: Optional[str] = None
    source_received_at: Optional[str] = None
    tags: list[str] = Field(default_factory=list)
    summary: Optional[str] = None
    classification: Optional[dict[str, Any]] = None
    target: str = "inbox"
    source_payload: Optional[dict[str, Any]] = None


class SaveItemResult(BaseModel):
    item_id: str
    file_path: str
    status: str
    title: str
    tags: list[str] = Field(default_factory=list)
    deduped: bool = False


def _clean_text(value: Optional[str]) -> str:
    return re.sub(r"\s+", " ", value or "").strip()


def _slug(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.lower()).strip("-")
    return (slug or "saved-item")[:80]


def _guess_title(data: SaveItemInput) -> str:
    if data.title:
        return _clean_text(data.title)[:240]
    if data.url:
        parsed = urlparse(data.url)
        host = parsed.netloc or parsed.path
        return (host or data.url)[:240]
    if data.text:
        first = next((line.strip() for line in data.text.splitlines() if line.strip()), "")
        return first[:120] or "Saved item"
    if data.file_path:
        return data.file_path.rsplit("/", 1)[-1][:240] or "Saved file"
    return "Saved item"


def _normal_content_type(data: SaveItemInput) -> str:
    if data.content_type in CONTENT_TYPES:
        return data.content_type
    if data.url and data.text:
        return "mixed"
    if data.url:
        return "link"
    if data.file_path:
        return "document"
    if data.text:
        return "text"
    return "unknown"


def _normal_capture_kind(data: SaveItemInput, content_type: str) -> str:
    if data.capture_kind in CAPTURE_KINDS and data.capture_kind != "unknown":
        return data.capture_kind
    if content_type == "image":
        return "photo"
    if content_type in CAPTURE_KINDS:
        return content_type
    return "unknown"


def _markdown_body(data: SaveItemInput, title: str) -> str:
    lines = [f"# {title}", ""]
    if data.url:
        lines.extend([f"Source URL: {data.url}", ""])
    if data.source_label:
        lines.extend([f"Source: {data.source_label}", ""])
    if data.text:
        lines.append(data.text.strip())
    elif data.url:
        lines.append(data.url)
    else:
        lines.append("Saved with no text body. See source metadata on the vault_items row.")
    lines.append("")
    return "\n".join(lines)


def _folder_for_target(target: str) -> tuple[str, str]:
    if target == "vault":
        return "/vault", "filed"
    return "/inbox", "inbox"


async def save_item(ctx: FunctionContext, data: SaveItemInput) -> SaveItemResult:
    pod = Pod.from_env()
    table = pod.table("vault_items")

    source_uri = data.source_uri or data.url
    if source_uri:
        existing = pod.records.list(
            "vault_items",
            limit=1,
            filter=[{"field": "source_uri", "op": "eq", "value": source_uri}],
        ).to_dict()["items"]
        if existing:
            row = existing[0]
            return SaveItemResult(
                item_id=str(row["id"]),
                file_path=row["file_path"],
                status=row.get("status", "inbox"),
                title=row.get("title", "Saved item"),
                tags=row.get("tags") or [],
                deduped=True,
            )

    if not any([data.text, data.url, data.file_path]):
        raise ValueError("save_item requires text, url, or file_path")

    title = _guess_title(data)
    folder, status = _folder_for_target(data.target)
    file_path = data.file_path

    if not file_path:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        file_path = f"{folder}/{stamp}-{_slug(title)}.md"
        pod.files.write_text(file_path, _markdown_body(data, title))

    now = datetime.now(timezone.utc).isoformat()
    source_type = data.source_type if data.source_type in SOURCE_TYPES else "other"
    content_type = _normal_content_type(data)
    capture_kind = _normal_capture_kind(data, content_type)
    row = table.create({
        "title": title,
        "status": status,
        "file_path": file_path,
        "content_type": content_type,
        "capture_kind": capture_kind,
        "source_type": source_type,
        "source_label": data.source_label,
        "source_uri": source_uri,
        "source_received_at": data.source_received_at,
        "tags": data.tags,
        "summary": data.summary or _clean_text(data.text)[:600] or data.url,
        "classification": data.classification or {},
        "source_payload": data.source_payload or {},
        "last_classified_at": now if data.classification else None,
    })
    pod.table("vault_events").create({
        "item_id": str(row["id"]),
        "event_type": "captured",
        "actor": "surface_agent" if source_type == "telegram" else "human",
        "note": f"Captured from {data.source_label or source_type}.",
        "metadata": {
            "source_type": source_type,
            "content_type": content_type,
            "source_uri": source_uri,
        },
    })

    return SaveItemResult(
        item_id=str(row["id"]),
        file_path=file_path,
        status=status,
        title=title,
        tags=data.tags,
        deduped=False,
    )
