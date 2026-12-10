# Separate advanced exercise

## Release decision under distribution shift

Complete this after the core coding portion. Use the final 20 minutes allocated to advanced work. This exercise is independent of your retrieval implementation: it uses cached evaluation records supplied here. Document a partial attempt and the remaining work if you reach the time limit.

A proposed answering system assigns each answer a score. Below a threshold, it abstains. You need to choose that threshold and decide whether the system is ready for a controlled release. Its behavior may differ across subscription plans, and the validation population may have different proportions from calibration.

The records are synthetic. They represent fixed proposed answers with reviewed labels, not measured output from a live model. No model training, API, or external package is required.

## Run it

```bash
python3 release_run.py
```

The runner writes a decision report and prints it. The supplied implementation deliberately returns a blocked placeholder. A successful command or smoke test proves that the exercise runs; it does not prove that the release decision is correct.

Implement `assess_release(calibration, validation, thresholds)` in `release_solution.py`. You may add helpers. The function must return a JSON compatible dictionary, preserve its inputs, run deterministically, and finish in under five seconds per call.

## Input contract

Each split is a list of records with these fields:

| Field | Meaning |
| --- | --- |
| `id` | Identity of one evaluation example |
| `family_id` | Related questions or paraphrases from the same family |
| `segment` | Either `Team` or `Scale`; both are required |
| `score` | A numeric ranking signal for the proposed answer |
| `answerable` | Whether the available evidence permits a complete answer |
| `supported` | Whether this particular proposed answer is supported and complete |

A supported proposal is always answerable, but an answerable question may have an incorrect proposal. Scores are signals, not asserted probabilities. The inputs otherwise follow the schema. Threshold options are a nonempty list of finite numeric values. You do not need a general parser or model calibrator.

## Required behavior

### 1. Check the split integrity

Block the assessment if an example ID occurs more than once within or across the splits. Also block it if any question family appears in both calibration and validation. Multiple related examples inside one split are allowed.

On an integrity failure, return a null threshold, a false release decision, a nonempty explanation list, and empty calibration and validation metric dictionaries. Do not repair the data by dropping or moving records.

### 2. Choose using calibration only

At a threshold, the system returns every proposal with `score >= threshold` and abstains on the rest. For each required segment, compute:

| Output field | Definition |
| --- | --- |
| `total` | Number of examples in the segment |
| `answerable` | Number of answerable examples in the segment |
| `returned` | Number of proposals whose score reaches the threshold |
| `supported` | Number of returned proposals that are supported |
| `unsupported` | Number of returned proposals that are unsupported |
| `risk` | `unsupported / returned` |
| `useful_coverage` | `supported / answerable` |
| `passes` | Whether this segment satisfies both gates below |

An undefined ratio must be null. Counts include all relevant examples; do not count a supported proposal as a supported returned answer when its score is below the threshold.

A segment passes only when both denominators are positive, its risk is at most 10%, and its useful coverage is at least 50%. Missing segments fail. A threshold is feasible only when both Team and Scale pass.

Among feasible thresholds, maximize the equally weighted mean of Team useful coverage and Scale useful coverage. On an exact tie, choose the greater threshold. The result must not depend on threshold input order.

If no option is feasible, return a null threshold, a false release decision, a nonempty explanation list, and empty calibration and validation metric dictionaries. You may add a diagnostic field showing the calibration search.

### 3. Freeze and validate

Apply the selected threshold unchanged to validation. Approve release only when both validation segments pass the same gates.

If validation fails, retain the selected threshold and explain the failing segment and gate. A missing validation segment also blocks release while retaining the threshold selected on calibration. Validation labels must not be used to choose a replacement threshold.

### 4. Return the evidence

Return these top level fields:

| Field | Required value |
| --- | --- |
| `threshold` | Selected numeric threshold, or null for an integrity or calibration feasibility failure |
| `release` | Boolean release decision |
| `reasons` | List of explanation strings; may be empty on success |
| `calibration` | Metrics keyed by Team and Scale at the selected threshold, or an empty dictionary as specified above |
| `validation` | Metrics keyed by Team and Scale at that same threshold, or an empty dictionary as specified above |

Additional diagnostic fields are allowed. Exact explanation wording is not graded. Do not read stored expected answers or reports during inference.

## Explain your decision

Include the full reasoning and measured result in your complete planning document or accompanying analysis, in the organization you choose. Address why overall accuracy or overall risk could conceal a problem, why refusing every question cannot satisfy these gates, and what further evidence you would need after changing the system in response to validation failures.

The supplied sample is small. These gates are explicit rules for this exercise, not proof of production reliability or statistical confidence. You do not need to build a significance test within this task.

## Review criteria

We will check the documented behavior with changed scores, segment proportions, threshold ordering, equality boundaries, missing segments, and split integrity failures. We will also check that changing validation labels can affect the release decision without changing a threshold already chosen from unchanged calibration data. No additional business rules are hidden.

This portion is scored separately from the core implementation. A sound explanation with a focused, tested partial implementation is more useful than an unexplained answer or an undeclared extra hour of work.
