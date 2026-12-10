# EvidenceDesk

## AlgoBound AI/ML engineering assessment

This assessment has three distinct parts: **a complete engineering specification and phased plan**, **a straightforward coding task**, and **a separate, more difficult AI evaluation exercise**. The planning deliverable is a major part of the assessment.

Allow **100 minutes of independent work and a 20 minute live review**. Use the available time honestly. Clearly distinguish work you planned, implemented, tested, and accepted. All products, policies, documents, and evaluation records supplied here are fictional.

## Part 1: Write the complete specification and phased plan

**Produce the full planning document itself before implementation. Print out or export the complete specification and phased implementation plan in full, and include the full document in your submission. A complete digital copy suitable for printing satisfies this requirement.**

Choose your own document structure, organization, and names. The document must stand on its own. Another engineer should be able to understand the intended system, the complete delivery sequence, the acceptance conditions, and the next executable step without reconstructing your intentions from code or conversation history.

The system to plan is a client document assistant that supports separate workspaces, document updates and version history, access controlled evidence, useful answers with traceable sources, explicit abstention, evaluation before release, operational monitoring, and recovery from a bad release. Use the supplied prototype as the starting point. Specify the full path to a usable service, while marking the small portion you will actually implement during this interview.

Your specification must make concrete decisions about:

1. **Problem and required behavior.** Define the users, observable outcomes, scope, assumptions, constraints, exclusions, and the conditions under which an answer is acceptable.
2. **Architecture and interfaces.** Explain responsibilities, data flow, document identity and versions, permission boundaries, retrieval, evidence selection, answer generation or extraction, and integration points. State the alternatives you considered and the tradeoffs behind your choices.
3. **Failure behavior and invariants.** Address missing evidence, stale documents, conflicting policies, incomplete answers, cross workspace access, invalid model output, upstream failure, and uncertain decisions. Make the required behavior testable.
4. **The entire implementation sequence.** Design your own phases from the current prototype through qualification, release, monitoring, and recovery. For every phase, specify its objective, entry conditions, accepted prerequisites, bounded implementation work, interfaces, outputs, ownership, and handoff.
5. **Phase acceptance gates.** Define the checks, expected outcomes, evidence, and exit criteria required before dependent work can be accepted. Explain what can proceed independently, what must wait, and what would block or reverse a phase.
6. **Independent verification.** Map requirements to tests and acceptance evidence. Define expected results from the requirements before relying on implementation behavior. Include negative cases, regressions, data split integrity, and validation of the final integrated version.
7. **Operational decisions.** Specify how you would choose and measure quality, latency, cost, and capacity targets; how you would detect a regression; and how a staged release or rollback would work. Label estimates and unresolved assumptions clearly.
8. **Execution and evidence.** Preserve your initial plan. After coding, record actual changes, commands, results, deviations, residual issues, the reviewed commit, and the acceptance status of each phase. Keep future work explicitly planned.

Every proposed phase must be specified sufficiently for an engineer to begin it and a reviewer to judge its completion. A sequence containing only “plan, build, test” is insufficient. Include the actual technical mechanisms and acceptance decisions. Where a decision remains open, state your working assumption, how you would resolve it, and which dependent work remains blocked.

**Submit the complete text of the specification and phase plan. An outline, a list of documents to create later, an unfinished template, or a prompt asking an assistant to write the plan does not meet this requirement.** There is no word count target. Completeness, precision, and useful complexity matter more than length. You are responsible for organizing the documents.

## Part 2: Implement the straightforward core

Improve a small Python service that selects supporting policy evidence or abstains. The default coding suite contains **12 questions**, each asking for one fact or information absent from the eligible policies. The runner, corpus, scorer, and basic scope filtering are supplied.

Implement one focused improvement in `solve(query, documents)`, preserve the evidence contract, add focused regression tests, and compare the baseline with your result. A reasonable text matching method with a defensible abstention rule is sufficient. The [core task](TASK.md) gives the exact boundary and the [interface reference](DESIGN.md) defines the output.

Use Python 3.10 or newer. The core runs with the standard library and needs no installation, API key, GPU, model download, or network connection.

```bash
git clone https://github.com/LinLee10/algobound_ai_engineer_case.git
cd algobound_ai_engineer_case
python3 -m unittest discover -s tests -v
python3 run.py --system baseline --suite core --output reports/baseline_core.json
python3 run.py --system solution --suite core --output reports/solution_core.json
```

The supplied smoke tests establish that the exercise runs. Correctness comes from the evaluation and your added tests. The larger stress suite is available for investigation and future planning; passing it is not required for core completion.

## Part 3: Complete the separate difficult exercise

Finally, attempt [Release decision under distribution shift](ADVANCED.md). It uses its own synthetic evaluation records and can be completed independently of your retrieval implementation.

Select an abstention threshold using calibration data, freeze the choice, and decide whether separate validation data supports release. The difficulty is preserving evaluation integrity, using the correct denominators, and recognizing when an aggregate result hides a failing segment. Explain the release decision and the evidence needed for the next phase.

```bash
python3 release_run.py --output reports/release.json
```

## Time and submission

| Work | Suggested minutes |
| --- | ---: |
| Complete specification and phase plan | 35 |
| Core implementation, tests, and comparison | 35 |
| Separate difficult exercise | 20 |
| Update the evidence record and output the full documents | 10 |
| Live review after submission | 20 |

The plan should cover the complete proposed system. The interview implementation covers only the explicitly bounded core and final exercise. Stop at the time limit and identify incomplete work accurately. The timing is an estimate, and prioritization is part of the assessment.

Return the full readable and printable planning documents, code, tests, reproducible results, commit identifier, actual time spent, and tool disclosure. A private submission is acceptable. Documentation, search, and coding assistants are allowed; explain how you verified their contributions. Expect to defend the specification, trace your code, and respond to one small change during the review.

## Assessment weights

| Area | Weight |
| --- | ---: |
| Complete specification, phase design, and acceptance reasoning | 40 |
| Core implementation and verification | 25 |
| Separate difficult exercise and evaluation judgment | 25 |
| Live explanation and adaptation | 10 |

The exercise measures applied AI engineering and engineering planning. It does not establish model training expertise or production readiness. Methodology and limitations are described in [SOURCES.md](SOURCES.md).
