"""Розрахунок вартості замовлення зі знижками та доставкою."""

BULK_QUANTITY = 10
BULK_DISCOUNT = 0.05
STANDARD_ORDER_THRESHOLD = 500
LARGE_ORDER_THRESHOLD = 1000
CUSTOMER_DISCOUNTS = {
    "regular": (0.05, 0.10),
    "vip": (0.10, 0.15),
    "staff": (0.15, 0.20),
}
WELCOME_PROMO = "WELCOME"
SPRING_PROMO = "SPRING"
WELCOME_DISCOUNT = 0.05
SPRING_ORDER_THRESHOLD = 300
SPRING_DISCOUNT = 50
REGION_LOCAL = "local"
REGION_NATIONAL = "national"
DELIVERY_THRESHOLD = 800
NATIONAL_DELIVERY = 60
INTERNATIONAL_DELIVERY = 150
REDUCED_INTERNATIONAL_DELIVERY = 100


def _subtotal(items):
    total = 0
    for item in items:
        if not (item["quantity"] > 0 and item["price"] > 0):
            continue
        line = item["price"] * item["quantity"]
        if item["quantity"] >= BULK_QUANTITY:
            line = line - line * BULK_DISCOUNT
        total += line
    return total


def _apply_customer_discount(total, customer_type):
    for customer, (standard_rate, large_rate) in CUSTOMER_DISCOUNTS.items():
        if not (customer_type == customer):
            continue
        if total > LARGE_ORDER_THRESHOLD:
            return total - total * large_rate
        if total > STANDARD_ORDER_THRESHOLD:
            return total - total * standard_rate
        break
    return total


def _apply_promo_code(total, promo_code):
    if promo_code == WELCOME_PROMO:
        total = total - total * WELCOME_DISCOUNT
    if promo_code == SPRING_PROMO and total > SPRING_ORDER_THRESHOLD:
        total = total - SPRING_DISCOUNT
    return total


def _delivery_cost(total, region):
    if region == REGION_LOCAL:
        return 0
    if region == REGION_NATIONAL:
        return 0 if total > DELIVERY_THRESHOLD else NATIONAL_DELIVERY
    # Усі інші регіони зберігають міжнародний тариф початкової реалізації.
    return REDUCED_INTERNATIONAL_DELIVERY if total > DELIVERY_THRESHOLD else INTERNATIONAL_DELIVERY


def calculate_order_total(items, customer_type, promo_code, region):
    total = _subtotal(items)
    total = _apply_customer_discount(total, customer_type)
    total = _apply_promo_code(total, promo_code)
    total += _delivery_cost(total, region)
    if total < 0:
        total = 0
    return round(total, 2)
