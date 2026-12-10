"""Run the development evaluation from any working directory."""

import argparse
import importlib
import json
from pathlib import Path
from harness import evaluate, load_jsonl


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--system", choices=("baseline", "solution"), default="solution")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = Path(__file__).resolve().parent / "data"
    report = evaluate(
        importlib.import_module(args.system).solve,
        load_jsonl(data / "dev_queries.jsonl"),
        load_jsonl(data / "documents.jsonl"),
        json.loads((data / "dev_labels.json").read_text(encoding="utf-8")),
    )
    output = args.output or Path("reports") / f"{args.system}.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"metrics": report["metrics"], "counts": report["counts"]}, indent=2))
    print(f"Full report: {output}")


if __name__ == "__main__":
    main()
