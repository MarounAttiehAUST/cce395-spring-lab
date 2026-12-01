"""Run the simulation."""
import numpy as np
from scipy.integrate import solve_ivp

from .model import rhs


def simulate(p, max_step=None, dt=1e-3):
    """Simulate from rest. Returns (t, x) as numpy arrays sampled every dt seconds.

    The adaptive solver's own steps are too sparse to locate the peak or the
    settling time precisely, so the solution is reported on a uniform grid.
    """
    if not dt > 0:
        raise ValueError("dt must be positive")
    t_end = p["t_end"]
    # Uniform grid 0, dt, 2dt, ... strictly inside [0, t_end], then t_end itself.
    # Points within half a step of t_end are dropped so the grid never runs past
    # t_end (solve_ivp rejects that) and never has a near-duplicate last sample.
    grid = np.arange(int(np.floor(t_end / dt)) + 1) * dt
    t_eval = np.append(grid[grid < t_end - 0.5 * dt], t_end)
    kwargs = {"rtol": 1e-8, "atol": 1e-10, "t_eval": t_eval}
    if max_step is not None:
        kwargs["max_step"] = max_step
    sol = solve_ivp(lambda t, y: rhs(t, y, p), [0.0, t_end], [0.0, 0.0], **kwargs)
    return sol.t, sol.y[0]


def simulate_euler(p, dt):
    """Forward Euler, for comparison only."""
    n = int(round(p["t_end"] / dt))
    t = np.linspace(0.0, n * dt, n + 1)
    x = np.zeros(n + 1)
    v = 0.0
    for i in range(n):
        dx, dv = rhs(t[i], [x[i], v], p)
        x[i + 1] = x[i] + dt * dx
        v = v + dt * dv
    return t, x
