VALID_CODES = {
    "DISCOUNT10": 0.10,
    "DISCOUNT20": 0.20,
}


def apply_discount(total: float, code: str) -> float:
    code = code.upper()

    if total < 0:
        raise ValueError("der Preis darf nicht negativ sein")
    if total == 0:
        return total

    if code in VALID_CODES:
        return total * (1 - VALID_CODES[code])

    raise ValueError(f"ungültiger Rabattcode: {code}")
