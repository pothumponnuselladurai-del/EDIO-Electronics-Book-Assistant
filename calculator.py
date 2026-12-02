
import sympy as sp

def calculate(expression):
    try:
        x = sp.Symbol("x")

        allowed = {
            "x": x,
            "sqrt": sp.sqrt,
            "sin": sp.sin,
            "cos": sp.cos,
            "pi": sp.pi
        }

        result = sp.sympify(
            expression,
            locals=allowed
        )

        return {
            "success": True,
            "result": str(result),
            "decimal": str(sp.N(result))
        }

    except Exception:
        return {
            "success": False,
            "error": "Invalid mathematical expression."
        }


def ohms_law(voltage=None, current=None, resistance=None):
    if voltage is None and current is not None and resistance is not None:
        return current * resistance

    if current is None and voltage is not None and resistance is not None:
        return voltage / resistance

    if resistance is None and voltage is not None and current is not None:
        return voltage / current

    return None
