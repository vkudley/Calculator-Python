"""Display widget for the calculator.

This module provides the display widget that shows the current value
and operation status.
"""

from PyQt6.QtWidgets import QLabel
from PyQt6.QtCore import Qt


class DisplayLabel(QLabel):
    """A QLabel subclass for displaying calculator values.

    This widget handles the display of the calculator's current value,
    formatted appropriately for readability.

    Attributes:
        min_font_size: Minimum font size for the display.
        max_font_size: Maximum font size for the display.
    """

    MIN_FONT_SIZE: int = 12
    MAX_FONT_SIZE: int = 48

    def __init__(self, parent=None) -> None:
        """Initialize the DisplayLabel.

        Args:
            parent: The parent widget.
        """
        super().__init__("0", parent)
        self._initialize()

    def _initialize(self) -> None:
        """Set up the display widget properties."""
        self.setObjectName("display_label")
        self.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.setMinimumHeight(60)
        self._current_text = "0"
        # Apply initial style with large font and light text for dark theme
        self.setStyleSheet(
            "QLabel {"
            "    background-color: transparent;"
            "    color: #f0f0f0;"
            "    font-weight: bold;"
            "    padding: 10px;"
            "    font-size: 48pt;"
            "}"
        )

    def set_value(self, value: str) -> None:
        """Set the displayed value.

        Args:
            value: The string value to display.
        """
        self._current_text = value
        self.setText(value)
        self._adjust_font_size()

    def _adjust_font_size(self) -> None:
        """Adjust the font size based on the length of the displayed text."""
        text_length = len(self._current_text)
        if text_length <= 8:
            font_size = self.MAX_FONT_SIZE
        elif text_length <= 12:
            font_size = 32
        elif text_length <= 16:
            font_size = 24
        else:
            font_size = max(self.MIN_FONT_SIZE, self.MAX_FONT_SIZE - (text_length - 16) * 2)

        self.setStyleSheet(
            f"QLabel {{ "
            "    background-color: transparent; "
            "    color: #f0f0f0; "
            "    font-weight: bold; "
            "    padding: 10px; "
            f"    font-size: {font_size}pt; "
            "}}"
        )

    def clear_display(self) -> None:
        """Clear the display to show '0'."""
        self.set_value("0")

    def show_error(self, message: str) -> None:
        """Show an error message.

        Args:
            message: The error message to display.
        """
        self._current_text = message
        self.setText(message)
        self.setStyleSheet(
            "QLabel {"
            "    background-color: transparent;"
            "    color: #ff6b6b;"
            "    font-weight: bold;"
            "    padding: 10px;"
            "    font-size: 24pt;"
            "}"
        )
