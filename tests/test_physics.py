"""Expected values come from MODEL.md (hand calculation), never from the simulation."""
import pytest

from msd.analysis import damping_for_overshoot, overshoot, peak_time, settling_time, steady_state
from msd.config import PARAMS
from msd.model import rhs
from msd.sim import simulate


@pytest.fixture(scope="module")
def response():
    return simulate(PARAMS)


def test_A1_rest_acceleration():
    # At rest, the only force is F, so a = F / m.
    assert rhs(0.0, [0.0, 0.0], PARAMS)[1] == pytest.approx(1.0)


def test_A2_steady_state(response):
    t, x = response
    assert steady_state(t, x) == pytest.approx(0.25, abs=0.002)


def test_A3_overshoot(response):
    t, x = response
    assert overshoot(t, x) == pytest.approx(52.7, abs=0.5)


def test_A4_peak_time(response):
    t, x = response
    assert peak_time(t, x) == pytest.approx(1.603, abs=0.005)


def test_A5_settling_time(response):
    t, x = response
    assert settling_time(t, x) == pytest.approx(9.80, abs=0.10)


def test_A6_convergence():
    t1, x1 = simulate(PARAMS, max_step=0.001)
    t2, x2 = simulate(PARAMS, max_step=0.0005)
    assert overshoot(t1, x1) == pytest.approx(overshoot(t2, x2), abs=0.05)


@pytest.mark.parametrize("dt", [0.003, 0.1 / 3, 7.0])
def test_simulate_grid_any_dt(dt):
    # Regression: a dt that doesn't divide t_end used to put a sample past t_end.
    t, _ = simulate(PARAMS, dt=dt)
    assert t[0] == 0.0 and t[-1] == PARAMS["t_end"]


def test_simulate_rejects_bad_dt():
    with pytest.raises(ValueError):
        simulate(PARAMS, dt=0.0)


def test_A7_damping_for_overshoot():
    # Inverse of the overshoot formula in MODEL.md: 10 % -> c = 2.365 N*s/m.
    assert damping_for_overshoot(10.0) == pytest.approx(2.365, abs=0.01)
