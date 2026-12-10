# EvidenceDesk

## AlgoBound AI/ML engineering case

Improve a small document answering service so it returns useful, supported evidence and declines questions the sources cannot answer. This is an original assessment for applied AI engineering. All product names, documents, questions, and policies are fictional.

**Time limit: 100 minutes of independent work, followed by a 20 minute live review.** Stop when the time expires and describe unfinished work. A sound, limited implementation with honest results is a valid submission.

## Start here

Use Python 3.10 or newer. The starter uses only the standard library. No installation, API key, GPU, model download, or network connection is required to run it.

```bash
git clone https://github.com/LinLee10/algobound_ai_engineer_case.git
cd algobound_ai_engineer_case
python3 -m unittest discover -s tests -v
python3 run.py --system baseline --output reports/baseline.json
python3 run.py --system solution --output reports/solution.json
```

Read [TASK.md](TASK.md), inspect a few failures in the baseline report, and edit `solution.py`. It starts with the same behavior as the baseline. The supplied smoke tests check that the exercise runs; passing them does not mean the answering system is correct.

## What you receive

| File | Purpose |
| --- | --- |
| `solution.py` | Your implementation, exposing `solve(query, documents)` |
| `baseline.py` | Frozen comparison system |
| `harness.py` and `run.py` | Transparent scorer and command line runner |
| `data/documents.jsonl` | 28 fictional policy documents and customer notes |
| `data/dev_queries.jsonl` | 24 development questions |
| `data/dev_labels.json` | Public development annotations |
| `tests/` | Infrastructure smoke tests; add your regression tests here |
| [DESIGN.md](DESIGN.md) | Data contract and scoring definitions |
| [SUBMISSION.md](SUBMISSION.md) | Short planning and results template to complete |

The baseline handles 13 of the 24 development questions correctly. Its retrieval recall at three is already 100% on this small set. The remaining work concerns which evidence to use, whether it is complete, and when to abstain. Better document ordering can still improve the selected answer.

## What to submit

Return your code, tests, completed `SUBMISSION.md`, and reproducible baseline and solution reports. Identify the commit reviewed and your actual time spent. Share your submission through the interviewer's agreed channel; a private repository or archive is fine. You do not need to publish a solution or open a public pull request to this starter.

Documentation, search, and coding assistants are allowed. Briefly disclose what you used and how you checked it. During the live review, you will explain one decision, inspect a failure, and make one small change using the same case rules.

The core implementation must run offline with the standard library. Optional experiments must not become dependencies of the submitted core. There is no extra credit for a UI, deployment, a framework, or a paid model. We care about the evidence behind your choices.

## What this measures

This case measures applied AI retrieval, evidence selection, abstention, evaluation, Python implementation, and communication. Its output is deliberately extractive: cited quotations form the answer. It does not test model training or establish that a generative model is safe in production.

For methodology and limitations, see [SOURCES.md](SOURCES.md).
