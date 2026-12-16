from legacy.pricing import calculate_order_total


def test_empty_items_returns_only_delivery():
    assert calculate_order_total([], "regular", None, "national") == 60


def test_zero_quantity_item_is_ignored():
    items = [{"price": 200, "quantity": 0}]
    assert calculate_order_total(items, "regular", None, "local") == 0


def test_negative_quantity_item_is_ignored():
    items = [{"price": 200, "quantity": -2}]
    assert calculate_order_total(items, "regular", None, "local") == 0


def test_negative_price_item_is_ignored():
    items = [{"price": -100, "quantity": 3}]
    assert calculate_order_total(items, "regular", None, "local") == 0


def test_single_item_quantity_one_no_discounts():
    items = [{"price": 100, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 100


def test_nine_items_do_not_get_bulk_discount():
    items = [{"price": 10, "quantity": 9}]
    assert calculate_order_total(items, "regular", None, "local") == 90


def test_ten_items_get_five_percent_bulk_discount():
    items = [{"price": 10, "quantity": 10}]
    assert calculate_order_total(items, "regular", None, "local") == 95


def test_regular_customer_boundary_500_has_no_discount():
    items = [{"price": 500, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 500


def test_regular_customer_above_500_gets_five_percent_discount():
    items = [{"price": 600, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 570


def test_regular_customer_boundary_1000_gets_five_percent_discount():
    items = [{"price": 1000, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 950


def test_regular_customer_above_1000_gets_ten_percent_discount():
    items = [{"price": 1100, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 990


def test_vip_customer_mid_tier_discount():
    assert calculate_order_total([{"price": 600, "quantity": 1}], "vip", None, "local") == 540


def test_vip_customer_top_tier_discount():
    assert calculate_order_total([{"price": 1100, "quantity": 1}], "vip", None, "local") == 935


def test_staff_customer_mid_tier_discount():
    assert calculate_order_total([{"price": 600, "quantity": 1}], "staff", None, "local") == 510


def test_staff_customer_top_tier_discount():
    assert calculate_order_total([{"price": 1100, "quantity": 1}], "staff", None, "local") == 880


def test_unknown_customer_type_gets_no_tier_discount():
    assert calculate_order_total([{"price": 1100, "quantity": 1}], "guest", None, "local") == 1100


def test_welcome_promo_applies_five_percent_discount():
    items = [{"price": 200, "quantity": 1}]
    assert calculate_order_total(items, "regular", "WELCOME", "local") == 190


def test_spring_promo_boundary_300_does_not_apply():
    items = [{"price": 300, "quantity": 1}]
    assert calculate_order_total(items, "regular", "SPRING", "local") == 300


def test_spring_promo_above_300_subtracts_fifty():
    items = [{"price": 400, "quantity": 1}]
    assert calculate_order_total(items, "regular", "SPRING", "local") == 350


def test_national_delivery_at_threshold_800_is_paid():
    # 800 * 0.95 (regular > 500) = 760 <= 800 -> доставка 60
    items = [{"price": 800, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "national") == 820


def test_national_delivery_above_800_is_free():
    # 900 * 0.95 (regular > 500) = 855 > 800 -> доставка 0
    items = [{"price": 900, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "national") == 855


def test_international_delivery_at_threshold_800_costs_150():
    # 800 * 0.95 = 760 <= 800 -> доставка 150
    items = [{"price": 800, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "eu") == 910


def test_international_delivery_above_800_costs_100():
    # 900 * 0.95 = 855 > 800 -> доставка 100
    items = [{"price": 900, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "eu") == 955
