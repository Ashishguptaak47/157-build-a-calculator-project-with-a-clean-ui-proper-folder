"""Application entrypoint for the modern calculator."""

from src.calculator.engine import CalculatorEngine
from src.calculator.history import HistoryManager
from src.calculator.ui import CalculatorUI


def main() -> None:
    engine = CalculatorEngine()
    history = HistoryManager()
    app = CalculatorUI(engine=engine, history=history)
    app.mainloop()


if __name__ == "__main__":
    main()
