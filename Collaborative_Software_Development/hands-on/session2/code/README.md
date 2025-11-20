# Workshop 4 Collaboration Code

Small 2D advection–diffusion toy model for the **Collaborative Work on Research Code** workshop.

It is intentionally simple but realistic enough to practice:

- Git branches, forks, and pull requests
- Code review on a numerical code
- Basic testing with `pytest`

## Structure

```
code/
  computation/
    __init__.py
    solver.py        # numerical core (advection–diffusion step, boundary)
    io_utils.py      # config + CSV I/O
    plotting.py      # Matplotlib plotting helper
    logger.py        # terminal logging with colored output
    run.py           # CLI entry point
  tests/
    __init__.py
    test_solver.py   # simple numerical sanity checks
    test_logger.py   # tests for terminal logging
  configs/
    base_config.csv  # simulation parameters
    make_ics.py      # initial condition generator
  requirements.txt
  README.md
 ```
## How to run

First, generate the desired initial condition in `test/make_ics` with the command:

```bash
python configs/make_ics.py
```

Then run the code using
```bash
python -m computation.run --config configs/base_config.csv --ic configs/base_ic.csv
```

## New Feature: Terminal Logging

The simulation now includes fancy colored terminal output that displays simulation progress in real-time!

### Usage

Control logging with the `--log-interval` flag:

```bash
# Log every 100 steps (default)
python -m computation.run --config configs/base_config.csv --ic configs/base_ic.csv --log-interval 100

# Log every 500 steps
python -m computation.run --config configs/base_config.csv --ic configs/base_ic.csv --log-interval 500

# Disable logging (set to 0 or a very large number)
python -m computation.run --config configs/base_config.csv --ic configs/base_ic.csv --log-interval 0
```

### What's Logged

The terminal logger displays:
- 🎬 **Simulation start**: Initial configuration and parameters
- 🚀 **Progress updates**: At each log interval, showing:
  - Current step and progress percentage
  - Simulation time
  - Total mass (to monitor conservation)
  - Field statistics (max, min, mean values)
  - Simulation parameters (D, vx, vy, dt)
- ✅ **Simulation end**: Final summary with mass conservation info

All output is color-coded for easy reading with emoji icons for visual appeal!




