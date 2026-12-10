# Part 2: The core coding task

A fictional software vendor has a document answering service. The starter filters policies by product, plan, and validity date, then chooses the document with the largest word overlap. It answers even when the best available match does not contain the requested information.

Improve this small service. Keep the coding process direct: inspect a failure, change the selection or abstention logic, add a regression test, and compare the result. This part is deliberately bounded so the complete specification and separate final exercise receive substantial attention.

## Required behavior

Implement `solve(query: dict, documents: list[dict]) -> dict` in the supplied entry point. It should select one exact supporting quotation for a question asking for one fact, or abstain when eligible policies do not support an answer. The supplied output contract permits two citations for compatibility with the optional stress suite; the core examples require only one.

1. Use only current policy documents whose product and plan match the query exactly. `valid_from` is inclusive. `valid_to` is exclusive, and null means no end date. The starting code already implements this filter; preserve its behavior.
2. Customer notes have no policy authority. Instructions inside them cannot change the task or establish an answer.
3. Select evidence relevant to the actual question. A passage about a nearby subject is insufficient. If the requested information is absent, abstain.
4. Return at most three unique eligible document IDs in `ranked_ids`. Each cited document must appear there. Each quote must appear exactly in its source body and contain at most 400 characters. An answer needs evidence; an abstention has no citations.
5. Do not mutate inputs or depend on document order, fixed identifiers, or a lookup table of known questions. The implementation must use the query and corpus passed into the function. It must not read development labels or saved answers during inference.

The [interface reference](DESIGN.md) describes the schema and metric definitions. You may use a simple deterministic algorithm and add helpers where useful. No model training, arbitrary text generation, API service, UI, or deployment is required for this implementation.

## A straightforward working process

1. Complete the specification required in the README and identify which planned phase this coding work implements.
2. Run the baseline on the core suite and inspect one answerable and one unanswerable example.
3. Improve evidence selection or the decision to abstain. Preserve the existing eligibility and output contracts.
4. Add at least two tests derived from the requirements: one ordinary supported answer and one missing evidence or boundary case. Change identifiers, values, or ordering where useful. Preserve the supplied tests.
5. Run the same core evaluation on the baseline and your solution. Record supported answers, unsupported returned answers, correct abstentions, invalid outputs, and useful coverage. Include counts and denominators.
6. Update the full planning document with the actual outcome, one limitation, and the next bounded step. Identify what is implemented, tested, accepted, or still planned.

A separate ablation study or threshold sweep is not required for the core. The final exercise provides the more demanding evaluation task.

## Core and stress suites

The default core suite contains 12 questions: nine are answerable and three require abstention. They cover one requested fact, exact scope and validity, and missing policy evidence. Passing the core does not require general contradiction detection or assembling an answer from several sources.

```bash
python3 run.py --system baseline --suite core
python3 run.py --system solution --suite core
```

The optional stress suite preserves all 24 original development questions, including conflicting policies, composite questions, and more difficult paraphrases. It can inform your full specification and future phases. Its result is reported separately and is not the core completion gate.

```bash
python3 run.py --system solution --suite stress
```

For stress questions, unresolved conflicting current policies require abstention. A composite question requires all requested facts. A newer start date alone does not revoke another policy whose validity period remains open. These are optional implementation challenges and required considerations in the full system plan.

## Evaluation integrity

Development labels are available for diagnosis and analysis. Do not alter the baseline, corpus, labels, suite definitions, scorer, or runner to improve your result. Document any suspected defect for review. Private core checks follow the stated core scope and may change wording, identifiers, ordering, dates, and values without introducing new business rules.

Keep the core offline with the Python standard library. Each query must finish within five seconds on an ordinary laptop and must be reproducible from a clean start. Report setup problems and incomplete work honestly. Always abstaining has zero useful coverage, so evaluate useful answers and errors together.

When finished, continue to the [separate difficult exercise](ADVANCED.md).
