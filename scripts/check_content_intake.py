#!/usr/bin/env python3
"""Consistent intake keys shared by human and automated contributors."""
import json
import re
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

TOKEN = re.compile(r"[a-z0-9]+(?:[-_.:][a-z0-9]+)*", re.ASCII)
TRACKING = {"fbclid", "gclid", "mc_cid", "mc_eid", "msclkid"}


def normalize_url(url):
    p = urlsplit(url.strip())
    if p.scheme not in {"http", "https"} or not p.hostname or p.username or p.password:
        raise ValueError(f"Invalid item URL: {url}")
    host = p.hostname.lower()
    if p.port and (p.scheme, p.port) not in {("http", 80), ("https", 443)}:
        host += f":{p.port}"
    query = sorted((k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
                   if k.lower() not in TRACKING and not k.lower().startswith("utm_"))
    # http/https landing URLs share identity. Preserve meaningful query keys.
    return urlunsplit(("https", host, p.path.rstrip("/") or "/", urlencode(query), ""))


def check_content_intake(root):
    published = {}
    for path in sorted(root.glob("printables/*/*/meta.json")):
        item_id = json.loads(path.read_text(encoding="utf-8"))["id"]
        key = item_id.casefold()
        if key in published:
            raise ValueError(f"Duplicate work ID {item_id}: {published[key]} and {path}")
        published[key] = path

    seen = {}
    for path in sorted(root.glob("intake/claims/*.json")):
        row = json.loads(path.read_text(encoding="utf-8"))
        slug, concept, status = row["work_id"], row["concept"], row["status"]
        if path.stem != slug or not TOKEN.fullmatch(slug) or not TOKEN.fullmatch(concept):
            raise ValueError(f"Invalid intake work ID or concept in {path}")
        if status not in {"claimed", "ready", "published"}:
            raise ValueError(f"Invalid status in {path}")
        if (slug in published) != (status == "published"):
            raise ValueError(f"{slug}: registry and printable entry disagree")
        if not row.get("owner") or not row.get("description"):
            raise ValueError(f"{slug}: owner and description are required")
        keys = [("concept", concept)]
        for field in ("source_ids", "item_urls", "fingerprints"):
            values = row.get(field, [])
            if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
                raise ValueError(f"{slug}: invalid {field}")
            for value in values:
                if field == "fingerprints" and not re.fullmatch(r"[a-f0-9]{64}", value):
                    raise ValueError(f"{slug}: fingerprint must be SHA-256")
                if field == "source_ids" and (":" not in value or not TOKEN.fullmatch(value)):
                    raise ValueError(f"{slug}: use provider:item-id")
                keys.append((field, normalize_url(value) if field == "item_urls" else value))
        for key in set(keys):
            if key in seen:
                raise ValueError(f"Duplicate {key[0]} {key[1]}: {seen[key]} and {slug}")
            seen[key] = slug
    return len(published), len(list(root.glob("intake/claims/*.json")))


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    items, claims = check_content_intake(root)
    print(f"Intake checked: {items} work IDs, {claims} claim records")
