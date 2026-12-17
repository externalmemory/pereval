# Row Provenance

Everything about *how a row was measured* rather than *what a task asks*. The README's table carries the numbers; this file carries the conditions they were produced under, the places where one row's convention differs from another's, and the individual cells that need a caveat.

Task-level scoring definitions live with the tasks: [CECL](tasks/cecl.md), [migration](tasks/migration.md), [quantile](tasks/quantile.md), [orbital](tasks/orbital.md). The four local rows are in [local-models.md](local-models.md). Known defects and unresolved questions are in [limitations.md](limitations.md).

## Conventions That Apply To Every Row

Each cell is the **worst-case (maximum) regret** over at least three runs, CCAR over eight instances. Lower is better everywhere.

A cell is reported only if none of its runs failed for reasons outside the agent's control. One column of the gemma row is a recorded exception to that rule, documented in [local-models.md](local-models.md).

**Eighteen of the 112 model cells have no `.eval` log behind them.** `logs/` holds no successful log at all for these model and task pairs:

| Row | Cells with no log |
| --- | --- |
| Claude Haiku 4.5 | CCAR, ballistic, two-body, three-body, flyby, quantile |
| nemotron-3-super | CCAR, ballistic, two-body, flyby, quantile |
| nemotron-3-ultra | ballistic, flyby, quantile |
| GLM-5.1 | flyby, quantile |
| mimo-v2.5 | flyby, quantile |

For those cells the only evidence is the markdown transcript in `runs/`, which is a derived file. That is a lower bound two ways. It counts only pairs with no log whatsoever, so it misses cells whose log covers different instances than the published figure, which is how an independent review arrived at 22 rather than 18 by also counting CCAR for GLM-5.1, nemotron-3-ultra and Kimi K3. And the README describes `runs/` and `logs/` together as the archive "behind every published table", which for these cells only `runs/` is.

The rule in `scripts/save_transcript.py` made this worse than it needed to be. It overwrites the transcript of a cell that is re-run, on the argument that a transcript is derived and the log is the record, and that argument was applied unconditionally while being true only where the log exists. Since 2026-11-15 each transcript records the log it was rendered from and the script moves an existing transcript to `<stem>-superseded.md` rather than replacing it when that log is gone, so these cells can no longer lose their only record to a re-run. It does not reconstruct the eighteen missing logs, which are not recoverable.

The **mean rank** column is a Borda count within each column, computed from the cells by `scripts/render_scores.py`. It is the only aggregate, because the cells are not comparable across columns. It cannot be recomputed from the table's *displayed* figures, because the ballistic column rounds to two significant digits and three of its rows share a displayed 12, three more a displayed 14 and two a displayed 60; the generator stores and ranks the unrounded cells, and [limitations.md](limitations.md#mean-rank-is-computed-from-the-cells) gives them. Until 2026-11-15 the column was maintained by hand and six of the fourteen values disagreed with their own columns, by up to 0.13.

Row labels name the model, not the endpoint that served it. A `:free` variant is the same weights under a different serving tier, and where the two have been compared directly they agree: Kimi K3 scored 0.023 free against 0.024 paid on one matched instance. Most of the free endpoints these rows were originally measured on have since been retired, so a cell is reproducible on the paid path and not on the one that produced it ([detail](limitations.md#serving-provenance-is-not-controlled)).

### The Matched Convention

Two rows, minimax-m3.1-flash and Claude Opus 5.5, were measured with three draws per instance rather than one. A maximum over their raw samples would be taken over fifteen or twenty four draws rather than three, which is not the same statistic as the archived cells. Both are therefore reported as **the mean, over every way of drawing one sample per instance, of the maximum across the same instances the other rows use**: three for the orbital, ballistic and CECL columns, eight for CCAR, and for quantile three paired single-instance runs on the archived seeds. On CCAR "the same instances" means the same as the other rows measured on the current generator; six rows are on an earlier instance set and are not matched to these ([detail](limitations.md#the-ccar-column-holds-two-instance-sets)). Migration is three instances for Opus and outside the convention for minimax, noted below.

Spreads for these rows are reported as **median (worst)**, not as a mean with a band, for the reason given in [limitations.md](limitations.md#three-runs-cannot-support-a-two-sd-band). The median is the median of the same combination distribution the cell averages, so it does not depend on which draw is labelled which pass.

## Claude Opus 5.5

Three passes over the archived instances at `epochs=1` on the same seeds, 29 problems per pass and 87 samples in all, every sample completing and none hitting a limit, for $18.36. Reported on the matched convention above.

Spread across the three passes, as median (worst), in column order: CCAR 0.074 (0.095), CECL 1.91e-06 (4.47e-06), migration 0.075 (0.204), ballistic 4.81 (6.74), two-body 0.086 (0.089), three-body 0.0388 (0.0432), flyby 0.67 (70), quantile 0.079 (0.098). The three per-pass maxima behind them, in pass order, are CCAR 0.095 / 0.059 / 0.074, CECL 4.47e-06 / 1.91e-06 / 1.87e-06, migration 0.075 / 0.204 / 0.061, ballistic 4.81 / 6.74 / 3.28, two-body 0.089 / 0.086 / 0.013, three-body 0.0388 / 0.0432 / 0.0388, flyby 0.52 / 69.75 / 0.44, quantile 0.073 / 0.079 / 0.098.

**The variance across passes is the finding.** The row takes four of eight columns and the aggregate, loses ballistic narrowly and quantile outright, places second on two-body behind SubQ Savant 1.4, and places third on CCAR behind SubQ Savant 1.4 on the same instance set and GLM-5.1 on a different one, so only the first of those two is a comparison ([detail](limitations.md#the-ccar-column-holds-two-instance-sets)). Judged on its worst pass rather than its mean, which is the pessimistic reading this suite is built around, only three of those five leads survive: three-body at 0.0432 against 3.3, CECL at 4.47e-06 against 6.5e-06, and migration at 0.204 against 0.301, so a 76x margin and two of roughly 1.5x measured on three instances.

The columns are not one distribution. Three-body is the most stable cell the suite has measured, three pass maxima of 0.0388, 0.0432 and 0.0388. The flyby spans 434x on a single instance, 0.375 then 69.75 then 0.161, with no limit hit in any of the three. Averaging that into one cell is the table's convention and not a description of it: eight of the nine flyby draws land under 0.67 and the ninth is 69.75, which is a model that usually solves the task rather than one that solves it, and the failing draw spent 29 tool calls against the 13 and 10 of the other two.

**Two defects are reproducible rather than sampled.** Migration instance 2 fails `fail_pd_rises_as_rating_falls` in three draws of three, and those are the only three of the row's 144 migration checks to fail. Ballistic instance 0 under-covers in three of three, at 0.877, 0.849 and 0.875, and it is simultaneously that column's worst cell, widest interval and worst point error, so it is off-centre rather than narrow. Coverage is reported on 78 of the 87 samples, 66 of them at or above 0.931 against a nominal 0.95 and six below 0.90.

Two deviations from the archived convention were applied to every column: `--max-tokens 24000`, because thinking is always on and counts against that limit, and `--token-limit 5000000` as a cost guard rather than a context guard. This is the only row served by a first-party endpoint rather than an aggregator, so the serving caveat above does not apply to it, and that is not evidence the others are wrong.

## minimax-m3.1-flash

Three draws per instance, reported on the matched convention above. Its as-measured maxima over all draws are higher, and are CCAR 0.091, CECL 1.2e-05, ballistic 11, two-body 0.102, three-body 361, flyby 1891 and quantile 0.076. Those range over all five orbital instances, two of which are outside the convention.

On the archived instances alone the spread reads, as median (worst), CCAR 0.090 (0.091), CECL 4.33e-06 (1.16e-05), ballistic 4.49 (4.64), two-body 0.085 (0.102), three-body 108 (361), flyby 388 (648) and quantile 0.068 (0.076). Migration has one draw per instance and so has no spread to report. No sample errored in any column.

**Its quantile row is weaker evidence than the rest.** Seven of its nine samples hit the four-hour wall clock, including the one that sets the as-measured maximum, while no archived quantile run was clock-bound, so 0.070 is an upper bound on its regret rather than a measurement of it. Its flyby run time-capped three of fifteen samples, as archived flyby rows also did, and the sample that sets the as-measured 1891 ran to completion uncapped.

**Its migration cell is outside the matched convention**, because that run took one draw per instance like every other row: it is a plain maximum over the same three instances. 0.629 is weaker evidence for a different reason. Two of its three instances were cut off by the six-hour wall clock before submitting, instance 0 at 470 messages and instance 1 at 479, and the cell is set by instance 0. Truncation can only have denied a lower-is-better regret more time to improve, so 0.629 bounds its regret from above. Nothing the scorer reports distinguishes a truncated run from a finished one here, since `completion`, `matrix_quarters` and `fit_years` all read as complete on all three; only `sample.limit` on the eval log shows it ([detail](limitations.md#a-time-limited-run-still-produces-a-score)).

**This row is two serving paths and the split was not recorded before.** Its migration cell comes from the paid `minimax/minimax-m3.1-flash` endpoint on 2026-10-22, the day `:free` was retired, while its seven other cells come from `:free`. Two further migration runs exist on the free path, and neither is a substitute for the published cell, because both predate the task revision the whole column was measured under. A three-draw run on 2026-10-21 has a matched-convention cell of 0.456 and a spread of 0.487 (0.634), but its system prompt is 739 characters shorter than the one every published cell was measured under: it asks for the 189 rows of `matrices.csv` covering the three scenarios and not the 329 that also carry twenty fitted historical years, and it does not state the quarter numbering, because the macro files it served still ran 1 to 80 and 81 to 89 rather than relative to the projection. It also ran under a four-hour limit rather than six. A single-draw run on 2026-10-19 scoring 0.558 is three task revisions further back again and on differently named instances. The two scorer commits in between left the headline `score` untouched, so neither figure is wrong; neither is a cell in this column ([detail](limitations.md#a-time-limited-run-still-produces-a-score)).

## gpt-6-luna

Measured on the archived convention, one draw per instance over the same instances every other row uses, so its cells are plain maxima and need no matched-convention adjustment. One pass, eight columns, 29 samples, every sample completing at `status=success` and none errored, 3h31m of wall clock for 38.4M tokens. Four samples hit the task message limit of 500 (CECL instances 0 and 2, CCAR instance 1, migration instance 1) and **none of them sets its column's cell**, so no number in this row rests on a truncated run.

**The flyby cell is the row's only genuinely good result, and it is good in a different way from Opus.** 45 against Opus's 24 makes it one of three rows inside the degenerate answer's 138 in the column where fifteen of eighteen are worse than a constant, and its three instances read 30.4, 15.7 and 44.8 where Opus's three draws of one instance read 0.52, 70 and 0.44. Opus usually solves the flyby and occasionally fails it outright; this row never does either. The mechanism is visible in the diagnostics: coverage 1.0, 0.9996 and 1.0 against mean widths of 32, 20 and 49 and point errors of 6.8, 4.7 and 4.7, so it buys coverage with width rather than accuracy, which is what keeps it mid-column rather than near the oracle's 0.31.

**Its migration cell is worse than the degenerate answer, and not because it ran out of room.** 1.094 is set by instance 0, which submitted after 23 messages with no limit hit, while instance 1 ran into the 500-message limit and scored 0.309 and instance 2 scored 0.202 in 56 messages. The worst cell in the column's weakest group is the instance the agent tried least on, which is a different failure from the truncation that bounds minimax's 0.629 from above.

**Its three-body cell is worse than the naive harmonic fit**, 408 against 332, driven by instance 2 narrowing to a width of 31.6 at coverage 0.656.

**Its CECL cell is one instance of three, not a weak column.** 0.00057 comes entirely from instance 1, the adverse pool, at coverage 0.686; instances 0 and 2 scored 1.6e-05 and 2.7e-07, the latter the lowest single-instance CECL figure measured anywhere in this suite. A maximum convention is the right way to report that and a poor way to describe it.

**Its ballistic instance 0 is a reproducible defect rather than a sampled one.** Two independent runs ninety minutes apart returned `winkler_regret` 12.365336039551813 and 12.365336039551858 with identical coverage of 0.285 in 20 messages each, differing only in the last bits of floating-point accumulation, which is the same shape as the Opus row's under-coverage on that instance in three of three.

**One rank in this row rests on three decimals.** Its ballistic cell is 12.365336, which shares a displayed 12 with GLM-5.1 and mimo-v2.5. GLM's 12.166 genuinely beats it, so rank 3 was never available; mimo's cell survives only as 12.365 in a `runs/` transcript, which is below the precision that separates the two ([detail](limitations.md#mean-rank-is-computed-from-the-cells)). Ranking the figures as recorded puts this row fifth and mimo fourth; treating the pair as tied would read 6.31 here and 7.44 there rather than 6.38 and 7.38.

Served by the OpenCode Go subscription at provider default sampling, with a custom `user-agent` and a per-conversation `x-opencode-session` header, which that endpoint requires of direct callers. Cost is metered rather than estimated, from the provider's own `/inference/go/v1/usage` endpoint: the pass moved the rolling five-hour window from 0 to 25 percent, the weekly from 15 to 25 and the monthly from 57 to 62, so a full eight-column row is about five points of a monthly allowance.

## Kimi K3

Paid, and not the only paid row: Claude Opus 5.5, Claude Haiku 4.5 and gpt-6-luna are too, and the first of those is frontier-class, which this line predates. Its cells come from two serving endpoints, compared on one matched instance ([detail](limitations.md#serving-provenance-is-not-controlled)).

## deepseek-v4-flash-0731

Replaces deepseek-v4-flash-free, a different and now-superseded model version whose row had three unmeasured cells. It beats the degenerate constant on every run of every task except two of three on the flyby ([detail](limitations.md#budget-confounds)).

## SubQ Savant 1.4

`subq-savant-1.4-free` on the OpenCode Go gateway, resolving to `canonical_id` `subquadratic/subq-savant-1.4`, released 2026-12-06 and carrying a catalogue `status` of **beta**. Every run in this row was metered at zero, so the row cost nothing and bought no leverage over the provider's stability. The `canonical_id` was re-read and asserted before every task in the row, because a `-free` pointer on this gateway has moved mid-row before ([detail](limitations.md#serving-provenance-is-not-controlled)).

**This row is the only one measured over a different transport.** The gateway advertises chat completions and rejects any request whose history contains an assistant `tool_call`, with `[validation_error] input/2/output: must be string; must be array; must match a schema in anyOf`. Five message shapes were tried and all five failed, so the row was measured through the Responses API instead, with `-M responses_api=true` recorded in each log's `model_args`. The agent loop is otherwise identical to every other row's. Encrypted reasoning replayed across 73 turns on the quantile run without a single rejection, so the transport works; it is nonetheless a difference from the other seventeen rows and it is a confound, not a footnote. The catalogue also reports `temperature: false`, and the server accepts a `temperature` field and ignores it, which is the worse of the two failure modes.

**The ballistic cell is a sign error, not a modelling failure.** 251.7 is set by instance 1, which submitted the absolute value of a quantity the task defines as negative: the generator's docstring reads "the **vertical impact coordinate in meters** of a projectile", which is bullet drop. Three diagnostics agree. Coverage is exactly 0.0000, `mae` is 8.146 against 0.355 and 0.558 on the sibling instances, almost exactly twice the typical magnitude and the signature of a reflection, and `mean_width` is 5.62, in line with the siblings, so the intervals are the right size on the wrong side of zero. The submission text records that the model fitted `log(-y)` and reports a 98.1% hold-out coverage, which it computed in `log(-y)` space and never mapped back. Without the blunder the column's cell would be instance 2's 3.406, which would place second. The cell is published as measured.

**The quantile cell rests on the column's three-draw convention and is set by the worst draw.** Seeds 1, 2 and 3 scored 0.3168, 0.0551 and 0.0653, a spread of 5.7x, so 0.3168 describes one draw of three rather than the row's typical behaviour on that column. Seed 1 bought coverage 0.970 with a `spread_ratio` of 69.48, which is the degenerate width strategy that pinball loss exists to punish. Seed 2 hit the task's 800-message limit at 399 model calls and still produced the best of the three.

**One instance of migration and one of two-body also hit their message caps**, at 500 each, and both completed. The caps were left at each task's published default rather than raised, so the row stays comparable with the seventeen beside it ([detail](limitations.md#a-time-limited-run-still-produces-a-score)).

## Qwen3.6-35B-A3B, gemma-4-26B-A4B, Nemotron-3.5-Lightning and Flint

The four local rows, served from one 48 GB Mac Mini rather than a hosted provider. Their weights, serving configuration, decoder settings and per-cell caveats are in [local-models.md](local-models.md).

Nemotron-3.5-Lightning is `mlx-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-4bit`, 30B total and 3B active, pinned at revision `55ac8c89`. It is the only row in the table measured at its own `generation_config.json` and nothing else, temperature 1.0 and top_p 0.95 with no `top_k`, `min_p` or presence penalty, which is the local equivalent of running a hosted row at its provider's default. All eight of its columns come from logs with no sample error, which is not true of any other local row.

Flint is `recursivesi/flint` as GGUF `Q4_K_M`, 39.8B total and about 2.5B active, Apache 2.0. It is the only row in the table not served by `mlx_lm.server`: Flint ships as GGUF rather than MLX, so it runs under LM Studio, which is llama.cpp underneath, at a configured context of 262,144. None of its runs set a token limit or a `max_tokens`, because the suite's `--token-limit 2500000` does not transfer to a backend with no prefix cache ([detail](local-models.md#a-second-serving-stack-lm-studio-instead-of-mlx)).

**Three of its twenty-six samples needed a second draw, and all three were tail draws rather than behaviour.** Ballistic instance-2 hit the 500-message cap at 248 model calls, two-body instance-1 hit a wall-clock cap at 106, and migration instance-1 died on a 262,144-token context overflow that ended the task. The next draw of each finished at 23, 35 and 84 calls, a tenth to a third of the first attempt, so every cell in the row is a first clean draw of a backend whose call counts move by an order of magnitude between runs of the same instance. The clean ballistic draw scores worse than the truncated one, 59.610 against 44.675, so the message cap had been hiding a worse number rather than costing a measurable one.

Its migration column takes instance-0 from the run that errored on instance-1. That sample completed and scored, the cell is set by a different instance, and ten earlier logs already back published cells the same way.

**Its quantile 0.115 records `np.percentile` rather than a tail estimate.** Seven of its eleven recorded draws are numerically identical to the Hyndman and Fan type 7 reference the scorer computes from ground truth, on six distinct datasets ([detail](local-models.md#what-has-been-measured-so-far)).
