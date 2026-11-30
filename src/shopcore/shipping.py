def calculate_shipping_costs(total_price: float) -> float:
    if total_price < 0:
        raise ValueError("der Warenwert darf nicht negativ sein")

    if total_price == 0:
        return 0

    if total_price >= 50:
        return 0

    return 4.90
