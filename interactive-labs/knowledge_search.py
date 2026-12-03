"""Search the local glossary; no external services."""
import json
from pathlib import Path

def search(query, records):
    return [r for r in records if query.casefold() in " ".join(map(str, r.values())).casefold()]

if __name__ == "__main__":
    records = json.loads((Path(__file__).resolve().parents[1] / "knowledge-base" / "knowledge_base.json").read_text(encoding="utf-8"))
    query = input("Search term or category: ")
    for record in search(query, records):
        print(record["term"], "-", record["definition"], "|", record["application"])
