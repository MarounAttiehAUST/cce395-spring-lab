"""Step-response metrics."""
import numpy as np

from .config import PARAMS


class StepResponse:
    """Metrics of a simulated step response x(t)."""

    def __init__(self, t, x):
        self.t = np.asarray(t)
        self.x = np.asarray(x)

    def steady_state(self):
        """Mean of the last 5% of the response."""
        n = max(1, len(self.x) // 20)
        return float(np.mean(self.x[-n:]))

    def overshoot(self):
        """Percent overshoot."""
        peak = float(np.max(self.x))
        xss = self.steady_state()
        return (peak - xss) / xss * 100.0

    def peak_time(self):
        """Time of the first maximum, in seconds."""
        return float(self.t[int(np.argmax(self.x))])

    def settling_time(self, band=0.02):
        """Last time the response is outside the band around steady state."""
        xss = self.steady_state()
        outside = np.where(np.abs(self.x - xss) > band * abs(xss))[0]
        if len(outside) == 0:
            return 0.0
        return float(self.t[outside[-1]])


# Function interface, kept for existing callers (msd/__main__.py, tests).
def steady_state(t, x):
    return StepResponse(t, x).steady_state()


def overshoot(t, x):
    return StepResponse(t, x).overshoot()


def peak_time(t, x):
    return StepResponse(t, x).peak_time()


def settling_time(t, x, band=0.02):
    return StepResponse(t, x).settling_time(band)


def damping_for_overshoot(target_percent, p=PARAMS):
    """Damping c (N·s/m) that gives `target_percent` overshoot (% of x_ss).

    Inverts OS = 100·exp(−ζπ/√(1−ζ²)) analytically, then c = 2ζ√(k·m).
    """
    if not 0.0 < target_percent < 100.0:
        raise ValueError("target_percent must be in (0, 100)")
    L = np.log(target_percent / 100.0)
    zeta = -L / np.sqrt(np.pi**2 + L**2)
    return float(2.0 * zeta * np.sqrt(p["k"] * p["m"]))
