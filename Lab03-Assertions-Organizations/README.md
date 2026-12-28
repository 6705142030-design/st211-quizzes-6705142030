# Lab 03 — Assertions & Organization

- **`shopping_cart.py`**: Implements `ShoppingCart` with item management (`add_item`, `remove_item`, `clear`), collection getters (`get_item_names`, `get_items`), `subtotal()`, `apply_discount()`, and `total()` with tax calculation.
- **`test_shopping_cart.py`**: Organizes tests into three classes (`TestCartInitialization`, `TestCartItemsAndCollections`, `TestCartPricingAndAssertions`) covering:
  - Floating-point assertions with `pytest.approx()`
  - List and dictionary collection assertions (including defensive copy checks)
  - Custom pytest markers: `smoke`, `regression`, and `slow`
  - One intentional `@pytest.mark.skip` (`test_apply_coupon_code`)
  - One intentional `@pytest.mark.xfail` (`test_exact_float_equality_fails`)

## Run Tests

```bash
python -m pytest Lab03-Assertions-Organizations -v
python -m pytest Lab03-Assertions-Organizations -m smoke -v
```