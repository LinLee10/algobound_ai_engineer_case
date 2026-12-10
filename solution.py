"""Your implementation lives here. The starting behavior matches baseline.py."""

import re


def solve(query: dict, documents: list[dict]) -> dict:
    documents = [
        doc for doc in documents
        if doc["source_type"] == "policy"
        and doc["product"] == query["product"] and doc["plan"] == query["plan"]
        and doc["valid_from"] <= query["as_of"]
        and (doc["valid_to"] is None or query["as_of"] < doc["valid_to"])
    ]
    words = set(re.findall(r"[a-z0-9]+", query["text"].lower()))
    ranked = sorted(
        documents,
        key=lambda doc: (
            -len(words & set(re.findall(r"[a-z0-9]+", (doc["title"] + " " + doc["body"]).lower()))),
            doc["id"],
        ),
    )[:3]
    if not ranked:
        return {"status": "abstain", "citations": [], "ranked_ids": [], "reason": "No documents."}
    top = ranked[0]
    return {
        "status": "answer",
        "citations": [{"document_id": top["id"], "quote": top["body"][:400]}],
        "ranked_ids": [doc["id"] for doc in ranked],
        "reason": "Largest word overlap.",
    }
