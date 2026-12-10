"""Infrastructure smoke tests. Baseline correctness is measured by run.py."""

import json
from pathlib import Path
import unittest
import baseline
import solution
from harness import evaluate, load_jsonl


class SmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = Path(__file__).resolve().parents[1] / "data"
        cls.documents = load_jsonl(data / "documents.jsonl")
        cls.queries = load_jsonl(data / "dev_queries.jsonl")
        cls.labels = json.loads((data / "dev_labels.json").read_text(encoding="utf-8"))

    def test_dataset_labels_match_queries(self):
        self.assertEqual({q["id"] for q in self.queries}, {label["query_id"] for label in self.labels})
        by_id = {doc["id"]: doc for doc in self.documents}
        for label in self.labels:
            for document_id, spans in label["support_spans"].items():
                for span in spans:
                    self.assertIn(span, by_id[document_id]["body"])

    def test_baseline_runs_and_returns_a_report(self):
        report = evaluate(baseline.solve, self.queries, self.documents, self.labels)
        self.assertEqual(report["counts"]["total"], len(self.queries))
        self.assertEqual(len(report["cases"]), len(self.queries))
        json.dumps(report, allow_nan=False)

    def test_solution_entrypoint_runs(self):
        result = solution.solve(self.queries[0], self.documents)
        self.assertIsInstance(result, dict)
        self.assertIn(result.get("status"), ("answer", "abstain"))

    def test_empty_corpus_is_supported(self):
        result = solution.solve(self.queries[0], [])
        self.assertEqual(result["status"], "abstain")
        self.assertEqual(result["citations"], [])


if __name__ == "__main__":
    unittest.main()
