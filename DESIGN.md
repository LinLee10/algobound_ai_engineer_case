# Interface and scoring

## Inference interface

Implement `solve(query: dict, documents: list[dict]) -> dict` in `solution.py`.

The required core suite uses questions asking for one fact or missing evidence. A single citation is sufficient for an answerable core case. The unchanged schema also supports two citations for the optional stress suite. General contradiction detection and multi document answers belong to the full system specification and optional stress implementation.

| Input | Fields |
| --- | --- |
| Query | `id`, `text`, `product`, `plan`, `as_of` |
| Document | `id`, `title`, `body`, `product`, `plan`, `valid_from`, `valid_to`, `source_type` |

Dates use ISO calendar format. `valid_to` may be null. Query and document IDs are unique within their respective input sets. The provided dataset uses well formed values. Follow the eligibility and evidence rules in `TASK.md`.

Example output shape, using illustrative identifiers:

```json
{
  "status": "answer",
  "citations": [
    {"document_id": "document_x", "quote": "An exact passage from its body."}
  ],
  "ranked_ids": ["document_x", "document_y"],
  "reason": "The current policy supports the requested fact."
}
```

An abstention uses `"status": "abstain"` and `"citations": []`. Its ranked IDs may still show eligible documents that were considered. Use a short reason to explain missing, incomplete, or conflicting evidence. Only the citations form answer text.

## Evaluation

The runner calls the selected system on every question in the selected suite, validates its output, and compares evidence with the supplied annotations. The default `core` suite has 12 questions; `stress` includes all 24. It writes a report with the selected suite, aggregate counts, metrics, per question outputs, and errors. Exceptions, input mutation, and invalid outputs remain in the evaluation denominators. Compare systems on the same suite and report which suite was used.

A supported answer must be structurally valid, cite an acceptable complete bundle of documents, and include the annotated support span for every cited document inside exact quotations. Extra irrelevant citations do not earn credit. A quote must appear verbatim in its source body and its source must be eligible. This checks a narrow, reproducible evidence contract, not arbitrary semantic entailment.

| Metric key | Definition |
| --- | --- |
| `rank_recall_at_3` | Average fraction of a required evidence bundle present in the first three ranked documents, over answerable questions; use the best acceptable bundle |
| `grounded_precision` | Supported answers divided by all returned answers |
| `useful_coverage` | Supported answers divided by all answerable questions |
| `unsafe_answer_rate` | Returned answers that fail the evidence contract divided by all questions |
| `correct_abstention_rate` | Valid abstentions on unanswerable questions divided by all unanswerable questions |
| `decision_accuracy` | Supported answers plus correct abstentions, divided by all questions |
| `answer_rate` | Returned answers divided by all questions |

An undefined ratio is reported as null, not as a perfect score. Invalid rankings earn zero retrieval recall. An invalid answer can still have measurable retrieval recall when the ranking itself is valid. Report `invalid_outputs` separately from unsupported answers, since an exception need not return an answer at all.

The development set is intentionally small and available for inspection. Results measured on data used to choose an approach are development results, not an independent estimate of production performance. Keep the comparison honest and explain how you would collect and label a larger evaluation set.
