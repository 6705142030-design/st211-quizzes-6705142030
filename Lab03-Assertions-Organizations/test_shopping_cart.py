import pytest
from shopping_cart import ShoppingCart


@pytest.fixture
def empty_cart():
    return ShoppingCart()


@pytest.fixture
def populated_cart():
    cart = ShoppingCart(tax_rate=0.07)
    cart.add_item("Book", 10.0, quantity=2)
    cart.add_item("Coffee", 3.5, quantity=1)
    return cart


class TestCartInitialization:
    @pytest.mark.smoke
    def test_default_cart_is_empty(self, empty_cart):
        assert empty_cart.is_empty() is True
        assert empty_cart.total_items() == 0
        assert empty_cart.tax_rate == pytest.approx(0.0)
        assert empty_cart.get_item_names() == []
        assert empty_cart.get_items() == {}

    @pytest.mark.parametrize("bad_tax", [-0.1, 1.1, 2.0])
    def test_invalid_tax_rate_range_raises(self, bad_tax):
        with pytest.raises(ValueError, match="Tax rate must be between 0 and 1"):
            ShoppingCart(tax_rate=bad_tax)

    @pytest.mark.parametrize("bad_type", ["0.07", None, True, False])
    def test_invalid_tax_rate_type_raises(self, bad_type):
        with pytest.raises(TypeError, match="Tax rate must be a number"):
            ShoppingCart(tax_rate=bad_type)


class TestCartItemsAndCollections:
    @pytest.mark.smoke
    def test_add_item_updates_collections(self, empty_cart):
        empty_cart.add_item("Apple", 1.25, quantity=3)
        empty_cart.add_item("Milk", 2.50, quantity=1)

        assert empty_cart.is_empty() is False
        assert empty_cart.total_items() == 4
        assert empty_cart.get_item_names() == ["Apple", "Milk"]
        assert "Apple" in empty_cart.get_item_names()
        assert "Banana" not in empty_cart.get_item_names()

        items = empty_cart.get_items()
        assert items == {
            "Apple": {"price": 1.25, "quantity": 3},
            "Milk": {"price": 2.5, "quantity": 1},
        }

    @pytest.mark.regression
    def test_add_existing_item_merges_quantity_and_updates_price(self, empty_cart):
        empty_cart.add_item("  Tea  ", 2.0, quantity=1)
        empty_cart.add_item("Tea", 2.5, quantity=2)

        assert empty_cart.get_item_names() == ["Tea"]
        assert empty_cart.total_items() == 3
        assert empty_cart.get_items()["Tea"] == {"price": 2.5, "quantity": 3}

    def test_get_items_returns_defensive_copy(self, populated_cart):
        items_copy = populated_cart.get_items()
        items_copy["Book"]["quantity"] = 99
        items_copy["Hacked"] = {"price": 0.01, "quantity": 1}

        assert populated_cart.get_items()["Book"]["quantity"] == 2
        assert "Hacked" not in populated_cart.get_item_names()

    @pytest.mark.parametrize("bad_name", ["", "   ", None, 123])
    def test_add_invalid_name_raises(self, empty_cart, bad_name):
        with pytest.raises(ValueError, match="Item name cannot be empty"):
            empty_cart.add_item(bad_name, 5.0)

    @pytest.mark.parametrize("bad_price", [0, -1.5, "5", True])
    def test_add_invalid_price_raises(self, empty_cart, bad_price):
        with pytest.raises(ValueError, match="Price must be a positive number"):
            empty_cart.add_item("Pen", bad_price)

    @pytest.mark.parametrize("bad_qty", [0, -2, 1.5, "2", False])
    def test_add_invalid_quantity_raises(self, empty_cart, bad_qty):
        with pytest.raises(ValueError, match="Quantity must be a positive integer"):
            empty_cart.add_item("Pen", 1.0, quantity=bad_qty)

    @pytest.mark.regression
    def test_remove_item(self, populated_cart):
        populated_cart.remove_item("  Coffee  ")
        assert populated_cart.get_item_names() == ["Book"]
        assert populated_cart.total_items() == 2

    def test_remove_missing_item_raises(self, populated_cart):
        with pytest.raises(KeyError, match="not found in cart"):
            populated_cart.remove_item("Laptop")

    def test_clear_empties_cart(self, populated_cart):
        populated_cart.clear()
        assert populated_cart.is_empty() is True
        assert populated_cart.get_item_names() == []
        assert populated_cart.subtotal() == pytest.approx(0.0)


class TestCartPricingAndAssertions:
    @pytest.mark.smoke
    def test_subtotal_with_float_precision(self, empty_cart):
        empty_cart.add_item("Pen", 0.1)
        empty_cart.add_item("Eraser", 0.2)
        assert empty_cart.subtotal() == pytest.approx(0.3)

    @pytest.mark.regression
    def test_apply_discount_and_total_with_tax(self, populated_cart):
        assert populated_cart.subtotal() == pytest.approx(23.5)
        assert populated_cart.apply_discount(10) == pytest.approx(21.15)
        assert populated_cart.total() == pytest.approx(25.145)
        assert populated_cart.total(discount_percent=10) == pytest.approx(22.6305)

    @pytest.mark.parametrize("bad_discount", [-1, 100.1, 150])
    def test_apply_invalid_discount_range_raises(self, populated_cart, bad_discount):
        with pytest.raises(ValueError, match="Discount percent must be between 0 and 100"):
            populated_cart.apply_discount(bad_discount)

    @pytest.mark.parametrize("bad_type", ["10", None, True])
    def test_apply_invalid_discount_type_raises(self, populated_cart, bad_type):
        with pytest.raises(TypeError, match="Discount percent must be a number"):
            populated_cart.apply_discount(bad_type)

    @pytest.mark.slow
    def test_large_cart_total_performance(self, empty_cart):
        for i in range(500):
            empty_cart.add_item(f"Item-{i}", 1.5, quantity=1)
        assert empty_cart.total_items() == 500
        assert empty_cart.subtotal() == pytest.approx(750.0)

    @pytest.mark.skip(reason="Coupon code support is not implemented yet")
    def test_apply_coupon_code(self, populated_cart):
        assert populated_cart.apply_coupon("SAVE10") == pytest.approx(21.15)

    @pytest.mark.xfail(reason="Exact float equality fails for 0.1 + 0.2 without pytest.approx")
    def test_exact_float_equality_fails(self, empty_cart):
        empty_cart.add_item("Pen", 0.1)
        empty_cart.add_item("Eraser", 0.2)
        assert empty_cart.subtotal() == 0.3