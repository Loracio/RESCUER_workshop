from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Optional

import numpy as np

try:  # Optional rich dependency for pretty terminal output
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    from rich import box
except ImportError:  # fallback if rich not installed
    Console = None  # type: ignore

__all__ = ["compute_total_mass", "SimulationLogger"]


def compute_total_mass(field: np.ndarray) -> float:
    """Compute total mass (sum of all concentrations).

    Parameters
    ----------
    field : ndarray
        2D concentration field.

    Returns
    -------
    float
        Total mass (sum of all entries as float).
    """
    return float(np.sum(field))


@dataclass
class SimulationLogger:
    """Helper for periodic simulation diagnostics.

    Attributes
    ----------
    log_interval : int
        How often (in steps) to emit diagnostics.
    start_time : float
        Wall clock start time for elapsed tracking.
    console : Optional[Console]
        Rich console if available; else None (plain prints).
    last_log_step : int
        Last step logged.
    """

    log_interval: int = 0
    start_time: float = time.time()
    console: Optional[Console] = None  # type: ignore
    last_log_step: int = -1

    def __post_init__(self) -> None:  # pragma: no cover (simple initialization)
        if self.log_interval <= 0:
            raise ValueError("log_interval must be > 0 to enable logging")
        if Console is not None:
            self.console = Console(highlight=False)
        else:
            self.console = None

    # ---- Public API -----------------------------------------------------
    def maybe_log(
        self,
        step: int,
        field: np.ndarray,
        dt: float,
        D: float,
        vx: float,
        vy: float,
    ) -> None:
        """Log diagnostics if this step hits the interval boundary.

        Parameters
        ----------
        step : int
            Current simulation step.
        field : ndarray
            Current concentration field.
        dt, D, vx, vy : float
            Simulation parameters.
        """
        if step % self.log_interval != 0:
            return
        if step == self.last_log_step:  # avoid double logging same step
            return
        self.last_log_step = step

        mass = compute_total_mass(field)
        minimum = float(np.min(field))
        maximum = float(np.max(field))
        mean = float(np.mean(field))
        std = float(np.std(field))
        elapsed = time.time() - self.start_time
        sim_time = step * dt

        if self.console:
            table = Table(
                title=f"Step {step} diagnostics", box=box.SIMPLE_HEAVY)
            table.add_column("Metric", style="bold cyan")
            table.add_column("Value", style="bold magenta")

            table.add_row("mass", f"{mass:.6g}")
            table.add_row("min", f"{minimum:.3g}")
            table.add_row("max", f"{maximum:.3g}")
            table.add_row("mean", f"{mean:.6g}")
            table.add_row("std", f"{std:.6g}")
            table.add_row("sim time", f"{sim_time:.3f}s")
            table.add_row("elapsed", f"{elapsed:.2f}s")
            table.add_row("dt", f"{dt}")
            table.add_row("D", f"{D}")
            table.add_row("vx", f"{vx}")
            table.add_row("vy", f"{vy}")

            header = Text(" Simulation status ", style="bold white on blue")
            panel = Panel(
                table,
                title=header,
                border_style="blue",
                padding=(1, 2),
            )
            self.console.print(panel)
        else:
            # Plain fallback
            print(
                f"[step {step}] mass={mass:.6g} min={minimum:.3g} max={maximum:.3g} "
                f"mean={mean:.3g} std={std:.3g} sim_t={sim_time:.3f}s elapsed={elapsed:.2f}s "
                f"(dt={dt}, D={D}, vx={vx}, vy={vy})"
            )
