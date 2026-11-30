VALID_CODES = {
    "SAVE10": 0.10,
}


def apply_discount(total: float, code: str) -> float:
    if total < 0:
        raise ValueError("der Preis darf nicht negativ sein")

    code = code.strip().upper()

    if code in VALID_CODES:
        return total * (1 - VALID_CODES[code])

    return total
