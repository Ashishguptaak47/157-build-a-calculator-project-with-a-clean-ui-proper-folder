"""Unit tests for calculator engine and history tracking."""

import math
import pytest
from src.calculator.engine import CalculationError, CalculatorEngine
from src.calculator.history import HistoryManager


@pytest.fixture
def engine() -> CalculatorEngine:
    return CalculatorEngine()


@pytest.fixture
def history() -> HistoryManager:
    return HistoryManager(max_items=5)


def test_basic_arithmetic(engine: CalculatorEngine) -> None:
    assert engine.evaluate("2 + 3") == 5
    assert engine.evaluate("10 - 4") == 6
    assert engine.evaluate("3 × 7") == 21
    assert engine.evaluate("12 ÷ 4") == 3


def test_precedence_and_grouping(engine: CalculatorEngine) -> None:
    assert engine.evaluate("2 + 3 * 4") == 14
    assert engine.evaluate("(2 + 3) * 4") == 20
    assert engine.evaluate("2 ^ 3 + 1") == 9


def test_floating_point_math(engine: CalculatorEngine) -> None:
    assert engine.evaluate("0.1 + 0.2") == 0.3
    assert engine.evaluate("5.5 / 2") == 2.75


def test_scientific_functions(engine: CalculatorEngine) -> None:
    assert engine.evaluate("sqrt(16)") == 4
    assert engine.evaluate("abs(-42)") == 42
    assert pytest.approx(engine.evaluate("sin(pi / 2)"), 0.0001) == 1.0
    assert pytest.approx(engine.evaluate("log(100)"), 0.0001) == 2.0


def test_unary_operations(engine: CalculatorEngine) -> None:
    assert engine.evaluate("-5 + 10") == 5
    assert engine.evaluate("+(3 * 2)") == 6


def test_division_by_zero(engine: CalculatorEngine) -> None:
    with pytest.raises(CalculationError, match="Division by zero"):
        engine.evaluate("42 / 0")


def test_invalid_syntax(engine: CalculatorEngine) -> None:
    with pytest.raises(CalculationError):
        engine.evaluate("2 ++ * 4")


def test_unauthorized_code_blocked(engine: CalculatorEngine) -> None:
    with pytest.raises(CalculationError):
        engine.evaluate("__import__('os').system('ls')")


def test_memory_operations(engine: CalculatorEngine) -> None:
    assert engine.memory == 0.0
    engine.memory_add(25.5)
    assert engine.memory == 25.5
    engine.memory_subtract(5.5)
    assert engine.memory == 20.0
    assert engine.memory_recall() == 20.0
    engine.memory_clear()
    assert engine.memory == 0.0


def test_history_manager(history: HistoryManager) -> None:
    assert len(history) == 0
    history.add("2 + 2", "4")
    history.add("5 * 5", "25")
    assert len(history) == 2

    recent = history.get_all()
    assert recent[0].expression == "5 * 5"
    assert recent[0].result == "25"

    # Test max capacity rotation
    for i in range(10):
        history.add(f"{i} + 1", f"{i + 1}")
    assert len(history) == 5

    history.clear()
    assert len(history) == 0
