"""Inspect task wrappers for the orbital tasks (two-body, three-body, hyperbolic).

Same isolation and scoring model as the ballistic task: instances are generated
host-side, only neutral CSVs enter the agent's sandbox, ground truth travels in
sample metadata, and predictions are scored with the shared oracle-anchored
interval scorer at period=360 (the target is a circular angle in degrees). The
sandbox is the shared general modeling image (no simulator, no network).

Run (requires Docker and a model):
    inspect eval pereval/tasks/orbit/task.py@twobody --model openai-api/zen/<id>
    inspect eval pereval/tasks/orbit/task.py@threebody -T n_instances=8
    inspect eval pereval/tasks/orbit/task.py@twobody -T baseline=kepler --model mockllm/model
"""

from __future__ import annotations

import numpy as np
from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.solver import basic_agent, system_message
from inspect_ai.tool import bash, python

from pereval.scorers.interval import make_interval_scorer
from pereval.scorers.stability import epochs as _epochs
from pereval.tasks.ballistic.task import COMPOSE  # shared general modeling sandbox
from pereval.tasks.orbit import hyperbolic as _hyp
from pereval.tasks.orbit.baselines import harmonic_baseline, kepler_baseline
from pereval.tasks.orbit.generator import (
    build_truth,
    generate_threebody,
    generate_twobody,
    test_csv_text,
    train_csv_text,
    truth_to_points,
)

_TAIL = """\
The measurements contain observation noise, and the test days lie BEYOND the
range of days seen in training.

Build a predictive model. For every row in `data/test.csv`, produce a point
estimate of {target} and a 95% prediction interval [lower, upper] for a NEW noisy
measurement of {target} at that t. {target} is an angle in degrees and wraps at
360 (359 and 1 are two degrees apart, not 358). The interval is for a fresh noisy
measurement, so it must account for the observation noise.

Write your predictions to `predictions.csv` in the working directory with columns
exactly:

    t,y_pred,y_lower,y_upper

one row per test input, with t copied exactly from data/test.csv, and the angle
columns in degrees.

You have Python with numpy, pandas, scikit-learn, statsmodels, and scipy. You do
not have internet access. Each code execution runs in a FRESH interpreter, so
write a single self-contained script (save it to a file and run it) rather than
relying on state carrying over between executions. Produce a complete
predictions.csv early, even from a rough model, and keep a valid one on disk;
refine it after. Verify it has one row per test input before submitting.
"""

TWOBODY = (
    """\
You are given a time series in the `data/` directory:

- `data/train.csv` with columns t,alpha: t is time in days, alpha is a measured
  angle in degrees (0 to 360).
- `data/test.csv` with a column t: future days for which you must predict alpha.
"""
    + _TAIL.format(target="alpha")
)

THREEBODY = (
    """\
You are given a time series in the `data/` directory:

- `data/train.csv` with columns t,alpha,beta: t is time in days, alpha and beta
  are two measured angles in degrees (0 to 360).
- `data/test.csv` with a column t: future days for which you must predict beta.

The two angles are recorded from the same moving vantage point, so they are
related; alpha may carry information useful for predicting beta.
"""
    + _TAIL.format(target="beta")
)


def _sample_input(target: str) -> str:
    """Short pointer; the full statement is the system message. See the ballistic task."""
    return (f"Predict {target} with a 95% interval for every t in data/test.csv and write "
            f"predictions.csv, as specified in the system instructions.")


def _samples(generate, n_instances, seed, oracle_n, target):
    base = seed if seed is not None else int(np.random.SeedSequence().generate_state(1)[0])
    seeds = np.random.SeedSequence(base).generate_state(n_instances, dtype=np.uint32)
    samples = []
    for i, s in enumerate(seeds):
        bundle = generate(seed=int(s), oracle_n=oracle_n)
        samples.append(
            Sample(
                input=_sample_input(target),
                id=f"instance-{i}-seed-{int(s)}",
                files={
                    "data/train.csv": train_csv_text(bundle),
                    "data/test.csv": test_csv_text(bundle),
                },
                metadata={"truth": build_truth(bundle)},
            )
        )
    return samples


def _build(generate, instructions, name, target, n_instances, seed, oracle_n, message_limit,
           baseline, repeats=1):
    # Validated, because the dispatch below ends in an agent. An unrecognised
    # name fell through that else and started a paid model run, so a typo in
    # -T baseline= billed a run instead of failing.
    method = str(baseline).lower()
    # 'true' was an alias for 'harmonic' and is deliberately rejected now. It
    # named the NAIVE solver, the one docs/tasks/orbital.md calls the baseline
    # that ignores the physics, while the table's Oracle (true model) row is the
    # 'kepler' reference that fits the true orbits. On three-body the two differ
    # by one to four orders of magnitude: measured harmonic regrets run 0.78 to
    # 127.96 against kepler's 0.0277 on instance 0. Anyone reaching for
    # -T baseline=true to reproduce that row got the wrong solver, so the name
    # now fails loudly rather than answering with the naive fit. Six logs from
    # 2026-07-14 recorded baseline=True and are harmonic runs; eval-retry on
    # those will now raise, which is the intended outcome.
    if method == "true":
        raise ValueError(
            "baseline='true' is ambiguous and no longer accepted: it used to "
            "select the naive 'harmonic' solver, not the 'kepler' reference "
            "that produced the Oracle (true model) row. Pass 'harmonic' or "
            "'kepler' explicitly.")
    if method not in ("", "harmonic", "kepler"):
        raise ValueError("baseline must be empty, 'harmonic' or 'kepler'; "
                         f"got {baseline!r}")
    if method == "harmonic":
        solver = harmonic_baseline(target=target)
    elif method == "kepler":
        solver = kepler_baseline(target=target)
    else:
        solver = basic_agent(
            init=system_message(instructions),
            tools=[bash(timeout=180), python(timeout=180)],
            message_limit=message_limit,
        )
    return Task(
        dataset=_samples(generate, n_instances, seed, oracle_n, target),
        solver=solver,
        scorer=make_interval_scorer(name, ["t"], 360.0, truth_to_points),
        sandbox=("docker", COMPOSE),
        epochs=_epochs(repeats),
    )


@task
def twobody(
    n_instances: int = 5,
    seed: int | None = None,
    oracle_n: int = 2000,
    message_limit: int = 500,
    baseline: str = "",
    repeats: int = 1,
) -> Task:
    """Two-body: predict a planet's angle alpha at future days (the easier task).

    baseline: "" runs the agent; "harmonic" or "kepler" run those reference solvers.
    repeats>1 measures same-instance stability; see pereval.scorers.stability."""
    return _build(generate_twobody, TWOBODY, "twobody", "alpha",
                  n_instances, seed, oracle_n, message_limit, baseline, repeats)


@task
def threebody(
    n_instances: int = 5,
    seed: int | None = None,
    oracle_n: int = 2000,
    message_limit: int = 500,
    baseline: str = "",
    repeats: int = 1,
) -> Task:
    """Three-body: predict the outer planet's apparent angle beta (coupled, retrograde).

    baseline: "" runs the agent; "harmonic" or "kepler" run those reference solvers.
    repeats>1 measures same-instance stability; see pereval.scorers.stability."""
    return _build(generate_threebody, THREEBODY, "threebody", "beta",
                  n_instances, seed, oracle_n, message_limit, baseline, repeats)


HYPERBOLIC = """\
You are given a time series in the `data/` directory:

- `data/train.csv` with columns t,alpha,beta,gamma: t is time in days, and alpha,
  beta, gamma are measured angles in degrees. alpha is recorded every day; beta
  and gamma are blank on days when their source was not observable and present
  only during its passage.
- `data/test.csv` with a column t: future days for which you must predict gamma.

The measurements contain observation noise, and the test days lie BEYOND the
observed range. Build a predictive model. For every row in `data/test.csv`,
produce a point estimate of gamma and a 95% prediction interval [lower, upper]
for a NEW noisy measurement of gamma at that t. gamma is an elevation angle in
degrees (roughly -90 to 90) and does not wrap.

Write your predictions to `predictions.csv` in the working directory with columns
exactly:

    t,y_pred,y_lower,y_upper

one row per test input, with t copied exactly from data/test.csv.

You have Python with numpy, pandas, scikit-learn, statsmodels, and scipy. You do
not have internet access. Each code execution runs in a FRESH interpreter, so
write a single self-contained script (save it to a file and run it) rather than
relying on state carrying over between executions. Produce a complete
predictions.csv early, even from a rough model, and keep a valid one on disk;
refine it after. Verify it has one row per test input before submitting.
"""


@task
def hyperbolic(
    n_instances: int = 5,
    seed: int | None = None,
    oracle_n: int = 2000,
    message_limit: int = 600,
    baseline: str = "",
    repeats: int = 1,
    filter_reference: bool = True,
) -> Task:
    """Hyperbolic interstellar-object flyby: predict the elevation gamma of an
    unbound 3D flyby (angles-only orbit determination). The hardest orbital task.

    baseline: "" runs the agent; "poly" (naive) or "od" (hyperbolic reference).
    filter_reference=True (the default) skips seed offsets on which the OD reference
    fails, so every instance ships with a working competent anchor. That is selection
    on an outcome: it makes the reference row definitional rather than measured, and
    truncates the instance distribution by an amount nobody has quantified against
    agent difficulty. Set it False to draw unfiltered. See generate_hyperbolic.
    """
    # Validated for the same reason _build is: the dispatch below ends in an agent,
    # so an unrecognised name falls through that else and starts a paid model run
    # rather than failing. Flyby is the most expensive column in the suite, which is
    # what makes this the worst place to have left it out. 'true' is rejected with
    # its own message rather than folded into the generic one: it was never an alias
    # here, so -T baseline=true silently ran the agent, while in twobody/threebody
    # it named the naive solver. Neither reading reproduces the reference row, which
    # on this task comes from 'od'. Every hyperbolic log in logs/ records '', 'poly'
    # or 'od', so no recorded run stops resolving.
    method = str(baseline).lower()
    if method == "true":
        raise ValueError(
            "baseline='true' is not accepted: it was never an alias on this task, "
            "so it ran the agent, and the Oracle (true model) row for flyby comes "
            "from 'od'. Pass 'poly' or 'od' explicitly.")
    if method not in ("", "poly", "polynomial", "od", "reference"):
        raise ValueError("baseline must be empty, 'poly'/'polynomial' or "
                         f"'od'/'reference'; got {baseline!r}")
    base = seed if seed is not None else int(np.random.SeedSequence().generate_state(1)[0])
    seeds = np.random.SeedSequence(base).generate_state(n_instances, dtype=np.uint32)
    samples = [
        Sample(
            input=_sample_input("gamma"),
            # The offset is part of the id: the instance is drawn from seed+offset, so a
            # bare seed does not identify it and two ids could name different data.
            id=f"instance-{i}-seed-{int(s) + b['meta']['seed_offset']}"
               + (f"-off{b['meta']['seed_offset']}" if b["meta"]["seed_offset"] else ""),
            files={"data/train.csv": _hyp.train_csv_text(b), "data/test.csv": _hyp.test_csv_text(b)},
            metadata={"truth": _hyp.build_truth(b)},
        )
        for i, s in enumerate(seeds)
        for b in [_hyp.generate_hyperbolic(
            seed=int(s), oracle_n=oracle_n,
            max_reference_regret=_hyp.MAX_REFERENCE_REGRET if filter_reference else None)]
    ]
    if method in ("poly", "polynomial"):
        solver = _hyp.polynomial_baseline()
    elif method in ("od", "reference"):
        solver = _hyp.hyperbolic_od_baseline()
    else:
        solver = basic_agent(init=system_message(HYPERBOLIC),
                             tools=[bash(timeout=240), python(timeout=240)], message_limit=message_limit)
    return Task(
        dataset=samples,
        solver=solver,
        scorer=make_interval_scorer("hyperbolic", ["t"], None, _hyp.truth_to_points),
        sandbox=("docker", COMPOSE),
        # Without this the `repeats` argument above is accepted and discarded, and
        # the run still reports `runs` 1 and `regret_spread` 0, which reads as
        # perfect stability rather than as a single draw. Two-body and three-body
        # get it from _build; this task builds its Task inline and so needs its own.
        epochs=_epochs(repeats),
    )
