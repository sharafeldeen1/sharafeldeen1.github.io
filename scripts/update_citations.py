import json
from datetime import datetime, timezone
from scholarly import scholarly

author = scholarly.search_author_id("ZyonBLUAAAAJ")
author = scholarly.fill(author, sections=["indices"])

data = {
    "citations": author.get("citedby"),
    "h_index": author.get("hindex"),
    "i10_index": author.get("i10index"),
    "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}

with open("citations.json", "w") as f:
    json.dump(data, f, indent=2)
print("Saved:", data)