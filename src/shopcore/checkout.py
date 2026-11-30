from shopcore.discount import apply_discount
from shopcore.pricing import calculate_total
from shopcore.shipping import calculate_shipping_costs


def calculate_checkout_total(items, code):
    total = calculate_total(items)
    total_after_discount = apply_discount(total, code)
    shipping_costs = calculate_shipping_costs(total_after_discount)
    return total_after_discount + shipping_costs
