# Modern Python Calculator

A desktop calculator built with Python and Tkinter featuring a modern dark-mode user interface, secure AST-based mathematical expression parsing (safe evaluation with zero `eval` vulnerabilities), memory functions, scientific operations, and calculation history.

## Features

- **Safe Evaluation Engine**: Custom Abstract Syntax Tree (AST) parser that whitelists safe mathematical operators and functions.
- **Modern Dark UI**: High-contrast, clean layout with responsive button states and dual-line calculation display.
- **Scientific & Memory Functions**: Supports trigonometric functions (`sin`, `cos`, `tan`), powers (`^`), square root (`sqrt`), logarithms (`log`, `ln`), percentages (`%`), constants (`pi`, `e`), and memory registers (`MC`, `MR`, `M+`, `M-`).
- **Session History**: Collapsible side panel to inspect and recall previous calculations.
- **Zero-Dependency GUI**: Uses Python's built-in `tkinter` library—runs out of the box on standard Python 3.8+ installations.

## Project Structure

```text
.
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
├── src/
│   └── calculator/
│       ├── __init__.py
│       ├── engine.py
│       ├── history.py
│       └── ui.py
└── tests/
    └── test_main.py
```

## Getting Started

### Prerequisites

Python 3.8 or higher. (On Linux, ensure `python3-tk` is installed: `sudo apt install python3-tk`).

### Running the Application

```bash
python main.py
```

### Running Tests

Install testing dependencies and run pytest:

```bash
pip install -r requirements.txt
pytest
```
