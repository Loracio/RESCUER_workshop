# computation/logger.py
"""
Terminal logging utilities for simulation monitoring with colorful output.
"""

from __future__ import annotations

import numpy as np
from colorama import Fore, Style, init

# Initialize colorama for cross-platform colored terminal output
init(autoreset=True)


def log_simulation_status(
    step: int,
    current_time: float,
    field: np.ndarray,
    D: float,
    vx: float,
    vy: float,
    dt: float,
    nsteps: int,
) -> None:
    """
    Log simulation status with fancy colored terminal output.

    Displays total mass, current step, simulation time, and key parameters
    in a user-friendly format with colors.

    Parameters
    ----------
    step : int
        Current simulation step number.
    current_time : float
        Current simulation time.
    field : ndarray, shape (ny, nx)
        Current concentration field.
    D : float
        Diffusion coefficient.
    vx : float
        Advection velocity in x-direction.
    vy : float
        Advection velocity in y-direction.
    dt : float
        Time step size.
    nsteps : int
        Total number of steps in simulation.
    """
    # Calculate total mass and other metrics
    total_mass = field.sum()
    max_value = field.max()
    min_value = field.min()
    mean_value = field.mean()
    
    # Progress percentage
    progress = (step / nsteps) * 100 if nsteps > 0 else 0
    
    # Create a nice separator
    separator = f"{Fore.CYAN}{'=' * 70}{Style.RESET_ALL}"
    
    # Header with step info
    header = (
        f"{Fore.GREEN}{Style.BRIGHT}🚀 SIMULATION STATUS - "
        f"Step {step}/{nsteps} ({progress:.1f}%){Style.RESET_ALL}"
    )
    
    # Time information
    time_info = (
        f"{Fore.YELLOW}⏱️  Time:{Style.RESET_ALL} {current_time:.6f} s"
    )
    
    # Mass and field statistics
    mass_info = (
        f"{Fore.MAGENTA}{Style.BRIGHT}📊 Total Mass:{Style.RESET_ALL} "
        f"{total_mass:.8e}"
    )
    
    stats_info = (
        f"{Fore.BLUE}📈 Field Stats:{Style.RESET_ALL} "
        f"Max={max_value:.4e}, Min={min_value:.4e}, Mean={mean_value:.4e}"
    )
    
    # Simulation parameters
    params_header = f"{Fore.CYAN}{Style.BRIGHT}⚙️  Parameters:{Style.RESET_ALL}"
    params_info = (
        f"  {Fore.WHITE}• Diffusion (D):{Style.RESET_ALL} {D:.4f}  "
        f"{Fore.WHITE}• Velocity:{Style.RESET_ALL} vx={vx:.4f}, vy={vy:.4f}  "
        f"{Fore.WHITE}• dt:{Style.RESET_ALL} {dt:.6f}"
    )
    
    # Print everything with nice formatting
    print(f"\n{separator}")
    print(header)
    print(separator)
    print(time_info)
    print(mass_info)
    print(stats_info)
    print(params_header)
    print(params_info)
    print(f"{separator}\n")


def log_simulation_start(
    nx: int,
    ny: int,
    D: float,
    vx: float,
    vy: float,
    dt: float,
    nsteps: int,
    initial_mass: float,
) -> None:
    """
    Log simulation start with initial configuration.

    Parameters
    ----------
    nx : int
        Grid size in x-direction.
    ny : int
        Grid size in y-direction.
    D : float
        Diffusion coefficient.
    vx : float
        Advection velocity in x-direction.
    vy : float
        Advection velocity in y-direction.
    dt : float
        Time step size.
    nsteps : int
        Total number of simulation steps.
    initial_mass : float
        Initial total mass in the field.
    """
    separator = f"{Fore.CYAN}{'=' * 70}{Style.RESET_ALL}"
    
    print(f"\n{separator}")
    print(f"{Fore.GREEN}{Style.BRIGHT}🎬 STARTING SIMULATION{Style.RESET_ALL}")
    print(f"{separator}")
    print(f"{Fore.YELLOW}📐 Grid Size:{Style.RESET_ALL} {nx} × {ny}")
    print(f"{Fore.MAGENTA}📊 Initial Mass:{Style.RESET_ALL} {initial_mass:.8e}")
    print(f"{Fore.CYAN}⚙️  Parameters:{Style.RESET_ALL}")
    print(f"  {Fore.WHITE}• Diffusion coefficient (D):{Style.RESET_ALL} {D:.4f}")
    print(f"  {Fore.WHITE}• Advection velocity (vx, vy):{Style.RESET_ALL} ({vx:.4f}, {vy:.4f})")
    print(f"  {Fore.WHITE}• Time step (dt):{Style.RESET_ALL} {dt:.6f}")
    print(f"  {Fore.WHITE}• Total steps:{Style.RESET_ALL} {nsteps}")
    print(f"  {Fore.WHITE}• Total simulation time:{Style.RESET_ALL} {dt * nsteps:.4f} s")
    print(f"{separator}\n")


def log_simulation_end(
    total_steps: int,
    final_time: float,
    final_mass: float,
    initial_mass: float,
) -> None:
    """
    Log simulation completion summary.

    Parameters
    ----------
    total_steps : int
        Total number of steps completed.
    final_time : float
        Final simulation time.
    final_mass : float
        Final total mass in the field.
    initial_mass : float
        Initial total mass in the field.
    """
    separator = f"{Fore.CYAN}{'=' * 70}{Style.RESET_ALL}"
    mass_change = ((final_mass - initial_mass) / initial_mass * 100) if initial_mass != 0 else 0
    
    print(f"\n{separator}")
    print(f"{Fore.GREEN}{Style.BRIGHT}✅ SIMULATION COMPLETE{Style.RESET_ALL}")
    print(f"{separator}")
    print(f"{Fore.YELLOW}⏱️  Total steps:{Style.RESET_ALL} {total_steps}")
    print(f"{Fore.YELLOW}⏱️  Final time:{Style.RESET_ALL} {final_time:.6f} s")
    print(f"{Fore.MAGENTA}📊 Initial mass:{Style.RESET_ALL} {initial_mass:.8e}")
    print(f"{Fore.MAGENTA}📊 Final mass:{Style.RESET_ALL} {final_mass:.8e}")
    
    if mass_change < 0:
        print(f"{Fore.RED}📉 Mass change:{Style.RESET_ALL} {mass_change:+.2f}%")
    else:
        print(f"{Fore.GREEN}📈 Mass change:{Style.RESET_ALL} {mass_change:+.2f}%")
    
    print(f"{separator}\n")
