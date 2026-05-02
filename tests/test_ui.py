"""UI tests for the Calculator application.

Tests cover the CalculatorWindow and DisplayLabel widgets using pytest-qt.
"""

import pytest
from PyQt6.QtWidgets import QPushButton, QLabel
from PyQt6.QtCore import Qt

from calculator.calc_window import CalculatorWindow
from calculator.widgets.display import DisplayLabel
from calculator.calculator import Operation


class TestDisplayLabel:
    """Tests for the DisplayLabel widget."""

    def test_display_initial_text(self, qtbot):
        """Test that display shows '0' initially."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        assert display.text() == "0"

    def test_display_set_value(self, qtbot):
        """Test setting display value."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        display.set_value("42")
        assert display.text() == "42"

    def test_display_clear(self, qtbot):
        """Test clearing display."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        display.set_value("123")
        display.clear_display()
        assert display.text() == "0"

    def test_display_show_error(self, qtbot):
        """Test showing error message."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        display.show_error("Error")
        assert display.text() == "Error"

    def test_display_alignment(self, qtbot):
        """Test that display is right-aligned."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        alignment = display.alignment()
        assert alignment & Qt.AlignmentFlag.AlignRight
        assert alignment & Qt.AlignmentFlag.AlignVCenter

    def test_display_object_name(self, qtbot):
        """Test that display has correct object name."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        assert display.objectName() == "display_label"

    def test_display_minimum_height(self, qtbot):
        """Test that display has minimum height."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        assert display.minimumHeight() == 60

    def test_display_font_size_adjustment(self, qtbot):
        """Test that font size adjusts for long numbers."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        display.set_value("12345678")
        # Should have a valid font set via QFont
        font = display.font()
        assert font.pointSize() > 0
        # Short text should use larger font (MAX_FONT_SIZE = 48)
        assert font.pointSize() == 48

    def test_display_font_size_for_long_text(self, qtbot):
        """Test font size adjustment for very long text."""
        display = DisplayLabel()
        qtbot.addWidget(display)
        display.set_value("12345678901234567890")
        # Long text should use smaller font
        font = display.font()
        assert font.pointSize() > 0
        # 20 chars > 16, so font_size = max(12, 48 - (20-16)*2) = max(12, 40) = 40
        assert font.pointSize() == 40


class TestCalculatorWindow:
    """Tests for the CalculatorWindow widget."""

    def test_window_created(self, qtbot):
        """Test that calculator window can be created."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        assert window is not None

    def test_window_title(self, qtbot):
        """Test that window has correct title."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        assert window.windowTitle() == "Calculator"

    def test_window_minimum_size(self, qtbot):
        """Test that window has minimum size."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        min_size = window.minimumSize()
        assert min_size.width() >= 320
        assert min_size.height() >= 480

    def test_window_object_name(self, qtbot):
        """Test that window has correct object name."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        assert window.objectName() == "calculator_window"

    def test_display_exists(self, qtbot):
        """Test that display widget exists."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")
        assert display is not None

    def test_clear_button_exists(self, qtbot):
        """Test that clear button exists."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        clear_btn = window.findChild(QPushButton, "btn_clear")
        assert clear_btn is not None

    def test_equals_button_exists(self, qtbot):
        """Test that equals button exists."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        equals_btn = window.findChild(QPushButton, "btn_equals")
        assert equals_btn is not None

    def test_digit_buttons_exist(self, qtbot):
        """Test that all digit buttons exist."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        for i in range(10):
            btn = window.findChild(QPushButton, f"btn_digit{i}")
            assert btn is not None

    def test_operation_buttons_exist(self, qtbot):
        """Test that all operation buttons exist."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        assert window.findChild(QPushButton, "btn_add") is not None
        assert window.findChild(QPushButton, "btn_subtract") is not None
        assert window.findChild(QPushButton, "btn_multiply") is not None
        assert window.findChild(QPushButton, "btn_divide") is not None

    def test_special_buttons_exist(self, qtbot):
        """Test that special function buttons exist."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        assert window.findChild(QPushButton, "btn_negate") is not None
        assert window.findChild(QPushButton, "btn_percentage") is not None
        assert window.findChild(QPushButton, "btn_decimal") is not None

    def test_initial_display_value(self, qtbot):
        """Test that initial display shows 0."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")
        assert display.text() == "0"

    def test_clear_button_resets_display(self, qtbot):
        """Test that clear button resets display to 0."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Input some values
        btn_1 = window.findChild(QPushButton, "btn_digit1")
        btn_1.click()
        assert display.text() == "1"

        # Clear
        btn_clear = window.findChild(QPushButton, "btn_clear")
        btn_clear.click()
        assert display.text() == "0"

    def test_addition_calculation(self, qtbot):
        """Test basic addition calculation."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Calculate 2 + 3 = 5
        window.findChild(QPushButton, "btn_digit2").click()
        window.findChild(QPushButton, "btn_add").click()
        window.findChild(QPushButton, "btn_digit3").click()
        window.findChild(QPushButton, "btn_equals").click()

        assert display.text() == "5"

    def test_subtraction_calculation(self, qtbot):
        """Test basic subtraction calculation."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Calculate 10 - 3 = 7
        window.findChild(QPushButton, "btn_digit1").click()
        window.findChild(QPushButton, "btn_digit0").click()
        window.findChild(QPushButton, "btn_subtract").click()
        window.findChild(QPushButton, "btn_digit3").click()
        window.findChild(QPushButton, "btn_equals").click()

        assert display.text() == "7"

    def test_multiplication_calculation(self, qtbot):
        """Test basic multiplication calculation."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Calculate 4 * 3 = 12
        window.findChild(QPushButton, "btn_digit4").click()
        window.findChild(QPushButton, "btn_multiply").click()
        window.findChild(QPushButton, "btn_digit3").click()
        window.findChild(QPushButton, "btn_equals").click()

        assert display.text() == "12"

    def test_division_calculation(self, qtbot):
        """Test basic division calculation."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Calculate 10 / 2 = 5
        window.findChild(QPushButton, "btn_digit1").click()
        window.findChild(QPushButton, "btn_digit0").click()
        window.findChild(QPushButton, "btn_divide").click()
        window.findChild(QPushButton, "btn_digit2").click()
        window.findChild(QPushButton, "btn_equals").click()

        assert display.text() == "5"

    def test_division_by_zero_shows_error(self, qtbot):
        """Test that division by zero shows error."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Calculate 10 / 0 = error
        window.findChild(QPushButton, "btn_digit1").click()
        window.findChild(QPushButton, "btn_digit0").click()
        window.findChild(QPushButton, "btn_divide").click()
        window.findChild(QPushButton, "btn_digit0").click()
        window.findChild(QPushButton, "btn_equals").click()

        assert "divide" in display.text().lower()

    def test_negate_button(self, qtbot):
        """Test negate button."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Enter 5 and negate
        window.findChild(QPushButton, "btn_digit5").click()
        window.findChild(QPushButton, "btn_negate").click()

        assert display.text() == "-5"

    def test_percentage_button(self, qtbot):
        """Test percentage button."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Enter 100 and calculate percentage
        window.findChild(QPushButton, "btn_digit1").click()
        window.findChild(QPushButton, "btn_digit0").click()
        window.findChild(QPushButton, "btn_digit0").click()
        window.findChild(QPushButton, "btn_percentage").click()

        assert display.text() == "1"

    def test_result_signal_emitted(self, qtbot):
        """Test that result_displayed signal is emitted."""
        window = CalculatorWindow()
        qtbot.addWidget(window)

        result_received = []

        def on_result(value):
            result_received.append(value)

        window.result_displayed.connect(on_result)

        # Calculate 2 + 3 = 5
        window.findChild(QPushButton, "btn_digit2").click()
        window.findChild(QPushButton, "btn_add").click()
        window.findChild(QPushButton, "btn_digit3").click()
        window.findChild(QPushButton, "btn_equals").click()

        assert len(result_received) == 1
        assert result_received[0] == 5.0

    def test_operation_signal_emitted(self, qtbot):
        """Test that operation_selected signal is emitted."""
        window = CalculatorWindow()
        qtbot.addWidget(window)

        operation_received = []

        def on_operation(op):
            operation_received.append(op)

        window.operation_selected.connect(on_operation)

        window.findChild(QPushButton, "btn_digit2").click()
        window.findChild(QPushButton, "btn_add").click()

        assert len(operation_received) == 1
        assert operation_received[0] == "add"

    def test_chained_calculation(self, qtbot):
        """Test chained calculations."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Calculate (5 - 3) = 2
        window.findChild(QPushButton, "btn_digit5").click()
        window.findChild(QPushButton, "btn_subtract").click()
        window.findChild(QPushButton, "btn_digit3").click()
        window.findChild(QPushButton, "btn_equals").click()
        assert display.text() == "2"

        # Then multiply by 2: 2 * 2 = 4
        window.findChild(QPushButton, "btn_multiply").click()
        window.findChild(QPushButton, "btn_digit2").click()
        window.findChild(QPushButton, "btn_equals").click()
        assert display.text() == "4"

    def test_decimal_input(self, qtbot):
        """Test decimal number input."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        # Enter 3.14
        window.findChild(QPushButton, "btn_digit3").click()
        window.findChild(QPushButton, "btn_decimal").click()
        window.findChild(QPushButton, "btn_digit1").click()
        window.findChild(QPushButton, "btn_digit4").click()

        assert display.text() == "3.14"

    def test_update_display_method(self, qtbot):
        """Test the update_display method."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        display = window.findChild(QLabel, "display")

        window.update_display("custom value")
        assert display.text() == "custom value"

    def test_button_sizes(self, qtbot):
        """Test that buttons have fixed sizes."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        btn = window.findChild(QPushButton, "btn_digit1")
        size = btn.size()
        assert size.height() == 56

    def test_window_layout(self, qtbot):
        """Test that window has proper layout."""
        window = CalculatorWindow()
        qtbot.addWidget(window)
        central = window.centralWidget()
        assert central is not None
        layout = central.layout()
        assert layout is not None