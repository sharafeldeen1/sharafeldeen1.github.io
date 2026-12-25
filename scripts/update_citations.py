import json
from datetime import datetime, timezone
from pathlib import Path
import os
from scholarly import scholarly

scholar_id = "ZyonBLUAAAAJ"
out_path = Path("citations.json")

author = scholarly.search_author_id(scholar_id)
author = scholarly.fill(author, sections=["indices"])

citations = author.get("citedby")
if not citations:
    raise RuntimeError("Could not fetch valid citation count")

data = {
    "citations": citations,
    "h_index": author.get("hindex"),
    "i10_index": author.get("i10index"),
    "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}

out_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
print("Saved:", data)
