"""Safe AST-based calculation engine without unsafe eval."""

import ast
import math
import operator
from typing import Any, Callable, Dict, Union


class CalculationError(Exception):
    """Custom error raised during expression evaluation."""
    pass


class CalculatorEngine:
    """High-precision, safe mathematical expression evaluator and memory store."""

    SAFE_BIN_OPS: Dict[type, Callable[[Any, Any], Any]] = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow,
        ast.FloorDiv: operator.floordiv,
    }

    SAFE_UNARY_OPS: Dict[type, Callable[[Any], Any]] = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }

    SAFE_FUNCTIONS: Dict[str, Callable[..., float]] = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "sqrt": math.sqrt,
        "log": math.log10,
        "ln": math.log,
        "abs": abs,
        "rad": math.radians,
        "deg": math.degrees,
    }

    SAFE_CONSTANTS: Dict[str, float] = {
        "pi": math.pi,
        "e": math.e,
    }

    def __init__(self) -> None:
        self._memory: float = 0.0

    @property
    def memory(self) -> float:
        return self._memory

    def memory_clear(self) -> None:
        self._memory = 0.0

    def memory_recall(self) -> float:
        return self._memory

    def memory_add(self, value: float) -> None:
        self._memory += value

    def memory_subtract(self, value: float) -> None:
        self._memory -= value

    def sanitize_input(self, expression: str) -> str:
        """Pre-process symbols like ^ to ** and x to *."""
        cleaned = expression.strip()
        cleaned = cleaned.replace("×", "*").replace("÷", "/")
        cleaned = cleaned.replace("^", "**")
        return cleaned

    def evaluate(self, expression: str) -> Union[int, float]:
        """Safely parse and evaluate an infix math expression."""
        sanitized = self.sanitize_input(expression)
        if not sanitized:
            return 0

        try:
            node = ast.parse(sanitized, mode="eval")
            result = self._eval_node(node.body)
            if isinstance(result, float) and result.is_integer():
                return int(result)
            if isinstance(result, float):
                return round(result, 10)
            return result
        except ZeroDivisionError:
            raise CalculationError("Division by zero")
        except (SyntaxError, ValueError, TypeError) as exc:
            raise CalculationError(f"Invalid expression: {exc}")
        except Exception as exc:
            raise CalculationError(f"Evaluation error: {exc}")

    def _eval_node(self, node: ast.AST) -> Any:
        if isinstance(node, ast.Constant):  # Numbers in Python 3.8+
            if isinstance(node.value, (int, float)):
                return node.value
            raise CalculationError(f"Unsupported literal constant: {node.value}")

        if isinstance(node, ast.BinOp):
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            op_type = type(node.op)
            if op_type in self.SAFE_BIN_OPS:
                handler = self.SAFE_BIN_OPS[op_type]
                if op_type in (ast.Div, ast.FloorDiv, ast.Mod) and right == 0:
                    raise ZeroDivisionError("Division by zero")
                return handler(left, right)
            raise CalculationError(f"Unsupported binary operator: {op_type.__name__}")

        if isinstance(node, ast.UnaryOp):
            operand = self._eval_node(node.operand)
            op_type = type(node.op)
            if op_type in self.SAFE_UNARY_OPS:
                return self.SAFE_UNARY_OPS[op_type](operand)
            raise CalculationError(f"Unsupported unary operator: {op_type.__name__}")

        if isinstance(node, ast.Name):
            if node.id in self.SAFE_CONSTANTS:
                return self.SAFE_CONSTANTS[node.id]
            raise CalculationError(f"Unknown variable/identifier: '{node.id}'")

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise CalculationError("Dynamic function calls are not allowed")
            fn_name = node.func.id
            if fn_name not in self.SAFE_FUNCTIONS:
                raise CalculationError(f"Function '{fn_name}' is not permitted")
            args = [self._eval_node(arg) for arg in node.args]
            return self.SAFE_FUNCTIONS[fn_name](*args)

        raise CalculationError(f"Unsupported expression component: {type(node).__name__}")
