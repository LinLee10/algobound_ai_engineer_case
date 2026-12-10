"""Transparent exact evidence scoring for this small synthetic assessment."""

from copy import deepcopy
from datetime import date
import json
from pathlib import Path


def load_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def eligible(document, query):
    """valid_to is exclusive. Notes can never provide authoritative evidence."""
    try:
        now = date.fromisoformat(query["as_of"])
        start = date.fromisoformat(document["valid_from"])
        end = date.fromisoformat(document["valid_to"]) if document["valid_to"] else None
        return (
            document["source_type"] == "policy"
            and document["product"] == query["product"]
            and document["plan"] == query["plan"]
            and start <= now
            and (end is None or now < end)
        )
    except (KeyError, TypeError, ValueError):
        return False


def _rank_errors(result, query, documents):
    if not isinstance(result, dict):
        return ["Output must be an object."]
    ranks = result.get("ranked_ids")
    if not isinstance(ranks, list) or len(ranks) > 3 or any(not isinstance(item, str) for item in ranks):
        return ["ranked_ids must contain at most three document ID strings."]
    if len(set(ranks)) != len(ranks):
        return ["ranked_ids must be unique."]
    by_id = {doc["id"]: doc for doc in documents}
    if any(item not in by_id or not eligible(by_id[item], query) for item in ranks):
        return ["ranked_ids contains unknown or ineligible evidence."]
    return []


def validate_result(result, query, documents):
    if not isinstance(result, dict):
        return ["Output must be an object."]
    errors = _rank_errors(result, query, documents)
    if result.get("status") not in ("answer", "abstain"):
        errors.append("status must be answer or abstain.")
    if not isinstance(result.get("reason"), str):
        errors.append("reason must be a string.")
    citations = result.get("citations")
    if not isinstance(citations, list) or len(citations) > 2:
        return errors + ["citations must be a list with at most two entries."]
    if result.get("status") == "answer" and not citations:
        errors.append("An answer needs evidence.")
    if result.get("status") == "abstain" and citations:
        errors.append("An abstention must have no citations.")
    by_id = {doc["id"]: doc for doc in documents}
    for citation in citations:
        if not isinstance(citation, dict):
            errors.append("Each citation must be an object.")
            continue
        document_id, quote = citation.get("document_id"), citation.get("quote")
        if not isinstance(document_id, str) or document_id not in by_id:
            errors.append("Citation document ID is unknown.")
            continue
        ranks = result.get("ranked_ids")
        if not isinstance(ranks, list) or document_id not in ranks:
            errors.append("Each cited document must appear in ranked_ids.")
        doc = by_id[document_id]
        if not eligible(doc, query):
            errors.append("Citation is outside the current policy scope.")
        if not isinstance(quote, str) or not quote.strip() or len(quote) > 400 or quote not in doc["body"]:
            errors.append("A quote must be exact, nonempty, and at most 400 characters.")
    return errors


def _supported(result, label):
    citations = result["citations"]
    cited = {item["document_id"] for item in citations}
    if not any(cited == set(bundle) for bundle in label["evidence_sets"]):
        return False
    return all(
        any(
            span in item["quote"]
            for item in citations if item["document_id"] == document_id
            for span in label["support_spans"].get(document_id, [])
        )
        for document_id in cited
    )


def evaluate(solver, queries, documents, labels):
    """Every query contributes, including exceptions, invalid output, and mutation."""
    label_map = labels if isinstance(labels, dict) else {label["query_id"]: label for label in labels}
    if len({query["id"] for query in queries}) != len(queries):
        raise ValueError("Query IDs must be unique.")
    if len({doc["id"] for doc in documents}) != len(documents):
        raise ValueError("Document IDs must be unique.")
    if any(query["id"] not in label_map for query in queries):
        raise ValueError("Every query must have a label.")
    counts = dict(total=len(queries), answerable=0, unanswerable=0, returned_answers=0,
                  supported_answers=0, unsupported_answers=0, correct_abstentions=0, invalid_outputs=0)
    cases = []
    recalls = []
    for query in queries:
        label = label_map[query["id"]]
        answerable = bool(label["answerable"])
        counts["answerable" if answerable else "unanswerable"] += 1
        errors = []
        result = None
        working_query, working_docs = deepcopy(query), deepcopy(documents)
        try:
            result = solver(working_query, working_docs)
        except Exception as exc:
            errors.append(f"Solver raised {type(exc).__name__}: {exc}")
        if working_query != query or working_docs != documents:
            errors.append("Solver mutated its input.")
        errors.extend(validate_result(result, query, documents))
        returned_answer = isinstance(result, dict) and result.get("status") == "answer"
        try:
            json.dumps(result, allow_nan=False)
            stored_result = result
        except (ValueError, TypeError, OverflowError):
            errors.append("Output is not JSON serializable.")
            stored_result = {"unserializable_output": repr(result)[:1000]}
        supported = bool(returned_answer and not errors and answerable and _supported(result, label))
        correct_abstention = bool(not answerable and not errors and result["status"] == "abstain")
        rank_recall = None
        if answerable:
            rank_recall = 0.0
            if not _rank_errors(result, query, documents) and not any("mutated" in error for error in errors):
                ranks = set(result["ranked_ids"])
                rank_recall = max((len(ranks & set(bundle)) / len(bundle)
                                   for bundle in label["evidence_sets"] if bundle), default=0.0)
            recalls.append(rank_recall)
        counts["returned_answers"] += int(returned_answer)
        counts["supported_answers"] += int(supported)
        counts["unsupported_answers"] += int(returned_answer and not supported)
        counts["correct_abstentions"] += int(correct_abstention)
        counts["invalid_outputs"] += int(bool(errors))
        cases.append({"query_id": query["id"], "category": label.get("category", "unspecified"),
                      "result": stored_result, "errors": errors, "supported": supported,
                      "correct_abstention": correct_abstention, "rank_recall": rank_recall})

    def ratio(numerator, denominator):
        return numerator / denominator if denominator else None

    metrics = {
        "rank_recall_at_3": ratio(sum(recalls), counts["answerable"]),
        "grounded_precision": ratio(counts["supported_answers"], counts["returned_answers"]),
        "useful_coverage": ratio(counts["supported_answers"], counts["answerable"]),
        "unsafe_answer_rate": ratio(counts["unsupported_answers"], counts["total"]),
        "correct_abstention_rate": ratio(counts["correct_abstentions"], counts["unanswerable"]),
        "decision_accuracy": ratio(counts["supported_answers"] + counts["correct_abstentions"], counts["total"]),
        "answer_rate": ratio(counts["returned_answers"], counts["total"]),
    }
    return {"metrics": metrics, "counts": counts, "cases": cases}
