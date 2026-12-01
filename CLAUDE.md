# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A mass-spring-damper step-response simulator (`m·x'' + c·x' + k·x = F`) for the CCE 395 / MTE 395 Claude Code lab. Per the README, **some tests fail on purpose**: the lab exercise is finding out why. Don't fix failing tests by editing the tests or `MODEL.md`. When asked to explain failures, diagnose them before changing code.

## Commands

```bash
python -m venv .venv && .venv\Scripts\activate   # Windows (source .venv/bin/activate on macOS/Linux)
python -m pip install -r requirements.txt         # numpy, scipy, matplotlib, pytest

python -m pytest -q                                          # all tests
python -m pytest -q tests/test_physics.py::test_A3_overshoot # single test
python -m msd run [--out results]                            # print metrics, write step.csv (+ step.png if matplotlib)
```

There is no build or lint step.

## Architecture

The pipeline is `config.PARAMS` → `model.rhs` → `sim.simulate` → `analysis.*`. `__main__.py` and the tests both wire these stages together.

- `msd/config.py`: `PARAMS` dict (m, c, k, F, t_end). Must match `MODEL.md`.
- `msd/model.py`: `rhs(t, y, p)` returns `[v, a]` for state `[x, v]`.
- `msd/sim.py`: `simulate(p, max_step=None)` uses adaptive `solve_ivp` (rtol 1e-8). With no `max_step`/`t_eval`, it returns only the solver's own steps, which are spaced far apart. Any metric taken from samples (peak time, settling time) is only as precise as that spacing. `simulate_euler` is for comparison only.
- `msd/analysis.py`: metrics computed from `(t, x)` arrays. `steady_state` is the mean of the last 5 % of samples; the other metrics are measured relative to it.

## Rules from MODEL.md

- `MODEL.md` is the source of truth for parameters, definitions and expected values: overshoot as a % of x_ss, a **2 %** settling band, and peak time 1.603 s.
- Never change expected values in tests. They come from `MODEL.md`, never from running the simulation.
- Results must not change when the time step is halved (see `test_A6_convergence`).
