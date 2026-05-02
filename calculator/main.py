"""Main entry point for the Calculator application.

This module provides the entry point for running the calculator application
on CachyOS with KDE Plasma and Qt6.
"""

import sys

from PyQt6.QtWidgets import QApplication

from calculator.calc_window import CalculatorWindow


def main() -> None:
    """Main entry point for the calculator application.

    Creates the QApplication and CalculatorWindow, then starts the event loop.
    """
    app = QApplication(sys.argv)
    app.setApplicationName("Calculator")
    app.setOrganizationName("Calculator")

    window = CalculatorWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()