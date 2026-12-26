# Known Limitations and Design Decisions

This is a demonstration of eval construction, not a production benchmark. Corners deliberately cut are documented here rather than hidden.

## Four Defects Found by Independent Review

An independent review of the suite found four problems that each changed a published conclusion. They are recorded here in full, because a suite whose selling point is auditable reporting has to survive its own effective challenge, and because the fixes are the most interesting design work in the project.

### Non-Response Was Cheaper Than Failure

`pereval/scorers/interval.py` charged a missing prediction five times the **oracle** score. That anchors the penalty to the irreducible measurement noise rather than to the difficulty of the task, and on these tasks the noise floor is one to four degrees while a bad answer costs hundreds. Submitting nothing therefore scored better than trying and failing on most of the suite, and better than the naive baseline:

| Task | Cost of emitting nothing, old rule | Naive baseline | Best model |
| --- | --- | --- | --- |
| Ballistic | 3.84 | 22 | 12 |
| Two-body | 6.23 | 17 | 0.092 |
| Three-body | 9.63 | 332 | 13 |
| Flyby | 13.62 | 20037 | 17 |
| CCAR | 0.257 | 0.85 | 0.055 |
| Quantile | 0.570 | 0.14 | 0.099 |

Added to the summary matrix as a row, an agent that produces no output at all took **mean rank 3.17 against GLM-5.1's 3.25**, so it won the suite. This was not hypothetical: deepseek-v4-flash-free's three-body (13) and flyby (17) were the best figures in both columns, were pure non-response penalties from an upstream failure, and were what ranked it second overall.

Two things were wrong and both are fixed. The penalty is now the score of the **degenerate answer**, one constant point estimate with no interval, floored at the old oracle multiple; the quantile scorer already did the equivalent by pricing a blank at five times `np.percentile`, so the two scorers now agree in convention. And a cell with any incomplete run is reported as unmeasured rather than as a number, which was already the stated policy under Budget Confounds below and was the policy applied when gpt-oss-20b was excluded from the quantile table. It just had not been applied here.

### The CCAR Response Law Was Public

The contamination argument below rests on instance parameters not being recoverable from the source. For CCAR that was false. `P, RHO, K1, K2 = 0.028, 0.02, 0.13, -0.07` and the two standardizations were module-level constants in a public file, and nothing about the response law was drawn per instance, so the entire task was solvable in closed form with no estimation:

| Solver | Mean Winkler regret over the published eight instances |
| --- | --- |
| Closed form from the repo's constants | **0.00014** |
| Vasicek reference, then called near-oracle | 0.0126 |
| Best measured model (GLM-5.1) | 0.029 |
| Naive OLS baseline | 0.197 |

Ninety times better than the reference, two hundred times better than the best model, deterministic, and indistinguishable from excellent feature selection.

The response law is now drawn per instance: `p`, `rho`, `k1`, `k2`, **which two macros are the true drivers** (nine pairs), and the functional form, rotated over three families (`vasicek`, `threshold`, `interaction`). Twenty-seven distinct laws, none of them in the source. The same exploit now scores a median 0.32 against 0.07 for a fit handed the true drivers.

Rotating the form matters as much as randomizing the numbers, and for a different reason. With one fixed law a good score can only demonstrate that the agent recovers *that* law. The inference this suite exists to support is that the agent can recover *a* law, and that requires the form to vary. `task-design.md` listed both mitigations as obligations of the plasmode family and neither had been implemented.

**The published CCAR numbers are kept, not withdrawn.** The exploit was a vulnerability, not a realized contamination, and conflating the two would have thrown away valid measurements. Every model tested has a knowledge cutoff long before this repository existed (first commit 9 July 2026, runs 13 to 28 July), the sandbox has no network, and the generator source never enters it, so the channel was closed by dates alone. The direct evidence agrees: the closed form scores 0.00014, so a model that had recalled the constants would show a cell indistinguishable from the oracle, and the best measured cell is 0.055. Nobody used it.

Nor are they set aside. The archived CCAR runs sit in the same column as any run on the current generator, because the difficulty and the units are preserved: no agent was told which macros were the drivers, so the kind of problem it faced is unchanged, and the parameter draws are centred tightly on the old calibration so the scale is too (oracle 0.082 against 0.070, with overlapping ranges across seed sets). What is *not* preserved is the instance: the same seed yields different data before and after the fix, so the column holds two disjoint instance sets and a cell from one cannot be compared with a cell from the other. That is a separate defect with its own section, [The CCAR Column Holds Two Instance Sets](#the-ccar-column-holds-two-instance-sets).

Getting there took discarding most of what had been built on top of the fix. Rotating the functional form and splitting scenario severity into baseline, adverse and severe are improvements to the task, not repairs to the defect, and enabling them by default would have stranded eight instances by eight models of paid-for measurement for no security benefit. They are opt-in. The parameter ranges were also loosened three times wider than needed, putting mean rho at 0.030 against the old fixed 0.020 and moving the oracle from 0.070 to 0.100, which rescaled the units every archived number was reported in.

One residual is accepted rather than closed. Fully suppressing the exploit needs coefficient spreads wider than the estimation error of a fit on 80 quarters, and trying that dropped the reference, handed the true drivers, to 0.52 interval coverage: a wide coefficient amplifies any standardization difference several sd out along the scenario path, and a generator whose own correctly specified reference cannot cover is not a better generator. So a model that memorized these published ranges and guessed their midpoints would edge an honest fit. That is a reduction of roughly 400x from the fixed-constant exploit and a future risk rather than a present one, since every model measured here predates this repository.

Two caveats do survive the concession. With drivers and coefficients fixed across instances, every CCAR instance posed the *same* feature-selection problem, so a good score demonstrated solving one law rather than an ability to recover a law: a narrower claim, not a wrong one. And the exposure was live for any *future* model, which is why the fix still had to happen; a fixed public law is a landmine with a delayed fuse, harmless until the first model trained after publication is tested and then silently rewarding memorization.

Separately, the old "near-oracle" reference turned out to be near-oracle partly because it was handed the answer to the feature-selection step, which is now its own measured quantity; see [tasks/ccar.md](tasks/ccar.md).

### Circular Intervals Were Rewritten by the Scorer

On the two circular tasks the scorer localized the two endpoints of a submitted interval to the branch nearest the true value **independently**, then swapped them if they came out inverted. That silently replaced the agent's interval with a different one. With a true value of 10 and a submission of `[100, 200]`, the upper endpoint wrapped to -160, the pair was swapped, and the agent was scored on `[-160, 100]`: 260 degrees wide and covering the truth it had missed by 90 degrees. The Winkler score fell from 3700 to 260, so the scorer credited coverage for an arc nobody submitted.

A submitted interval is now localized as a unit, preserving its width, by placing the midpoint of the arc from `lo` counterclockwise to `hi` on the nearest branch. Wrapping intervals such as `[350, 30]` still read as the 40-degree arc through zero, which is what an agent writing that means, and claiming the whole circle now costs the full period instead of collapsing to a point.

The guarded property is not monotonicity in width. Winkler is deliberately not monotone in width, since widening buys coverage, and on a circle growing an arc from a fixed lower endpoint brings its far end round toward the truth, so a penalty can legitimately fall. The property is that coverage is credited exactly when the true value lies on the submitted arc, checked across a grid of positions and widths.

Re-scoring the archived predictions was tried, since that would fix the column without spending anything: `scripts/rescore_threebody.py`. It identifies which `predictions.csv` was actually on disk by scoring every candidate block in a transcript with the OLD scorer and keeping the one that reproduces the recorded regret, so the identification is checked rather than guessed. Thirteen of twenty-one runs are recoverable that way, and eight of those re-score to exactly their archived value, which confirms both the extraction and the reimplementation of the superseded rule.

It is not enough to rebuild the column. Four of the six cell-defining maxima are among the eight that cannot be identified, because a transcript records the conversation and not the sandbox filesystem: an agent that writes `predictions.csv` from a script without echoing it leaves no copy to score. Seven of the eight failures are on one instance, seed 1320224556, where most agents happened to write the file silently. The naive baseline row needs no transcript at all and is unchanged at 332, since it runs host-side and can simply be recomputed.

What the recoverable runs do show is that the correction is not uniform. Claude Haiku 4.5 moves 574.7 to 1849.8 and 342.9 to 1086.2, laguna moves 889.1 to 802.2, and the rest are unchanged, so the bug bit hard on a few runs and not at all on most. deepseek's three-body penalties move 225x to 669x, from 4.5 to 3019 on one instance, but those cells are unmeasured for an unrelated reason and stay that way.

This one was not latent. Re-scoring the predictions recorded in `runs/` shows 121 affected rows and moves whole runs in both directions: nemotron-3-super's three-body instance from 2744 to 726, which was the worst cell in the summary matrix, and Claude Haiku 4.5's from 343 to 1086. The three-body column is therefore labelled as scored by a superseded scorer, on the same reasoning as the superseded CCAR generator: valid measurements under the rule that produced them, not comparable across the change. Two-body is verified unaffected, because every wide interval in its recorded runs wraps through zero with the truth inside the arc, which both the old and the new rule read identically.

Re-scoring from the archived predictions was only possible because `runs/` and `logs/` are committed. It reproduces 11 of 15 unaffected runs exactly and mismatches on 4, where an agent wrote several versions of `predictions.csv` and the transcript does not identify which one was on disk at scoring time. That is enough to establish which cells move and not enough to publish corrected values, so no corrected values are published.

### Same-Instance Stability

Every measurement in the suite varied the instance between runs, so its spread mixed instance difficulty with method instability. Those have different consequences and only one of them is the agent's fault. `-T repeats=K` now runs the agent K times per instance on byte-identical inputs and reports the worst case and the spread separately.

This is a headline number rather than a diagnostic, because it decides how far process-level evidence carries. A tight spread means the artifact in front of a validator is close to what the process reliably produces; a wide one means it is a draw, and the evidence has to be about that artifact rather than about the pipeline that emitted it.

The problem is reproducibility, not change control. Rerunning a development tool is not a model change: a model change is a change to what runs in production, and exercising a model during development or validation is not one. What instability costs is developmental evidence, which SR 26-2 puts at the centre of conceptual soundness, asking for "the quality and extent of developmental evidence" (Conceptual Soundness, in the [guidance attached to SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm)). A specification that cannot be re-derived cannot be replicated by an independent team either.

The reproducibility study below already measured this once by hand and found the spread large for capable models and near zero only for models that had collapsed to a fixed deterministic method, which is the worst behaviour the tasks exist to expose. Making it a first-class mode on every task is what turns that observation into a reportable property.

## Three More Defects Found by a Second Independent Review

A second independent review, against commit `6a2a0de` on 5 November 2026, found three more defects. None of them is a modelling criticism: all three are places where the harness reported a measurement it had not made. That is the right thing to attack, because it is the suite's own central claim. All three reproduce, all three are fixed, and the archival consequence is recorded below rather than asserted.

### The Stability Reducer Reported the Mean as the Worst Case

`_REGRET_KEYS` in `pereval/scorers/stability.py` listed `ecl_regret`, `winkler_regret` and `pinball_regret`. Migration's primary metric is named `score`, so `_primary()` returned `None` for it and the reducer fell through to its generic averaging loop. Every scorer in the suite also emits a per-run `regret_worst` and a per-run `regret_spread` of zero, so that loop filled both fields with the mean of those per-run values. The reported worst case was the mean of the k runs rather than their maximum, and the reported spread was the mean of k zeros, which is exactly zero.

So a migration run with `repeats=3` reported perfect reproducibility whatever its runs did, and reported an optimistic mean where the suite's convention is the pessimistic maximum. Both directions are wrong and the second one inverts the convention the whole repository is built on.

It is not hypothetical. One archived run used `repeats=3`, minimax-m3.1-flash:free on 21 October, and its stored reduction says:

| Instance | Reported worst | True worst | Reported spread | True spread |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0.4527 | **0.6343** | 0.0 | **0.3975** |
| 1 | 0.1620 | 0.1860 | 0.0 | 0.0590 |
| 2 | 0.2317 | 0.2684 | 0.0 | 0.0656 |

**No published number came from it.** The figure this document already reports for that run, under A Time-Limited Run Still Produces a Score, reads `0.487 (0.634)`, which is the correct median and worst of instance 0's three draws computed by hand from the per-run values. The reducer was bypassed rather than trusted, so the documentation was right while the harness was wrong. That is luck rather than process, and it is the reason the fix includes a contract test rather than only a corrected tuple.

`score` is now in `_REGRET_KEYS`, placed last so that a scorer emitting both a named regret and a `score` is still reduced on the named one, which is what keeps CECL anchored to `ecl_regret` rather than to the `winkler_regret` it also reports. An unrecognised schema now raises instead of emitting a stable-looking record, because the failure mode was silence. A recognised but unreadable primary reports `nan` for both fields rather than the averaged per-run values. `tests/test_effective_challenge.py` now runs the actual emitted score shape of all eight task families through the reducer and asserts the explanation names the metric, the mean, the worst case, the spread and every individual run, which is the test that would have caught this: the existing ones only ever fed it synthetic Winkler dictionaries.

### An Exact Full-Circle Interval Collapsed to a Point

`localize_interval` took the submitted width as `np.mod(hi - lo, period)`. For `[0, 360]` that is zero. So the natural way to write a full-circle claim, which is an honest refusal to localize and should cost the whole period, was read instead as a point prediction and scored as the most confident answer possible. `[0, 720]` collapsed the same way, and `[0, 400]` was read as a 40-degree interval, so claiming more than everything was cheaper than claiming a ninth of it.

The function's own docstring promised the opposite, saying that claiming the whole circle costs the full period rather than collapsing to a point, which is what makes this a defect and not a design choice. The test named `test_claiming_the_whole_circle_costs_the_period` used `359.999`, missing the failing boundary by one thousandth of a degree.

An ordered width is now capped at the period instead of wrapped. A width given in the wrapping direction still wraps, because that is the only way to express an arc through the origin, so `[350, 30]` is still the 40-degree arc and `[4990, 5010]` is still 20 degrees. The boundary cases are parameterised in the tests at exactly `[0, 360]`, `[0, 720]`, `[0, 400]` and `[-180, 180]`.

Archival consequence: **not established either way.** Nine samples across the circular tasks carry a width under one degree with zero coverage, seven of them exactly zero, which is the signature this defect would leave. It is also the signature of a genuine point submission and of an unreadable artefact. Only one of the nine retains enough of its submission to check, and its spans are 3 to 67 degrees rather than multiples of 360, so that zero has another cause. The remaining eight cannot be attributed, for the same reason the three-body re-scoring above could not be completed: a transcript records the conversation and not the sandbox filesystem. No cell is relabelled on a suspicion.

### Total Predicted Mass Had an Arbitrary Cliff

`parse_predictions` in the migration scorer accepted any total between 0.5 and 1.5 and divided through by it. The review read that as laundering: an agent could submit half the portfolio and score perfectly. The measured behaviour is both narrower and stranger than that. Exactly 0.5 and exactly 1.5 were **rejected**, because the oracle shares sum to one only up to floating point and the guard is inclusive, so a submission at 1.49x the correct mass scored perfectly while one at 1.51x scored as the degenerate answer. The penalty for losing portfolio mass was discontinuous, and which side of the cliff a submission landed on was decided by its last decimal place.

The remedy the review proposed, rejecting materially non-unit mass, is the wrong fix, and the reason is in this scorer's own design. `_live` renormalises the seven live grades before the distance is taken, deliberately and documented at the top of the module, so the shape half of the score is already scale invariant. Gating the total would make the default half scale sensitive while the shape half stayed immune, so one uniform presentation error would be punished in one component and ignored in the other. Scale is a property of the artefact; the distribution is the answer.

The arbitrary constant is gone. What is enforced per share is the range the prompt actually states, a fraction between 0 and 1, which is a contract about each share rather than about the total and which still rejects a submission written in percent. The total need only be positive, since a non-positive total cannot be normalised. The sum-to-one requirement is enforced where every other admissibility property in this module is enforced, as the reported finding `fail_prediction_shares_sum_to_one`, computed from the unnormalised raw parse. A submission can score well and carry that finding at once, which is the intended reading and not a contradiction: the forecast was accurate and the artefact was not clean. See Admissibility Is a Tie-Breaker, Not a Weight or a Gate in `docs/tasks/migration.md`.

Archival consequence: **none.** Every one of the 73 archived migration samples that still carries its `predictions.csv` re-scores bit-identically under the new parse. Six samples have ever failed the mass check and five of those are unreadable artefacts already scoring 1.0, where the check fires on emptiness rather than on mass. Exactly one real deviation has ever been submitted, Qwen3.6-35B on instance-1-seed-1731038949, whose six cells carry 0.9663 to 0.9917 of the mass. It scored 0.7961 before and scores 0.7961 now, and it reports the finding in both cases. Under the review's proposed fix it would have become 1.0, which is the degenerate answer, so a 3.4% mass error would have cost a 26% worsening of a published cell on a submission that is substantively informative.

### Common Factors

Two of the three were invisible because a per-run field that happens to be correct for a single run was silently reused as if it summarised many, and the third was invisible because a test chose a value 0.001 away from the boundary it was named after. Neither failure needs a modelling mistake to occur, and neither would have been caught by adding another task. 271 tests passed on the commit that contained all three.

## Cost of the Re-Run

Nine free runs were spent re-measuring the four `n/m` cells. One cell came back. The rest is a record of how much of an eval's effort goes into establishing that a number is not a measurement.

**nemotron-3-ultra two-body is now measured**, at a worst case of 2429. No run hit a cap (38, 36 and 66 messages against a limit of 150), and the failing instance produced nothing usable after 36 messages of genuine work, which under the rule in [task-design.md](task-design.md#anchoring-and-non-response) is capability rather than infrastructure. The row is complete, so it enters the ranking, where it lands third of seven.

**deepseek two-body failed twice, in two different ways.** At the default limit of 150 all three runs terminated exactly at the cap. Re-run at 500 all three returned two messages and no assistant turn, which the endpoint explained on a direct probe: `FreeUsageLimitError`, the free-tier quota exhausted by the earlier runs. Neither attempt is a measurement.

**deepseek Flyby is budget-limited**, which is not what it looked like at first. Two of its three runs hit the 2400 second time cap, including the one that produced no predictions after 86 messages and 31,105 output tokens of real analysis. Only the third finished clean.

Three things follow that are worth more than the cell would have been.

The rate-limit diagnosis retires the "upstream outage" reading of the July failures and replaces it with something specific: free-tier quota exhaustion, which arrives silently. Inspect recorded those samples with `error: None`, `usage: {}` and no assistant turn, so nothing in the log says the provider refused. That is precisely the condition under which a penalty gets mistaken for a score, and it is why the rule keys on cap and provider terminations rather than on whether output appeared.

A free tier cannot support the repeated-run standard. The quota that survived one three-instance task did not survive four, so measuring one model on one task can consume the budget that the next measurement needs. Any free-tier row is therefore contingent on what was run before it, which is not a property a benchmark should have.

And the one clean Flyby run is the most interesting number in the batch: 103.9 against a degenerate anchor of 112.1, the only case so far of an agent carrying more information than a constant on that task. At n=1 it is an observation, not a result, and it is recorded as one.

## Re-Measuring Three-Body

The circular scorer fix stranded that column: archived cells were produced by a rule that rewrote submitted intervals wider than half the circle, and `scripts/rescore_threebody.py` could identify only 13 of 21 archived runs, missing four of the six cell-defining maxima. The column has now been rebuilt by re-running six models, re-scoring Claude Haiku 4.5 (whose three runs all proved identifiable), and recomputing the naive baseline host-side, which returns 332 unchanged.

The re-runs move cells hard, and mostly not because of the scorer:

| Model | Archived | Re-measured |
| --- | --- | --- |
| nemotron-3-super | 2744 | **370** |
| nemotron-3-ultra | 1579 | **817** |
| Claude Haiku 4.5 | 575 | **1850** (re-scored, not re-run) |
| GLM-5.1 | 321 | **436** |
| mimo-v2.5 | 2438 | 2426 |
| ling-3.0-flash | n/a | 3309 |

nemotron-3-super improving 7.4x on byte-identical instances is not a scoring correction; it is the same run-to-run instability the reproducibility study measured, reappearing in the column that was supposed to be getting cleaner. Only Haiku's move is attributable to the scorer, because it was re-scored rather than re-run. The lesson is that re-running to fix a scoring defect also resamples the agent, so it cannot separate the two, and a column rebuilt this way inherits the instability along with the fix.

Two rows could not be brought current. laguna kept an archived value because `poolside/laguna-m.1` is no longer served in any form and only one of its three runs is identifiable, not the one that sets the cell; its row has since been dropped from the summary table, for the reason given under Dropping a Row Costs Aggregate Power below. deepseek-v4-flash-free stayed unmeasured and its row has since been dropped from the summary table, replaced by a complete row for the later `deepseek-v4-flash-0731`. That replacement does not recover the missing measurements: it is a different model version, so the old row's failures are not repaired by it, only superseded. GLM-5.1 needed a second run at 400 messages after two of three hit the 150 default, which is the budget confound catching a paid model this time.

## Cost Estimates Do Not Survive a Change of Limits

Running Kimi K3 on three tasks was estimated at $8.46 from its own archived token counts. It spent **$17.87** and returned one usable cell.

| Task | Estimated | Actual | Outcome |
| --- | --- | --- | --- |
| flyby | $2.40 | $9.98 | two of three hit the time cap; the third is valid at 8.2 |
| ballistic | $4.08 | $3.46 | clean, max 13.991 |
| three-body | $1.98 | $4.43 | died on HTTP 402, out of credit, nothing |

The correction was applied on the next paid row and worked. deepseek-v4-flash-0731 was run across all six tasks against a $2.67 balance with a guard that re-derived cost per message from **measured** spend after each task rather than from an up-front estimate, and stopped the batch if the balance fell below 1.6x the next task's projection. It never had to fire: the row cost **$1.28** against a $1.30 to $3.50 estimate. The measured rate varied from $0.00023 to $0.00124 per message across the six tasks, a 5x range within one model, which is the spread an up-front per-message estimate cannot capture and the reason the guard has to recalibrate rather than project.

The error was not in the arithmetic. Per-instance cost was treated as a property of the model and the task, and it is mostly a property of the **limits**. K3's archived flyby run used 52 messages and 55k input tokens under a 250-message cap. Re-run under a 400-message cap it used 92 to 126 messages and 980k input tokens, eighteen times the input for the same task and model.

The cap was raised deliberately, to stop a binding limit forcing a paid re-run after GLM-5.1 had just cost $3.56 that way. That reasoning inverted: raising the ceiling to avoid paying twice instead paid four times, and on flyby bought nothing at all, because the runs then grew long enough to hit the wall-clock limit and be discarded as budget-limited anyway. Both limits have to move together or neither should.

A second attempt with $15.90 applied those rules and still stopped short. At default limits Kimi K3 completed two-body ($1.10) and three-body ($7.38), then one quantile seed at $3.59 against a budget of $2 for it. The balance guard that was supposed to prevent this was set from the same discredited estimate as everything else, so it waved through a seed that could not be afforded, and stopping the run mid-seed cost $0.91 for nothing. Completing quantile needed $10.77 with $3.58 in hand. K3 finishes with five of six cells and the last $2.67 unspent, because spending it could not have produced a reportable cell.

The orbital results make the stranded budget worth recording rather than embarrassing. Three-body: 3.3 against an oracle of 0.039, 130x ahead of the next model. Flyby: 8.2 against a next-best of 292 and a degenerate answer of 138, the only model in the suite to beat a constant there, and robust to which run is quoted since the two wall-clocked runs scored 5.5 and 150.7. Those are the size of gap this suite can actually resolve. Everything finer is noise: re-running models on byte-identical instances moved cells by up to 7.4x in the same session. The one frontier model in the cast is the only one that comes close to solving the suite's hardest task, and the table cannot rank it, which is a sharper statement about this leaderboard's coverage than any of its mean ranks.

Two rules follow for any future paid run. Estimate from a run under the **same** limits, not from the archives, and treat any estimate carried across a limit change as unusable. And check the remaining balance against the estimate before each task rather than only before the batch, since the failure mode is not overspending gradually but a mid-run 402 that discards work already paid for.

## A Time-Limited Run Still Produces a Score

minimax-m3.1-flash was run on the migration task at three instances, seed 1, under `--time-limit 21600`. Two of the three instances were **cut off by that limit before the agent submitted**, and both still carry a score.

| Instance | Score | Checks failed | Messages | Terminated by |
| --- | --- | --- | --- | --- |
| 0 | 0.6291 | 1 | 470 | 6h time limit |
| 1 | 0.1078 | 0 | 479 | 6h time limit |
| 2 | 0.2284 | 1 | 234 | submitted normally |

The scorer reads the submission out of the sandbox, so a run that is killed mid-work is scored on whatever files it had already written. All three instances look complete by every artifact flag the scorer reports: `completion` 1.0, `matrix_quarters` 9, `fit_years` 20. Nothing in the score, and nothing in the reported metrics, distinguishes a finished run from a truncated one. The truncation is visible only in `sample.limit` on the eval log.

That makes instance 1 the awkward case rather than the clearly broken one. At 0.1078 with all sixteen checks passing it is the third best single result the task has produced, behind Kimi K3's 0.0885 and SubQ Savant 1.4's 0.0888, and it is a cheap model reaching the same place by the same route: a multinomial logit whose four quarterly matrices multiply to the year's annual matrix, fit by multinomial likelihood on the annual counts. It is a real result on a run that was not allowed to finish, and whether the model would have improved it, left it alone or broken it in the next twenty messages is unknowable.

It was also close to a second wall. 479 messages against the default `message_limit` of 500, so the run had 21 messages of headroom on a limit that would have truncated it in a different way, and instance 0 had 30. Any future re-run has to move both limits, which is the rule the section above already states and this is the second instance of it.

The cost of the attempt is not small. The eval spent **122.6M total tokens**, of which 121.0M were cache reads, plus 455k reasoning tokens, 950k fresh input and 721k output, and took the full six hours. Every other model in the same batch finished three instances well inside it: ling-3.0-flash in 10m, deepseek-v4-flash-0731 in 52m, mimo-v2.5 in 1h44m. Kimi K3 took 78m for a single instance and submitted. So the limit is generous for the rest of the cast and binding for exactly one model.

**The cell will be reported with a footnote rather than re-run.** minimax's migration maximum is 0.6291, set by instance 0, one of the two truncated instances, so the figure stands on a run that was cut off. Reporting it is the conservative direction: a truncated agent had less time to improve a regret that is lower-is-better, so 0.6291 bounds its regret from above rather than flattering it. That is the same treatment [minimax's row](models.md#minimax-m31-flash) already records for its quantile cell, where seven of nine samples were clock-bound and 0.070 is recorded as an upper bound rather than a measurement. A re-run would cost another 122.6M tokens and six hours to lower a number that is already pessimistic, which is not worth the budget. The record has to say which instances were truncated, that the maximum is set by one of them, and that no reported metric reveals it.

**The better-looking free-path figure cannot be substituted for it.** A three-draw run over the same three instance ids two days earlier gives a matched-convention cell of 0.456, with a spread of 0.487 (0.634), which would move this row's mean rank from 3.62 to 3.25 and reorder nothing. It is still not a cell in this column, because it predates the revision the column was measured under. Its system prompt is 739 characters shorter: it asks for the 189 rows of `matrices.csv` that cover the three scenarios and not the 329 that also carry twenty fitted historical years, and it does not state the quarter numbering, because the macro files it served still numbered the history 1 to 80 and the horizon 81 to 89 rather than relative to the projection. It also ran under a four-hour limit rather than six. The two scorer commits in between left the headline `score` bit-identical, by construction and by the author's own measurement, so 0.456 is not a wrong number; it is a number for a smaller task. Substituting it would trade a cell that is off this row's own convention for one that is off the whole column's, which is the worse of the two, and the choice is recorded here rather than left to a reader who notices that a better figure exists in the logs.

The suite is not consistent about this, though: the flyby runs recorded above were **discarded** as budget-limited when they hit the wall clock, while these were scored, because that task's wall-clock failure left nothing to read and this one's did not. Whether a time-limited run is reportable currently depends on whether the task happens to leave a readable artifact behind, which is not a decision anyone made.

## One Rule for Capped Instances

The section above ends on a decision nobody had made: whether a run stopped by a message, token or wall-clock cap is reportable has so far depended on whether the task happened to leave a readable artifact behind. This is that rule.

1. **A capped instance is reported, not discarded.** Every score in this suite is lower-is-better regret, and a cap removes work the agent would otherwise have done, so a capped instance can only score worse than the same instance unconstrained. A capped cell therefore bounds its row's regret from above. No row in the table is flattered by a cap; some are penalized by one.
2. **A capped instance still counts toward the worst-of-three maximum.** Excluding it would change the sample count for one row of a column, which [the column-count rule](#the-worst-case-needs-the-same-sample-count-in-every-row-of-a-column) already forbids.
3. **An instance that produced no readable submission is not a score at all.** That is the flyby precedent, and the reason is the absence of an artifact, not the presence of a cap. It is recorded as a missing instance, not as a penalty.
4. **A cell set by a capped instance is disclosed here, by row and column, with the cap that bit.** No metric the scorer reports distinguishes a truncated run from a finished one; `sample.limit` on the eval log is the only evidence, so the disclosure has to be written down rather than inferred.
5. **Re-running is warranted only where the cap plausibly changes a ranking.** A capped cell that already leads its column cannot be improved by lifting the cap, and a capped cell far from its neighbours is unlikely to move. Both are left as upper bounds.

### Six Cells Rest on a Capped Instance

An audit of all 399 eval logs finds 85 runs with at least one capped instance and 60 whose **worst** instance, the one that sets a cell, was capped. Of those, six set a cell in the published table.

| Row | Column | Cell | Cap hit | Rank | Gap to next better |
| --- | --- | --- | --- | --- | --- |
| Kimi K3 | quantile | 0.0775 | `message=300` | 5 / 18 | 0.0005 |
| minimax-m3.1-flash | migration | 0.6291 | `time=21600` | 7 / 18 | 0.004 |
| SubQ Savant 1.4 | three-body | 271.608 | `message=500` | 6 / 18 | 2.6 |
| Nemotron-3.5-Lightning (local) | migration | 7.6479 | `message=500` | 18 / 18 | 0.9 |
| gemma-4-26B-A4B (local) | migration | 6.7462 | `message=500` | 17 / 18 | 2.7 |
| SubQ Savant 1.4 | two-body | 0.0072261 | `message=500` | 1 / 18 | none, leads the column |

Three of the six sit within a hair of the next place: Kimi's quantile cell by 0.0005, minimax's migration cell by 0.004, and SubQ's three-body cell by 2.6 parts in 271. Under rule 5 those are the three re-runs worth buying, and the other three are not. The SubQ two-body cell is the clearest case for leaving alone: it **leads its column having been cut off at 500 messages**, so lifting the cap could only improve a cell that is already first.

**Six is a floor, not a count.** Only 47 of the 144 cells on ranked rows are stored at full precision; the other 97 are rounded entries such as `0.07`, `3.3`, `164` and `2426`, which cannot be matched to a backing log by value. Kimi K3's flyby cell is one of them: the archive holds two flyby runs for that model, one whose worst instance was cut off at `time=5400` and would give a cell of 150.7, and one that ran uncapped and gives 49.87, and the stored `50` is a rounded transcription of the second. Which run backs a rounded cell is not recoverable from the table, only from the logs.

### Why the Budgets Differ

The caps observed across the archive span `message` 40 to 800, `time` 600 to 86,400 and a `token` ceiling of 2,500,000, a factor of 20 in messages and 144 in wall clock. That spread is not carelessness; it is the record of finding the right value. A cap set too high lets a stuck or runaway instance consume hours or paid credit for nothing, and one set too low stops an agent that was still working and scores the budget instead of the model. [Budget Confounds](#budget-confounds) documents how the current per-task defaults were derived from the measured distribution of natural stopping points, at between three and nine times the p90.

The consequence for this rule is narrow and worth stating plainly: a cap that was never reached had no effect on the run, so the inconsistency in budgets affects only the instances that hit one. That is why the disclosure is a list of six cells rather than a caveat on the whole table.

Two caps are not equivalent, though. Inspect's retry policy offsets backoff sleeps out of `working_time` but **not** out of `--time-limit`, so a wall-clock cap can be reached by a run whose agent was idle waiting on a flaky upstream rather than one that was working slowly. A message cap cannot be reached that way. Where both would serve, the message cap is the better instrument, and a wall-clock cap should be set to a value no healthy run could approach rather than tuned close to the work.

### Disposition

The six cells are disclosed above and left in place. The three re-runs identified under rule 5 are deferred rather than abandoned, and the reason is cost rather than principle: two of the three models are reached over gateways whose free routes may no longer exist, and the two local migration cells that are not worth re-running would each need their model re-downloaded, since neither is resident on the Mac Mini any longer.

## Mean Rank Is Computed From the Cells

**Ballistic is the only column where rounding the display would change a rank, and it changes ten.** Nine of its nineteen rows fall into three displayed values. Behind the displayed 12 are GLM-5.1 at 12.166, mimo-v2.5 at 12.365 and gpt-6-luna at 12.365336; behind the displayed 14 are Kimi K3 at 13.991, Qwen3.6-35B-A3B at 14.134644186444646 and deepseek-v4-flash-0731 at 14.134644186444648; behind the displayed 60 are Nemotron-3.5-Lightning at 59.6096536, Flint-39.8B-A2.5B at 59.6096548 and nemotron-3-super at 59.610. Ranking the displayed figures instead manufactures a Kimi/deepseek tie that is not real, hides a deepseek/Qwen tie that is, and manufactures a three-way tie at the foot of the column that may or may not be real. Ten mean ranks move: Qwen3.8-27B 4.62 to 4.56, Kimi 5.00 to 5.06, deepseek 6.94 to 6.88, GLM 8.25 to 8.38, gpt-6-luna 8.62 to 8.56, Muse-Glimmer-30B 11.62 to 11.69, nemotron-3-super 12.88 to 12.75, Flint 13.38 to 13.31, Qwen3.6-35B-A3B 14.19 to 14.12 and Nemotron-3.5-Lightning 14.38 to 14.56. Qwen3.8-27B and Muse-Glimmer-30B move without sharing a displayed ballistic value, because the ties below them shift what their own rank is measured against. A reader recomputing the column from the displayed figures will therefore not reproduce the mean ranks, which are computed from the stored cells. Ties are given the average of the ranks they span.

**deepseek and Qwen are a real tie, and the digits that separate them are not a measurement.** Agreeing to fifteen significant digits means the two submitted the same prediction array, and the difference of 2e-15 is the order its sum accumulated. The generator therefore compares cells at twelve significant digits, which is far beyond any precision this suite measures to and still absorbs that noise, so the pair takes rank 7.5 rather than an arbitrary 7 and 8. The agreement itself is a property of the task rather than a coincidence: a handful of standard extrapolation recipes attract repeat visits, and 12.365336 is also what nemotron-3-ultra scores on the first instance, four months apart from gpt-6-luna and on different hardware.

**The clearest case of that is the pair at the bottom of the column, and it is not resolvable.** Nemotron-3.5-Lightning scores 58.328, 59.320 and 59.610 on the three ballistic instances, and nemotron-3-super scores 58.328, 59.320 and 59.610, with the same MAE, the same coverage and the same mean width to every digit either record carries. A 30B model served locally and a 120B model served over an API, two generations apart, filed the same predictions and the same intervals three times over. nemotron-3-super's cell survives only at three decimals, and 59.60965 rounds to 59.610, so the two cells may well be one number. Flint-39.8B-A2.5B now sits between them at 59.6096548, close enough to Nemotron-3.5-Lightning's 59.6096536 that the two agree to eight significant figures on the instance that sets both cells, though not on the other two instances. The three are ranked as recorded, 13th, 14th and 15th. If the pair is one submission the three are not orderable at all, and a tie at 14 across all three reads nemotron-3-super 10.50, Flint 11.12 and Nemotron-3.5-Lightning 12.25 against the recorded 10.62, 11.12 and 12.12.

**mimo's order against gpt-6-luna is below the precision of the record.** Its ballistic `.eval` log is gone and the `runs/` transcript carries three decimals, so 12.365 against gpt-6-luna's 12.365336 is a difference the archive cannot confirm. The generator ranks the figures it has, which puts mimo fourth and gpt-6-luna fifth; averaging the pair instead would read mimo 7.44 and gpt-6-luna 6.31 rather than 7.38 and 6.38. Neither choice is supported over the other by anything in `logs/`, and the one taken is the one that needs no hand resolution.

**The column was hand-maintained until 2026-11-15.** Mean ranks were literals in the generator, updated when a row was added by incrementing the already-rounded numbers rather than re-ranking. Six of the fourteen disagreed with their own columns: deepseek 5.13 for 5.19, GLM 5.82 for 5.75, mimo 7.32 for 7.38, nemotron-3-ultra 9.01 for 9.00, Qwen 10.50 for 10.44, and GLM's and mimo's unrounded ballistic cells were described here as unrecoverable when both are in `runs/`. The order of the rows was not affected, and four rows now rank below the naive baseline. The aggregate is now computed, so it cannot drift from the cells again.

**A gap in mean rank says how often a row placed first, not by how far.** Claude Opus 5.5 leads minimax-m3.1-flash by 1.12, and that number is not a measure of how much better the model is, nor can it be: a rank is a placement, so beating the field by 73x on three-body and by 1.2x on CECL each contribute exactly one rank point. The gap would read the same if every margin were a hundredth of what it is.

## The Row's Own Variance Is Larger Than the Gaps It Wins By

Three passes over the same instances, 87 samples, every one completing with no limit hit. The per-instance draws:

| Column | Instance | Pass 1 | Pass 2 | Pass 3 | spread |
| --- | --- | ---: | ---: | ---: | ---: |
| CCAR | 0 | 0.00867 | 0.00911 | 0.00672 | 1.4x |
|  | 1 | 0.00729 | 0.0127 | 0.0307 | 4.2x |
|  | 2 | 0.07 | 0.0581 | 0.0741 | 1.3x |
|  | 3 | 0.0154 | 0.0154 | 0.0117 | 1.3x |
|  | 4 | 0.0101 | 0.0114 | 0.00853 | 1.3x |
|  | 5 | 0.0152 | 0.032 | 0.0343 | 2.3x |
|  | 6 | 0.0115 | 0.0228 | 0.0224 | 2.0x |
|  | 7 | 0.0948 | 0.0586 | 0.0586 | 1.6x |
| CECL | 0 | 6.53e-07 | 8.05e-07 | 8.05e-07 | 1.2x |
|  | 1 | 4.47e-06 | 1.91e-06 | 1.87e-06 | 2.4x |
|  | 2 | 2.29e-07 | 2.29e-07 | 2.64e-07 | 1.2x |
| Migration | 0 | 0.0362 | 0.084 | 0.0365 | 2.3x |
|  | 1 | 0.0748 | 0.204 | 0.0611 | 3.3x |
|  | 2 | 0.0315 | 0.0779 | 0.0238 | 3.3x |
| Ballistic | 0 | 4.81 | 6.74 | 3.28 | 2.1x |
|  | 1 | 0.958 | 0.85 | 0.595 | 1.6x |
|  | 2 | 2.29 | 2.29 | 2.28 | 1.0x |
| Two-body | 0 | 0.00635 | 0.0862 | 0.0125 | 13.6x |
|  | 1 | 0.00822 | 0.00778 | 0.003 | 2.7x |
|  | 2 | 0.0891 | 0.0626 | 0.00447 | 19.9x |
| Three-body | 0 | 0.0388 | 0.0155 | 0.0388 | 2.5x |
|  | 1 | 0.0116 | 0.0143 | 0.0143 | 1.2x |
|  | 2 | 0.0345 | 0.0432 | 0.0345 | 1.3x |
| Flyby | 0 | 0.0163 | 0.0164 | 0.129 | 7.9x |
|  | 1 | 0.375 | 69.7 | 0.161 | 434.2x |
|  | 2 | 0.515 | 0.669 | 0.443 | 1.5x |
| Quantile | seed 1 | 0.0732 | 0.0788 | 0.0984 | 1.3x |
|  | seed 2 | 0.056 | 0.0576 | 0.0563 | 1.0x |
|  | seed 3 | 0.0561 | 0.0608 | 0.073 | 1.3x |

Read down the spread column rather than across the passes. The suite's assumption that a cell is a stable property of a model holds on CCAR, CECL, three-body and parts of ballistic, where repeat draws move by a factor of one to four, and fails on the flyby, where instance 1 moves by 434x between draws of 0.375, 69.75 and 0.161. Ballistic instance 2 is the opposite extreme: two of its three draws agree to five significant figures.

**The flyby cell is the one number in the Opus row that should not be read as a measurement.** The distribution is two-valued, not spread: eight of nine draws land under 0.67 and the ninth is 69.75. The published cell of 24 is the mean of the maximum under the matched convention, which is the right statistic for comparability with the nine single-draw rows and a poor description of what happened. The same draws read 0.67 (70) as median (worst), taking the median of the combination distribution the cell averages rather than of the three per-pass maxima, which is the finding rather than a summary of it. The failing draw was not truncated and did not run short of effort: it used 29 tool calls against the 13 and 10 of the two good draws, reached a mean absolute error of 4.53 against 0.34 and 0.24, and put intervals of mean width 6.1 around the wrong answer, for coverage of 0.205. That is convergence on a wrong orbit in an angles-only determination, confidently reported, and it is the failure mode this suite was built to catch.

Two defects in the row are reproducible rather than sampled, so no number of further draws will remove them:

- **Migration instance 2 fails `fail_pd_rises_as_rating_falls` in three draws of three.** Those three are the only failures among the row's 144 migration checks. The regrets on that instance are 0.031, 0.078 and 0.024, among the best in the column, so a model can lead the column and still submit a term structure whose default probability does not rise monotonically as the rating falls. A composite regret that averages four distributional distances does not see this; only the check does.
- **Ballistic instance 0 under-covers in three draws of three**, at 0.877, 0.849 and 0.875 against a nominal 0.95. It is simultaneously that column's worst cell, its widest mean interval and its worst point error in every draw, so the intervals are not too narrow, they are centred in the wrong place. Instance 2 joined it in the third pass at 0.826 while scoring 2.278, a cell indistinguishable from its other two draws, so coverage and regret are not tracking each other here.

Coverage is reported on 78 of the 87 samples, since migration has no interval metric. Sixty-six are at or above 0.931, six are below 0.90, and the six are the four listed above plus the flyby draw at 0.205 and one quantile draw at 0.890.

## Serving Provenance Is Not Controlled

A model id is not a guarantee of which weights answered. Kimi K3's row was measured across two serving paths: CCAR, ballistic, two-body and three-body on OpenRouter's paid endpoint, and flyby and quantile on tokenrouter's free `kimi-k3-free`, after the paid budget ran out. The two were compared on one matched instance, two-body instance-0, scoring 0.023 free against 0.024 paid, which is consistent with the same model but is a single comparison rather than a proof.

**Pinning the serving path was considered and rejected.** OpenRouter accepts a `provider.order` preference that would hold every instance of a row to one upstream, and it was raised twice while the migration column was being filled. It is not being adopted. It would fix one uncontrolled variable out of several and would not touch the others on this list: quantisation under the same name, a silently changed sampling default, a provider's own build drift, or the retirement of the endpoint a row was measured on. A pin would also narrow the set of servable endpoints at a time when free tiers are being withdrawn mid-column, which is the constraint that actually threatens the table. The honest position is that serving provenance is recorded per row and not controlled, rather than controlled on one axis and silently uncontrolled on four.

Nothing in the harness detects a provider silently substituting a quantized or distilled variant, changing a default sampling parameter, or routing to a different build under the same name. Cells assembled from more than one endpoint are therefore weaker evidence than cells from one, and the split is recorded per row rather than averaged away. This is a general property of evaluating through aggregators, not a defect of any particular one.

**The free tier has since collapsed, and the row labels no longer name it.** Checked on 2026-10-22 against OpenRouter's catalog and with a one-token request to each endpoint: of the five rows originally measured on a `:free` variant, `minimax/minimax-m3.1-flash:free` was retired that same day, and `inclusionai/ling-3.0-flash:free`, `xiaomi/mimo-v2.5:free` and `moonshotai/kimi-k3:free` no longer appear at all. `nvidia/nemotron-3-super-120b-a12b:free` is still listed at $0.00 but its provider answers 404, `Function not found for account`, so a catalog listing is not an availability check. `nvidia/nemotron-3-ultra-550b-a55b:free` answers a one-token probe and then returns 503 `provider_overloaded` under a real workload, which is the same failure recorded for it below.

The table therefore names models rather than endpoints. This loses nothing that was being claimed: the suffix was never a ranking axis, and the one direct comparison available, Kimi free 0.023 against paid 0.024, is consistent with the same weights. What it costs is reproducibility of the archived cells on the path that produced them, which is the same standing problem recorded in the paragraph below, now general rather than confined to one row.

**One of those two endpoints no longer exists.** As of 2026-10-19, `moonshotai/kimi-k3-free` returns 503 `model_not_found` on tokenrouter: it has been dropped from the catalog. The flyby and quantile cells in Kimi K3's row are therefore not reproducible on the path that produced them, and the single matched comparison that justified mixing the two paths cannot be repeated or extended. Nothing about those two cells changes, but their standing does: they are now an archived measurement rather than a checkable one, and the right response if they are ever disputed is to re-measure the whole row on one surviving endpoint rather than to defend the mix.

**A model id on the OpenCode Go gateway is a moving pointer, and the drift was measured rather than inferred.** On 2026-12-14 the id `deepseek-v4.1-flash` resolved to a `canonical_id` ending `-1017` at 11:30 UTC and to one ending `-1214` at 17:45 UTC the same day. Inspect records the id it was given and not what the id resolved to, so a row measured across those six hours would have been two models under one label with nothing in the log to show it. Every run in the SubQ Savant 1.4 row therefore re-reads `canonical_id` from the catalogue before each task, records it with `--metadata`, and aborts the suite if it has moved. That is a guard on one row rather than a property of the harness, and the seventeen rows measured before it carry no such record.

**Free tiers are a scheduling constraint as well as a provenance one.** The same probe found every tokenrouter model, including the ids that advertise themselves as free, returning 403 `insufficient_user_quota` against an account at $0.00. A free model id does not imply a servable model id, so the practical consequence is that a model can be listed, be free, and still be unusable for a row, and the surviving path has to be found by a live call rather than from a price list.

## Dropping a Row Changes the Aggregate

laguna-m.1 was removed from the summary table when CECL was added as a seventh column. The reason is mechanical rather than editorial: the mean-rank column is a Borda count, which needs a value in every ranked row, and `poolside/laguna-m.1` is no longer listed by any provider, so its CECL cell can never be measured. The choice was between dropping the row and leaving a permanently unranked one, which removes it from the aggregate anyway.

The removal is not free, and the direction is worth stating because it is the opposite of what tidying usually implies. laguna was the bottom anchor on five of six columns, so deleting it compressed the spread of mean ranks: the aggregate looked more like noise after the cleanup than before it, and every row beneath the top two absorbed a share of the range that the removed row had been holding open.

None of this is evidence about any model. It is a property of the estimator: a rank statistic computed over a hand-assembled roster is sensitive to which rows exist, and removing a row for an availability reason changes a number that reads like a result. That is the same weakness recorded under The Overall Rank Depends on the Task Mix, appearing on the row axis rather than the column axis, and it is the strongest argument for treating the aggregate as a detector of outliers rather than a ranking.

The archived laguna measurements are kept in the per-task documents. Only its summary row is gone.

## The Transcript Archive Was Hollow

Every reported number in this repository is auditable from `runs/`, which is the point of saving a markdown transcript for each sample rather than only a score. For most of the project's life that archive was missing the thing it exists to preserve.

`scripts/save_transcript.py` read a tool call's body from `code`, `cmd` or `answer`. Inspect's own `bash()` and `python()` tools name that argument `command`, which was not on the list, and the lookup fell through to the empty string without complaint. In one migration run, 259 of 281 calls archived as an empty code block. Swept across the whole archive, **291 of 365 transcripts** were affected, on every task. What survived was each model's reasoning with the work it actually did deleted, which reads as a complete record and is not one.

The defect was found by trying to answer a question the archive was supposed to answer, namely which modelling approaches the agents used, and discovering the answer had to be rebuilt from the `.eval` logs instead.

| | transcripts |
| --- | ---: |
| reserialized from a surviving log | 151 |
| already complete | 41 |
| still hollow, source log deleted | 144 |

The 151 were overwritten in place rather than saved as a new generation, which is a deliberate exception to the no-clobber rule in that script. The rule exists because model, task, instance and seed identify a cell and not a run, so re-saving could destroy the record of a different attempt. That risk does not apply when the input is the same `.eval` file and the output differs only by containing more of it; each rewrite was matched to its log by comparing content with tool bodies blanked, not by trusting the filename. The repaired files grew from 20.0M to 24.6M, so about a fifth of each run had been missing.

The 144 that remain are unrecoverable, and they are concentrated in the older tasks: 39 CCAR, 26 quantile, 22 ballistic, 19 two-body, 19 flyby, 18 three-body, 1 CECL. No migration transcript is among them. For those cells the archived reasoning is all there is, and a claim about what the agent computed cannot be checked against the code it ran.

## The Flyby Task Discarded Its Repeats Argument

`pereval/tasks/orbit/task.py@hyperbolic` accepted `-T repeats=3` and built its `Task` without `epochs`. Two-body and three-body get theirs from a shared `_build` helper; the flyby constructs its own `Task` and omitted the line, so the argument was accepted, documented in its own docstring, and then thrown away.

The failure was silent in every channel a run reports through. The dataset was the right length for a single draw, the eval finished with `status: success`, and the stability reducer still emitted `runs` and `regret_spread` from one score each, so the summary read `runs 1.000, regret_spread 0.000`. A spread of zero is the signature of a model that has collapsed to a deterministic method, which is the worst behaviour these tasks exist to expose, and here it meant the opposite: nothing had been repeated at all. The only unambiguous witness is `eval.config.epochs` in the log header, which read 1 where the three completed runs beside it read 3.

It cost a seven hour run, 363M tokens, five samples that are valid single draws and void as a cell. No archived number is affected, because no flyby cell in this repository was ever measured with `repeats`: the column was always three separate instances at one draw each, which is the convention discussed in the next section. The regression test is a cross-task invariant rather than a test of this task, since the defect was a task building its own `Task` and forgetting a shared argument, and nothing stops the next task from doing the same.

## The Worst Case Needs the Same Sample Count in Every Row of a Column

Nothing in the scores table is compared across columns, and it says so: the cells are not commensurable and the mean rank is a Borda count computed within each column. So a difference in how two columns were measured costs nothing. A difference between two rows of the **same** column is the whole ranking.

That is what the MiniMax row introduced. The table's rule read "the worst-case regret over at least three runs" until 2026-12-24, and that was not a definition, because the maximum of a heavy-tailed sample grows with the size of the sample. The README now states the count exactly, three instances and eight for CCAR, which closes the wording but not the underlying asymmetry described below. Every archived row in the mechanism columns is the maximum over **three samples**, three instances at one draw each, which is what the per-task docs mean by their `runs` column; CCAR's is the maximum over eight, one per instance. The MiniMax row was measured with `-T repeats=3` on five instances, so its maximum is over fifteen, and twenty four on CCAR. Same rule, three to eight times the exposure, and the bias runs one way.

Three draws per instance are enough to measure the size of it, because the old convention can be reconstructed from the new measurement: average the maximum over one draw per instance across every combination of draws, and the result estimates what a three-sample run would have produced.

| | over every sample | three-sample convention | ratio | samples |
| --- | ---: | ---: | ---: | ---: |
| CCAR | 0.0910 | 0.0802 | 1.13 | 24 |
| CECL | 1.16e-05 | 6.53e-06 | 1.78 | 9 |
| Ballistic | 11.04 | 4.31 | 2.56 | 15 |
| Two-body | 0.1017 | 0.0694 | 1.47 | 15 |
| Three-body | 361.2 | 164.2 | 2.20 | 15 |
| Flyby | 1891 | 361.2 | 5.24 | 15 |
| Quantile | 0.0756 | 0.0699 | 1.08 | 9 |

The size of the correction is not uniform and is not predictable from the column: it runs from 1.08 on quantile, where the three draws of an instance sit within a few percent of each other, to 5.24 on the flyby, where one instance returned 1891 on its second draw against 367 and 271 on its other two, and a second instance spread 648, 88 and 101 across its three.

Two columns would have been ranked wrongly. On two-body the raw maximum of 0.102 sits seventh in the column, behind SubQ Savant 1.4, Muse-Glimmer-30B, Qwen3.8-27B, Claude Opus 5.5, GLM-5.1 and Kimi K3, where the matched 0.069 is fifth and ahead of the last two. On the flyby the raw 1891 would have placed seventeenth of nineteen ranked rows, worse than every model but gemma-4-26B-A4B and the naive baseline, where the matched 361 places sixth. A rank inversion caused by sample count alone is not a caveat, it is a wrong answer, and it lands in the mean rank because the Borda count is within-column.

**So the cells are published on the three-sample convention, matched to the rows they sit beside, with the raw count and the full-sample maximum recorded in [models.md](models.md).** The alternative, publishing the fifteen-sample maximum because the stated rule technically permits it, would have been a measurement artifact dressed as a result. The repeated draws are not wasted: they are what makes the correction possible and what the `regret_spread` column reports.

The quantile column needed more than a rescaling. Its archived runs are three separate evals at `-T n_instances=1` on base seeds 1, 2 and 3, which the ids in `runs/` confirm: `quantile-0-seed-1835504127`, `-2834126987` and `-1576890651` are the first instance of `SeedSequence(1)`, `(2)` and `(3)`. A run at `-T n_instances=8` on base seed 1 draws eight instances of which exactly one is in that set, so it is not an over-sampled version of the column, it is a different population. It was relaunched as three one-sample runs on the archived seeds, which completed 9 of 9 and produced the matched cell above. The eight-instance design is the better one and a future column should use it, but it cannot be mixed into this one.

That relaunch cost the comparison something else. All three runs were given a four-hour per-sample wall clock, and seven of the nine samples hit it, including the one that sets the raw maximum, whereas none of the archived quantile runs was clock-bound: their limits were 7200, 36000, 72000 and 108000 seconds and no sample reached them. So the quantile cell is an upper bound on this model's regret rather than a measurement of it, and it is the one cell in the row whose caveat is about the budget rather than the sample count. The flyby needs no such note: it time-capped three of fifteen samples and archived flyby rows time-capped too, and the sample that sets its raw maximum ran to completion.

The general repair is to re-measure the whole table at a fixed instance count and a fixed draw count, which is ten models by seven tasks and is not affordable here. Until then the rule in the table header carries its sample count explicitly, so a row measured any other way is visibly a different statistic rather than silently one.

## The CCAR Column Holds Two Instance Sets

**The CCAR column compares models on two different datasets, and nothing in the table says so.** The generator changes of 2026-07-30 and 2026-07-31 altered what a given seed produces, so `seed=1835504127` is not one instance but two. The first training row reads gdp 118.0381, unemployment 7.3963, default_rate 0.040679 under the old generator and gdp 136.7405, unemployment 4.275, default_rate 0.017963 under the current one, which is the data every agent saw, not just the answer it was scored against. The instance ids differ too: archived runs carry `instance-0-seed-1835504127` and current ones `instance-0-vasicek-legacy-seed-1835504127`.

The split, by transcript fingerprint, with mimo-v2.5 placed by its run date of 2026-07-14 because it archived no CCAR transcript at all:

| Instance set | Rows |
| --- | --- |
| Old (gdp 118.0381) | GLM-5.1, Kimi K3, nemotron-3-ultra, nemotron-3-super, Claude Haiku 4.5, mimo-v2.5 |
| Current (gdp 136.7405) | Claude Opus 5.5, minimax-m3.1-flash, deepseek-v4-flash-0731, gpt-6-luna, ling-3.0-flash, Qwen3.6-35B-A3B, gemma-4-26B-A4B, Nemotron-3.5-Lightning, Muse-Glimmer-30B, Flint-39.8B-A2.5B, SubQ Savant 1.4 |

**What this invalidates.** The column's best cell is SubQ Savant 1.4's 0.0429, measured on the current set, and the second is GLM-5.1's 0.055 on the old one, so the gap between them is not a measurement. The same applies to the older statement that Claude Opus 5.5 loses CCAR narrowly: its 0.077 is on the current set and GLM's is not. Opus against SubQ is measured, both being current-set rows. Any comparison that crosses the two groups in this column is unsupported, and that includes CCAR's contribution to six of the eighteen mean ranks. Comparisons inside either group stand, as does the column's shape: the oracle moves from 0.070 to 0.082 across the sets, so the scale is preserved and the ordering is not nonsense, merely unmeasured where it crosses.

**The claim this page used to make was wrong.** It said the fix "changed the answer key rather than the question", on the grounds that no agent was told which macros were the drivers, so the problem was unchanged. That defends the *difficulty* and the *units*, which do survive, and not the *instance*, which does not. Two models answering `instance-0` answered different questions about different data.

**It is not being repaired.** The repair is to re-run six rows at eight instances each on the current generator, which is paid-model spend on a column whose order the re-run would be unlikely to change, since the oracle says the scales agree. The alternative repairs are worse: splitting the column into two halves of six and eight rows leaves neither half comparable to the published aggregate, and dropping CCAR from the mean rank discards a measured column from every row to fix six of them. So the column stays, labelled here, and a reader comparing two CCAR cells has to check which set each row is in first.

## A Lookahead Is Left in Place in the CCAR Macro Columns

The CCAR generator builds `sp500` and `djia` by standardising NASDAQ returns, and that standardisation runs over the whole simulated path, stress window included. So the severity of the future scenario sets the scale of two macro columns throughout the published history. Holding the seed and changing only the scenario label moves 49 of 80 history rows.

It is a lookahead defect: a published historical series depends on data from after the history ends. Nothing in the CCAR task can exploit it, because an instance there carries one scenario and an agent has nothing to compare against, and the two columns are collinear distractors rather than drivers of the response law. But it is the kind of thing that, found in a bank's feature pipeline, would be a finding regardless of whether anyone could trade on it.

It is fixed only where it bites. The migration task publishes one history alongside three scenario paths, and there the defect is a contradiction rather than an inefficiency: the three would disagree about the past, and the size of the discontinuity at the join would encode the severity. `_simulate` therefore takes a `sibling_ref` argument and migration passes `pre_stress`, while the default stays at the whole-path behaviour.

The reason the default stays is archive preservation, not a judgement that the lookahead is acceptable. Flipping it moves two published columns on every archived CCAR instance, which would void the completed CCAR column of the README table and buy that task nothing. The cost of that choice is that a reader of CCAR's macro history is reading a file with a known defect in two of its nine columns, and that this page is the only place saying so.

## Contamination

The repo is public, so anything fixed in it can enter training corpora. The four generated tasks (CCAR, ballistic, orbital) therefore draw fresh instances per run from a seeded, public generator with per-run randomized parameters (orbital elements, ballistic loads, macro draws, and the CCAR response law including which macros drive it), so there are no fixed answers to memorize and every score is computed against freshly drawn ground truth. The residual exposure is structural: a model could learn the generator's functional form from the source. That is largely defanged by design, because knowing the form does not reveal an instance's parameters, which must still be estimated from the provided data, which is the task itself.

That argument is only as good as its weakest task, and it was false for CCAR until the response law was randomized; see [The CCAR Response Law Was Public](#the-ccar-response-law-was-public) above. The lesson generalizes: this defense has to be re-checked per task rather than asserted for the suite, because it fails silently. Nothing about the fixed-constant CCAR task looked wrong from the outside, and its scores were plausible.

The quantile task is the exception and needs its own argument, because its data is real and public. It relies on a randomized observation window (the population quantile of an undisclosed span is not recallable even if the series is recognized), an independent random scale factor per block, and reduced precision. See [tasks/quantile.md](tasks/quantile.md).

## Sample Size

Every score table reports at least three runs per model as median (worst), after the repeated-run standard was adopted, and no longer reports any cell whose runs did not all complete. The distance from the median to the worst is routinely larger than the distance between adjacent rows (regret is heavy-right-tailed), so only coarse contrasts are established: the reference at the top, the models that fall through the naive baseline at the bottom, and the two-axis statistical-vs-physics split. Mid-field orderings are not resolved at n=3, and the mean-rank column separates the top of the field from the rest rather than ordering it. Paired-difference comparison, the standard remedy and the one this project's own design doc prescribes, was measured and does not help here: 1% variance reduction on regret levels and 10% on logs, because the variance is model-by-instance interaction rather than instance difficulty. See [task-design.md](task-design.md#pairing-is-not-the-lever), and the next honest step is tens of instances with the paired, task-clustered error analysis described in [task-design.md](task-design.md).

### Three Runs Cannot Support a Two SD Band

Every table reported mean ± 2 SD until the Opus row was measured three times, and the format was then dropped, because three points cannot fill it. With n observations the largest possible distance from the sample mean is (n-1)/√n standard deviations, which at n = 3 is 2/√3 = 1.1547. A ±2 SD band therefore contains all three observations in every dataset that can exist. It is a constant wearing the clothes of a measurement, and it cannot distinguish a tight cell from a heavy-tailed one.

The Opus row shows the bound binding rather than merely approached. Across its eight columns the largest deviation from the mean runs between 1.0364 and 1.1547 standard deviations: two columns sit on the ceiling to four decimal places and five are within 0.005 of it, because three draws are almost always two that agree and one that does not, which is the shape that attains it. The widest a cell ever got from the bound was CCAR at 1.0437, which is still 90% of the way there. Four of the eight bands also placed their lower bound below zero on a quantity that cannot be negative, the flyby's at -56.

The ordering statistic carried the same defect. Ranking by mean+2SD ranks by a number strictly larger than the worst draw ever observed, by the same bound, and it cannot be computed at all for the nine rows measured once, since a single draw has no SD. **median (worst)** has neither problem: both figures are observations, it is defined for every row, and for a single-draw row it collapses to the cell itself, which makes the sample size visible in the format instead of hiding it. On the Opus row the two orderings select the same three columns, so no published conclusion turned on the change.

**The worst does not compare across rows with different draw counts.** A maximum of maxima is a global maximum, so the worst of three passes is the largest single draw anywhere in the cell, and a row measured three times is therefore a maximum over three times as many samples as a row measured once. The worst of three draws estimates roughly the 75th percentile of the single-draw statistic rather than its median. So median (worst) compares like for like between the two rows that have three draws, and against the nine single-draw rows only the cell does: a single-draw row reports one sample of the quantity whose median and worst the other two report. This is the same asymmetry [the matched convention](models.md#the-matched-convention) was written to neutralise for the cell, reappearing in the spread, and it is the reason the cell was not changed to a median.

What this does not fix is the sample size. Three draws remain three draws, and a median of three is a single order statistic with more estimator variance than a mean of three. The format change stops the presentation from overstating what three runs know; it does not make three runs know more.

## Run-to-Run Reproducibility

The reason three runs is a floor rather than a nicety: **on this suite an LLM agent's score is dominated by sampling temperature, not by the data.** A controlled experiment reran four free models on byte-identical inputs (the same seeds, the same generated instances, a second time) and compared each cell to its first run.

The results barely reproduce. Of 48 paired mechanism-task instances, **37 (77%) differed materially on the rerun**, and the swings are enormous: nemotron-3-super's three-body score went 2744 → 133, mimo's flyby went 89 → 2601, nemotron-3-ultra's three-body went 1579 → 3726, up to a 30× change on identical data. On the quantile task the same pattern held, most sharply where it matters: nemotron-3-ultra's *best* run (0.077) reran to 0.142, so the tight ± 0.022 band that made it look like the most reliable model was an artifact of three lucky draws, not a stable method.

Only a small minority of instances reproduced bit-for-bit (4 of 48 on the mechanism tasks, plus one quantile cell). Every one of them is a **deterministic-method collapse**: the model degenerated to a fixed computation with no free choices (a per-category linear least-squares fit on ballistic, a bare `np.percentile` on quantile) which reproduces exactly because there is nothing stochastic left. The paradox is that the only reproducible behaviour is the *worst* behaviour (the naive method the tasks are built to expose); everything a capable model does is a dice roll.

Two consequences follow. First, "method-switching" is stochastic method *sampling*, confirmed by the fact that the data is held constant. A model that fits a GPD on one run and a kitchen sink of skew-normal, Weibull and KDE on the next is not responding to the sample; it is rolling dice over its own repertoire. Second, this is itself a model-risk finding worth more than any single score: for these agentic modelling tasks, **a deployed model would hand you a materially different analysis each time you ran it on the same data**, and only a repeated-run harness makes that visible. A mean-only or single-shot leaderboard would report one of those draws as *the* number and hide the fact that the next draw is 30× worse.

## Objective Scoring, No Judge

All scoring is objective and anchored to a known target: a Winkler interval score against a Monte-Carlo predictive distribution with known parameters for the generated tasks, and pinball regret against the population itself for the quantile task. There is no LLM judge and none of the judge-agreement or judge-circularity problems that dog rubric-based evals.

The deliberate cost is that only the numeric prediction is scored, not the reasoning behind it: a model that reaches a well-calibrated answer for the wrong reason is not penalized except insofar as the flaw surfaces out of sample. Rubric scoring of methodology (did it check signs, handle the outlier, justify the transform) would need a judge and is out of scope here by choice.

## A Model That Never Submits Cannot Be Measured

deepseek-v4.1-flash-1017 was piloted on three-body at three instances, seed 1, the same instances that set deepseek-v4-flash-0731's published 269, and it is **not in the table**. Two attempts spent 73.3M tokens and produced no scored sample.

The first attempt carried `--token-limit 2500000`, the figure the local protocol in [local-models.md](local-models.md#candidates-still-to-test) uses, and all three samples were stopped by it at 117, 104 and 124 messages against a message limit of 1200. Every score came back exactly equal to the degenerate penalty with `completion` 0.0.

**A token limit does not transfer between serving endpoints.** On instance-0 the per-call reported prompt stayed between 241 and 1,264 tokens across all 58 calls of the 0731 run on OpenRouter, summing to 158,492, against 931 rising monotonically to 115,152 on tokenrouter, summing to 2,491,391. `basic_agent` resends the whole history on every call, so a flat curve means that path reported only the new tokens per turn and netted out the cache reads. Same conversation shape, 15.7x apart in reported total. This is the same class of problem as Flint's, where the suite's token limit does not survive the move to a backend with no prefix cache, and it means a token cap is a property of the endpoint rather than of the task.

The second attempt dropped the token limit and kept everything else. All three samples died on `401 Unauthorized` after 1h32m and 65,640,471 tokens. That is a third free-tier failure signature beside the 403 `insufficient_user_quota` and 503 `provider_overloaded` recorded above, and unlike those it is transient: minutes later the free id answered a probe 200 while the paid id answered 403 at an account balance of $0.00. Pushing 65M tokens through a free endpoint in 92 minutes is the likely cause.

**Neither cap is the reason the row is absent.** In five of the six samples across both attempts the model never wrote `predictions.csv` at all, after 51 to 69 tool calls each, against a system prompt that tells it to produce a complete file early from a rough model and refine afterwards. 0731 produced one on all three instances. On the sixth sample it did finish the work, and then declared completion in prose instead of calling the submit tool: 354 consecutive assistant turns with no tool call, answering `basic_agent`'s continue message with "Complete.", "The task is complete." and "The work is complete; nothing further remains to be done." That stretch consumed 59.8M of the attempt's 65.6M input tokens. A model that will not call submit cannot be scored by this harness, and fixing that means changing the agent loop, which would change what every archived column means.

One measurement does survive the pilot. The release claims shorter outputs than its predecessor, and on matched instances it is the reverse: at an identical 58 tool calls on instance-0, output tokens were 94,895 against 0731's 46,990 and reasoning tokens 64,832 against 28,659, with instance-1 taking 51 tool calls against 36. Output accounting has no cache to net out, so that comparison does not suffer the defect the input comparison does.

**The suite now stops this shape rather than paying for it.** `pereval/_stall.py` registers an Inspect hook that raises a limit when 30 consecutive assistant turns carry no tool call and no more than 64 characters of content, before the next request is sent. Both thresholds are measured rather than chosen: a sliding window over all 359 archived logs, 1,076 samples and 251 stalls of four or more idle turns, 205 of which the model recovered from and went on to call a tool again. At 30 turns and 64 characters nothing that recovered is touched and three stalls fire, all three terminal. Shorter windows are not safe, because a stall is not the same thing as a failure: at 8 turns 12 of the recovered stalls would have been cut off, at 12 turns 6 of them, and at 20 turns one, a Qwen3.6-35B CECL sample that recovered after 23 idle turns and submitted normally. Two of the three that do fire set published cells, Flint's quantile seed 2 and a Flint two-body sample, and neither number changes, because an empty or one-line turn writes nothing to the sandbox: whatever the scorer read at the end was already there when the stall began. On the loop described above it fires at idle turn 75 of 354.

Two things it does not do. It does not catch the verbose stall: 0731's own 156-turn three-body loop ran at a median of 306 characters a turn, and catching that needs the threshold at 400, which fires on four stalls that recovered, including gpt-6-luna's quantile seed 0. On these two signals a model repeating itself at length is not separable from a model thinking. And it does not change scoring. A stalled sample is scored off the sandbox exactly as a message-limited or time-limited one already is, which is the behaviour recorded under [A Time-Limited Run Still Produces a Score](#a-time-limited-run-still-produces-a-score), so the same open question applies to it: the harness produces a number and the reporting policy, not the harness, decides whether that number is a cell.

Both logs are archived, with the three transcripts of the second attempt. The first attempt's transcripts were overwritten by the second under the convention in `scripts/save_transcript.py` and can be rebuilt from its log.

## Budget Confounds

A tight message or time limit silently truncates slow or verbose models and produces penalty-scored results that misrepresent capability rather than measuring it. This has bitten this project repeatedly:

- A CCAR row for deepseek-v4-flash-free read 0.084 at message limit 120 and 0.043 at limit 300, the same eight paired instances. The first number measured the budget, not the model.
- A three-body run scored as a failure until it was re-run without a 30-minute cap, at which point it reached the reference.
- In a sandbox-free quantile pilot, a frontier model spent 63,997 of 64,000 output tokens doing regression arithmetic longhand and emitted nothing.

Limits are therefore set generously by default, actual message counts are recorded, and any row near its cap is treated as unmeasured rather than as a score.

"Generously" was aspirational until it was measured. The original defaults (150 for ballistic, two-body, three-body and CCAR, 250 for flyby, 300 for quantile) bound on five separate occasions: deepseek on two-body, GLM-5.1 on three-body, deepseek on CCAR, and Kimi K3 on both flyby and quantile. Three of those wasted paid API credit on runs that were then discarded and had to be bought again.

The raised defaults then bound once more, which is the useful part of the story. deepseek-v4-flash-0731 hit the new 500-message three-body ceiling on one instance of three. Re-run at 1200 the same model on the same instance finished in **190 messages**, well under even the old 500, and scored 269 rather than the truncated 340. So the cap was not binding on the work the task requires; it was binding on one run that had gone into a loop, and the re-run did not go into it. That is the same pattern as Kimi K3's quantile seed, which finished in 39 messages under a raised ceiling after hitting 300 under the old one. The lesson is not that these tasks need ever larger budgets. It is that message count is dominated by which path a run happens to take, so a cap set near the typical run silently converts a bad draw into a bad score, and a cap set far above it costs nothing on the runs that never approach it.

The defaults are set from the observed distribution rather than guessed, at between three and nine times the p90. The table counts only **natural stopping points**: runs that ended on their own, excluding runs that hit a message or wall-clock limit, whose message count measures the limit rather than the work, and excluding upstream non-responses of two messages or fewer. The recipe is stated explicitly because an earlier version of this table could not be reproduced from the archive, and a figure nobody can recompute is not evidence.

| Task | runs | median | p90 | max | new default |
| --- | --- | --- | --- | --- | --- |
| ballistic | 66 | 31 | 54 | 114 | 500 |
| two-body | 59 | 32 | 56 | 76 | 500 |
| three-body | 34 | 72 | 130 | 190 | 500 |
| flyby | 13 | 64 | 171 | 194 | 600 |
| quantile | 10 | 42 | 110 | 250 | 800 |
| CCAR | 59 | 42 | 145 | 189 | 500 |

The excluded population is the more informative one. 23 of 57 three-body runs and 22 of 88 ballistic runs ended at a limit, most of them at the low experimental ceilings used early on, and a further 16 ballistic and 19 two-body samples were upstream non-responses that never produced a message count at all. The largest natural stopping point anywhere in the archive is the 190-message three-body run described above, which is why 500 is not a tight ceiling on any task.

The asymmetry is what makes this close to free. A ceiling costs nothing for a model that stops on its own, which is most of them: raising it does not make a 43-message ballistic run any longer. It only binds on the runs that would otherwise be truncated, and a truncated run costs nearly as much as a completed one while yielding nothing at all. Running long is a wall-clock problem; hitting a cap is a wasted measurement.

Two riders. The wall-clock limit has to move with the message limit or the failure simply relocates, which is exactly what happened when K3's flyby ceiling went to 400 without touching the clock and two of three runs were then discarded on time instead. And archived rows whose runs came close to their old caps, notably GLM-5.1's three-body at 140 of 150, may improve under the new ceiling for budget reasons rather than capability ones; message counts are recorded per run so that can be checked rather than assumed.

## Metric Choice Is Not Neutral

The quantile task makes this explicit: four defensible criteria (point accuracy, point centring, interval coverage, interval score) rank the same five reference estimators in incompatible orders. A single headline number always encodes a choice about what matters. Where that choice is contestable, the alternatives are reported alongside rather than buried.

## The Overall Rank Depends on the Task Mix

The README's mean-rank column is a Borda count over the suite's eight columns: four physics and mechanism columns (ballistic, two-body, three-body, flyby) and four statistical-modelling columns (CCAR, CECL, migration, quantile). With migration added the portfolio is balanced by column count for the first time, four against four, where it was four against two before CECL and four against three before migration. That removes the tilt this section was originally written to warn about: weighting the two axes equally is now arithmetically identical to weighting by column count, so the aggregate no longer favours physics-capable models by construction.

Balanced is not the same as independent. The eight columns are not eight axes: the Spearman rank-correlation matrix across them has a participation ratio of 2.96 effective dimensions over the nineteen ranked rows, lower than the 3.5 measured over six columns, so the columns added since have agreed with the existing ones more than they diversified them. That figure is a property of the cast as much as of the columns, and it moves whenever the cast does: 2.62 with sixteen rows, 2.96 when Muse-Glimmer-30B was added, 3.14 when SubQ Savant 1.4 was, and back to 2.96 now that Qwen3.8-27B is in. The first two rises came from rows that lead a column outright and sit near the foot of another; the fall came from the opposite kind of row, one whose column ranks run 2 to 7 with no extreme at either end, which is what a single dominant component looks like. Eight correlated votes over nineteen rows is a thin aggregate, and the fix for a weak aggregate is more tasks rather than more interpretation of this one.

**The mix no longer changes who leads.** Claude Opus 5.5 is first on the statistical axis and first on the physics axis, so its position does not depend on the weighting. It is not first on every individual column, placing second on ballistic, fourth on two-body and sixth on quantile, which is the distinction between leading an aggregate and leading a task. Its two-body placing moved from third to fourth when Qwen3.8-27B entered the column above it. It also places third on CCAR, behind SubQ Savant 1.4 on the same instance set and GLM-5.1 on a different one, so only the first of those two placements is measured. Below it the mix reorders the field substantially, and the per-axis split is the more informative reading:

- **nemotron-3-ultra is 8th of nineteen on the statistical axis and 17th on the physics axis**, a split of nine places and still the widest in the table. ling-3.0-flash shows the same shape less sharply, 9.5th against 15th; deepseek-v4-flash-0731 is milder still, 5.5th against 6th.
- **gpt-6-luna and mimo-v2.5 run the other way**, 5th on physics against 9.5th on statistical and 7.5th against 11th respectively. For gpt-6-luna this is almost entirely the flyby cell, where it places 2nd.
- **Only the top two are perfectly balanced**, Claude Opus 5.5 and minimax-m3.1-flash, each first and second on both axes. Four rows are half a place out: Qwen3.8-27B at 3rd on physics against 3.5th on statistical, Kimi K3 at 4th against 3.5th, deepseek-v4-flash-0731 at 6th against 5.5th and nemotron-3-super at 13th against 12.5th. Nemotron-3.5-Lightning is a place and a half out at 17th against 15.5th and Qwen3.6-35B-A3B three places at 14th against 17th. Being equally bad on both axes is what makes an aggregate position mean what the aggregate claims to mean, and it is uncommon: twelve of the nineteen rows move by two places or more between the axes.
- **Flint-39.8B-A2.5B runs the same way as nemotron-3-ultra and more sharply than any other local row**, 12.5th on statistical against 17th on physics. Three of its four mechanism cells are set by a sample covering under 11 percent of the truth, so the split is a calibration result rather than a modelling one ([detail](local-models.md#what-has-been-measured-so-far)).
- **Muse-Glimmer-30B splits the opposite way from every other local row**, 10th on physics against 14th on statistical, and with Qwen3.8-27B it is one of only two local rows whose physics placing is in the top half. The split is carried by two-body, where it now places second behind SubQ Savant 1.4, against a migration cell worse than the degenerate answer ([detail](local-models.md#the-row)).
- **SubQ Savant 1.4 is the counter-example to the whole section**, 7.5th on physics against 5.5th on statistical, a split of two places that hides the most extreme per-column spread in the table: first on CCAR and two-body, 18th on ballistic and 17th on quantile. A row can be balanced across the two axes and wildly unbalanced within each of them, which is a limit of a two-axis reading rather than a property of the model.
- **gemma-4-26B-A4B is the clearest case of the mix deciding a row's position**, 11.5th on physics against last on statistical, a split of seven and a half places. Replacing its mixed-decoder cells reversed the direction of that split: the row it replaced was last on physics and 11th on statistical.
- The *naive baseline* splits 10th on physics against 17th on statistical, which is a statement about the baseline rather than about the models: a harmonic or parabolic fit is a far better answer to a mechanism-reconstruction task than a historical-average rule is to a forecasting one.

So the overall rank is a property of the task portfolio, not of the models in isolation. It is meaningful only relative to the stated task set, and this suite makes no claim that its mix is canonical; it is simply the columns that exist so far. A different or larger mix would reorder the field, and the honest reading of the matrix remains the per-axis story rather than the single aggregate. The aggregate's own best demonstration of that is at the bottom, where it ranks four rows below the naive baseline: Qwen3.6-35B-A3B at 13.19, Nemotron-3.5-Lightning at 13.50, Claude Haiku 4.5 at 13.62 and gemma-4-26B-A4B at 14.00, against the baseline's 12.75. Qwen has crossed that line twice without ever being re-measured: below it at 10.44 against 10.38, above it at 10.81 against 10.88 once the local Nemotron row was added, and below it again at 11.06 against 10.75 once the gemma row was replaced. It is still below it, at 13.19 against 12.75, and every one of those six figures describes the same unchanged set of eight cells. A within-column Borda count moves every row whenever the field changes, which is the plainest available demonstration that this aggregate is a property of the portfolio and the cast rather than of any model in it.

