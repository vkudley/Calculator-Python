"""Main calculator window for the PyQt6 application.

This module provides the main calculator window with buttons and display.
"""

from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QGridLayout,
)
from PyQt6.QtCore import Qt, pyqtSignal

from calculator.calculator import Calculator, Operation
from calculator.widgets.display import DisplayLabel


class CalculatorWindow(QMainWindow):
    """Main window for the calculator application.

    This class creates the calculator UI with a display and button grid
    for basic arithmetic operations.

    Signals:
        result_displayed: Emitted when a new result is displayed.
        operation_selected: Emitted when an operation is selected.
    """

    result_displayed = pyqtSignal(float)
    operation_selected = pyqtSignal(str)

    def __init__(self) -> None:
        """Initialize the CalculatorWindow."""
        super().__init__()
        self._calculator = Calculator()
        self._initialize_ui()
        self._connect_signals()

    def _initialize_ui(self) -> None:
        """Set up the user interface."""
        self.setWindowTitle("Calculator")
        self.setMinimumSize(320, 480)
        self.setObjectName("calculator_window")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(8, 8, 8, 8)
        main_layout.setSpacing(6)

        self._display = DisplayLabel()
        self._display.setObjectName("display")
        main_layout.addWidget(self._display)

        button_layout = QGridLayout()
        button_layout.setSpacing(4)

        buttons = [
            ("C", 1, 0, "clear"),
            ("±", 1, 1, "negate"),
            ("%", 1, 2, "percentage"),
            ("÷", 1, 3, "divide"),
            ("7", 2, 0, "digit7"),
            ("8", 2, 1, "digit8"),
            ("9", 2, 2, "digit9"),
            ("×", 2, 3, "multiply"),
            ("4", 3, 0, "digit4"),
            ("5", 3, 1, "digit5"),
            ("6", 3, 2, "digit6"),
            ("-", 3, 3, "subtract"),
            ("1", 4, 0, "digit1"),
            ("2", 4, 1, "digit2"),
            ("3", 4, 2, "digit3"),
            ("+", 4, 3, "add"),
            ("0", 5, 0, "digit0"),
            ("00", 5, 1, "digit00"),
            (".", 5, 2, "decimal"),
            ("=", 5, 3, "equals"),
        ]

        for text, row, col, action in buttons:
            btn = QPushButton(text)
            btn.setObjectName(f"btn_{action}")
            btn.setFixedSize(64, 56)
            btn.setStyleSheet(self._get_button_style(action))
            button_layout.addWidget(btn, row, col)

        main_layout.addLayout(button_layout)

    def _get_button_style(self, action: str) -> str:
        """Get the stylesheet for a button based on its action.

        Args:
            action: The action type of the button.

        Returns:
            The CSS stylesheet string for the button.
        """
        if action in ("clear", "negate", "percentage"):
            return (
                "QPushButton {"
                "    background-color: #555555;"
                "    color: #f0f0f0;"
                "    border: 1px solid #444444;"
                "    border-radius: 8px;"
                "    padding: 8px;"
                "    font-size: 18px;"
                "    font-weight: bold;"
                "}"
                "QPushButton:hover {"
                "    background-color: #666666;"
                "}"
                "QPushButton:pressed {"
                "    background-color: #444444;"
                "}"
            )
        elif action in ("add", "subtract", "multiply", "divide"):
            return (
                "QPushButton {"
                "    background-color: #777777;"
                "    color: #f0f0f0;"
                "    border: 1px solid #666666;"
                "    border-radius: 8px;"
                "    padding: 8px;"
                "    font-size: 22px;"
                "    font-weight: bold;"
                "}"
                "QPushButton:hover {"
                "    background-color: #888888;"
                "}"
                "QPushButton:pressed {"
                "    background-color: #666666;"
                "}"
            )
        elif action == "equals":
            return (
                "QPushButton {"
                "    background-color: #4a90d9;"
                "    color: white;"
                "    border: 1px solid #3a7bc8;"
                "    border-radius: 8px;"
                "    padding: 8px;"
                "    font-size: 22px;"
                "    font-weight: bold;"
                "}"
                "QPushButton:hover {"
                "    background-color: #5a9fe9;"
                "}"
                "QPushButton:pressed {"
                "    background-color: #3a7bc8;"
                "}"
            )
        else:
            return (
                "QPushButton {"
                "    background-color: #3a3a3a;"
                "    color: #f0f0f0;"
                "    border: 1px solid #2a2a2a;"
                "    border-radius: 8px;"
                "    padding: 8px;"
                "    font-size: 20px;"
                "    font-weight: bold;"
                "}"
                "QPushButton:hover {"
                "    background-color: #4a4a4a;"
                "}"
                "QPushButton:pressed {"
                "    background-color: #2a2a2a;"
                "}"
            )

    def _connect_signals(self) -> None:
        """Connect button signals to handler methods."""
        self.findChild(QPushButton, "btn_clear").clicked.connect(self._clear)
        self.findChild(QPushButton, "btn_negate").clicked.connect(self._negate)
        self.findChild(QPushButton, "btn_percentage").clicked.connect(self._percentage)
        self.findChild(QPushButton, "btn_add").clicked.connect(lambda: self._set_operation(Operation.ADD))
        self.findChild(QPushButton, "btn_subtract").clicked.connect(lambda: self._set_operation(Operation.SUBTRACT))
        self.findChild(QPushButton, "btn_multiply").clicked.connect(lambda: self._set_operation(Operation.MULTIPLY))
        self.findChild(QPushButton, "btn_divide").clicked.connect(lambda: self._set_operation(Operation.DIVIDE))
        self.findChild(QPushButton, "btn_equals").clicked.connect(self._calculate)
        self.findChild(QPushButton, "btn_digit0").clicked.connect(lambda: self._input_digit(0))
        self.findChild(QPushButton, "btn_digit1").clicked.connect(lambda: self._input_digit(1))
        self.findChild(QPushButton, "btn_digit2").clicked.connect(lambda: self._input_digit(2))
        self.findChild(QPushButton, "btn_digit3").clicked.connect(lambda: self._input_digit(3))
        self.findChild(QPushButton, "btn_digit4").clicked.connect(lambda: self._input_digit(4))
        self.findChild(QPushButton, "btn_digit5").clicked.connect(lambda: self._input_digit(5))
        self.findChild(QPushButton, "btn_digit6").clicked.connect(lambda: self._input_digit(6))
        self.findChild(QPushButton, "btn_digit7").clicked.connect(lambda: self._input_digit(7))
        self.findChild(QPushButton, "btn_digit8").clicked.connect(lambda: self._input_digit(8))
        self.findChild(QPushButton, "btn_digit9").clicked.connect(lambda: self._input_digit(9))
        self.findChild(QPushButton, "btn_decimal").clicked.connect(self._input_decimal)

    def _input_digit(self, digit: int) -> None:
        """Handle digit button press.

        Args:
            digit: The digit that was pressed.
        """
        try:
            self._calculator.input_digit(digit)
            self._display.set_value(self._calculator.display_value())
        except Exception as e:
            self._display.show_error(str(e))

    def _input_decimal(self) -> None:
        """Handle decimal point button press."""
        try:
            self._calculator.input_decimal()
            self._display.set_value(self._calculator.display_value())
        except Exception as e:
            self._display.show_error(str(e))

    def _set_operation(self, operation: Operation) -> None:
        """Set the arithmetic operation.

        Args:
            operation: The operation to perform.
        """
        try:
            self._calculator.set_operation(operation)
            self._calculator._has_decimal = False
            self.operation_selected.emit(operation.value)
            self._display.set_value(self._calculator.display_value())
        except Exception as e:
            self._display.show_error(str(e))

    def _calculate(self) -> None:
        """Perform the calculation."""
        try:
            result = self._calculator.calculate()
            self._display.set_value(self._calculator.display_value())
            self.result_displayed.emit(result)
        except Exception as e:
            self._display.show_error(str(e))

    def _clear(self) -> None:
        """Clear the calculator."""
        self._calculator.clear()
        self._display.clear_display()

    def _negate(self) -> None:
        """Negate the current value."""
        try:
            self._calculator.negate()
            self._display.set_value(self._calculator.display_value())
        except Exception as e:
            self._display.show_error(str(e))

    def _percentage(self) -> None:
        """Calculate percentage."""
        try:
            self._calculator.percentage()
            self._display.set_value(self._calculator.display_value())
        except Exception as e:
            self._display.show_error(str(e))

    def update_display(self, value: str) -> None:
        """Update the display with a value.

        Args:
            value: The value to display.
        """
        self._display.set_value(value)