# Calculator - Python Qt6 Application

A simple calculator application built with Python and PyQt6 for CachyOS with KDE Plasma.

## Features

- Basic arithmetic operations: addition, subtraction, multiplication, division
- Clean, modern UI compatible with KDE Plasma theming
- Keyboard support for number pad and operations
- Error handling for division by zero and invalid operations

## Requirements

- Python 3.10+
- PyQt6 6.5+

## Installation

### From source

```bash
pip install -e .
```

### Dependencies

See `requirements.txt` for a full list of dependencies.

## Usage

Run the calculator:

```bash
calculator
```

Or:

```bash
python -m calculator.main
```

## Testing

Run the test suite:

```bash
pytest
```

Run with coverage report:

```bash
pytest --cov=calculator --cov-report=term-missing
```

## Project Structure

```
Calculator-Python/
├── calculator/           # Main package
│   ├── __init__.py
│   ├── main.py           # Entry point
│   ├── calculator.py     # Business logic
│   ├── calculator_window.py  # Qt6 UI
│   └── widgets/          # Custom widgets
│       └── display.py
├── tests/                # Test suite
│   ├── __init__.py
│   ├── conftest.py       # Pytest fixtures
│   ├── test_calculator.py  # Unit tests
│   └── test_ui.py        # UI tests
├── pyproject.toml        # Project configuration
├── requirements.txt      # Quick install
└── README.md
```

## KDE Plasma Integration

This application uses PyQt6 which natively integrates with KDE Plasma. The UI follows KDE Human Interface Guidelines through Qt's style system.

## License

MIT