"""Calculator business logic module.

This module contains the core calculator logic for basic arithmetic operations.
"""

from enum import Enum
from typing import Optional


class Operation(Enum):
    """Supported arithmetic operations."""

    ADD = "add"
    SUBTRACT = "subtract"
    MULTIPLY = "multiply"
    DIVIDE = "divide"


class CalculatorError(Exception):
    """Base exception for calculator errors."""

    pass


class DivisionByZeroError(CalculatorError):
    """Exception raised when dividing by zero."""

    pass


class InvalidInputError(CalculatorError):
    """Exception raised for invalid input."""

    pass


class Calculator:
    """A calculator that performs basic arithmetic operations.

    This class handles the core calculation logic including addition,
    subtraction, multiplication, and division.

    Attributes:
        current_value: The current accumulated value of the calculator.
        previous_value: The stored value before an operation.
        operation: The currently selected operation.
        waiting_for_operand: Whether the calculator is waiting for a new operand.
    """

    def __init__(self) -> None:
        """Initialize the Calculator with default values."""
        self._current_value: float = 0.0
        self._previous_value: Optional[float] = None
        self._operation: Optional[Operation] = None
        self._waiting_for_operand: bool = False
        self._has_decimal: bool = False
        self._decimal_digits: int = 0

    @property
    def current_value(self) -> float:
        """Get the current value of the calculator.

        Returns:
            The current accumulated value.
        """
        return self._current_value

    @property
    def previous_value(self) -> Optional[float]:
        """Get the previous value stored before the current operation.

        Returns:
            The previous value, or None if no value is stored.
        """
        return self._previous_value

    @property
    def operation(self) -> Optional[Operation]:
        """Get the current operation.

        Returns:
            The current operation, or None if no operation is set.
        """
        return self._operation

    @property
    def waiting_for_operand(self) -> bool:
        """Check if the calculator is waiting for a new operand.

        Returns:
            True if waiting for a new operand, False otherwise.
        """
        return self._waiting_for_operand

    def set_value(self, value: float) -> None:
        """Set the current value of the calculator.

        Args:
            value: The value to set.

        Raises:
            InvalidInputError: If the value is not a finite number.
        """
        if not isinstance(value, (int, float)):
            raise InvalidInputError(f"Invalid value type: {type(value)}")
        if isinstance(value, float) and (value != value or value == float("inf") or value == float("-inf")):
            raise InvalidInputError("Value must be a finite number")
        self._current_value = float(value)
        self._waiting_for_operand = False

    def input_digit(self, digit: int) -> None:
        """Input a digit into the calculator.

        Args:
            digit: The digit to input (0-9).

        Raises:
            InvalidInputError: If the digit is not between 0 and 9.
        """
        if not isinstance(digit, int) or digit < 0 or digit > 9:
            raise InvalidInputError("Digit must be an integer between 0 and 9")

        if self._waiting_for_operand:
            self._current_value = float(digit)
            self._waiting_for_operand = False
            if self._has_decimal:
                self._decimal_digits = 1
        else:
            if self._has_decimal:
                self._decimal_digits += 1
                self._current_value = self._current_value + float(digit) / (10 ** self._decimal_digits)
            else:
                self._current_value = self._current_value * 10 + float(digit)

    def input_number(self, number: float) -> None:
        """Input a complete number into the calculator.

        Args:
            number: The number to input.

        Raises:
            InvalidInputError: If the number is not finite.
        """
        if isinstance(number, float) and (number != number or number == float("inf") or number == float("-inf")):
            raise InvalidInputError("Number must be a finite value")
        self._current_value = float(number)
        self._waiting_for_operand = False
        self._has_decimal = False

    def input_decimal(self) -> None:
        """Input a decimal point into the calculator.

        Raises:
            InvalidInputError: If a decimal point has already been entered.
        """
        if self._has_decimal:
            raise InvalidInputError("Decimal point already entered")
        if self._waiting_for_operand:
            self._current_value = 0.0
            self._has_decimal = True
            self._decimal_digits = 0
            self._waiting_for_operand = False
        else:
            self._has_decimal = True
            self._decimal_digits = 0

    def set_operation(self, operation: Operation) -> None:
        """Set the arithmetic operation to perform.

        Args:
            operation: The operation to perform.

        Raises:
            InvalidInputError: If the operation is None.
        """
        if operation is None:
            raise InvalidInputError("Operation cannot be None")
        self._operation = operation
        self._previous_value = self._current_value
        self._waiting_for_operand = True

    def calculate(self) -> float:
        """Perform the pending calculation.

        Returns:
            The result of the calculation.

        Raises:
            CalculatorError: If no operation is set.
            DivisionByZeroError: If dividing by zero.
        """
        if self._operation is None:
            raise CalculatorError("No operation set")

        if self._previous_value is None:
            raise CalculatorError("No previous value")

        previous = self._previous_value
        current = self._current_value

        result = self._perform_operation(previous, current, self._operation)

        self._current_value = result
        self._previous_value = None
        self._operation = None
        self._waiting_for_operand = False

        return result

    def _perform_operation(
        self,
        a: float,
        b: float,
        operation: Operation
    ) -> float:
        """Perform the specified operation on two values.

        Args:
            a: The first operand.
            b: The second operand.
            operation: The operation to perform.

        Returns:
            The result of the operation.

        Raises:
            DivisionByZeroError: If dividing by zero.
        """
        if operation == Operation.ADD:
            return a + b
        elif operation == Operation.SUBTRACT:
            return a - b
        elif operation == Operation.MULTIPLY:
            return a * b
        elif operation == Operation.DIVIDE:
            if b == 0:
                raise DivisionByZeroError("Cannot divide by zero")
            return a / b
        else:
            raise CalculatorError(f"Unknown operation: {operation}")

    def clear(self) -> None:
        """Reset the calculator to its initial state."""
        self._current_value = 0.0
        self._previous_value = None
        self._operation = None
        self._waiting_for_operand = False
        self._has_decimal = False
        self._decimal_digits = 0

    def negate(self) -> None:
        """Negate the current value."""
        self._current_value = -self._current_value

    def absolute(self) -> float:
        """Return the absolute value of the current value.

        Returns:
            The absolute value of the current value.
        """
        result = abs(self._current_value)
        self._current_value = result
        return result

    def percentage(self) -> float:
        """Calculate the percentage of the current value.

        Returns:
            The percentage value.
        """
        if self._previous_value is not None:
            result = self._previous_value * (self._current_value / 100)
        else:
            result = self._current_value / 100
        self._current_value = result
        return result

    def display_value(self) -> str:
        """Get the value to display, formatted for readability.

        Returns:
            A formatted string representation of the current value.
        """
        value = self._current_value
        if value == 0:
            return "0"
        if abs(value) >= 1e15:
            return f"{value:.6e}"
        if self._has_decimal:
            # Show with decimal point
            if value == int(value):
                return f"{int(value)}."
            formatted = f"{value:.10f}".rstrip("0")
            # Ensure there's a decimal point
            if "." not in formatted:
                formatted += "."
            return formatted
        if value == int(value) and abs(value) < 1e15:
            return str(int(value))
        # Format with limited decimal places
        formatted = f"{value:.10f}".rstrip("0").rstrip(".")
        return formatted
