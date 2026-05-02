"""Pytest fixtures for the Calculator test suite."""

import pytest

from calculator.calculator import Calculator, Operation


@pytest.fixture
def calculator():
    """Create a fresh Calculator instance for each test.

    Returns:
        A new Calculator instance with default values.
    """
    calc = Calculator()
    calc.clear()
    return calc


@pytest.fixture
def calculator_with_value(calculator):
    """Create a Calculator with an initial value set.

    Args:
        calculator: The base calculator fixture.

    Returns:
        A Calculator with current_value set to 10.0.
    """
    calculator.set_value(10.0)
    return calculator


@pytest.fixture
def calculator_with_operation(calculator):
    """Create a Calculator with an operation set.

    Args:
        calculator: The base calculator fixture.

    Returns:
        A Calculator with previous_value=20.0 and operation=ADD.
    """
    calculator.set_value(20.0)
    calculator.set_operation(Operation.ADD)
    return calculator