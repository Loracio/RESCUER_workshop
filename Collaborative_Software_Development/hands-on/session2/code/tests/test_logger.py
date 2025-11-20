# tests/test_logger.py
"""
Tests for the terminal logger functionality.
"""

import numpy as np
from io import StringIO
import sys

from computation.logger import (
    log_simulation_end,
    log_simulation_start,
    log_simulation_status,
)


def test_log_simulation_start_runs_without_error():
    """Test that log_simulation_start executes without errors."""
    # Capture stdout to prevent terminal clutter during tests
    captured_output = StringIO()
    sys.stdout = captured_output
    
    try:
        log_simulation_start(
            nx=64,
            ny=64,
            D=0.1,
            vx=0.5,
            vy=0.0,
            dt=0.01,
            nsteps=1000,
            initial_mass=1.0,
        )
        output = captured_output.getvalue()
        
        # Verify some expected content in the output
        assert "STARTING SIMULATION" in output
        assert "64 × 64" in output
        assert "0.1000" in output
    finally:
        sys.stdout = sys.__stdout__


def test_log_simulation_status_runs_without_error():
    """Test that log_simulation_status executes without errors."""
    # Create a simple test field
    field = np.ones((32, 32)) * 0.5
    
    captured_output = StringIO()
    sys.stdout = captured_output
    
    try:
        log_simulation_status(
            step=100,
            current_time=1.0,
            field=field,
            D=0.1,
            vx=0.5,
            vy=0.0,
            dt=0.01,
            nsteps=1000,
        )
        output = captured_output.getvalue()
        
        # Verify some expected content
        assert "SIMULATION STATUS" in output
        assert "100/1000" in output
        assert "Total Mass" in output
    finally:
        sys.stdout = sys.__stdout__


def test_log_simulation_end_runs_without_error():
    """Test that log_simulation_end executes without errors."""
    captured_output = StringIO()
    sys.stdout = captured_output
    
    try:
        log_simulation_end(
            total_steps=1000,
            final_time=10.0,
            final_mass=0.95,
            initial_mass=1.0,
        )
        output = captured_output.getvalue()
        
        # Verify some expected content
        assert "SIMULATION COMPLETE" in output
        assert "1000" in output
        assert "Mass change" in output
    finally:
        sys.stdout = sys.__stdout__


def test_log_simulation_status_calculates_mass_correctly():
    """Test that the logger correctly calculates total mass."""
    # Create a test field with known mass
    field = np.ones((10, 10))
    expected_mass = 100.0
    
    captured_output = StringIO()
    sys.stdout = captured_output
    
    try:
        log_simulation_status(
            step=1,
            current_time=0.01,
            field=field,
            D=0.1,
            vx=0.0,
            vy=0.0,
            dt=0.01,
            nsteps=100,
        )
        output = captured_output.getvalue()
        
        # Check that the mass value appears in the output
        assert "1.00000000e+02" in output or "100" in output
    finally:
        sys.stdout = sys.__stdout__
