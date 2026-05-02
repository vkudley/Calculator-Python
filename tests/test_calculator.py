"""Unit tests for the Calculator business logic module.

Tests cover all arithmetic operations, error handling, and edge cases.
"""

import pytest
from calculator.calculator import (
    Calculator,
    CalculatorError,
    DivisionByZeroError,
    InvalidInputError,
    Operation,
)


class TestCalculatorInit:
    """Tests for Calculator initialization."""

    def test_initial_current_value(self, calculator):
        """Test that initial current value is 0.0."""
        assert calculator.current_value == 0.0

    def test_initial_previous_value(self, calculator):
        """Test that initial previous value is None."""
        assert calculator.previous_value is None

    def test_initial_operation(self, calculator):
        """Test that initial operation is None."""
        assert calculator.operation is None

    def test_initial_waiting_for_operand(self, calculator):
        """Test that initial waiting_for_operand is False."""
        assert calculator.waiting_for_operand is False


class TestCalculatorSetOperation:
    """Tests for setting operations."""

    def test_set_add_operation(self, calculator):
        """Test setting ADD operation."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.ADD)
        assert calculator.operation == Operation.ADD
        assert calculator.previous_value == 5.0
        assert calculator.waiting_for_operand is True

    def test_set_subtract_operation(self, calculator):
        """Test setting SUBTRACT operation."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.SUBTRACT)
        assert calculator.operation == Operation.SUBTRACT

    def test_set_multiply_operation(self, calculator):
        """Test setting MULTIPLY operation."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.MULTIPLY)
        assert calculator.operation == Operation.MULTIPLY

    def test_set_divide_operation(self, calculator):
        """Test setting DIVIDE operation."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.DIVIDE)
        assert calculator.operation == Operation.DIVIDE

    def test_set_operation_none_raises(self, calculator):
        """Test that setting None operation raises InvalidInputError."""
        with pytest.raises(InvalidInputError):
            calculator.set_operation(None)


class TestCalculatorAddition:
    """Tests for addition operation."""

    def test_add_positive_numbers(self, calculator):
        """Test adding positive numbers."""
        calculator.set_value(2.0)
        calculator.set_operation(Operation.ADD)
        calculator.input_number(3.0)
        result = calculator.calculate()
        assert result == 5.0

    def test_add_negative_numbers(self, calculator):
        """Test adding negative numbers."""
        calculator.set_value(-2.0)
        calculator.set_operation(Operation.ADD)
        calculator.input_number(-3.0)
        result = calculator.calculate()
        assert result == -5.0

    def test_add_zero(self, calculator):
        """Test adding zero."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.ADD)
        calculator.input_number(0.0)
        result = calculator.calculate()
        assert result == 5.0

    def test_add_large_numbers(self, calculator):
        """Test adding large numbers."""
        calculator.set_value(1e10)
        calculator.set_operation(Operation.ADD)
        calculator.input_number(1e10)
        result = calculator.calculate()
        assert result == 2e10


class TestCalculatorSubtraction:
    """Tests for subtraction operation."""

    def test_subtract_positive(self, calculator):
        """Test subtracting positive numbers."""
        calculator.set_value(10.0)
        calculator.set_operation(Operation.SUBTRACT)
        calculator.input_number(3.0)
        result = calculator.calculate()
        assert result == 7.0

    def test_subtract_negative_result(self, calculator):
        """Test subtraction resulting in negative."""
        calculator.set_value(3.0)
        calculator.set_operation(Operation.SUBTRACT)
        calculator.input_number(10.0)
        result = calculator.calculate()
        assert result == -7.0

    def test_subtract_zero(self, calculator):
        """Test subtracting zero."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.SUBTRACT)
        calculator.input_number(0.0)
        result = calculator.calculate()
        assert result == 5.0


class TestCalculatorMultiplication:
    """Tests for multiplication operation."""

    def test_multiply_positive(self, calculator):
        """Test multiplying positive numbers."""
        calculator.set_value(4.0)
        calculator.set_operation(Operation.MULTIPLY)
        calculator.input_number(3.0)
        result = calculator.calculate()
        assert result == 12.0

    def test_multiply_by_zero(self, calculator):
        """Test multiplying by zero."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.MULTIPLY)
        calculator.input_number(0.0)
        result = calculator.calculate()
        assert result == 0.0

    def test_multiply_negative(self, calculator):
        """Test multiplying negative numbers."""
        calculator.set_value(-4.0)
        calculator.set_operation(Operation.MULTIPLY)
        calculator.input_number(-3.0)
        result = calculator.calculate()
        assert result == 12.0

    def test_multiply_fraction(self, calculator):
        """Test multiplying fractions."""
        calculator.set_value(0.5)
        calculator.set_operation(Operation.MULTIPLY)
        calculator.input_number(2.0)
        result = calculator.calculate()
        assert result == 1.0


class TestCalculatorDivision:
    """Tests for division operation."""

    def test_divide_even(self, calculator):
        """Test even division."""
        calculator.set_value(10.0)
        calculator.set_operation(Operation.DIVIDE)
        calculator.input_number(2.0)
        result = calculator.calculate()
        assert result == 5.0

    def test_divide_with_remainder(self, calculator):
        """Test division with remainder."""
        calculator.set_value(10.0)
        calculator.set_operation(Operation.DIVIDE)
        calculator.input_number(3.0)
        result = calculator.calculate()
        assert abs(result - 3.3333333333) < 1e-10

    def test_divide_by_zero(self, calculator):
        """Test division by zero raises DivisionByZeroError."""
        calculator.set_value(10.0)
        calculator.set_operation(Operation.DIVIDE)
        calculator.input_number(0.0)
        with pytest.raises(DivisionByZeroError):
            calculator.calculate()

    def test_divide_negative(self, calculator):
        """Test dividing negative by positive."""
        calculator.set_value(-10.0)
        calculator.set_operation(Operation.DIVIDE)
        calculator.input_number(2.0)
        result = calculator.calculate()
        assert result == -5.0


class TestCalculatorCalculate:
    """Tests for calculate method."""

    def test_calculate_no_operation(self, calculator):
        """Test calculate without operation raises error."""
        with pytest.raises(CalculatorError):
            calculator.calculate()

    def test_calculate_resets_state(self, calculator):
        """Test that calculate resets operation and previous value."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.ADD)
        calculator.input_number(3.0)
        calculator.calculate()
        assert calculator.operation is None
        assert calculator.previous_value is None
        assert calculator.waiting_for_operand is False

    def test_chained_calculations(self, calculator):
        """Test chained calculations."""
        calculator.set_value(10.0)
        calculator.set_operation(Operation.SUBTRACT)
        calculator.input_number(3.0)
        calculator.calculate()
        assert calculator.current_value == 7.0

        calculator.set_operation(Operation.MULTIPLY)
        calculator.input_number(2.0)
        result = calculator.calculate()
        assert result == 14.0


class TestCalculatorInput:
    """Tests for input methods."""

    def test_input_digit(self, calculator):
        """Test inputting a single digit."""
        calculator.input_digit(5)
        assert calculator.current_value == 5.0

    def test_input_multiple_digits(self, calculator):
        """Test inputting multiple digits."""
        calculator.input_digit(1)
        calculator.input_digit(2)
        calculator.input_digit(3)
        assert calculator.current_value == 123.0

    def test_input_digit_after_operation(self, calculator):
        """Test inputting digit after operation starts new value."""
        calculator.set_value(5.0)
        calculator.set_operation(Operation.ADD)
        calculator.input_digit(3)
        assert calculator.current_value == 3.0

    def test_input_invalid_digit_negative(self, calculator):
        """Test inputting negative digit raises error."""
        with pytest.raises(InvalidInputError):
            calculator.input_digit(-1)

    def test_input_invalid_digit_too_large(self, calculator):
        """Test inputting digit > 9 raises error."""
        with pytest.raises(InvalidInputError):
            calculator.input_digit(10)

    def test_input_number(self, calculator):
        """Test inputting a complete number."""
        calculator.input_number(42.5)
        assert calculator.current_value == 42.5

    def test_input_invalid_number_inf(self, calculator):
        """Test inputting infinity raises error."""
        with pytest.raises(InvalidInputError):
            calculator.input_number(float("inf"))

    def test_input_invalid_number_nan(self, calculator):
        """Test inputting NaN raises error."""
        with pytest.raises(InvalidInputError):
            calculator.input_number(float("nan"))

    def test_set_value(self, calculator):
        """Test setting a value directly."""
        calculator.set_value(100.0)
        assert calculator.current_value == 100.0

    def test_set_value_invalid_type(self, calculator):
        """Test setting invalid type raises error."""
        with pytest.raises(InvalidInputError):
            calculator.set_value("not a number")


class TestCalculatorClear:
    """Tests for clear method."""

    def test_clear_resets_current_value(self, calculator):
        """Test clear resets current value to 0."""
        calculator.set_value(42.0)
        calculator.clear()
        assert calculator.current_value == 0.0

    def test_clear_resets_previous_value(self, calculator):
        """Test clear resets previous value to None."""
        calculator.set_value(42.0)
        calculator.set_operation(Operation.ADD)
        calculator.clear()
        assert calculator.previous_value is None

    def test_clear_resets_operation(self, calculator):
        """Test clear resets operation to None."""
        calculator.set_value(42.0)
        calculator.set_operation(Operation.ADD)
        calculator.clear()
        assert calculator.operation is None

    def test_clear_resets_waiting_flag(self, calculator):
        """Test clear resets waiting_for_operand to False."""
        calculator.set_value(42.0)
        calculator.set_operation(Operation.ADD)
        calculator.clear()
        assert calculator.waiting_for_operand is False


class TestCalculatorNegate:
    """Tests for negate method."""

    def test_negate_positive(self, calculator):
        """Test negating positive number."""
        calculator.set_value(5.0)
        calculator.negate()
        assert calculator.current_value == -5.0

    def test_negate_negative(self, calculator):
        """Test negating negative number."""
        calculator.set_value(-5.0)
        calculator.negate()
        assert calculator.current_value == 5.0

    def test_negate_zero(self, calculator):
        """Test negating zero."""
        calculator.set_value(0.0)
        calculator.negate()
        assert calculator.current_value == 0.0


class TestCalculatorAbsolute:
    """Tests for absolute method."""

    def test_absolute_positive(self, calculator):
        """Test absolute of positive number."""
        calculator.set_value(5.0)
        result = calculator.absolute()
        assert result == 5.0
        assert calculator.current_value == 5.0

    def test_absolute_negative(self, calculator):
        """Test absolute of negative number."""
        calculator.set_value(-5.0)
        result = calculator.absolute()
        assert result == 5.0

    def test_absolute_zero(self, calculator):
        """Test absolute of zero."""
        calculator.set_value(0.0)
        result = calculator.absolute()
        assert result == 0.0


class TestCalculatorPercentage:
    """Tests for percentage method."""

    def test_percentage_with_previous(self, calculator):
        """Test percentage with previous value set."""
        calculator.set_value(200.0)
        calculator.set_operation(Operation.ADD)
        calculator.input_number(10.0)
        result = calculator.percentage()
        assert result == 20.0

    def test_percentage_without_previous(self, calculator):
        """Test percentage without previous value."""
        calculator.set_value(100.0)
        result = calculator.percentage()
        assert result == 1.0


class TestCalculatorDisplayValue:
    """Tests for display_value method."""

    def test_display_zero(self, calculator):
        """Test display of zero."""
        calculator.set_value(0.0)
        assert calculator.display_value() == "0"

    def test_display_integer(self, calculator):
        """Test display of integer value."""
        calculator.set_value(42.0)
        assert calculator.display_value() == "42"

    def test_display_negative(self, calculator):
        """Test display of negative value."""
        calculator.set_value(-42.0)
        assert calculator.display_value() == "-42"

    def test_display_decimal(self, calculator):
        """Test display of decimal value."""
        calculator.set_value(3.14)
        assert calculator.display_value() == "3.14"

    def test_display_very_large(self, calculator):
        """Test display of very large number."""
        calculator.set_value(1e16)
        assert "e" in calculator.display_value()

    def test_display_small_decimal(self, calculator):
        """Test display of small decimal."""
        calculator.set_value(0.001)
        assert calculator.display_value() == "0.001"