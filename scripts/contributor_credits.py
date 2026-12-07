"""Read identities expressly approved for public contributor credit.

This register is an editorial allowlist, not a submissions inbox. Never store
private consent records, legal names, email, profile URLs or analytics here.
"""
import json
import re
import unicodedata

ID = re.compile(r"[a-z0-9][a-zA-Z0-9-]{0,95}\Z")
FIELD = "contributor_credit"
JOINERS = {"\u200c", "\u200d"}  # Legitimate joining characters in some languages.

def _unique(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError("Duplicate key in public-credit register")
        data[key] = value
    return data

def load_public_credits(root):
    path = root / "intake/contributor-credits.json"
    if not path.is_file():
        return {}
    records = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_unique)
    if not isinstance(records, dict):
        raise ValueError("Public-credit register must be an object")
    public = {}
    for slug, rec in records.items():
        if (not ID.fullmatch(slug) or not isinstance(rec, dict)
                or set(rec) != {"display_name", "consent"} or rec["consent"] is not True
                or not isinstance(rec["display_name"], str)):
            raise ValueError("Public-credit records require exact display name and opt-in")
        name = rec["display_name"]
        if (not name or name != name.strip() or len(name) > 80
                or not any(unicodedata.category(c)[0] in "LNS" for c in name)
                or any(unicodedata.category(c)[0] == "C" and c not in JOINERS for c in name)):
            raise ValueError("Invalid public display name")
        public[slug] = name
    return public
