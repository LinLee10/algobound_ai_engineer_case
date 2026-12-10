"""Run the development evaluation from any working directory."""

import argparse
import importlib
import json
from pathlib import Path
from harness import evaluate, load_jsonl


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--system", choices=("baseline", "solution"), default="solution")
    parser.add_argument("--suite", choices=("core", "stress"), default="core")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = Path(__file__).resolve().parent / "data"
    suite_ids = json.loads((data / "suites.json").read_text(encoding="utf-8"))[args.suite]
    query_map = {query["id"]: query for query in load_jsonl(data / "dev_queries.jsonl")}
    queries = [query_map[identifier] for identifier in suite_ids]
    report = evaluate(
        importlib.import_module(args.system).solve,
        queries,
        load_jsonl(data / "documents.jsonl"),
        json.loads((data / "dev_labels.json").read_text(encoding="utf-8")),
    )
    report["suite"] = args.suite
    output = args.output or Path("reports") / f"{args.system}_{args.suite}.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"suite": args.suite, "metrics": report["metrics"], "counts": report["counts"]}, indent=2))
    print(f"Full report: {output}")


if __name__ == "__main__":
    main()
