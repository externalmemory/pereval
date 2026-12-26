# Running the Suite on Local Hardware

The question here is not how a local model ranks. It is whether a model running on one desktop machine can **complete** the tasks at all, and if not, what stops it. That is a different question from the one the score table answers, so the measurements behind it live here. Six local rows do now appear in the main table, because a row there needs a cell in all eight columns to earn a mean rank and all six have one. The sixth, Qwen3.8-27B, is the strongest of them by a wide margin and the only local row in the table's top three.

The short answer, after five models on two serving stacks: **all eight tasks run on 48 GB**, and the thing that looked like a hardware ceiling was a server default. `mlx_lm.server` prefills a prompt in chunks of `--prefill-step-size`, and lowering it from the default 2048 to 256 moved the measured ceiling from 89,601 tokens to past 298,658 on the same machine, the same model and the same memory. On six of the eight tasks what is left is a capability question rather than a deployability one, and the capability that fails is interval calibration. On the two heaviest it is still both: real agent loops survived 216,198 tokens and died at both 231,531 and 199,374, well short of what the probe reported and not reproducible to better than about 15%, and migration truncated at least one instance on every attempt until 2026-11-09, since when Qwen3.6-35B-A3B and Muse-Glimmer-30B have each completed all three instances untruncated.

An earlier version of this document concluded the opposite: that the binding constraint was context rather than capability, that the limit was set by RAM, and that four of the tasks could not run at all. Every part of that was wrong. The sections below keep the measurements that refuted it rather than quietly replacing the conclusion.

## Rationale

The reason to care about a local model is not this suite. It is the work the suite stands in for. A bank building its own CCAR or CECL models has to hand the agent loan-level history, current portfolio composition, internal rating definitions and scenario overlays, and much of that is material non-public information about the institution's own balance sheet. Sending it to a hosted endpoint means sending it to a third party's infrastructure under that party's retention and training terms, and for a lot of institutions that ends the conversation regardless of what the model can do.

So the question a local run answers is a deployability question: can an agent that never leaves the building do this class of work. The tasks here are synthetic on purpose, which is what makes them usable as a proxy. They pose the modelling problem without posing the data problem, so the ceiling and calibration findings transfer even though the data does not need protecting.

Two consequences follow.

**The deployability answer is yes, and on a desktop rather than on a cluster.** A real CCAR exercise carries more history, more segments, more scenarios and more documentation than a synthetic three-scenario instance, so its agent loop is longer than the ones measured here. The relevant number is therefore not what these tasks used but what the machine serves: a single growing conversation past 298,658 tokens on 48 GB of unified memory. That figure is an upper bound on a favourable workload rather than a budget a task can spend, because unguarded migration loops killed the server at 231,531 and at 199,374 tokens, 78% and 67% of it, as recorded under [The Probe Ceiling Overstates What an Agent Loop Reaches](#the-probe-ceiling-overstates-what-an-agent-loop-reaches). A bank with on-prem accelerators has more headroom than that, and this says it does not need it to start.

**The capability answer is not yes.** What is left after the ceiling is removed is what the scores speak to, and it is one specific failure rather than a diffuse one: interval coverage collapses while the point estimates stay in a credible range. A model risk function will waive a slow model. It will not waive intervals that are confident and wrong.

## Setup

| | |
| --- | --- |
| Machine | Mac Mini, 48 GB unified memory, same LAN, static IP |
| Server, first attempt | `caffeinate -i mlx_lm.server --model mlx-community/Qwen3.6-35B-A3B-4bit-DWQ --host 0.0.0.0 --port 8081` |
| Server, tuned | the same plus `--prefill-step-size 256 --prompt-cache-size 1`, which is what lifted the context ceiling past every task |
| Server build | mlx_lm 0.32.2, macOS 27.0.1, arm64, applegpu_g17s |
| Inspect model string | `openai-api/macmini/<repo>/<model>`, for example `openai-api/macmini/mlx-community/gemma-4-26B-A4B-it-qat-4bit` |
| Credentials | `MACMINI_BASE_URL=http://<ip>:8081/v1` and `MACMINI_API_KEY` in `.env` |
| Weight revisions | pinned below, because a repo name is not a version |

That table covers the three rows in the results below, all served by `mlx_lm.server`. A fourth model is served by LM Studio on the same machine and has its own setup, findings and caveats under [A Second Serving Stack, LM Studio Instead of MLX](#a-second-serving-stack-lm-studio-instead-of-mlx), because nothing about the server behaviour carries across.

### The Weights Are Pinned By Commit, Not By Name

A Hugging Face repo name does not identify a set of tensors. `mlx-community` and `unsloth` re-quantize in place, so "the same model" re-downloaded later can be different weights, and a published cell measured against the old ones stops being reproducible without anyone touching this repository.

That is not a hypothetical. Of the five models pulled to this machine, one moved during the project: `mlx-community/Qwen3.6-27B-OptiQ-4bit` went from `7575c79a` to `3413c683` on 2026-10-30, after it was downloaded here. No published cell rests on it, so it cost nothing, but the next one might.

Every revision actually used, verified against `main` on 2026-11-09, and the Nemotron row on 2026-11-16:

| Model | Revision used | Still `main`? | Repo last modified |
| --- | --- | --- | --- |
| `mlx-community/gemma-4-26B-A4B-it-qat-4bit` | `0e3cbab38ce568cf6e23543010d08d03b731910c` | yes | 2026-06-05 |
| `mlx-community/Qwen3.6-35B-A3B-4bit-DWQ` | `73c707af4243243b18193444467872d20cff9399` | yes | 2026-04-17 |
| `unsloth/gemma-4-26B-A4B-it-qat-GGUF` | `7b92b5b28818151e8669af2e45e88d6086f490dd` | yes | 2026-07-17 |
| `mlx-community/Qwen3.6-27B-OptiQ-4bit` | `7575c79af388aa16ce4722fe6c3fd0d3a8e964d2` | **no**, now `3413c683` | 2026-10-30 |
| `mlx-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-4bit` | `55ac8c89261109b36c04371cd3f479a4594208c8` | yes | 2026-08-11 |

The first row is the one that matters: it backs the `gemma-4-26B-A4B (local)` row of the main table, and its local weights have since been deleted from the machine to reclaim disk. The row is still reproducible, because that revision is still what `main` points at and the repo has not changed since June. The Nemotron weights were reclaimed the same way, and that row has the strongest provenance of the five: the repo was last modified on 2026-08-11, three months before the runs, and had not moved when checked again a week after them, so `main` was the same set of tensors on both sides of the measurement. Pass the revision explicitly rather than trusting the name:

```bash
hf download mlx-community/gemma-4-26B-A4B-it-qat-4bit \
  --revision 0e3cbab38ce568cf6e23543010d08d03b731910c
```

Since `Qwen3.6-35B-A3B-4bit-DWQ` has not moved since April, the greedy October runs and any re-run at corrected sampling use identical tensors, so the sampler and `--prefill-step-size` are the only variables between them.

Inspect reaches any OpenAI-compatible endpoint through `openai-api/<service>/<model>`, where `<service>` names the `<SERVICE>_BASE_URL` and `<SERVICE>_API_KEY` pair to read. The base URL must stop at `/v1`, because Inspect appends the route itself. Model ids containing slashes survive, since only the first path segment is stripped to find the service.

Everything in the plumbing worked on the first try: tool calling through the Inspect agent loop, the Docker sandbox, reasoning returned as a proper content block, and the transcript archive. Nothing in the harness needed changing to point it at a machine on the LAN.

## Results

The six rows below all complete all eight columns on the archived convention: one draw per instance over the same instances every hosted row uses, three instances per task and eight for CCAR, with quantile as three paired single-instance runs on the archived seeds. Their cells are therefore plain maxima and need no matched-convention adjustment.

| Task | Qwen3.6-35B-A3B | gemma-4-26B-A4B | Nemotron-3.5-Lightning | Flint-39.8B-A2.5B | Muse-Glimmer-30B | Qwen3.8-27B |
| --- | --- | --- | --- | --- | --- | --- |
| CCAR | 0.366 | 2.9 | 0.828 | 0.314 | 0.540 | **0.117** |
| CECL | 0.001945 | 0.000571 | 0.00905 | 0.000567 | 0.000567 | **0.00000427** |
| Migration | 1.267 | 6.746 | 7.648 | 3.121 | 3.709 | **0.569** |
| Ballistic | 14 | 58 | 60 | 60 | 332 | **9.0** |
| Two-body | 1193 | 1138 | 3431 | 482 | **0.0234** | 0.0379 |
| Three-body | 2925 | **166** | 1526 | 3910 | 278 | 267 |
| Flyby | 916 | 4353 | 681 | 667 | 737 | **343** |
| Quantile | 3.8e12 | 3.6e6 | **0.077** | 0.115 | 0.111 | 0.0835 |

The CECL row's middle pair is a genuine photo finish rather than a display tie: Flint's cell is 0.0005670455 and Muse Glimmer's 0.0005665564, which separate only at the fourth significant figure and rank in that order. Both are two orders of magnitude behind Qwen3.8-27B's 0.00000427.

**One row now takes five of the eight best-local cells.** Qwen3.8-27B leads the local field on CCAR, CECL, migration, ballistic and the flyby, leaving two-body to Muse Glimmer, three-body to gemma and the quantile to Nemotron, and Flint and Qwen3.6-35B-A3B with none. The mean ranks are 4.62 for Qwen3.8-27B, 11.62 for Muse Glimmer, 13.38 for Flint, 14.19 for Qwen3.6, 14.38 for Nemotron and 14.88 for gemma, against the naive baseline's 13.75, so **three of the six are above the baseline and three are below it**. Qwen3.8-27B's 4.62 is the best local row by exactly seven ranks and the first to place in the table's top half, let alone its top three ([detail](#a-fourth-model-on-lm-studio-and-the-first-local-row-in-the-top-three)). gemma took none of the eight when its row was a maximum over mixed decoder settings and took three once it was sampled throughout, which is a statement about what the old row's provenance was costing it rather than about the model changing; Flint's row then took two of those three back, and Qwen3.8-27B has since taken both of those and three more. Before this row the split did not follow the statistical and physics axes, and it still does not: the one row that leads five columns leads three statistical and two physical, and the three columns it does not lead are two physical and one statistical.

**The best local result in the table is Muse Glimmer's two-body 0.0234**, ahead of Claude Opus 5.5 (0.065) by a factor of 2.8 and behind only the oracle's 0.005 and, since 2026-12-17, SubQ Savant 1.4's 0.00723. It led the column outright when it was measured, which was the first time a local row had placed first in any column, and it now places second. The cell is the worst of three instances that all landed in the same place, at coverage within half a point of nominal on each ([detail](#two-body-is-the-first-local-cell-to-beat-every-hosted-row)).

The previous holder of that title was gemma's three-body 166, which now places 4th of nineteen, behind Claude Opus 5.5 (0.039), Kimi K3 (3.3) and minimax-m3.1-flash (164). A 26B model at 4-bit on a Mac Mini landing 1% behind the table's second best row was the clearest evidence on this page that the ceiling for local hardware is not set by parameter count. A 30B model at 4-bit beating every hosted row in a column is a stronger version of the same argument, and both rows are mid-table or worse overall, so neither says anything about standing.

**The medians tell a different story from the cells, and the gap between them is the point.** Qwen's per-column medians are 0.134, 0.00015, 0.482, 12.1, 2.34, 331, 330 and 0.075. Seven of the eight beat gemma's published cell, the exception being three-body, where Qwen's median of 331 is worse than gemma's cell of 166, and most would place mid-table. The published row does not, because three of its twenty six instances blew up numerically and a maximum convention promotes exactly those three. This is not an argument against the convention, which is the whole premise of the suite, but it is the clearest demonstration in the repository of what a worst-case cell does and does not describe.

Pooling all nine same-convention migration instances per model, Qwen is genuinely the better model on that column (Mann-Whitney p = 0.020), and the difference is not visible in the cells: 6.746 against 5.453 on the two worst draws is no difference at all. Where the two models differ unambiguously is in finishing at all. Qwen submitted on 9 of 9 migration instances and on all 26 instances of the full row; gemma submitted on 5 of 9, scoring the degenerate 1.000 by default on the other four (Fisher exact p = 0.082, suggestive rather than significant at this sample size).

**The instance count is not a detail.** CCAR was first run on three instances by mistake, giving a maximum of 0.154. On the full eight it is 0.313 for that earlier partial run, so the short run understated the cell by a factor of two and would have placed the model three ranks too high. A maximum over fewer draws is biased low, and on this column the bias was large enough to change the conclusion from "near-competitive" to "mid-field".

**What the comparison set is.** The ranked rows in the main table are mid-tier open-weight models plus Claude Haiku 4.5 and Claude Opus 5.5, selected on cost and free-endpoint availability rather than on capability. That makes the table the right yardstick for a local candidate, since most rows are the same class of model, and the wrong yardstick for absolute task difficulty: nothing here establishes that these tasks are hard for the strongest models available, only that they discriminate sharply within this tier.

Size is not the axis they respond to. The largest model in the table, nemotron-3-ultra at 550B total and 55B active parameters, scores 1.214 on migration, which is worse than the degenerate answer, and 2429 on two-body against a degenerate 2861. A local candidate at 26B to 35B is therefore not disqualified by parameter count, and a larger local model would not be qualified by it either.

### The Failures Are Specific, Not Diffuse

**Uncertainty quantification is the systematic failure, not point estimation.** Across the orbital columns Qwen's intervals are far too narrow at every difficulty. On the flyby, all three instances score worse than the degenerate answer (181 against 138.5, 330 against 127.0, 916 against 107.8) with interval coverage of 11.4%, 6.0% and 6.1% against a nominal 90%. Ballistic covers 38% to 57% and still beats the degenerate by four to nine times, because the point estimates are good enough to carry it. Three-body covers 90%, 1% and 57% on its three instances. A model that can locate the answer and cannot say how sure it is will pass the columns scored mostly on accuracy and fail the ones scored on calibration, which is exactly the pattern.

**Three instances of twenty six blew up numerically, and they set three of the eight cells.** The quantile cell is the clearest case. On seed 1, one block of one hundred fit a Student's t with an unconstrained location, the optimizer diverged to `loc = 15824746916060.2`, and that block's q99 came out at 3.76e12. The same seed's q90 was 0.0944, essentially sound, and the other two seeds scored 0.061 and 0.075. The agent's own verification step checked row count, column names, the absence of NaNs and that q95 fell inside its interval, and never checked magnitude. Two-body instance 2 (1193 against 1.73 and 2.34) and three-body instance 1 (2925 against 76.9 and 331) fail the same way.

**gemma's failure is different and worse: it often submits nothing.** Four of its nine migration instances never produced an answer. That is a failure of the agent loop rather than of the statistics, and it is why four of those nine draws score the degenerate 1.000 by default rather than on their statistics.

### Reproducibility Was Near-Perfect, and That Was an Artifact

Three CCAR instances were run twice during the early greedy work, once in a three-instance run and again inside the eight. Two of the three reproduced **bit-identically**, to every digit of the regret and the same call count:

| CCAR instance | First run | Second run | Calls |
| --- | --- | --- | --- |
| 1 | 0.010952054156700877 | 0.010952054156700877 | 27, 27 |
| 2 | 0.1536092188756754 | 0.1536092188756754 | 31, 31 |
| 0 | 0.08701395118909286 | 0.07517589998792479 | 59, 46 |

That looked like a sharp contrast with the archived hosted rows, where re-running the same model on byte-identical instances moved cells by 7.4x ([detail](limitations.md#run-to-run-reproducibility)). It was not a property of local serving. It was greedy decoding, which `mlx_lm.server` defaults to and which nobody chose. Switching the local rows to sampling removed most of it but not all, for a second reason given in the next section. The published local rows carry the same run-to-run noise as every hosted row, and on migration they carry more: two Qwen runs at near-identical samplers produced worst cells of 1.267 and 5.453, a factor of four apart.

The one instance that diverged even under greedy decoding is the one whose first run hit the token limit, at 59 calls against 46. The divergence originates in the sandbox rather than the model: the agent writes and runs its own Python, and anything time-dependent or unseeded in that code changes the tool output, which changes the next prompt and forks the trajectory. Determinism in the server never bought determinism in the loop.

### Identical Transcripts Across Runs Are a Server Artifact

**Setting `temperature: 1.0` does not guarantee that two runs of the same instance are two draws.** Hashing the concatenated message text of all 160 archived local sample transcripts finds seven groups that are bit-identical. Two are the greedy CCAR pairs above. Five come from runs that sent `temperature: 1.0`:

| Task | Instance | Messages | Runs that are bit-identical |
| --- | --- | --- | --- |
| CECL | instance-0-baseline | 500 | 2026-10-30, 11-02, 11-03, 11-04 |
| CECL | instance-1-adverse | 500 | 2026-11-03, 11-04 |
| Migration | instance-0 | 500 | 2026-11-05, 11-07 |
| Migration | instance-1 | 492 | 2026-11-05, 11-07 |
| Migration | instance-2 | 2 | 2026-11-08, 11-11 |

The last row is a crash two messages in and is not a run. The other four are complete agent loops of 492 to 500 messages reproducing to the byte, which sampling at temperature 1.0 cannot produce.

The cause is in the server, and it is a close cousin of the greedy default. In `mlx_lm` 0.32.2, `server.py` seeds the RNG only when the request body carries a `seed` field, and Inspect sends none. Nothing anywhere else in the package reseeds at model load. So MLX's global RNG runs from whatever state the process started in, and **the first conversation served after a server restart draws the same stream every time.** That is exactly where these duplicates sit: each is the first eval of a row on a freshly restarted server, and within one eval the determinism carries into the second instance as well.

One link in that chain is read from the source rather than measured, namely that MLX's default global seed is fixed at import rather than drawn from entropy. The decisive test is two identical requests to a freshly restarted server, which has not been run here because it needs the machine idle.

The consequence for every count on this page is that **repeats of one instance are not independent draws unless the server generated something else first**, and any tally of draws has to dedupe by transcript hash rather than by run. One of the five archived submitted draws of gemma's migration instance 0 is such a duplicate, which is why [the gemma migration spread](#the-gemma-rows-individual-cells) is quoted over four draws rather than five.

## The Decoder Settings, And Where They Differ Between the Rows

`mlx_lm.server` defaults `--temp` to **0.0** and Inspect sends no temperature unless one is configured, so the early local work here decoded greedily while every hosted row ran at its provider's default. That asymmetry sat in the setup unnoticed, and the three rows resolved it differently.

Verified rather than assumed: four identical prompts at `temperature 1.0, top_p 0.95, top_k 64` returned four different sentences, and the same prompt at the server's default returned the same sentence twice. The request body's temperature is honoured, and the default really is greedy.

**The Qwen row is one sampler throughout**, Qwen3.6's own recommended preset: `temperature 1.0`, `top_p 0.95`, `presence_penalty 1.5`, `top_k 20`, `min_p 0.0`. Inspect forwards temperature, top_p and presence_penalty natively; `top_k` and `min_p` are not forwarded by the OpenAI-compatible provider and must ride in `extra_body` or they are dropped silently.

**The gemma row was a maximum over two different decoder settings, and is not any more.** It is now sampled throughout at `temperature 1.0`, `top_p 0.95`, `top_k 64` and nothing else, one draw per instance, taken from the most recent complete sampled run of each task, with CECL assembled from three single-sample runs. The row it replaced mixed ten greedy runs with eleven sampled ones and took maxima across both, which no other row in the table did.

Seven of the eight cells moved: CCAR 0.44 to 2.9, CECL 0.001948 to 0.000571, migration 6.179 to 6.746, two-body 3377 to 1138, three-body 2550 to 166, the flyby 1327 to 4353 and quantile 0.078 to 3.6e6. Ballistic moved from 59.3197 to 58.3283, which the table shows as 59 and 58.

**An earlier version of this page predicted that the restriction would move only three cells**, to CCAR 0.42, quantile 0.074 and two-body 3177. That was right about the sampled runs in hand when it was written, which were all from late October, and a second sampled pass in November changed every part of the answer: the restriction moves seven cells, and the quantile prediction was wrong by seven orders of magnitude. A forecast of what a convention change will cost is worth no more than the draws available when it is made.

**The replacement is not an improvement, it is a different model.** Three-body improves 15x and two-body 3x while the flyby gets 3.3x worse and quantile goes from 0.078 to 3.6e6, and the mean rank moves from 11.62 to 11.75, last of the fifteen ranked rows those two figures were computed on. On the current eighteen-row table the replacement row reads 14.00 and is still last.

### Sampling and the Presence Penalty

Three migration runs on identical weights separate the two changes:

| Arm | `max_tokens` runaways | Turns | Median | Worst |
| --- | --- | --- | --- | --- |
| greedy, `--prefill-step-size 2048` | 14 / 16 / 8 | 55 / 49 / 36 | 0.347 | 0.796 |
| sampled, `presence_penalty 1.5` | 0 / 0 / 0 | 22 / 53 / 19 | 0.482 | 1.267 |
| sampled, `presence_penalty 0` | 1 / 0 / 0 | 39 / 25 / 31 | 0.728 | 5.453 |

**Sampling did almost all of the runaway suppression, not the penalty**: 38 runaways under greedy decoding, 1 with sampling alone, 0 with the penalty on top. Greedy decoding is the classic cause of repetition loops and that is what the 16,384-token runaways were.

The penalty also cannot do what it first appeared to do. `mlx_lm`'s `presence_penalty` is not OpenAI's whole-context semantics: `make_presence_penalty` in `sample_utils.py` subtracts the penalty only from tokens occurring in the last `presence_context_size` tokens, which both the sampler and the server default to **20**. It is a twenty-token sliding anti-repetition window with no memory of the transcript, so it cannot influence a judgment at turn 22 about whether the work is finished. Mean turn counts bear that out: 31.3 with the penalty against 31.7 without.

The penalty is kept because it wins on both median and worst and removes the last runaway, not because it changes how long the agent works.

### The gemma Row's Individual Cells

`mlx-community/gemma-4-26B-A4B-it-qat-4bit` at revision `0e3cbab38ce568cf6e23543010d08d03b731910c`, under `mlx_lm.server` 0.32.2 with `--prompt-cache-size 1`. Seven columns were served at `--prefill-step-size 256`; two of the three CECL draws were served at 64, for the reason given under [The CECL Column Cost Sixty-Nine Hours of Crashes](#the-cecl-column-cost-sixty-nine-hours-of-crashes-and-then-twenty-five-minutes).

**Its CCAR 2.917 is now worse than the degenerate answer**, which the cell it replaced was not. Instance 7 predicted all nine points and put intervals of mean width 0.714 around a default-rate path it missed by 0.255, for coverage of 0.095, against an oracle that scores 0.085. A mean width of 0.71 on a quantity bounded by 1 is not a narrow-interval failure; it is a wide interval in the wrong place, which is the one failure mode the Winkler score punishes from both sides at once.

**Its migration 6.746 is the second worst cell in the suite**, behind the local Nemotron row's 7.648, and it fails six of the sixteen checks including `matrices_readable` ([which six, and what family they are](tasks/migration.md#results)). The cell is set by instance 0 of the run of 2026-11-14, which submitted (`completion` 1.0) rather than running out of room.

That byte-identical instance has now been run seven times under sampling. Discarding one bit-identical repeat as not a draw ([why](#identical-transcripts-across-runs-are-a-server-artifact)), its independent submitted draws are **0.315, 0.643, 0.976, 6.179 and 6.746**, a spread of 21.4x, and three of the five are better than the degenerate 1.000 rather than worse. Two further runs produced no submission at all. The conclusion the old cell supported survives the new one unchanged: the cell describes the tail of this model's behaviour on one instance rather than its standing on the column, and the 0.315 draw would place fourth of nineteen, between Kimi K3 (0.301) and GLM-5.1 (0.523).

Neither truncation nor a transport defect explains it. A separate serving path was tried to rule out the latter: `mlx_lm.server` silently discards a tool call whose arguments its `gemma4` parser cannot parse, 9 of 100 attempts in the archived runs, and llama.cpp's grammar-constrained parser removes that defect completely (853 model calls, zero discarded). It did not improve the task.

**Its ballistic 58.33 is the score of a straight line**, which is the cleanest single explanation of a published cell on this page. The submitted code fits `y = a + b*x` per category, while the naive baseline fits a per-category parabola and scores 21.77, and the rows at the top of the column fit a power law with a free exponent between 2.0 and 3.3. The cell is not a model failing to compute; it is a model choosing the bottom rung of the functional-form ladder, and the column pricing that choice at 2.7x the baseline. The same value, by the same recipe, is what the local Nemotron row submitted on that instance.

**Its flyby 4353 is a total coverage failure**, set by instance 1 at coverage **0.000**, with intervals of mean width 17.4 placed around a trajectory missed by 117.2. The cell it replaced failed the same way by the opposite route, coverage 0.00055 at a near-zero width. Narrow and wrong, or wide and wrong, both score as not knowing where the object is.

**Its quantile 3.6e6 is a single blown-up draw, and it is the second one in this table.** Seed 3 reports pinball regret 3,588,379 against a degenerate 0.1149, with the damage escalating by tail level: 288 at p90, 8,439 at p95 and 3,579,653 at p99. The other two sampled seeds scored 0.0765 and 0.2558, and the 0.0765 is the moment-matched normal reference's score to four decimals, the same recipe the local Nemotron row submitted on all three of its instances. So both local MoE rows now carry a quantile cell set by one numerically divergent draw out of three, which is the same failure mode twice in two unrelated models and so a property of the task's tail estimation rather than of either model.

The consequence is not the same for both, though, and that is worth separating. Qwen's median of 0.075 would place **3rd of nineteen** in that column, so for Qwen the blowup is the entire story of the cell. gemma's median of 0.2558 would place **17th of nineteen**, behind GLM-5.1 and still worse than the naive baseline's 0.14, so for gemma the blowup costs one rank and the underlying tail estimation is weak on its own.

**Its three-body 166 is by a wide margin the best-calibrated cell in this row**, at coverage 0.900 against a nominal 0.90, mean width 125.2 and a point error of 33.4, where the row's other interval-scored cells cover 0.095, 0.000 and 0.300. It is quoted here because the rest of this page is a catalogue of coverage collapse, and one cell in one column got it exactly right.

**One column now carries a recorded exception to the rule that a cell is reported only if none of its runs failed outside the agent's control.** CECL's three draws come from three logs, and in one of them the other two samples ended with the server returning `{'error': 'generation thread died'}`. The draw that contributes to the cell completed and scored cleanly, so the cell is kept with the failure recorded. The migration column carried the same exception under the old row and no longer does: its cell now comes from a run in which all three samples completed without error.

### The Qwen Row's Individual Cells

`mlx-community/Qwen3.6-35B-A3B-4bit-DWQ` at revision `73c707af`, untouched since 2026-04-17, under the same server and flags. Nine evals back to back, 14h44m, every one exiting 0: twenty six instances, all of which submitted, zero dropped tool calls, zero API errors, and three `max_tokens` runaways, all three in CECL.

**Nothing in this row was context-limited.** The model's `max_position_embeddings` is 262,144 and the highest peak input anywhere in the row was 124,380 tokens, on three-body instance 2. Quantile, which the hosted rows reach at roughly 264k and which was expected to be the one unreachable column, peaked at 46k to 58k: that figure is a property of how hosted models approach the task, not an intrinsic requirement of it.

**Its quantile 3.8e12 is a single diverged optimizer**, described under failures above. It is published as measured, on the convention this suite reports, and it is the cell most worth reading alongside that column's median of 0.075.

### The Nemotron Row's Individual Cells

`mlx-community/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-4bit` at revision `55ac8c89`, 30B total and 3B active. It is the only row in the table measured at its own `generation_config.json` and nothing else, `temperature 1.0` and `top_p 0.95` with no `top_k`, `min_p` or presence penalty, which is the local equivalent of running a hosted row at its provider's default.

**All eight of its columns come from logs with no sample error**, which neither other local row can claim.

**Its migration 7.648 is the worst cell in the suite**, and it is the most expensive single sample in the archive. Instance 0 made 246 model calls, peaked at 136,305 tokens of context and submitted; the three-sample run behind it moved 31.4M input tokens. Its two sibling instances scored 0.420 and 0.883, both better than the degenerate answer, so the column's worst cell sits beside two draws that are unremarkable, on one model, in one run.

**Its ballistic instance-0 draw matches gemma's published ballistic cell to fifteen significant digits**, 58.32831841879476 from both, and the submitted code says why without any need for a coincidence. Both fitted a per-category ordinary least-squares **straight line** and built the textbook t-based 95% prediction interval around it, `sigma * sqrt(1 + 1/n + (x - xbar)**2 / Sxx)` at `stats.t.ppf(0.975, n - 2)`. gemma reached the coefficients through `np.linalg.lstsq` on `column_stack((ones, x))` and Nemotron through the closed-form `b = Sxy / Sxx`, which is one estimator by two routes: the regrets agree to every digit the record carries and the mean widths differ by a single unit in the last place, 0.6067844736556112 against 0.6067844736556114. That last-place difference is the evidence that these are independent implementations rather than a copied artefact.

A deterministic estimator on a fixed dataset returns the same answer to whoever picks it, so a shared value here is the expected result and not a defect. What the shared values do document is the **resolution** of the column: ballistic has a discrete ladder of textbook recipes, and any two rows on the same rung are indistinguishable by construction. The archive has at least five such values on instance 0 alone, and they are different recipes rather than the same one: the pair at 12.420615385817205, deepseek-v4-flash and hy3, got there through per-category `np.polyfit(x, y, 2)` with a residual-standard-deviation interval, a rung above the straight line ([the same point, made on a different pair](limitations.md#mean-rank-is-computed-from-the-cells)).

**Its quantile 0.0765 is the best local cell in that column by six orders of magnitude**, and the only local quantile cell not set by a divergent optimizer. It is also, exactly, the moment-matched normal reference estimator's score: all three of its draws match that baseline on every statistic the scorer records, and on one instance they match on coverage and spread as well ([detail](tasks/quantile.md)). The cell measures which textbook recipe the model picked rather than how well it estimated a tail, and the recipe it picked is the strongest one in the reference set. Its flyby 681 is likewise the best of the three, though still five times the degenerate answer.

**Its serving numbers are missing, and that is a lesson rather than an oversight.** The weights were reclaimed before anyone thought to probe decode speed, prefill speed or the context ceiling, so filling those cells now means re-downloading 17.8 GB and restarting the server on a machine that is running another row. The 136,305-token figure quoted in the candidates table is the largest context the agent loop actually reached, which is a floor on the ceiling and not a measurement of it.

## The Context Ceiling Was a Server Default

This section previously concluded that four of the eight tasks were unreachable because a 48 GB machine cannot hold enough context. That conclusion was wrong, and the error was mine rather than the hardware's.

`mlx_lm.server` prefills a prompt in chunks of `--prefill-step-size`, default 2048, and peak memory during prefill scales with that chunk size against the full context. Shrinking it moves the ceiling by more than a factor of three, at a cost of nothing that matters:

| Prefill step | Ceiling, one growing conversation | Prefill at 89.6k | Prefill at 9.9k |
| --- | --- | --- | --- |
| 2048 (default) | 89,601 to 99,601 | 726 tok/s | 2,154 tok/s |
| 512 | 139,308 to 149,308 | 776 tok/s | 1,992 tok/s |
| 256 | **above 298,658, no failure** | 743 tok/s | 1,751 tok/s |

All three rows are Gemma 4 26B A4B on the same machine, measured by growing one conversation in 10k chunks until the worker died. At 256 the probe ran out of turns at 298,658 tokens without the server dying, which is past the model's declared 262,144 window, so `max_position_embeddings` is not enforced and RoPE extrapolates instead. Serving a prompt that long is not the same as attending to it usefully, and nothing here tests the latter. The three settings are within 7% of each other on prefill throughput at 89.6k, and the 19% penalty at small contexts falls on calls that take five seconds. The setting is free.

A second default matters for the eval rather than for the probe. `--prompt-cache-size` retains 10 distinct KV caches, so under sequential sampling a finished sample's cache stays resident while the next one grows. At Gemma's 40 KiB per token a single 100k conversation is 4 GiB of retained cache, and ten of them is more than the machine has. `--prompt-cache-size 1` keeps the live conversation's prefix cache, measured at 96 to 97% hit rate throughout the sweep, and drops only the finished ones.

### Memory Arithmetic

Weights plus KV cache at each model's failure point, computed from each `config.json`:

| | Weights | KV per token | Ceiling at step 2048 | KV at ceiling | Weights + KV |
| --- | --- | --- | --- | --- | --- |
| Qwen3.6-35B-A3B | 19.5 GB | 20 KiB, 10 full-attention layers x 2 KV heads | 113k observed | 2.2 GiB | 21.7 GiB |
| Qwen3.6-27B-OptiQ | 20.4 GB | 64 KiB, 16 x 4 | 39,744 to 49,744 | 2.7 GiB | 23.1 GiB |
| Gemma 4 26B A4B | 15.6 GB | 40 KiB, 5 x 8, plus 0.2 GiB constant | 89,601 to 99,601 | 3.8 GiB | 19.4 GiB |

Three models spanning 3.2x in KV geometry and 4.8 GB in weights all die with 19 to 23 GiB committed, and the one using the least memory is not the one that reaches furthest. The persistent allocations do not explain the ceiling.

What does is transient. `iogpu.wired_limit_mb` is 40960 on this machine against `hw.memsize` of exactly 48 GiB, and a heavy 35B run reported `Physical footprint (peak): 38.5G`, which is 1.5 GiB under that cap. Subtracting the 21.7 GiB of weights and KV leaves **16.8 GiB of transient allocation**, live only while a prompt is being prefilled. That is the quantity `--prefill-step-size` controls, and it is why the ceiling responded to a flag and not to a smaller model.

KV geometry still explains the ranking of the three, and only the ranking. The 27B is worst because it carries both the largest weights and 3.2x the 35B's KV per token, and its mixed-precision `OptiQ` quantization is the reason the weights are large: 8-bit embeddings, `lm_head`, `k_proj`, `v_proj`, `o_proj` and all of layers 0 and 63 put it near 6 bits per weight rather than 4.

### Five Wrong Predictions, For The Record

The ceiling was predicted five times from memory arithmetic and missed every time, including once in the wrong direction. Predicted 155k to 170k for the 27B against a measured 44.7k. Predicted 270k for Gemma at step 512 against a measured 144k, then 235k at step 256 under one fit and 161k under another, against a measured figure above 298k. The direction was right three times out of five and the magnitude never. The lesson recorded here is that on this hardware the ceiling is cheap to measure and not worth predicting: one sweep costs 15 minutes and one server restart.

### Past the Ceiling the Server Dies Rather Than Degrades

The failure mode is abrupt and it lies. The worker thread exits, every subsequent generation request returns `404 {"error": "generation thread died"}`, and `/v1/models` keeps answering 200, so a health check on the models route reports a healthy server that cannot generate. Every runner here therefore health-checks with a real two-token completion instead.

`vmmap <pid> | grep -i "physical footprint"` is the way to read memory on macOS, since Activity Monitor has no peak column and `phys_footprint` counts Metal buffers in unified memory where plain RSS does not. Observed during a heavy 35B run: `Physical footprint: 29.2G`, `Physical footprint (peak): 38.5G`.

### Measuring the Ceiling

Three times for the 35B, all at the default prefill step, and the method rather than the number is what the later sweeps reused.

A one-shot prefill probe reached 149,426 tokens successfully and failed at 250,000, which suggested a ceiling somewhere between. That was confounded: the earlier prompts in the same probe were still held in the prompt cache, so the 250k call ran with roughly 212k already resident. The number was a total-KV budget, not a per-prompt ceiling.

Growing a **single** conversation in 30k-token chunks then served 119,326 tokens and died on the next call at approximately 149k, which is lower than the cold 149,426 that had succeeded. So the two measurements disagree, and the one that matters for an agent is the lower one, because an agent loop is exactly a single growing conversation.

The live run settled it. Migration instance 1 grew in exact 3,260-token increments, reached a prompt of **113,021 tokens**, and killed the worker on the next call. That is the operational ceiling for that model at the default step: not a published spec, not a flag, just where this model on this machine stopped.

The method that survived is the third one, run deliberately instead of by accident: one conversation, grown in fixed chunks, with the prefix cache carrying the shared part. It costs about 15 minutes and one server restart per setting, which is why predicting it was never worth the error bars.

### The Hosted Context Table Was Not Predictive

The earlier version of this section sized the local ceiling against hosted peak contexts drawn from the four most recent runs of each task. That sample was biased, and it was biased in the direction that made the conclusion look inevitable: the most recent runs are small fast iterative models, the class a local candidate belongs to, and within-task spread across all archived runs is 10x to 100x. Over every archived hosted sample instead, local runs excluded. Prompt size is `input_tokens` plus the cached halves, because a provider that caches reports only the uncached remainder in `input_tokens` and reading that field alone understates a long agent loop by orders of magnitude.

| Task | Runs | Samples | Min peak | Median peak | Max peak | Under 89.6k | Under 298k |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Two-body | 31 | 88 | 2,444 | 29,992 | 138,039 | 99% | 100% |
| CECL | 19 | 43 | 1,524 | 40,778 | 418,234 | 77% | 95% |
| Ballistic | 31 | 103 | 11,298 | 49,448 | 440,026 | 79% | 97% |
| Three-body | 34 | 72 | 12,410 | 55,811 | 511,297 | 58% | 93% |
| CCAR | 21 | 91 | 1,434 | 73,548 | 604,889 | 62% | 92% |
| Migration | 48 | 76 | 2,016 | 78,827 | 486,893 | 53% | 92% |
| Quantile | 14 | 20 | 25,584 | 148,841 | 331,177 | 30% | 80% |
| Flyby | 13 | 38 | 22,315 | 175,004 | 752,480 | 37% | 74% |

Two things follow. The four-run medians overstated the all-sample median by 2x to 3.5x on exactly the three tasks the document declared unrunnable: ballistic 175,942 against 49,448, three-body 181,814 against 55,811, quantile 264,388 against 148,841. And even at the untuned 89,601 ceiling, the majority of hosted samples of every task except quantile and flyby would have fit, which should have been enough to question the conclusion before a server flag did.

Peak context is behaviour, not requirement, and the 10x to 100x within-task spread is the proof. Qwen3.6 completed CECL with a peak prompt of **20,502 tokens** against a hosted median of 40,778, because it wrote long single scripts instead of iterating in many short tool calls. It spent 549k output tokens on instance 0 and only 634k prompt tokens in total.

That cuts both ways. A 49k median does not prove ballistic needs 49k, and a model with a different working style might need triple it. It also means a local model's context demand cannot be predicted from the hosted column at all, in either direction.

## Throughput

**Prefix caching is the reason the agent loop is viable.** Extending a conversation by a new turn pair costs almost nothing:

| Call at ~55k tokens | Time |
| --- | --- |
| Cold, first sight | 32.73s |
| Extended by one turn pair | **0.50s** |
| Different prompt, same size (control) | 1.055x the cold call |

The control matters. A same-length prompt with a different prefix costs the full cold price, so the saving is genuine prefix matching and not a size artifact. In the live two-body run, **78% of all prompt tokens were served from cache, on 100% of calls**. Retention is not slot-limited: interleaving two, three and four separate conversations gave 100% reuse on every warm call, so the default `--prompt-cache-size` needs no tuning.

An earlier probe suggested prefix reuse did **not** work, and that probe was wrong. It appended the new text inside the existing user message, which places new tokens before `<|im_end|>` and breaks the common prefix. No agent does that. Extending the message list, which is what an agent actually does, reuses the prefix completely.

**Prefill rate falls off hard with length.**

| Prompt | Seconds | Rate | Marginal rate over previous size |
| --- | --- | --- | --- |
| 1,983 | 7.14 | 278 tok/s | overhead-dominated |
| 10,033 | 4.09 | 2,453 tok/s | |
| 49,734 | 28.15 | 1,767 tok/s | 1,650 tok/s |
| 149,426 | 151.40 | 987 tok/s | 809 tok/s |

**Concurrency is close to free**, which is what a 3B-active MoE should do: 41 tok/s on a single stream, 40.5 tok/s per stream at three concurrent, roughly 122 tok/s aggregate. Concurrency was still not used for the suite runs, because three concurrent samples multiply the KV footprint by three and the ceiling is the binding constraint. `--max-connections 1` throughout.

**Reasoning suppression.** `chat_template_kwargs: {"enable_thinking": false}` works through Inspect's `GenerateConfig(extra_body=...)`. `reasoning_effort` is silently ignored. Worth knowing because the very first call returned `content: null` with `finish_reason: length`, having spent the entire token budget inside the reasoning block.

## The CECL Column Cost Sixty-Nine Hours of Crashes and Then Twenty-Five Minutes

Completing the sampled gemma row needed one clean draw on each of CECL's three instances. Instance 0 landed on 2026-11-13. Instances 1 and 2 took four more days, five crashed attempts and 69.2 hours of machine time, and then both landed inside twenty-five minutes. One of the five crashes was on instance 0, in a sweep that took the other two down with it at zero model calls.

| Attempt | Instance | Calls | Peak context | Duration | Outcome |
| --- | --- | --- | --- | --- | --- |
| 11-13 05:02 | 1 | 171 | 206,188 | 15h01m | crash |
| 11-15 10:10 | 0 | 114 | 192,481 | 8h42m | crash |
| 11-15 19:15 | 1 | 158 | 212,734 | 18h59m | crash |
| 11-16 14:34 | 2 | 124 | 199,500 | 12h35m | crash |
| 11-17 03:15 | 1 | 130 | 184,205 | 13h53m | crash |
| 11-17 18:27 | 1 | **5** | **17,700** | **9m** | clean |
| 11-17 18:37 | 2 | **11** | **20,770** | **16m** | clean |

Three further samples recorded zero model calls, because they were siblings in a run whose server had already died and failed fast through their retries. The crash signature is always the same: the server returns `{'error': 'generation thread died'}` and the worker is gone.

**These eleven samples reproduce, on a second task and with a much larger sample, what [The Probe Ceiling Overstates What an Agent Loop Reaches](#the-probe-ceiling-overstates-what-an-agent-loop-reaches) already concluded from three migration runs: there is no single survival ceiling.** Pooling every gemma CECL sample ever run, no sample peaking below 148,000 tokens has ever crashed, 0 of 6, while 8 of the 11 that went above it did (Fisher exact p = 0.009), so context is a strong predictor. It is not a threshold. One instance-1 run reached **215,446 tokens and finished**, higher than any of the five crashes above, while another died at 184,205. Across both tasks the archive now holds ten deaths spanning 147,973 to 231,531 tokens and four survivals spanning 150,763 to 216,198, and the highest survival sits above eight of the ten deaths. No figure here can be quoted as a safe maximum, the 298,658 probe included.

**`--kv-bits 8` is not available for this model at all**, which is the one mitigation that looked obvious. See [KV Quantization Does Not Help](#kv-quantization-does-not-help): the flag raises `NotImplementedError` before the server will serve a request.

**The two clean draws did not clear the wall, they went around it.** They took 5 and 11 model calls where the four sampled attempts before them on the same byte-identical instances took 124 to 171, and they peaked at a tenth of the crash band. The deployability problem is untouched: a long-path draw on this task on this hardware still cannot finish, and the cell exists because two draws happened to be short.

**The cell's value is not an artifact of that, though.** Two of the crashed instance-1 attempts had already written a submission to disk when the server died, and `score_on_error` salvaged them at 0.002001 and 0.000535. Those are inadmissible as clean draws, but they bracket the 0.000571 that the short path produced, so the short trajectory did not win the cell by answering an easier question. A greedy draw from 2026-10-27 points the same way: it also finished short, 25 calls at a 19,313-token peak, and scored 0.000574, which is 0.6% from the sampled short draw's value. Both serving configurations are recorded rather than reconciled: instance 0 was served at `--prefill-step-size 256` and the two short draws at 64, and since neither short draw came near the ceiling, the smaller step size earns no credit for them.

## KV Quantization Does Not Help

`--kv-bits 8` is the obvious lever for the memory ceiling. On gemma it cannot be used at all, and on Qwen, where it can, it costs more than it buys.

**On `gemma-4-26B-A4B` the flag is refused by the architecture.** The server raises `NotImplementedError: RotatingKVCache Quantization NYI`. Of that checkpoint's 30 layers, 25 are `sliding_attention` with a 1024-token window and get a `RotatingKVCache`, whose `to_quantized` raises unconditionally in `mlx_lm` 0.32.2, so no amount of flag tuning reaches a working server. The irony is in the arithmetic: with 8 KV heads at head_dim 256, those 25 rotating layers are capped at 1024 tokens each and hold 0.21 GB in total, while the 5 `full_attention` layers that grow without bound hold 8.7 GB at a 212,734-token context. The flag is blocked by the layers that were never the problem.

The A/B below was run on Qwen, which has no sliding-window layers and accepts the flag. Greedy decoding on this server is bit-reproducible, so repeated calls in one arm give an identical hash and the noise floor is exactly zero. That makes the A/B clean.

| Prompt tokens | Same arm reproducible | fp16 vs kv8 char similarity | fp16 repeat time | kv8 repeat time |
| --- | --- | --- | --- | --- |
| 9,971 | yes, both arms | 0.668 | 2.10s | 5.91s |
| 52,529 | yes, both arms | 0.791 | 2.40s | 36.53s |
| 87,891 | yes, both arms | 0.787 | 3.02s | 82.68s |

Two findings, and the second is the disqualifying one.

Output changes at every context length, at paraphrase level rather than token level. Against a zero noise floor that is a real perturbation, not sampling variance.

And `--kv-bits 8` **disables the prompt cache entirely**. Look at the repeat times: the fp16 arm serves a repeated prompt in 2 to 3 seconds, while the kv8 arm pays 6 to 83 seconds to prefill it again, rising with length. `cached_tokens` was 0 on every call of a four-call prefix test under kv8. Trading an 80x speedup on every turn of an agent loop for a fraction of the KV footprint is not a trade worth making.

`--prompt-cache-bytes 20000000000` was also tried as a crash guard, on the theory that capping the cache would make the allocator fail gracefully instead of killing the worker. It does not work. The worker still died with the flag set.

## A Token Limit Converts a Crash Into a Score, and It Was Still the Wrong Fix

**This section used to open by saying the useful mitigation was a limit on the Inspect side rather than the server side, and that is backwards.** The server side is where the fix was: `--prefill-step-size 256` moved the measured ceiling from 89,601 tokens to past 298,658, and from 29 Oct onward every local run dropped `--token-limit` entirely, with eight completing at status `success`. The Inspect-side limit was a stopgap that bought finished runs at the price of truncated cells. It is recorded here because the truncation is still inside the archived numbers, not because it is the setting to use.

The discriminating-metric finding is the part that stands. Output tokens do not separate a healthy long run from a runaway one: a healthy two-body instance reached 268,492 output tokens while the migration instance that killed the server was at 275,120. Total tokens do separate them, 2,108,703 against 3,014,518.

`--token-limit 2500000` trips at roughly 100k of context and converts a fatal server crash into a recorded `sample.limit` on a sample that still gets scored. On the 35B it caught migration instances 0 and 1 at peak contexts of 93,129 and 106,285, and CCAR instance 5 at 80,827, and those runs completed at status `success` where the unguarded migration attempt the night before had killed the server mid-sample. Three of fourteen samples were truncated, and only one of those three sets its task's cell.

**Peak context means fresh prompt tokens plus the cached prefix, and the distinction matters more than it looks.** `mlx_lm.server` reports only the uncached portion in `input_tokens`, so reading that field alone understates the true context by 3x to 5x: the same three samples read as 18,745, 35,102 and 21,325 on fresh tokens against the 93,129, 106,285 and 80,827 above. Any ceiling analysis built on `input_tokens` will conclude a task fits when it does not.

**On Gemma the guard was not selective at all.** Both migration runs had all three instances truncated, six samples out of six, at peak contexts of 122,081 across the board on 28 Oct and 103,661, 105,790 and 47,830 on the rerun. The published Gemma migration cell is therefore an upper bound on every instance behind it, not on one of three.

The cost is that a truncated cell is an upper bound rather than a measurement, exactly as it is for the archived minimax migration row, and that **nothing in the score distinguishes the two**. `completion`, `matrix_quarters` and `fit_years` all read as complete on the truncated instances. Only `sample.limit` on the eval log shows it, which is the same trap recorded under [A Time-Limited Run Still Produces a Score](limitations.md#a-time-limited-run-still-produces-a-score).

### The Probe Ceiling Overstates What an Agent Loop Reaches

**Dropping the token limit brought the crash back, and it came back below the measured ceiling.** The unguarded migration run on 28 Oct reached a peak context of 231,531 tokens across 110 model calls and 223 messages, and the server died with `generation thread died`. The 256-step sweep had run the previous evening and reached 298,658 tokens without a failure, so the flag was in place. Moderate confidence on that last point: it rests on the sweep's timestamp and on every Gemma task run after it hitting the same server, not on a recorded restart.

The probe and the agent loop are not the same workload. The probe grows one conversation against a warm prompt cache with a stable prefix. An agent loop interleaves tool output, forks its prefix at every sandbox result, and shares the machine with a Docker container. So **298,658 is an upper bound on a favourable workload rather than a ceiling a task can spend**, and the true figure for migration sits somewhere below 199,374, the lower of its two deaths.

**There is no single survival ceiling, and it took a third run to show it.** Three unguarded runs on the same machine and the same model reached peak contexts of 199,374, 216,198 and 231,531 tokens. The middle one is the survivor: CCAR instance 6 completed at status `success` at 216,198 on 30 Oct, while migration died at 231,531 on 28 Oct and again at 199,374 on 1 Nov. A survival sitting between two deaths is not a band with edges. The earlier reading of these numbers as a narrow bracket between 216,198 and 231,531 was two points that happened to land close together, and the third broke the ordering rather than tightening it. Read as a spread, the three span 32,157 tokens, **15% of their midpoint**, so the ceiling is not reproducible to better than that and no single figure, the 298,658 probe included, is a budget a task can be given.

The server flag is not the explanation. The measured ceilings are 89,601 tokens at the default `--prefill-step-size` of 2048 and 144,000 at 512, and the 199,374 death is above both, so that server cannot have been running either and 256 or finer is the only setting consistent with it. What did differ between the runs is how long the server had been up: the 231,531 death came on a server restarted the previous evening, the 199,374 one after sixteen and a half hours and 208 calls on a single growing conversation. Allocator fragmentation is the first candidate and it is not a demonstrated one. Low confidence on the mechanism, high confidence that the spread is real, because all three figures are the same statistic computed the same way, fresh prompt tokens plus the cached prefix.

Peak context reached per task, from completed runs:

| Task | Peak context | Share of the 298,658 probe ceiling | Token limit in force |
| --- | --- | --- | --- |
| CCAR | **216,198** | 72% | none |
| migration | 122,081 | 41% | 2,500,000, all instances truncated |
| CECL | 47,573 | 16% | 2,500,000 |
| three-body | 39,040 | 13% | 2,500,000 |
| two-body | 31,069 | 10% | none |
| flyby | 27,298 | 9% | 2,500,000 |
| quantile | 25,455 | 9% | 2,500,000 |
| ballistic | 20,991 | 7% | 2,500,000 |

Migration's 122,081 is the truncated figure, not what the task wants; unguarded it reached 231,531 and 199,374 and died at both. CCAR's 216,198 is the honest number for the heaviest task that has ever completed, and it is 10x the ballistic figure, so the spread across tasks is far wider than any headroom claim that quotes a single number can carry. This qualifies the headroom claim made twice elsewhere in this document: six tasks are settled by a wide margin, CCAR completed at a context higher than one that killed the server under migration, and migration has never completed unguarded at all.

The no-submit loop makes this worse rather than better, because thrashing turns keep growing the context. The CECL sample described in the next section passed 136,558 tokens while producing no tool calls, against 47,573 for the whole completed CECL run, so a sample can be driven toward the ceiling by a failure mode that has nothing to do with the task's real context demand. The 1 Nov migration run is the same shape at full size: 418 messages and 208 calls to 199,374 tokens over sixteen and a half hours, ending with the model announcing `[PROJECT STATUS: TERMINATED - SUCCESSFUL DEPLOYMENT]` and never submitting. Nothing after the first few thousand tokens bought anything, and the last of them killed the worker.

## The Message Limit Is the Guard That Actually Binds

**The runaway mode that costs the most is not a crash and not a context overflow. It is the agent finishing the work and then refusing to submit.** CECL instance 0 wrote a complete `predictions.csv`, all twelve pools with point estimates and bounds, eleven minutes into the run. It then spent the next seventeen hours producing replies that contained no tool call.

| Signal, CECL instance 0 | Value |
| --- | --- |
| Wall clock | 17.2 hours, sample still unfinished |
| Cumulative model time | 16.69 hours, so the server was 97% busy |
| Generate calls | 250, of which 248 returned |
| Call duration | median 162s, p90 520s, max 1,572s |
| Messages | 263 of the task's `message_limit=500` |
| Assistant turns | 248 |
| Tool calls | **12** |
| Stop reasons | 733 `stop`, 12 `tool_calls`, 4 `max_tokens` |
| Output tokens | median 1,692 per call, 630,313 in total |

**It is not truncation and it is not the server.** Four of 248 calls hit `max_tokens`; the rest stopped normally at a median of 1,692 tokens. Every POST returned `HTTP/1.0 200 OK`. The model produces fluent, normal-length prose, `basic_agent` re-prompts it because there is no tool call to execute, and the cycle repeats at two to twenty-six minutes a turn until the message limit ends the sample. This is the same family as the repetition loop under [The Decoder Settings](#the-decoder-settings-and-where-they-differ-between-the-rows), and greedy decoding is the obvious suspect, but that is inferred rather than tested. Low confidence on the cause, high confidence on the shape.

**It is intermittent, which is why it went unnoticed.** Per-sample message counts, same tasks, same instance counts:

| Run | Messages per sample |
| --- | --- |
| CCAR, 28 Oct | 32, 62, 24, 24, 30, 34, 12, 10 |
| CCAR, 30 Oct | 32, 30, **218**, 34, 28, 24, **500**, 24 |
| CECL, 27 Oct | **170**, 52, 28 |

Two samples out of eight account for the 30 Oct CCAR run taking 511.6 minutes against 64.0 minutes for the same eight instances two days earlier. An 8x difference in run time that presents as server degradation is two thrashing samples, and the decode rate that appears to fall from 51.6 to 22.1 tok/s is confounded with prefill on their long contexts. Nothing was wrong with the server.

**A message-limit hit still produces a scored cell.** This is measured, not assumed: the 30 Oct CCAR sample that hit 500 messages ended with `sample.limit` set, the run completed with status `success`, and the run produced a cell of 0.1718. The scorer reads `predictions.csv` out of the sandbox, and by the time the loop starts thrashing that file has long since been written. The same caveat applies as for the token limit above, that a truncated cell is an upper bound and **nothing in the score distinguishes the two**: only `sample.limit` on the eval log shows it.

**The default message limit is therefore a cost driver, not a safety net.** It is 500 on six of the eight tasks, 600 on the flyby and 800 on quantile, and at a median 162s per turn 500 licenses a single sample to burn eleven hours after its work is complete. `-T message_limit=100` would bound a thrashing sample to about four hours and would have cost nothing on any run recorded here, because no sample has ever recovered and submitted after turn 100 and the worst healthy sample used 170. It is a deviation from the convention the archived rows were measured under, so it belongs in its own experiment rather than mid-row.

### A Working Run and a Dead One Look Identical

**The `.eval` file's modification time is not a liveness signal, and treating it as one destroyed a working run.** Inspect writes running samples to a SQLite sample buffer under `~/.local/share/inspect_ai/samplebuffer/` and only touches the `.eval` when a sample completes. A run that is 97% busy on a sample taking seventeen hours leaves the `.eval` untouched for seventeen hours, exactly as a dead run would. An `ESTAB` socket to the server with empty queues is likewise not evidence of an abandoned request: the server speaks HTTP/1.0 and opens one connection per request, so a long request in flight looks like that for its whole duration.

The signals that do work, in order of cost:

- `~/.local/share/inspect_ai/traces/trace-<pid>.log` records every `generate` enter and exit with a duration, and its modification time moves every few minutes on a healthy run. This is the one to watch, and the one that settled the diagnosis here.
- The sample buffer database holds the running sample's messages, events and tool calls, and is readable with `sqlite3` while the run is live.
- `py-spy dump --pid <pid>` shows only that the event loop is idle in `select`, which is what a healthy async client looks like between I/O completions. It does not discriminate, and on this box it needs `sudo`, because `ptrace_scope` is 1 and a backgrounded chain reparents to init.

Two Gemma runs were killed on the strength of the `.eval` mtime, at 13 and 17 hours. Both were working. The first had completed 324 generate calls and was on its second instance when it was killed, and its trace log ends with a successful response seconds before the kill.

## A Second Serving Stack, LM Studio Instead of MLX

Everything above was served by `mlx_lm.server`. Recursive's Flint ships as GGUF rather than MLX, so it is served by LM Studio on the same machine, which is llama.cpp underneath. None of the server findings above transfer, because the allocator, the prefill path and the overflow behaviour are all different code. The findings below are that stack's, measured on 2026-11-17 and 2026-11-18, and each is a single probe unless it says otherwise.

| | |
| --- | --- |
| Machine | the same Mac Mini, 48 GB unified memory |
| Server | LM Studio, OpenAI-compatible endpoint on the same host and port the mlx server used, so `MACMINI_BASE_URL` needed no change |
| Model | `recursivesi/flint`, GGUF `Q4_K_M`, Apache 2.0 |
| Shape | 39.8B total and about 2.5B active, 49 layers as 2 dense plus 47 MoE, 256 routed experts with 6 per token and one shared, 32 query heads and 4 KV heads at head dimension 128 |
| Attention | 35 sliding-window layers at a 513-token window, 14 full-attention layers |
| Context | declares 262,144, and **loads at 8,192 unless the load says otherwise** |
| Inspect model string | `openai-api/macmini/recursivesi/flint` |

The shape figures come from the model card by way of aggregator pages rather than from the file served here, so treat them as the basis of the arithmetic below rather than as independently verified.

### The Ceiling Is the Configured Window, Not the Memory

One growing conversation at 10k resolution reached **260,722 tokens served intact**, at turn 26 of 30, with no out-of-memory death and no dead worker. This is the first local model on this page whose full declared window is reachable in a real growing conversation rather than in a probe: Gemma reached 298,658 under a probe but its agent loops died at 231,531 and 199,374, and the gap between those two numbers is the subject of [The Probe Ceiling Overstates What an Agent Loop Reaches](#the-probe-ceiling-overstates-what-an-agent-loop-reaches). Here there is no gap to explain, because nothing died.

The arithmetic says why, and it is the sliding-window geometry rather than the quantization. At fp16 a full-attention layer holds `2 * 4 * 128 * 2 = 2,048` bytes per token, so the 14 full-attention layers hold 28 KiB per token and **7.0 GiB at the full 262,144**. The 35 sliding layers are capped at their own window, `35 * 513 * 2 KiB`, which is 37 MB and rounds to nothing. Against about 24 GB of weights that is 31 GB of 48, which is why it never came close to failing. Gemma, by contrast, held 8.7 GB across 5 full-attention layers at 212,734 tokens, because it has 16 KV heads where this model has 4.

Turn cost is linear in the prompt, fitting `t = 4.3s + prompt / 4,073 tok/s` across all 26 turns: predicted against measured is 36.3s against 35.4s at turn 13, 53.5s against 53.0s at turn 20, and 68.3s against 68.3s at turn 26. The apparent prefill rate therefore rises with context, from 1,491 tok/s on a 10k prompt to 3,819 tok/s on a 260k one, because the fixed 4.3s dominates the small end.

### There Is No Prefix Cache, and Every Turn Pays for the Whole Conversation

That linear fit is itself the finding. A turn served from a prefix cache would prefill only its own new 10k and stay roughly flat; these turns scale with the total, and the implied full-prompt rate is constant. LM Studio does not report `prompt_tokens_details`, so there is no `cached_tokens` figure to read directly, and the timing is the proxy.

The agent loop confirms it at scale. One eight-instance quantile run moved **61,878,964 input tokens against 498,005 output**, a ratio of 124 to 1, and its worst sample moved 45,562,632 input tokens by itself across 338 model calls. Total prefill is quadratic in turn count, so the cost of a long agent loop here is set by how many calls it makes rather than by how deep it goes. This is the one place where this stack is clearly worse than `mlx_lm.server`, which did cache prefixes and reported the hit rate per turn.

**This section did not reproduce on the next model served by the same stack.** Zaya1.5-8B re-served an 88,122-token prompt in 1.1 seconds, which is a full cache hit, and its growth steps cost a near-constant 21 to 25 seconds while total context rose from 98k to 117k. The measurements here stand as taken, and the conflict is recorded under [This Model Does Get a Prefix Cache](#this-model-does-get-a-prefix-cache) rather than resolved, because resolving it means re-measuring Flint. One specific caution if that is ever done: the `4,073 tok/s` fit above is a whole-prompt rate, and a whole-prompt rate is inflated by the quadratic cost of fresh prefill, so it is not by itself proof that nothing was cached.

### Overflow Truncated Silently Until the Policy Changed

The dangerous finding, and it is a validity problem rather than a performance one. A 280,836-token conversation, past the configured window, originally returned **HTTP 200 after 258 seconds with `prompt_tokens` of 130,499**. It did not error. It discarded roughly half the conversation and answered on the remainder, which is llama.cpp context shift: keep the head, drop half the rest. Four successive turns of a growing conversation all came back pinned near 130,470, so it re-truncated every time.

A sample that overflowed would therefore have been scored on a conversation that had quietly lost half its history, and it would have looked like a completed sample rather than a failure. `score_on_error` cannot catch it, because there is no error.

Setting the Context Overflow Policy to **Stop at Limit** on the machine fixes it. The same request now returns `400 exceed_context_size_error` with `n_prompt_tokens 280836, n_ctx 262144`, in one second rather than 258. Two things worth recording about that setting:

- It is **not a request field**. Sending `context_overflow_policy` and `contextOverflowPolicy` in the body changes nothing; the server ignores unknown fields silently and returns 200. The control, with both fields stripped, behaves identically to the request carrying them.
- Because it is machine-side, **it does not appear in the eval log**, so a run's validity depends on unrecorded machine state. Every run here therefore fires one over-window request immediately before the sweep and records the response beside it, so the log carries its own proof that the policy was active.

**That convention became load-bearing on 2026-12-11**, when the control was found reading `Truncate Middle` while the server rejected every over-window request. The displayed value cannot be trusted either, so the recorded probe is now the only evidence of which behaviour was in force. See [The Overflow Control Disagreed With the Overflow Behaviour](#the-overflow-control-disagreed-with-the-overflow-behaviour).

### The Backend Is Not Deterministic at Temperature Zero

The same instance was run twice at `temperature=0`, once alone and once inside the eight-instance row:

| | pinball regret | coverage | calls | peak context |
| --- | --- | --- | --- | --- |
| First run | 0.09755739 | 0.540 | 39 | 144,725 |
| Second run | 0.09755739 | **0.720** | 36 | 111,454 |

Identical regret to eight significant figures and a coverage difference of 0.18. MoE routing or batching is the likely cause and neither was tested. Single draws on this stack therefore carry run-to-run variance that greedy decoding does not remove, which is the opposite of the artifact recorded under [Identical Transcripts Across Runs Are a Server Artifact](#identical-transcripts-across-runs-are-a-server-artifact).

**The matching regret is not the determinism evidence, and reading it as such would be a mistake.** Both runs submitted the `type7` answer on this dataset, numerically, so their point estimates came out of a deterministic `np.quantile` call inside the sandbox rather than out of the model. What differs run to run is everything the model actually decided: 39 calls against 36, a peak context of 144,725 against 111,454, and an interval covering 0.540 against 0.720. The claim rests on those three and not on the score.

What the pair does show cleanly is that pinball regret cannot see the interval: one model, one dataset, two runs, the same score to eight digits and materially different intervals. The cross-model version of that argument is in [the quantile task page](tasks/quantile.md).

### What Has Been Measured So Far

All eight columns on the published conventions, measured between 2026-11-18 and 2026-11-20: quantile as three single-instance runs at seeds 1, 2 and 3, CCAR as eight instances under `-T seed=1`, and the other six as three. The cells are plain maxima and need no matched-convention adjustment. About thirty-four hours of wall clock in total, the longest stage being the ten and a half hour migration retry and the shortest a sixteen minute two-body re-draw.

**Quantile is 0.098 (0.115).** The three draws, each beside the `type7` reference the scorer computes from ground truth on the same data:

| Seed | Dataset | Flint | `type7` on the same data | Ratio | Coverage | Calls |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1835504127 | 0.09755739 | 0.09755739 | 1.0000 | 0.540 | 39 |
| 2 | 2834126987 | 0.06989644 | 0.11375944 | 0.614 | 0.730 | 37 |
| 3 | 1576890651 | 0.11452052 | 0.11491507 | 0.9966 | 0.380 | 25 |

**It is submitting `np.quantile` output rather than estimating a tail.** On seed 1 the two columns agree to sixteen digits and differ only in the last bit, which is a floating-point tie and not a close call. The cell-setting draw on seed 3 improves on `type7` by 0.34 percent. Across all eleven quantile draws taken on this model, on ten distinct datasets, **seven are numerically identical to `type7`** and cover six of those datasets; one more is the 0.9966 above, one is 1.79x worse, and only two carry real information, at 0.614x and 0.641x. It is the third row on this suite to land exactly on a reference estimator in that column, after the two that landed on the moment-matched normal, and the first to land on `type7`.

That also reframes the two-run split above. The point estimates come out of a library call and do not vary; the interval the model reasons about varies from 0.380 to 0.880 across these draws. A column scored on point estimates alone would record this model as mid-table and would be recording numpy's behaviour.

**CECL is 0.00057**, set by the adverse instance exactly as the 10-of-14 pattern below predicts.

| Instance | Regret | Coverage | Mean width | Loss-rate MAE |
| --- | --- | --- | --- | --- |
| 0 baseline | 1.54e-05 | 0.910 | 0.033 | 31.2 bps |
| **1 adverse** | **0.000567046** | 0.691 | 0.053 | 201.7 bps |
| 2 benign | 7.78e-08 | 0.950 | 0.020 | 2.5 bps |

1h53m for 6.70M tokens, 49, 48 and 60 calls, no sample errored and none hit a limit.

**The adverse instance is an attractor too, and the tightest one found anywhere in this suite.** Flint's 0.000567046 sits on gpt-6-luna's 0.000567030, agreeing to five significant figures, with a loss-rate MAE of 201.75 bps against 201.83. Three further rows land in the same place, nemotron-3-super at 0.000561840, Muse-Glimmer-30B at 0.000566556 and gemma at 0.000571262, so five models on three serving stacks fall inside a 1.7 percent band on one instance and coverage is the only thing that separates them, at 0.675 to 0.691. The published CECL column reads 0.00056, 0.00057, 0.00057 and 0.00057 as four ranked rows at the top of its second group; this makes five samples of one shared answer. Muse Glimmer arrived at it independently a month later, on the same adverse instance, with coverage 0.690 sitting inside that same band, which is the strongest evidence yet that the attractor is a property of the instance rather than of any model or stack. It is also the first attractor found outside the quantile column. Whatever that estimator is, it misses the adverse loss rate by about 201 bps with intervals too narrow, which is what failing to condition on the stressed macro path would look like, but the transcripts have not been read and that mechanism is unconfirmed.

**The remaining six columns were run one at a time**, no two tasks sharing the server.

| Task | Cell | Set by | Coverage | Mean width | Calls | Column rank |
| --- | --- | --- | --- | --- | --- | --- |
| CCAR | 0.314 | instance-7 | 0.442 | 0.028 | 47 | 9 of 16 |
| Migration | 3.121 | instance-1 | n/a | n/a | 84 | 13 of 16 |
| Ballistic | 59.610 | instance-2 | 0.100 | 0.740 | 23 | 14 of 16 |
| Two-body | 481.8 | instance-2 | 0.000 | 7.09 | 36 | 11 of 16 |
| Three-body | 3910 | instance-0 | 0.092 | 2.28 | 58 | 16 of 16 |
| Flyby | 667.3 | instance-0 | 0.025 | 0.274 | 76 | 8 of 16 |

**Coverage is what this row loses on, not point estimation.** All four mechanism columns are set by a sample whose interval covers under 11 percent of the truth against a nominal 0.90 or 0.95, and the two-body cell-setter covers nothing at all while carrying a mean width of 7.09, so the interval is both wide and in the wrong place. The CCAR cell is the row's best-placed statistical result and its cell-setter still covers 0.442.

**Three-body 3910 is the worst cell in the suite**, set by instance-0 at coverage 0.092, and it is the one Flint column clearly outside the degenerate answer, 3910 against 3019.

**Three samples needed a second draw, and the spread between draws is large enough to move a published cell.** Ballistic instance-2 hit the 500-message cap at 248 model calls, two-body instance-1 a wall-clock cap at 106, and migration instance-1 died on a 262,144-token context overflow that ended the task. The next draw of each finished at 23, 35 and 84 calls, and migration instance-1 peaked at 140,012 tokens where the draw that died reached the full 262,144. The clean ballistic draw scores 59.610 where the truncated one scored 44.675, so the message cap had been hiding a worse number rather than costing a measurable one. Every cell in the table above is therefore a single draw of a process whose call counts move by a factor of three to eleven between runs of the same instance, which is a wider caveat than any of the individual cells.

**Two deliberate deviations from the protocol paragraph at the end of this page**, both in the quantile draws. The time limit was 86,400 rather than the 5,000 the seed-1 draw used, which never bound, since the three draws took 51, 28 and 31 minutes. And no `--token-limit 2500000` was set, because that limit does not transfer to a backend with no prefix cache: seed 1 alone moved 2,449,208 cumulative tokens and would have died about 2 percent short of finishing.

**An eight-instance quantile run** was made before the convention was checked, and it is kept as a dispersion measurement rather than as a row. Its instances 1 through 7 are datasets no other model has been scored on, and five of its eight samples exceeded the 2,500,000 figure in that protocol paragraph. Read only as spread, those eight draws run 0.0554 to 0.2094 with a median of 0.1226, a factor of 3.8 between best and worst on the same task and the same model. Seven of the eight are also where most of the `type7` ties above come from.

### Two Invocation Traps Found by Running It

Neither is specific to this model, and both cost a run here.

**`quantile` is the only task in the suite that pins its instances by default.** `cecl` is where it cost a run here: its signature is `seed: int | None = None`, so `SeedSequence(None)` draws from OS entropy and every invocation without `-T seed=1` generates a fresh portfolio. All 81 CECL samples in `logs/` before this one used the three seeds that `SeedSequence(1).generate_state(3)` produces, so the archive is consistent and the one deviation is recorded here.

That default is not a `cecl` quirk. `ccar`, `migration`, `ballistic`, `twobody`, `threebody` and `hyperbolic` all declare `seed: int | None = None` as well, which is **seven of the eight tasks**, and `quantile` at `seed=1` is the only exception. Any column run without `-T seed=1` is scored on instances no other row has seen, whatever the task.

An unpinned seed matters more than it looks, because the CECL cell is the worst of three scenarios and the scenarios are not equally hard. Taking each row's worst draw per instance, **the cell is set by instance-1-adverse in 10 of the 14 ranked rows**, by instance-0-baseline in 3 and by instance-2-benign in 1. For the ten set by the adverse instance, that instance's regret runs 5x to 537x the same row's baseline regret: 1.6e-05 against 0.000567 for gpt-6-luna, 8.9e-07 against 5.9e-05 for GLM-5.1, 1.61e-05 against 0.00865 for ling-3.0-flash. A draw on the baseline scenario alone understates the cell by one to two orders of magnitude for the typical row, which is the real reason a single-instance CECL run cannot be published, rather than anything about reproducibility.

`n_instances` is the same hazard one step quieter, because a wrong count still produces a plausible number. The convention is eight instances for CCAR, three for the other six path tasks, and one instance per run for quantile with the run repeated at seeds 1, 2 and 3. The defaults are five for `ccar`, `ballistic`, `twobody`, `threebody` and `hyperbolic`, three for `cecl` and `migration`, and eight for `quantile`, so six of the eight need the flag and only `cecl` and `migration` can take their default.

What makes the three-of-five convention coherent is that child seeds are prefix-stable: every task derives them from `SeedSequence(base).generate_state(n_instances)`, and a shorter call returns a prefix of the longer stream. The eight-instance quantile run above is the proof, since its first three children were 1835504127, 1731038949 and 1320224556, the same three `generate_state(3)` produces. So `-T n_instances=3` draws exactly the first three instances a run at five would have drawn.

**The quantile count is the one that cost a run here.** Every prior quantile log is `n=1` with sample id `quantile-0`, so the comparison set is one dataset per seed. Passing `-T n_instances=8` instead produces `quantile-0` through `quantile-7`, of which exactly one is inside that set. The eight-instance run on this page is the result, and it is why the row had to be re-measured three times at one instance.

## A Second Model on LM Studio, and Two Stack Findings That Did Not Replicate

Everything in the LM Studio section above was measured on Flint. Zyphra's Zaya1.5-8B-Diffusion was loaded on the same machine and the same server on 2026-12-11, and two of the stack findings recorded above do not reproduce on it. That is the reason this section exists: the earlier measurements stand as taken, and the discrepancies are recorded rather than resolved, because resolving them means re-measuring Flint.

| | |
| --- | --- |
| Machine | the same Mac Mini, 48 GB unified memory |
| Server | LM Studio on the same host and port as before, so `MACMINI_BASE_URL` needed no change |
| Model | `Zyphra/ZAYA1.5-8B-Diffusion-GGUF`, `Q4_K_M`, Apache 2.0, GGUF arch tag `zaya1` |
| Shape | 8.8B total and 1.3B active per token, 40 layers, 16 experts per layer at top-1 routing, plus 0.67B of diffusion draft heads for a 9.5B checkpoint |
| Attention | compressed convolutional attention, 2 KV heads at head dimension 128, no sliding-window layers stated |
| Context | declares 131,072, and **loaded at 8,192 until the load said otherwise** |
| Inspect model string | `openai-api/macmini/zaya1.5-8b-diffusion` |

Shape figures come from the model card rather than from the served file. The KV figure below is the one number on that card that can be checked against itself, and it is consistent: 40 layers times 2 KV heads times 128 head dimension times 2 for K and V times 2 bytes is exactly 40,960 bytes per token.

### The Diffusion Decoding Does Not Run Here

The feature in the model's name is the one thing about it that is inert on this machine. Zyphra's GGUF card states that these files run in autoregressive mode and that diffusion multi-token decoding is not yet supported in their llama.cpp; the self-speculative scheme, which verifies 7 drafted tokens and drafts the next 7 per forward pass for a claimed speedup of up to 2.1x, needs the vLLM `zaya` images.

Decode measured 94 to 99 tok/s across three probes, which is plain autoregressive decoding and is fast for the file size because only 1.3B of 8.8B parameters are active per token, not because anything is being drafted. Any throughput comparison with the rows above should be read as a 1.3B-active model against Flint's 2.5B-active and gemma's 4B-active, with the model's name set aside.

### The 8,192 Default Is Not a Flint Quirk

`loaded_context_length` read **8,192** against a `max_context_length` of 131,072 on first load, which is the second independent confirmation of the trap recorded for Flint. LM Studio's native `GET /api/v0/models` reports both fields and is the cheapest way to catch it, since the OpenAI-compatible `/v1/models` reports neither.

At 8,192 this model cannot run the suite, and not by a small margin. Archived local completions reach 46k to 231k tokens of context across 23 to 338 model calls, while this model spent 695 reasoning tokens deciding how many files were in a three-line directory listing. The sharpest demonstration is a single request at `max_tokens 16384` against the 8,192 window: it returned 8,157 completion tokens, **all** of them reasoning, zero visible content, `finish_reason` of `length`, in 87 seconds. A context cap turns an ordinary turn into a turn that produces nothing, and a run of those is indistinguishable from the stall the detector in `pereval/_stall.py` was built to catch.

Memory is not what sets the window here, and it is not close. KV is 40 KiB per token, so the full 131,072 costs 5.0 GiB against 5.6 GiB of `Q4_K_M` weights and 0.4 MiB of convolution state, about **10.6 GiB** against the 40,960 MB `iogpu.wired_limit_mb`. This is the first local candidate whose entire declared window costs under a quarter of the budget, so the window was loaded at 131,072 and no smaller figure was considered. The card's own llama.cpp suggestion of `-c 32768` is for general use and is too small for this suite.

### The Overflow Control Disagreed With the Overflow Behaviour

The machine's Context Overflow Policy read **Truncate Middle** throughout, and the server rejected every over-window request anyway:

| Prompt tokens | Against `n_ctx` 131,072 | Result |
| --- | --- | --- |
| 117,602 | 0.90x | 200, served intact |
| 128,488 | 0.98x | 200, served intact |
| 131,457 | 1.003x | 400 `exceed_context_size_error` |
| 152,242 | 1.16x | 400 |
| 159,168 | 1.21x | 400 |
| 167,093 | 1.27x | 400 |

385 tokens past the window is enough to draw a hard error, so there is no soft band in which history is quietly dropped, and `prompt_tokens` on the two passing calls came back matching exactly what was sent. This is the safe behaviour that [Overflow Truncated Silently Until the Policy Changed](#overflow-truncated-silently-until-the-policy-changed) had to be configured for on 2026-11-18, arriving with the control set to the dangerous value.

Why the two disagree is unknown. The candidates are that the control governs the LM Studio chat UI rather than the server path, that it is a per-model load setting whose displayed value reset on the new load while the effective value persisted, or that an update changed the API path to reject unconditionally. Distinguishing them would mean reading LM Studio's version history and changes nothing operationally, so it was not pursued. **The control was left alone**, because the risk is asymmetric: if rejection is already in force the change is a no-op, and if it is not, the change would move the machine from the safe behaviour to the dangerous one on the authority of a label just shown to be unreliable.

The practical consequence is that the convention of firing one over-window request immediately before each sweep and recording the response in the transcript is now load-bearing rather than belt-and-braces. The label cannot be trusted and the policy still does not appear in an eval log.

### This Model Does Get a Prefix Cache

[There Is No Prefix Cache, and Every Turn Pays for the Whole Conversation](#there-is-no-prefix-cache-and-every-turn-pays-for-the-whole-conversation) does not reproduce here. Six calls, in the order sent:

| Call | Prompt tokens | Secs |
| --- | --- | --- |
| A, fresh | 88,122 | 91.0 |
| A, immediate repeat | 88,122 | **1.1** |
| A, repeated again | 88,122 | **0.7** |
| A plus 9,787 | 97,909 | 21.0 |
| plus 9,776 | 107,685 | 22.9 |
| plus 9,767 | 117,452 | 25.0 |

An 88,122-token prompt re-served in 1.1 seconds has nothing left to prefill. The three growth steps then cost a near-constant 21 to 25 seconds while total context rises from 98k to 117k, so a turn's cost tracks its own increment and not the whole conversation. Total prefill over an agent loop is therefore linear in call count on this model, where the Flint measurement made it quadratic.

**The cache holds one sequence, and the eviction is what proves the mechanism.** An earlier five-call sequence reads as a contradiction until the order is taken into account:

| Call | Prompt tokens | Secs | Slot held, going in |
| --- | --- | --- | --- |
| A, fresh | 107,668 | 130.8 | nothing |
| B, A plus 14,669 | 122,337 | 37.1 | **A** |
| C, a different prefix | 107,672 | 131.5 | B |
| A again | 107,668 | 131.1 | C |
| B again | 122,337 | 37.1 | **A** |

Every fast call is one whose prefix the immediately preceding call had computed, and every slow call had the slot overwritten in between. The slow repeat of A is not counter-evidence to the cache, it is C evicting it. Confidence high that a prefix cache exists and that it evicts, moderate that it holds exactly one sequence, since only single-slot behaviour was probed.

**Dividing total prompt tokens by elapsed time is not a prefill rate, and reading it as one is how this was nearly missed.** Fresh prefill is quadratic in its own length, because the new tokens attend to everything ahead of them. Fresh prompts of 88,122, 107,668 and 117,602 tokens took 91.0, 130.8 and 155.3 seconds, time ratios of 1.44 and 1.70 against length-squared ratios of 1.50 and 1.79. The apparent split between a slow regime near 820 tok/s and a fast one near 3,300 tok/s was an artifact of that metric, not two code paths. Note that the same artifact would inflate the `t = 4.3s + prompt / 4,073 tok/s` fit recorded for Flint, which is one of the things a re-measurement would have to separate.

**Measured incrementally, prefill stops being the bottleneck.** About 2.1ms per new token at 100k of context means a turn adding 2,000 tokens prefills in four or five seconds, against 7 to 85 seconds of decode at 94 to 99 tok/s for a model that emits between 695 and 8,157 reasoning tokens per turn. The constraint on this row is the model's own verbosity, not the serving stack.

### Concurrency Now Costs Rather Than Saves

A single-slot cache is coherent only while one conversation is in flight. Inspect runs samples as concurrent asyncio tasks even at `--max-connections 1`, which limits requests in flight and not samples in flight, so three instances would interleave their requests and evict each other on every turn, putting every call back on the fresh path. At 100k of context that is 131 seconds a turn against 21.

**`--max-samples 1` is therefore added to the protocol for this stack.** It is the one flag this finding changes, it argues for keeping `--max-connections 1` rather than raising it, and it cuts against the instinct to use an idle machine by adding parallelism. Moderate confidence: it follows directly from the eviction measurements above but has not been measured end to end against a three-instance run.

The flag survives and the reasoning behind it does not. Muse Glimmer retains three sequences without evicting any of them, so the single-slot premise is model-specific rather than a stack property, and `--max-samples 1` is nonetheless still right for a different reason: concurrent samples divide the context window between them. See [Concurrent Samples Share the Window, and That Cost the Flyby Column](#concurrent-samples-share-the-window-and-that-cost-the-flyby-column), where a three-sample run died at a peak of 36,443 tokens against a declared 131,072.

### What Works, And What Is Still Unmeasured

Verified end to end before any task was started, all on the 131,072 load:

| Check | Result |
| --- | --- |
| Chat completion | works, visible text in `content`, thinking in `reasoning_content` |
| Native tool calling | works, `finish_reason` of `tool_calls`, arguments well formed |
| Tool result round trip | works, continued correctly from a `role: tool` message |
| `submit` | works, chose `submit` over the other tool unprompted |
| `pereval/tasks/smoke.py` | `exact` 1.000 |
| Two-call `basic_agent` task with one tool | `includes` 1.000, 2 model calls, 6 seconds |

One of those deserves its own line, because the model card makes it a correctness requirement rather than an optimization. The card states that each assistant message's `reasoning_content` must be sent back unchanged in multi-turn tool use and that dropping it changes the conversation. Inspect does resend it: `default_reasoning_handler` in `_openai.py` returns the field in `extra_body` when the content's `internal` marker names it, and the second call's `call.request` in the eval log carries `assistant: ['content', 'reasoning_content', 'tool_calls']`. So the harness satisfies the requirement without a patch, which is worth knowing because the openrouter provider carries a separate replay path for the same problem.

Nothing about capability has been measured. The card names long-context reasoning as the model's weakest axis for its size, at 57.7% on AA-LCR against 60.5% and 64.0% for two smaller models, and this suite is long-context agentic reasoning, so a poor row is the expectation rather than a surprise.

**Sampling departs from every other row on this page, deliberately.** Zyphra specifies temperature 0.6 and top-p 0.95 and ran its own evals with thinking forced on. The local rows above used greedy decoding, which [Remaining Levers](#remaining-levers) already records as having been set wrong by default and as the cause of a migration repetition loop. The card's values are used here, so this row is not decoder-comparable with the four above it in either direction. Thinking is left on, which on llama.cpp is the default and unavoidable per request short of `enable_thinking: false` or a server-wide `--reasoning off`.

### The CECL Column Produced No Row

The first column attempted, on 2026-12-11, ran 20h53m for 46,165,791 tokens and produced nothing publishable. All three samples hit the 500-message limit, none called `submit`, and none left a `predictions.csv` in the sandbox.

| Instance | Model calls | Tool calls | `submit` | Peak prompt tokens | Input tokens |
| --- | --- | --- | --- | --- | --- |
| 0 baseline | 249 | 235 | 0 | 119,769 | 14,996,091 |
| 1 adverse | 254 | 241 | 0 | 131,063 | 14,685,574 |
| 2 benign | 249 | 237 | 0 | 129,286 | 14,771,477 |

**The numbers the scorer emitted are the no-submission penalty and must not be read as results.** On all three samples `completion`, `point_completion`, `interval_completion`, `coverage` and `mean_width` are all exactly 0.0, `ecl_regret` equals `zero_regret` to the last digit, and `winkler_regret` equals `degenerate_regret` to the last digit. A column scored this way is measuring the absence of an answer. This is the second model to be archived without a row for that reason, after [deepseek-v4.1-flash-1017](limitations.md#a-model-that-never-submits-cannot-be-measured), and the published table did not grow for it.

**The failure is not the stall this suite has seen before.** Each sample made 235 to 241 tool calls across 249 to 254 model calls, so the model was acting on nearly every turn rather than looping on the continue message. The detector added in `pereval/_stall.py` correctly did not fire on any of the three, which is its first field test and a useful negative one: a 249-call sample that never submits is not the pathology that detector exists to catch.

**Between a quarter and a third of every sample's tool calls died on malformed code**, 59 of 235, 86 of 241 and 64 of 237, almost all `SyntaxError`. The signature in the offending lines is specific and mechanical rather than a reasoning failure:

| Offending line, verbatim | Defect |
| --- | --- |
| `intercept = -0.029819389600002723decision = slope * 5 + intercept` | two statements concatenated with no newline |
| `import pandas as pd, numpy as np from sklearn.linear_model import LinearRegression` | two import statements run together on one line |
| `import pandas as pd, df = pd.read_csv('data/history.csv'); subB = df[...]` | the same missing newline, recurring |
| `hpi=-0.??? Wait forecast hpi at q1 is 0.0475; negative? Actually positive?` | deliberation prose emitted into the code field |
| `avg_pd = sub.groupby('np.round(sub['unemployment'],3))['pd'].mean()` | quote nesting |

Dropped newlines between statements account for most of them. **Whether that is the model or this llama.cpp build is not established here, and it cannot be settled on this machine.** The model has a working reasoning channel and used it heavily, 356,177 to 580,750 reasoning tokens per sample, and of 84 prose-bearing arguments examined on instance 1 only 5 contained text also present verbatim in that turn's reasoning, so this is not a parser splitting the two channels at the wrong point. That leaves the model generating broken code and a decoding defect in a day-old GGUF implementation as the live hypotheses, with the card's own note that diffusion decoding is unsupported in their llama.cpp as weak circumstantial support for the second. Separating them needs the vLLM `zaya` images, which this hardware cannot run. Low confidence either way.

**One measurement worth keeping is the context behaviour under a real agent loop.** Instance 1 peaked at 131,063 prompt tokens against the 131,072 window, nine tokens short, and no sample errored on overflow. The 500-message limit bound first on all three, so the full window was reachable in a live loop without a single `exceed_context_size_error`, which is what the stack is supposed to do and the first confirmation of it on this model at full size. A longer message limit would have hit the ceiling instead.

**An early `predictions.csv` is what the prompt asks for and is what never appeared.** The CECL instructions say to write a complete `predictions.csv` early and refine it. Instance 0 instead created `predictions.py`, then spent six later tool calls trying to read that script back, repeatedly getting an empty or missing file. The sandbox at the end held `predictions.py`, `data/forecast.csv`, `data/policy.json`, `data/pools.csv` and `data/history.csv`, and no submission. That is the same shape as the deepseek pilot, where five of six samples never wrote the file either, on a different model, a different provider and a different task.

## A Third Model on LM Studio, and the First Local Row Above Every Other Local Row

Meta's Muse Glimmer 30B was loaded on the same machine and server on 2026-12-12 and ran the full suite over the following day. It is the best behaved local model tested: it completes every column, it submits on 23 of its 24 instances, and its mean rank of 9.88 is 1.74 ranks ahead of Flint, which held the best local row until now.

| | |
| --- | --- |
| Machine | the same Mac Mini, 48 GB unified memory |
| Server | LM Studio on the same host and port, so `MACMINI_BASE_URL` needed no change |
| Model | `meta/muse-glimmer`, `Q4_K_M`, Apache 2.0, GGUF arch tag `muse-glimmer`, LM Studio `type` of `vlm` |
| Shape | dense, 52 layers, 6,656 hidden, 19,968 intermediate, 202,048 vocab, 32 query heads and 2 KV heads at head dimension 128, logit softcapping at 20.0 |
| Attention | 39 sliding-window layers at window 2,048 and 13 full-attention layers, in a repeating three-sliding-then-one-full pattern |
| Context | declares 131,072, which is also `max_position_embeddings`, and **loaded at 8,192 until the load said otherwise** |
| Inspect model string | `openai-api/macmini/meta/muse-glimmer` |

The shape figures are read from `config.json` rather than from a model card, which matters for the section below. The checkpoint is multimodal, with a 50-layer vision encoder at hidden size 1,536 inside the published 29.6B total, so the text decoder is roughly 27.8B of it. Only `tool_use` is advertised by the server, and nothing here exercised the vision path.

### The Row

Cells are plain maxima on the archived convention, three instances per task, eight for CCAR, quantile as three paired single-instance runs on seeds 1, 2 and 3.

| Task | Cell | Rank | Column context |
| --- | --- | --- | --- |
| CCAR | 0.540 | 14 / 18 | inside the degenerate answer (0.57), outside Flint's 0.314 |
| CECL | 0.000567 | 10 / 18 | a hair better than Flint's 0.000567, which it ties at three digits and beats at twelve |
| Migration | 3.709 | 15 / 18 | worse than the degenerate answer (1.000) and than Flint's 3.121 |
| Ballistic | 332 | 18 / 18 | last in the column, 5.4x the degenerate answer (61) |
| Two-body | 0.0234 | 2 / 18 | led the column when measured; second since SubQ Savant 1.4's 0.00723 |
| Three-body | 278 | 7 / 18 | second best local after gemma's 166, inside the naive fit (332) |
| Flyby | 737 | 11 / 18 | between Nemotron-3.5-Lightning (681) and GLM-5.1 (899), outside the degenerate answer (138) |
| Quantile | 0.111 | 9 / 18 | inside Flint (0.115), the degenerate answer (0.12) and the naive baseline (0.14) |

**Mean rank 11.62**, summing to 93 over the eight columns, which places 11th of the nineteen ranked rows. It, Flint and Qwen3.8-27B are the three local rows above the naive baseline's 13.75. It tied nemotron-3-ultra exactly at 9.88 before the SubQ Savant row was added and the two now tie again at 11.62, so both of its recorded movements are changes in the field rather than in the row.

**The signature is a high ceiling with extreme within-task variance, and a maximum convention taxes that directly.** Ballistic spreads 24x across its three instances (13.5, 332, 62.0) and three-body 36.5x (278, 7.6, 197). The best instances are competitive with frontier hosted rows and the worst are catastrophic, so every cell here is set by the one draw that went wrong. This is the same shape as the Qwen row, where medians and cells tell different stories, and the gap is wider here than on any other local row.

### Two-Body Is the First Local Cell to Beat Every Hosted Row

**0.0234 was the best two-body cell in the table among ranked rows when it was measured**, ahead of Claude Opus 5.5 at 0.065 by a factor of 2.8, and behind only the oracle's 0.005. No local row had led a column before. SubQ Savant 1.4 took the column on 2026-12-17 with 0.00723, so the cell now places second; the heading above and the reading below are left as written, because what they describe is the measurement and not the standing.

The supporting diagnostics are what make it credible rather than a lucky draw. Per-instance regret is 0.0234, 0.00748 and 0.00717, so the cell is the worst of three results that are all in the same place. Coverage is **0.9496, 0.9478 and 0.9506 against a nominal 0.95** on the three instances, which is the only local row on this page to hit nominal coverage on an interval task, and `completion` is 1.0 on all three. Degenerate regret on these instances is about 2,500, so the submission is roughly five orders of magnitude better than the constant.

Read it as a correctly solved two-body problem with correctly calibrated intervals, three times over, and not as a statement about the model's standing overall, which is 10th.

### The Memory Claim I Withdrew Was Correct

An earlier pass asserted that this model's KV cost is about 13 KiB per token, on the strength of a 13-global and 39-local sliding-window layout, and concluded that memory was a non-issue. That claim was **withdrawn** rather than downgraded, because none of four researched pages corroborated the layer split. `config.json` corroborates it exactly, so the withdrawal was the error and the original claim stands.

`layer_types` is 39 `sliding_attention` and 13 `full_attention` in a repeating three-then-one pattern, confirmed against `layer_rope_theta`, which carries a zero in every fourth position. With 2 KV heads at head dimension 128 in bfloat16, each layer costs 2 x 128 x 2 x 2 = 1,024 bytes per token, so:

| Quantity | Value |
| --- | --- |
| Full-attention layers, unbounded in context | 13 x 1,024 = **13.0 KiB per token** |
| Sliding layers, capped by the 2,048 window | 39 x 1,024 x 2,048 = 81.8 MiB, constant |
| KV at the full 131,072 | **1.70 GiB** |

Against roughly 18 GB of `Q4_K_M` weights and a 40,960 MB `iogpu.wired_limit_mb`, the entire declared window costs under 5% of the budget. The claim was also settled empirically before the config was read, by serving 128,500 tokens and getting a hard rejection at 133,000, and the two agree.

The general lesson is not about this model. Withdrawing a quantitative claim because secondary sources fail to confirm it, when the primary source is one HTTP request away and decides it outright, is the wrong move. A config file beats four summaries.

### The 8,192 Default and the Cosmetic Overflow Control, Confirmed a Third Time

`loaded_context_length` read **8,192** against a `max_context_length` of 131,072 on first load. That is the third independent confirmation, after Flint and Zaya, and it is now unambiguously a property of the stack rather than a quirk of any model. The native `GET /api/v0/models` remains the only cheap way to see it.

The Context Overflow Policy likewise read a truncating value while the server hard-rejected every over-window request, which is the third confirmation of that disagreement. 128,500 tokens served intact and 133,000 drew a 400 `exceed_context_size_error`. The operational consequence is the one already recorded: no successful run on this stack can have been silently truncated, and the label cannot be trusted.

### The Prefix Cache Holds More Than One Sequence

[Concurrency Now Costs Rather Than Saves](#concurrency-now-costs-rather-than-saves) added `--max-samples 1` to the protocol on the strength of Zaya's single-slot cache and its eviction pattern. That does not reproduce here. Three disjoint sequences totalling **180,768 tokens, 1.38x the configured window**, were each re-served as sub-second cache hits when the requests were sequential, so the cache holds at least three sequences and does not evict on a single interleaved turn.

An earlier version of this measurement was suspected of being an artifact, because the first attempt's three sequences summed to 129,168 tokens, or 98.5% of the window, and could plausibly have been one contiguous allocation. Re-running at about 60k each, well past the window in total, retained all three. The suspicion is disproved and the finding stands.

Full-prompt repeats came back in 0.3 to 0.8 seconds, and cache extension costs about 5.0 ms per new token at 100k of context.

### Concurrent Samples Share the Window, and That Cost the Flyby Column

The cache finding above is about **retention across sequential requests** and says nothing about **simultaneous active context**, and conflating the two is how the flyby column was lost on its first attempt. llama.cpp divides `n_ctx` across parallel slots, so three concurrently active samples get roughly 44k each out of 131,072, not 131,072 each.

The first flyby run, at `--max-connections 3 --max-samples 3`, died with "Context size has been exceeded" at a peak of **36,443 tokens**, far below the declared window, and because the eval aborted on that sample error, the two healthy instances were discarded with it. Re-run at `--max-connections 1 --max-samples 1`, all three samples scored and nothing errored. Serialising cost 2h36m against the failed concurrent attempt's 1h28m.

**So `--max-samples 1` survives for this stack, but for a different reason than the one recorded for Zaya.** It is not about cache eviction, which does not happen here. It is that relaxing it trades per-sample context for throughput, and the trade is invisible until a task needs more context than its share. The seven columns that ran concurrently were unaffected because none of them peaked above 57,746 tokens, and because this server rejects rather than truncating, a sample that had exceeded its share would have errored loudly rather than quietly losing history. No published cell on this row is at risk from it.

### The Flyby Column Is Bounded by the Token Limit, Not by Context

Two of the three flyby instances hit the 2,500,000 token limit: instance 0 at 2,499,741 input tokens and instance 1 at 2,480,780. Instance 0 never produced a usable `predictions.csv` at all, scoring `coverage` 0.0, `mean_width` 0.0 and `completion` 0.0, with its regret falling back to exactly the degenerate 138.543.

**The cell survives this cleanly, and that is luck rather than design.** The maximum comes from instance 2, which recorded no limit and spent 2,213,684 tokens, so no capped run sets the published number. It is nonetheless a **lower bound**: had instance 0 been allowed to continue, it could only have moved the cell upward. This is a live instance of the open question about a written rule for capped runs, and on this row it resolves in the cell's favour without needing one.

What bound the column was never context. Flyby peaked at 49,481 prompt tokens, 38% of the window, while making 133, 111 and 90 model calls, the most of any task on this row. It is the only task here with a `message_limit` of 600 rather than 500, and it spent its budget on call count rather than on context depth.

### Calibration Tracks Whether the Physics Was Solved

The two-body result invites a general claim about calibration that the rest of the row refuses.

| Task | Coverage by instance | Nominal |
| --- | --- | --- |
| Two-body | 0.9496, 0.9478, 0.9506 | 0.95 |
| Quantile | 0.87, 0.84, 0.93 | reference estimator reaches 0.84 |
| Three-body | 0.700, 0.970, 0.639 | 0.95 |
| CCAR | 0.39 to 0.92 | 0.95 |
| Ballistic | 0.206, 0.077, 0.177 | 0.90 |
| Flyby | 0.000, 0.050, 0.012 | 0.90 |

Coverage is excellent where the model solved the problem and near zero where it did not, with three-body instance 1 reaching **0.970** and the flyby collapsing to 0.021 on average. The correct reading is not that this model is well calibrated but that its intervals are honest about a solution it actually has and worthless about one it does not, which is the behaviour you would want and is not what the two-body headline alone implies. On quantile it is the first local row to cover at or above the reference estimator on all three draws, against Flint's 0.380, 0.540 and 0.730.

[Calibration is the second](#remaining-levers) recorded coverage collapse as near-universal across local rows with gemma's three-body as the sole exception. That generalisation now has a second and much larger exception, and it is task-shaped rather than model-shaped.

### The Code Is Clean, Which Is Why the Agent Loop Terminates

Across the whole row, **15 of 1,976 tool calls returned a syntax or indentation error, 0.76%**. Zaya's abandoned CECL run failed 59 of 235, 86 of 241 and 64 of 237 on the same measure, between 25% and 36%, so the rate differs by a factor of 33 to 47 on the same serving stack and the same llama.cpp. Whatever produced Zaya's dropped newlines, it is not this build.

That is the proximate reason this row exists at all. `basic_agent` terminates only on a `submit` tool call, and the two models archived without rows, deepseek-v4.1-flash-1017 and Zaya, both failed by never reaching one. This model submitted on **23 of 24 instances**, the exception being the token-capped flyby instance 0. The full row cost 42,816,925 tokens and about 22 hours of wall clock across ten runs.

Other runtime errors were unremarkable in both rate and kind: 20 `ValueError`, 16 `NameError`, 13 `KeyError` and 6 `TypeError` across the same 1,976 calls.

### ATEM Tool Calling Works, and Reasoning Effort Is a System Prompt Line

Native tool calling works, including the ATEM XML form, which parses correctly here and therefore dates this llama.cpp build as recent enough. The trace goes to `reasoning_content` with the answer in `content`, and a tight `max_tokens` returns empty `content` with a `finish_reason` of `stop`, which is documented in the vLLM recipe and was observed twice before it was understood. Reading that as a broken chat template was the first mistake made on this model.

**Reasoning effort is not an API field.** It is a system prompt line of the form `Reasoning strength: <low|medium|high|xhigh>`, which LM Studio exposes as a chat-template field defaulting to `high`. Measured directly, the knob reaches the model: no system line produced 828 reasoning tokens on a fixed prompt, against 230 at `low`, 960 at `high` and 781 at `xhigh`, so the default this row ran under sits closest to `xhigh`. Turning it down to buy wall clock is available and was not used, because the recipe states that `high` or `xhigh` is what coding and agentic tasks need, and because it would break decoder comparability.

An earlier reading of the run's reasoning volume as "270 to 427 tokens per call, so it may be at low effort" was wrong, and wrong in an instructive way: the per-call distribution is bimodal with a median of 0 and a p90 between 1,101 and 1,432, so the mean described neither mode.

### Decode Is Slow, Prefill Is the Worst on the Table, and Neither Bound the Run

| Measurement | Value |
| --- | --- |
| Decode, single stream | 16.3 tok/s median, 16.1 worst |
| Decode, three concurrent | 33.0 tok/s aggregate, 1.99x, 11.0 per stream |
| Cold prefill | 263 to 318 tok/s over eight measurements |
| Cache extension at 100k | about 5.0 ms per new token |
| Effective harness throughput | 24.2 tok/s on ballistic, 25.5 on three-body |

**Cold prefill of 263 to 318 tok/s is the worst figure on this page**, against OptiQ's 374, Flint's 1,491 and gemma's 2,100, and it declines with length as quadratic attention predicts. It was expected to dominate and it did not. Effective harness throughput, output tokens over wall duration, is the **best of any local row measured**, which is what actually predicts suite cost, and it made an initial projection of 2.5 to 5.8 days far too pessimistic: the remaining seven columns took 16h22m.

The reconciliation is the prefix cache. A row whose turns are served from cache pays its quadratic prefill once per conversation rather than once per turn, so a bad cold number and a good effective number are consistent. The same caution recorded for Zaya applies with more force here, since dividing total prompt tokens by elapsed time on this model would report a prefill rate an order of magnitude above any genuinely cold measurement.

**Sampling is Meta's recommendation and is byte-identical to the gemma row's.** Temperature 1.0, top-p 0.95, top-k 64, no penalties, and the card says explicitly not to run it greedy. That makes this the one local row that is decoder-comparable with an existing local row, where the Zaya row is comparable with none. The settings live in `configs/muse-glimmer.yaml`, because Inspect's OpenAI-compatible provider forwards temperature and top-p natively and silently drops top-k, which has to ride in `extra_body`. An early throughput probe passed `top_k` inside `extra_body` on a raw HTTP call, where that convention means nothing and the value was dropped, which was harmless for a timing test and would not have been for a scored one.

## A Fourth Model on LM Studio, and the First Local Row in the Top Three

Qwen3.8-27B was loaded on the same machine and server on 2026-12-14 and took twelve days to produce a row, almost all of that lost to memory failures rather than spent on the tasks. It is the strongest local row measured by a wide margin: mean rank **4.62** against Muse-Glimmer-30B's 11.62, placing 3rd of the nineteen ranked rows behind Claude Opus 5.5 and minimax-m3.1-flash and ahead of Kimi K3. No local row had previously reached the top half of the table.

| | |
| --- | --- |
| Machine | the same Mac Mini, 48 GB unified memory |
| Server | LM Studio on the same host and port |
| Model | `qwen3.8-27b`, MLX 4-bit from `mlx-community`, served over the MLX path rather than GGUF, LM Studio `type` of `vlm` |
| Shape | dense, 64 layers, 5,120 hidden, 17,408 intermediate, 248,320 vocab, 24 query heads and 4 KV heads at head dimension 256 |
| Attention | 48 linear-attention layers and 16 full-attention layers, `full_attention_interval` of 4, so three linear then one full, repeating |
| Context | declares 262,144, which is also `max_position_embeddings`, and **loaded at 8,192 until the load said otherwise** |
| Decoder | temperature 1.0, top-p 0.95, top-k 20 in `extra_body`, `--max-tokens 16384` |
| Inspect model string | `openai-api/macmini/qwen3.8-27b` |

The shape figures are read from `config.json` under `text_config`, not from a model card. The checkpoint is multimodal and LM Studio types it `vlm`, which costs it KV cache quantization for the reason given below; nothing here exercised the vision path.

### The Row

Cells are plain maxima on the archived convention, three instances per task, eight for CCAR, quantile as three paired single-instance runs on seeds 1, 2 and 3.

| Task | Cell | Rank | Column context |
| --- | --- | --- | --- |
| CCAR | 0.117 | 6 / 19 | between gpt-6-luna (0.117) and Kimi K3 (0.12), inside the degenerate answer (0.57) |
| CECL | 0.00000427 | 2 / 19 | second only to Claude Opus 5.5 (0.0000028), ahead of SubQ Savant 1.4 (0.0000045) |
| Migration | 0.569 | 6 / 19 | between mimo-v2.5 (0.556) and deepseek-v4-flash-0731 (0.625), inside the naive baseline (0.765) |
| Ballistic | 9.0 | 3 / 19 | behind minimax-m3.1-flash (4.3) and Claude Opus 5.5 (4.9), ahead of GLM-5.1 (12.2) |
| Two-body | 0.0379 | 3 / 19 | behind SubQ Savant 1.4 (0.00723) and Muse-Glimmer-30B (0.0234), ahead of Claude Opus 5.5 (0.065) |
| Three-body | 267 | 5 / 19 | behind gemma-4-26B-A4B (166), inside the naive fit (332) |
| Flyby | 343 | 5 / 19 | between mimo-v2.5 (292) and minimax-m3.1-flash (361), outside the degenerate answer (138) |
| Quantile | 0.0835 | 7 / 19 | 0.00005 behind Claude Opus 5.5's 0.083, ahead of nemotron-3-ultra (0.099) |

**Mean rank 4.62**, summing to 37 over the eight columns. **No cell falls below 7th in its column**, and no other local row has more than one cell in the top seven: Muse-Glimmer-30B has its two-body, gemma its three-body, Nemotron-3.5-Lightning its quantile, and Flint and Qwen3.6-35B-A3B have none. The CECL cell is the second time a local row has placed second in a column, after Muse-Glimmer-30B's two-body.

**The signature is the opposite of Muse-Glimmer-30B's.** Where that row pairs a high ceiling with 24x within-task variance, this one is consistent: its column ranks run 2 to 7 with no extreme at either end, and it submitted on all 29 instances of the published row at `completion` 1.0. That consistency is what makes its aggregate position mean something, and it is also why adding it [lowered the suite's effective dimensionality](limitations.md#the-overall-rank-depends-on-the-task-mix) from 3.14 to 2.96: a row that is uniformly good strengthens the first principal component rather than diversifying the field.

### The Memory Ceiling Is a Band, Not a Threshold

This is the dominant finding of the row and it cost more time than every other problem on this page combined. Eight samples died with a fatal Metal out-of-memory, at peak prompts of **198,259, 203,162, 204,811, 213,814, 222,496, 223,918, 244,836 and 251,792** tokens. Five samples succeeded *above* the lowest of those figures, topping out at **261,641**.

The overlap is not marginal. Three-body instance 2 died three times, at 213,814, 244,836 and 223,918, then completed on the fourth attempt at **260,572**, which is 15,736 tokens above its own highest fatal peak. Quantile seed 2 died at 251,792 and then succeeded at **216,914**, 34,878 tokens lower. In both cases nothing about the configuration changed between attempts.

So the failure tracks allocator state rather than a token count, and the practical consequence is that **retrying an identical configuration is a strategy rather than a hope**. Three-body instance 2 took four attempts and quantile seed 2 took four runs across eight days, and both landed.

### The Wired Memory Limit Moved the Band Without Creating a Threshold

`sudo sysctl iogpu.wired_limit_mb=40960` on a 48 GB machine raises the cap on what the GPU may wire, from a macOS default of roughly 36 GB. It is an operating-system allocation cap rather than an inference parameter, so it is not a measurement deviation, and **it does not survive a reboot**.

Under the default, deaths clustered at 198,259, 198,489, 203,162 and 204,811 and nothing above 200,000 had ever completed. The 198,489 is the one death of the nine that reached the client as a bare "model has crashed" 400 rather than as the traceback, which is the same event seen from the other side of the socket. Under 40,960 MB, deaths run 213,814 to 251,792 and successes reach 260,572 and 261,641. The band moved up by roughly 10,000 to 50,000 tokens and the overlap remained, which is why the fragmentation hypothesis that prompted two clean reboots is not supported: a ceiling that varies within a single process is not explained by stale allocation from previous ones.

Going further was declined. Six GB for macOS on a 48 GB machine that has already thrown a `watchdog timeout: no checkins from watchdogd in 94 seconds` kernel panic trades a recoverable error for an unrecoverable one.

### Two Distinct MLX Faults, Only One of Them Fatal

They are easy to confuse because both report `Insufficient Memory (00000008:kIOGPUCommandBufferCallbackErrorOutOfMemory)`.

**Fatal**, on the generation path, kills the sample:

```
batch_generator.py", line 806, in prompt_step
    mx.eval([c.state for c in self.prompt_cache])
```

**Not fatal**, on the background cache-writer thread:

```
cache_io_thread.py", line 139, in _run ... blob_store.py", line 103, in put
    mx.save_safetensors(buffer, arrays, safetensor_metadata)
```

The second logs as "Failed to commit pending prompt cache save" and the run continues, because the save path is best-effort by construction. It is not free: `mx.save_safetensors` needs a buffer roughly the size of the cache it is persisting, so the save briefly needs close to double the cache's footprint, and when it fails the next turn re-prefills a prompt the server already held. On one three-body run the turn cadence went from 2 to 11 minutes before the first such error to 55 and 71 minutes after it. Confidence that lost cache reuse is the main driver of that slowdown rather than prompt growth alone: moderate.

### `state=loaded` Is Not a Liveness Signal

After a fatal exception LM Studio latches the traceback and replays it as a **sticky HTTP 400 in about 33 milliseconds to every request**, including a four-token `"hi"`, while continuing to report `state=loaded` at `loaded_context_length` 262,144. Only an eject and reload clears it. A reboot is not needed and the sysctl survives.

Any health check that polls `/v1/models` or reads `state` therefore passes against a server that cannot generate a single token. The retry scripts here gate on a real completion returning 200 at a context at or above 245,760 instead, and that gate caught the latched state three times and a dead server eleven more, each time without launching a run that was certain to fail.

The same distinction matters for progress monitoring: Inspect writes a sample's events to the `.eval` file only when the sample ends, so a working run and a hung one look identical on disk, and `docker exec <container> ls -lat /workspace` is the only cheap progress signal.

### KV Cache Quantization Is Refused for This Model

The obvious lever against a KV-bound ceiling is quantizing the cache, and it is unavailable here. LM Studio routes `qwen3_5` with `"type": "vlm"` through the batched-vision path, which returns:

> the mlx-vlm batched vision path does not support KV cache quantization yet

That is mlx-engine issues #381 and #286, and it applies regardless of the group-size strategy or the `start quantizing when ctx reaches this length` threshold in the interface, since the refusal happens before any of those are consulted. The same model served as a GGUF under llama.cpp would have `--cache-type-k/v`, which is one reason a second serving stack for the same weights is worth having.

### The 600-Second Client Timeout Turns a Working Run Into a Zero

The first migration attempt scored `completion 0.0` on instance 1 after running the full 24-hour limit, with 104 model calls and a peak of 210,285 tokens. The sample did not crash and did not run out of context. Twenty six of its calls returned a timeout at exactly 600 seconds.

That is `DEFAULT_TIMEOUT = httpx.Timeout(timeout=600, connect=5.0)` at `openai/_constants.py:9`. On a machine where a single turn at 200,000 tokens of context routinely takes longer than ten minutes, the SDK default is below the task's natural turn length, and the resulting failure looks like a model that cannot finish rather than a client that hung up.

**The only knob that reaches it is `-M client_timeout=3600`**, which the OpenAI-compatible provider passes to the client constructor (`openai_compatible.py:71,125-126,149-151`). `--timeout` is the wrong one: at `openai.py:667` `config.timeout` feeds `model_retry_config`, the retry budget, not the HTTP client. The rerun with `client_timeout=3600` completed instance 1 in 6.97 hours with 0 of 84 calls timing out, and every published cell in this row carries that argument in its log's `model_args`.

### Calibration Tracks Whether the Task Was Solved

Coverage holds where the model has a solution and collapses where it does not, and the split is sharp:

| holds | | collapses | |
| --- | --- | --- | --- |
| Two-body | 0.9526, 0.9494, 0.9645 | CCAR | **0.7061** on the cell-setting instance |
| Quantile | 0.95, 0.88, 0.84 | Ballistic | **0.5128** |
| CECL | 0.9508, 0.9491, 0.8930 | Flyby | **0.4976** |
| | | Three-body | **0.2015** |

In all four collapsing columns **the cell is set by the lowest-coverage instance, not by the worst point estimate**, and in the three where coverage holds it is not. Three-body instance 2 is the extreme: mae 15.8 with intervals 21.5 wide and one truth in five inside a 95% interval. Flyby instance 2 is worse in a different way, scoring 343 where the degenerate constant on that same instance scores 107.8, so the submission did active harm.

This makes the row the second exception to the generalisation under [Remaining Levers](#remaining-levers) that coverage collapses on every interval-scored task for local models, and it is a different shape of exception from Muse-Glimmer-30B's. That row covers nominally on two-body and quantile and collapses to 0.021 on the flyby; this one covers nominally on two-body, quantile and CECL and degrades gradually in proportion to how far the task is from solved.

### It Did Not Recover the Flyby Physics

The flyby cell of 343 places 5th, and 5th in that column means least bad rather than solved. None of the three instances attempted orbit determination to a conclusion. `sinh` appears zero times across all three transcripts. Instance 0 engaged most heavily, mentioning Kepler 43 times, and then wrote:

> honestly, the most robust route is: forget physical interpretation; go for statistical/empirical modeling

and submitted Fourier series. Instance 1 reached the correct structural insight unprompted, that the three angles lie on a one-dimensional curve driven by a single degree of freedom, concluded that no closed form existed, and built a fifteen-model ensemble. Instance 2 never mentioned Kepler at all and adopted a bounded oscillation that predicts the elevation returning through +24 degrees by day 638, which an unbound flyby cannot do.

For contrast, Claude Opus 5.5 fits the observer's heliocentric orbit from the first angle, then solves six target elements through the line-of-sight vector, carrying both branches with `H = H - (e*sinh(H) - H - M)/(e*cosh(H) - 1)`, and returns e = 1.8257 with residuals at the noise floor in 23 turns. The ladder across the table is full recovery under 1, partial recovery 10 to 50, none 300 and up.

### Half the Elapsed Time Produced Nothing

| | |
| --- | --- |
| Published row | 29 instances, 1,463 model calls, 123.6M prompt tokens, 3.0M completion tokens, **127.6 hours** of sample wall clock |
| Lost to fatal memory faults | 10 samples, **92.8 hours** |
| Lost to the client timeout | one sample at the full 24-hour limit, plus the 3.4-hour sibling discarded with it, **27.4 hours** |

So roughly 120 hours of machine time produced nothing against 128 hours that produced the row, over twelve days from 2026-12-14 to 2026-12-26. The prompt-to-completion ratio of 41 to 1 is the agent loop re-sending a growing conversation each turn, and it is why the context ceiling binds here and not on a chat workload.

None of that is a cost in the sense the hosted rows have one: the hardware is bought, the electricity is negligible and nothing here had a deadline. It is recorded because it is the honest answer to how long a local row takes on a machine at the edge of its memory, and because the retry discipline it forced, a real-completion health gate and up to four attempts per instance, is what eventually produced all eight columns.

### Decode Is the Slowest Measured, and It Was Never the Constraint

| | |
| --- | --- |
| Decode | **11.7 tok/s**, 1,200 tokens in 102.3 seconds |
| Cold prefill | **461 tok/s** at 9,375 tokens |
| Effective harness throughput | 6.5 output tok/s over sample wall clock |

Decode at 11.7 tok/s is **the slowest of any local row measured**, below Muse-Glimmer-30B's 16.3, OptiQ's 14 and a fifth of gemma's 74. Cold prefill at 461 tok/s is mid-table, between OptiQ's 374 and Flint's 1,491 and above Muse-Glimmer-30B's 263 to 318. Neither number bounded the suite. Memory did, and after memory the per-sample clock came closest: three instances ran past twelve hours and quantile seed 3 finished at 21.13 hours against a 24-hour limit, so one slower draw on that seed would have been truncated rather than scored.

## Remaining Levers

The gap is no longer context, and the fix was never a better model. One server flag moved the measured ceiling from 89,601 tokens to past 298,658, which settles six of the eight tasks outright, so for those the levers that remain are all about the scores. CCAR, migration and CECL are not settled. CCAR and migration reached 216,198 and 231,531 tokens, 72% and 78% of a ceiling that is itself optimistic, and migration crashed the server at that figure and again at 199,374. CECL is the worst of the three and the best measured: eight of its samples have crashed the server between 147,973 and 212,734 tokens, and the two draws that completed the column did so by taking 5 and 11 model calls rather than by surviving a long path ([detail](#the-cecl-column-cost-sixty-nine-hours-of-crashes-and-then-twenty-five-minutes)).

**Sampling is the first lever, and it was set wrong by default.** See [The Decoder Settings](#the-decoder-settings-and-where-they-differ-between-the-rows). Greedy decoding is what put the migration agent into a repetition loop, and it is also the reason the local rows are not strictly comparable with the hosted ones.

**Calibration is the second, and nothing here says it is cheap.** Coverage is the component that collapses, on every task where an interval is scored, on four of the six local models tested. Muse-Glimmer-30B and Qwen3.8-27B are the two exceptions. Qwen3.8-27B holds coverage where the task is tractable and loses it where the task is not, covering 0.9494 to 0.9645 across the three two-body instances and 0.84 to 0.95 across the three quantile seeds, while the instance that sets each of its ballistic, CCAR, flyby and three-body cells covers 0.5128, 0.7061, 0.4976 and 0.2015. Muse-Glimmer-30B is the older exception and a large one, covering 0.9496, 0.9478 and 0.9506 against a nominal 0.95 on two-body and at or above the reference estimator on all three quantile draws, while collapsing to 0.021 on the flyby ([detail](#calibration-tracks-whether-the-physics-was-solved)); before it the sole exception was gemma's three-body cell at coverage 0.900. Flint's row is the sharpest case: the sample that sets each of its four orbital and ballistic cells covers 0.100, 0.000, 0.092 and 0.025 against a nominal 0.95 or 0.90. The point estimates stay in a credible range while the intervals are narrow and misplaced, which is a prompting and scoring-feedback problem as much as a model one. Nothing in the serving setup touches it.

**More memory is no longer on the list.** The ceiling turned out to be transient prefill workspace rather than a persistent allocation, so buying RAM buys a smaller multiple of what a flag already gave for free. Moderate confidence: the mechanism is inferred from a 16.8 GiB residual and from the response to `--prefill-step-size`, not from an allocator trace.

**Cutting context demand is still available and still a harness change.** The agent loop's context is dominated by accumulated tool output, so trimming or summarizing it would move every task at once, and it would change what the archived columns mean. That makes it a change to the harness rather than to the serving setup, and out of scope here.

## Candidates Still To Test

Tested so far, all 4-bit on the same 48 GB machine, the first four under `mlx_lm.server` and the last three under LM Studio:

| Model | Ceiling at step 2048 | Weights | Decode | Prefill at 10k | Cells |
| --- | --- | --- | --- | --- | --- |
| Qwen3.6-35B-A3B-4bit-DWQ | 113k observed | 19.5 GB | 41 tok/s | 2,453 tok/s | four tasks, one an upper bound |
| Qwen3.6-27B-OptiQ | 39,744 to 49,744 | 20.4 GB | 14 tok/s | 374 tok/s | none, screened out on the ceiling |
| Gemma 4 26B A4B QAT | 89,601 to 99,601 | 15.6 GB | 74 tok/s | 2,100 tok/s | all eight tasks |
| NVIDIA Nemotron 3.5 Lightning 30B A3B | 136,305 reached, not probed | 17.8 GB | not measured | not measured | all eight tasks |
| Flint 39.8B A2.5B, GGUF | 260,722 served, no failure | about 24 GB | 71 tok/s | 1,491 tok/s | all eight columns, on convention |
| Zaya1.5-8B-Diffusion, GGUF | 131,063 reached in a live loop | 5.6 GB | 94 to 99 tok/s | see note | none, no row |
| Muse Glimmer 30B, GGUF | 128,500 served, 133,000 refused | about 18 GB | 16.3 tok/s | 263 to 318 tok/s | all eight columns, on convention |
| Qwen3.8-27B, MLX | 261,641 served, 198,259 killed a run | 16.1 GB | 11.7 tok/s | 461 tok/s | all eight columns, on convention |

The Flint row's ceiling is not comparable to the four above it. Those are `--prefill-step-size 2048` figures on `mlx_lm.server`, where the setting was the binding constraint; Flint is served by llama.cpp, which has no such setting, and its figure is the largest prompt a growing conversation served without failing. Its decode and prefill numbers are single probes at short context, and its apparent prefill rate rises to 3,819 tok/s at 260k for the reason given under [The Ceiling Is the Configured Window, Not the Memory](#the-ceiling-is-the-configured-window-not-the-memory).

The Zaya row's ceiling cells are not comparable with any row above it either, and its prefill cell is deliberately empty. Its two figures are the largest prompt served and the smallest refused, 2,969 tokens apart, which brackets the configured window rather than probing a failure point: nothing died, because 131,072 costs 10.6 GB of the 48 and the server rejects anything past it. No single prefill number is honest for it, because fresh prefill is quadratic in length and an extending prompt is served from a prefix cache, so the two differ by more than a factor of six on the same machine. The figures are under [This Model Does Get a Prefix Cache](#this-model-does-get-a-prefix-cache). Its decode rate is also the only one on this table that is not what the model's name implies, for the reason under [The Diffusion Decoding Does Not Run Here](#the-diffusion-decoding-does-not-run-here).

**The Qwen3.8-27B row's ceiling cell is two numbers because there is no single one.** Its entries are the largest prompt a sample carried to completion and the smallest that killed one, and unlike every other row on this table those two are in the wrong order: the band overlaps by 63,382 tokens, and five samples completed above the figure that killed the lowest failure ([detail](#the-memory-ceiling-is-a-band-not-a-threshold)). Its weight figure is the published repository size of `mlx-community/Qwen3.8-27B-4bit` rather than a resident measurement, and both of its throughput numbers are single probes taken on an idle server after the row was finished, so they describe the model rather than the conditions the suite ran under.

The Nemotron row is the one entry whose serving numbers are missing, and they are missing for a reason worth recording: its weights were reclaimed before anyone thought to probe it, so filling those three cells now means re-downloading 17.8 GB and restarting the server on a machine that is running another row. The ceiling figure given is not a probe but the largest context the agent loop actually reached, on migration instance 0, which is a floor on the ceiling rather than a measurement of it. The screening question those columns exist to answer was in any case answered by the row itself: the model completed all eight columns without hitting a context wall.

The 27B was screened out before any task ran: the smallest ceiling of the three despite being the smallest model by parameter count, because `OptiQ` mixed precision puts it near 6 bits per weight and its KV geometry is 3.2x the 35B's per token. It is also the slowest of the three by a factor of three on decode, which is the one axis where a local model has no margin to give away.

Still queued:

- Muse Glimmer 1.5 30B, the post-training successor to the Muse Glimmer row above and byte-identical to it in `config.json` apart from `max_position_embeddings`, which makes the pair the only matched-architecture generational comparison the suite can produce
- NVIDIA Nemotron Cascade-3 30B A3B, downloaded and unrun

The thing to watch is interval coverage rather than the point estimates, because it is the component that has failed on most of the models measured across the full suite and the one a model risk function will not waive. Muse-Glimmer-30B is the first local row to pass it on any task, and it passes on two while failing the flyby outright. Flint fails on the two columns it has: its three quantile draws cover 0.380, 0.540 and 0.730 where the reference estimator on that task reaches 0.840, and its CECL cell is set by the one instance of three whose coverage falls to 0.691 against 0.950 on the benign pool.

The protocol for each: `--prefill-step-size 256 --prompt-cache-size 1` on the server, a real completion as the health check rather than `/v1/models`, and on the Inspect side `-T n_instances=3 -T seed=1 --max-tokens 16384 --max-connections 1 --max-samples 1 --token-limit 2500000 --time-limit 86400`, eight instances for CCAR, three single-instance runs at seeds 1, 2 and 3 for quantile, and a transcript saved to `runs/` per sample. Sampling goes in a `--generate-config` file, because Inspect's OpenAI provider forwards `temperature` and `top_p` but silently drops `top_k`, which has to ride in `extra_body` instead. Measure the ceiling first and report it alongside the cells, because a ceiling reached mid-suite costs a human restart and a ceiling measured first costs 15 minutes. Watch progress on `~/.local/share/inspect_ai/traces/trace-<pid>.log` rather than on the `.eval` file, for the reason given under [A Working Run and a Dead One Look Identical](#a-working-run-and-a-dead-one-look-identical).
