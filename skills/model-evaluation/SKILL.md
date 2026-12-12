---
name: model-evaluation
description: "Evaluate a model honestly against a pass bar or a rival (detector, classifier, language model): held-out data, a fixed protocol, confidence intervals, each number with its command. Triggers: evaluate the model, mAP, accuracy, F1, latency, benchmark, compare models, eval report. Not for summarizing a data table (corporate-data-research)."
---

# Model evaluation

Training, retraining or preparing a dataset comes first: [training and data preparation](references/training.md), which ends where this skill starts.

An evaluation answers one decision: does this model meet the bar, or does it beat that one. A number without its data split, protocol and command is not an answer.

## Steps

1. Write down the decision, the metric and the pass bar before running anything, for example "mAP50-95 on the held-out site set at least 0.70, p95 latency under 70 ms on the target device". Name the metric variant exactly: mAP50 and mAP50-95, macro and micro F1, top-1 and top-5 are different numbers. Done when the bar is written and dated before the first run.
2. Pin the test set. Freeze the examples, the label definitions and the split. Hold it out from training and from any tuning, deduplicate it against training (near-duplicate frames from one video count as leakage), and group related examples so a group sits in one split. Split by site, camera, time or user when the model will meet new ones. Never evaluate on data the model or its threshold was tuned on. Done when its size, class counts and hash are recorded.
3. Pin the model and pipeline: the weights file hash, the commit, the preprocessing (resize, normalization, letterbox), the confidence and NMS thresholds, and the exact runtime (framework, precision, device). The deployed pipeline is the one to measure. Done when each item has a recorded value.
4. Run a baseline on the same data and protocol: the current production model, a published checkpoint or a trivial rule. A pass with no baseline cannot show progress. Run every candidate on the same example IDs and report the numerator, the denominator and how missing predictions were handled. Done when baseline and candidate rows sit side by side.
5. Measure accuracy on the full test set with a 95% confidence interval (bootstrap over images or samples), plus per-class and per-slice results; a good average can hide a failing class. Done when every headline number has its interval and its slice table.
6. Measure speed with a fixed protocol: warm-up runs discarded, batch size and input size stated, at least 100 timed runs, p50 and p95, end to end and model-only reported separately, on the target device. Done when both latencies are reported with the protocol beside them.
7. For language and other generative models: a fixed prompt set the model never saw in tuning, temperature and seed stated, several samples per prompt, and a rubric. When a model judges, check it against human labels on a sample, and never let a model judge its own output alone. Done when the judge's agreement with people is reported.
8. Look at the failures: a confusion matrix or error list, the paired disagreements between candidates, and a handful of real failure examples saved as files. Group errors by an interpretable slice and name the failure patterns before proposing a fix. Keep exploratory tuning separate from the held-out comparison. For an object detector, also list the weak images: per image, each class's recall and precision at a fixed overlap threshold (IoU 0.5) against a per-class bar, strict on the common class and looser on the rare one. A class with no bar must not mark an image weak. Save the bars beside the list so the same list can be rebuilt. Beside it keep a box table, one row per unmatched box: image, class, false positive (a prediction matching no label) or false negative (a label no prediction matched), the box, the score for a prediction, and its best IoU with any box on the other side plus that box's class. Keep the one-to-one match assignment, and flag a duplicate (a second same-class prediction on a label that is already matched) separately: it is a false positive, not a miss. The overlap is a clue, not proof: none suggests a pure miss or phantom, partial a localisation error, high with another class a confusion. Store the matching thresholds with it. Both lists rank the next round's labelling queue; a held-out image explains a failure but never enters training or tuning, so the queue takes similar cases from the training pool or newly collected data. Done when the patterns are named and the example files exist.
9. Report as a table, one row per metric, with the date. Report train-set or validation numbers only labelled as such, never in place of held-out numbers. Done when every number in the report has a row.

| Metric | Value | 95% CI | Bar | Result | Data (name, size, hash) | Model (hash, commit) | Protocol | Command |
|---|---|---|---|---|---|---|---|---|

## Red flags

- A score far above the baseline on a small test set: check for leakage first.
- Train or validation accuracy far above held-out accuracy: the model memorised; the held-out number is the real one.
- A threshold or prompt chosen while looking at the test results: the test set is spent; hold out a fresh one.
- Latency measured on a different device, precision or batch size than production.
- A headline that passes while one slice fails: when two datasets are pooled, one can carry the pass. Put the per-slice table beside the headline and say which slice carries it.
- A score on training images quoted as accuracy. A model can score far higher on the images it trained on than on held-out ones; only the held-out number is accuracy.

## Try it

Two text classifiers predict labels on the same set of short reviews.

**Expected result.** A protocol, confusion counts, paired error examples and uncertainty appropriate to the sample size.

If each classifier gets three of four examples correct, the shared accuracy does not identify which individual cases changed. Pair predictions by example ID and show both disagreements.

**Limit.** A small or unrepresentative holdout cannot establish real-world performance.

## Hand-check a paired comparison

Use labels A, B, B, A for four held-out items. Candidate P predicts A, A, B, A. Candidate Q predicts B, B, B, A. Both score 3/4. The first two items are disagreements in opposite directions. Reporting only accuracy would hide that difference. Keep a row per item so another reader can recover both numerators. With four items a 95% interval on 3/4 spans most of the range, so the report says the sample cannot separate the two.
