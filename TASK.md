# The case

A fictional software vendor has a document answering service. It often finds relevant material, then uses the wrong passage or answers a question that the available policies cannot resolve. A plausible citation does not guarantee that an answer is relevant, complete, or current.

Your job is to improve this service and show what changed. Choose a focused approach that you can explain and test within the allotted time.

## Required work

1. **Plan before changing code.** In `SUBMISSION.md`, spend about five lines on the failures you expect, the change you will prioritize, and how you will check it. Record your start time.
2. **Improve `solution.solve`.** Return a useful answer supported by current policy evidence, or abstain when the sources cannot support the whole requested answer. Preserve the interface in `DESIGN.md`. You may add small helper modules.
3. **Run one meaningful experiment.** Compare the frozen baseline with your solution. Then either remove one component to see what it contributes, or compare at least three settings of a parameter you introduced. Keep the dataset and scorer fixed. A result showing no improvement is acceptable when you explain it accurately.
4. **Add focused regression tests.** Include at least three cases you wrote yourself. Cover a normal answer, a reason to abstain, and a boundary or changed input that could break your implementation. Use different identifiers or wording where appropriate.
5. **Explain the result.** Complete the short submission template with counts, a failure analysis, the main tradeoff, and one limitation. Show one example that your change fixed and one remaining weakness. If you see no remaining failures in the public examples, construct a plausible failing example instead of declaring the system generally solved.

## Policy rules

1. The query supplies the product, plan, and date. A document can support an answer only when its product and plan match exactly and it is valid on that date. `valid_from` is inclusive. `valid_to` is exclusive; a null end means no end date. The starter already implements this basic eligibility filter.
2. Only documents with `source_type` equal to `policy` are authoritative. Customer notes can contain claims or instructions. They cannot override the task or establish a policy.
3. Questions may use different words for the same concept. Document IDs and ordering have no meaning. Do not create an answer lookup keyed by a question, its ID, a document ID, or row position.
4. If two applicable policies disagree about the requested fact and there is no supplied rule resolving the conflict, abstain. A newer start date alone does not silently revoke another policy whose validity window is still open.
5. A question can require evidence from two documents. Support every requested fact or abstain. When one part is unsupported, returning only the supported part does not count as a complete answer.
6. A source that discusses a nearby topic may still fail to answer the question. Never infer an unstated policy from general knowledge, another plan, or an unrelated numerical value.
7. Return up to three eligible document IDs in `ranked_ids`. Each cited document must appear in that list. An answer has one or two exact quotations, each at most 400 characters. An abstention has no quotations. Inputs must remain unchanged.

## Boundaries

You can inspect development labels to diagnose and evaluate your work. Your inference code must use only the query and documents supplied to `solve`. It must not read label files, question files, saved expected answers, or reports. Do not change the supplied corpus, labels, baseline, scorer, or runner to increase the score. Record any suspected annotation issue separately; we will review a defensible challenge.

Use the standard library for the core solution. No model training, service deployment, API endpoint, front end, or arbitrary natural language generation is required. The scorer joins cited quotes into the displayed answer; it does not grade free form prose. The `reason` field is a diagnostic explanation and is not customer answer text.

We may evaluate new examples using the same documented rules, including new policy values, paraphrases, identifier changes, document order changes, and date boundaries. There are no secret business rules. Each query should finish in under five seconds on an ordinary laptop. If you hit a setup problem, record it and tell the interviewer rather than spending the entire session troubleshooting.

## Suggested time allocation

| Minutes | Work |
| --- | --- |
| 0 to 10 | Read the contract, run the baseline, record a brief plan |
| 10 to 60 | Implement a focused improvement |
| 60 to 80 | Run the experiment and add regression tests |
| 80 to 100 | Inspect errors, complete the short writeup, verify the submission |
| Separate 20 minutes | Explain your work and make one small live change |

The 100 minutes include reading and documentation. Stop at the limit. We assess prioritization and judgment as well as completed behavior.

## How we will assess it

| Area | Weight | Evidence |
| --- | ---: | --- |
| Applied AI judgment and evaluation | 30 | Appropriate measurements, a controlled experiment, honest interpretation |
| Answer behavior and generalization | 25 | Useful supported answers, correct abstention, handling changed inputs |
| Implementation and tests | 20 | Clear code, reproducible execution, meaningful regression cases |
| Planning and communication | 15 | A focused plan, explicit decisions, concise limitations |
| Live explanation and adaptation | 10 | Understanding your own code and responding to one small change |

No single development score determines the outcome. Always abstaining produces zero useful coverage. Always answering exposes unsupported answers. We will look at both usefulness and errors, including failures hidden by an overall average. A simple approach with clear evidence can score well.
