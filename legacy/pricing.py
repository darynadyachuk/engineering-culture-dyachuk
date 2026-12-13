"""Розрахунок вартості замовлення."""

BULK_MIN_QUANTITY = 10
BULK_DISCOUNT_RATE = 0.05

HIGH_ORDER_THRESHOLD = 1000
MEDIUM_ORDER_THRESHOLD = 500

CUSTOMER_DISCOUNT_RATES: dict[str, tuple[float, float]] = {
    "regular": (0.10, 0.05),
    "vip": (0.15, 0.10),
    "staff": (0.20, 0.15),
}

WELCOME_PROMO_CODE = "WELCOME"
WELCOME_DISCOUNT_RATE = 0.05
SPRING_PROMO_CODE = "SPRING"
SPRING_MIN_TOTAL = 300
SPRING_DISCOUNT_AMOUNT = 50

FREE_DELIVERY_THRESHOLD = 800
NATIONAL_DELIVERY_COST = 60
INTERNATIONAL_HIGH_ORDER_DELIVERY_COST = 100
INTERNATIONAL_DEFAULT_DELIVERY_COST = 150

PRICE_PRECISION = 2


def _calculate_line_total(item: dict) -> float:
    quantity = item["quantity"]
    price = item["price"]
    if quantity <= 0 or price <= 0:
        return 0.0

    line = price * quantity
    if quantity >= BULK_MIN_QUANTITY:
        line -= line * BULK_DISCOUNT_RATE
    return line


def _apply_customer_discount(total: float, customer_type: str) -> float:
    rates = CUSTOMER_DISCOUNT_RATES.get(customer_type)
    if rates is None:
        return total

    high_rate, medium_rate = rates
    if total > HIGH_ORDER_THRESHOLD:
        return total - total * high_rate
    if total > MEDIUM_ORDER_THRESHOLD:
        return total - total * medium_rate
    return total


def _apply_promo_discount(total: float, promo_code: str | None) -> float:
    if promo_code == WELCOME_PROMO_CODE:
        return total - total * WELCOME_DISCOUNT_RATE
    if promo_code == SPRING_PROMO_CODE and total > SPRING_MIN_TOTAL:
        return total - SPRING_DISCOUNT_AMOUNT
    return total


def _calculate_delivery(total: float, region: str) -> float:
    if region == "local":
        return 0.0
    if region == "national":
        return 0.0 if total > FREE_DELIVERY_THRESHOLD else float(NATIONAL_DELIVERY_COST)
    if total > FREE_DELIVERY_THRESHOLD:
        return float(INTERNATIONAL_HIGH_ORDER_DELIVERY_COST)
    return float(INTERNATIONAL_DEFAULT_DELIVERY_COST)


def calculate_order_total(items, customer_type, promo_code, region):
    total = sum(_calculate_line_total(item) for item in items)
    total = _apply_customer_discount(total, customer_type)
    total = _apply_promo_discount(total, promo_code)
    total += _calculate_delivery(total, region)
    return round(max(total, 0.0), PRICE_PRECISION)
