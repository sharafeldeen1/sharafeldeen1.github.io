import serpapi
import json
from datetime import datetime, timezone
import os
from pathlib import Path

scholar_id = os.environ.get("SCHOLAR_ID")
API_KEY = os.environ.get("SERPAPI_KEY")
out_path = Path("citations.json")

if not API_KEY:
    raise ValueError("SERPAPI_KEY is not configured")

client = serpapi.Client(api_key=API_KEY)
results = client.search({
  "engine": "google_scholar_author",
  "author_id": scholar_id
})

data = {
    "citations": results["cited_by"]["table"][0]["citations"]["all"],
    "h_index": results["cited_by"]["table"][1]["h_index"]["all"],
    "i10_index": results["cited_by"]["table"][2]["i10_index"]["all"],
    "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}

out_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
print("Saved:", data)
