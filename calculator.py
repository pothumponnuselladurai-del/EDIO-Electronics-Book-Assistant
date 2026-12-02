
def ohms_law(voltage=None, current=None, resistance=None):

    if voltage is None and current is not None and resistance is not None:
        voltage = current * resistance
        return {
            "formula": "V = I × R",
            "answer": voltage,
            "unit": "Volts"
        }

    elif current is None and voltage is not None and resistance is not None:
        current = voltage / resistance
        return {
            "formula": "I = V / R",
            "answer": current,
            "unit": "Amperes"
        }

    elif resistance is None and voltage is not None and current is not None:
        if current == 0:
            return {"error": "Current cannot be zero."}

        resistance = voltage / current
        return {
            "formula": "R = V / I",
            "answer": resistance,
            "unit": "Ohms"
        }

    return {
        "error": "Enter exactly two values to calculate the third."
    }
