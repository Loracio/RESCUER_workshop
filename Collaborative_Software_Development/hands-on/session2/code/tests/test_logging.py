import numpy as np
import re

from computation.logging_utils import compute_total_mass, SimulationLogger


def test_compute_total_mass():
    field = np.array([[1.0, 2.0], [3.0, 4.0]])
    assert compute_total_mass(field) == 10.0


def test_simulation_logger_interval(monkeypatch, capsys):
    # Force plain output by simulating rich missing (if rich installed this will still work)
    logger = SimulationLogger(log_interval=2)

    # Small field
    field = np.zeros((4, 4))
    field[1, 1] = 1.0

    # Step 0 should log
    logger.maybe_log(step=0, field=field, dt=0.1, D=0.01, vx=0.5, vy=0.0)
    out = capsys.readouterr().out
    assert "step 0" in out or "Step 0" in out

    # Step 1 should NOT log
    logger.maybe_log(step=1, field=field, dt=0.1, D=0.01, vx=0.5, vy=0.0)
    out = capsys.readouterr().out
    assert out == ""  # no new output

    # Step 2 should log again
    logger.maybe_log(step=2, field=field, dt=0.1, D=0.01, vx=0.5, vy=0.0)
    out = capsys.readouterr().out
    assert re.search(r"step 2|Step 2", out)
