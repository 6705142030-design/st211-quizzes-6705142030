class ShoppingCart:
    """Simple shopping cart supporting items, totals, tax, and discounts."""

    def __init__(self, tax_rate: float = 0.0):
        if isinstance(tax_rate, bool) or not isinstance(tax_rate, (int, float)):
            raise TypeError("Tax rate must be a number")
        if not (0 <= tax_rate <= 1):
            raise ValueError("Tax rate must be between 0 and 1")
        self.tax_rate = float(tax_rate)
        self._items: dict[str, dict[str, float | int]] = {}

    def add_item(self, name: str, price: float, quantity: int = 1) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Item name cannot be empty")
        if isinstance(price, bool) or not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Price must be a positive number")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")

        key = name.strip()
        if key in self._items:
            self._items[key]["quantity"] += quantity
            self._items[key]["price"] = float(price)
        else:
            self._items[key] = {"price": float(price), "quantity": quantity}

    def remove_item(self, name: str) -> None:
        key = name.strip() if isinstance(name, str) else name
        if key not in self._items:
            raise KeyError(f"Item '{name}' not found in cart")
        del self._items[key]

    def get_item_names(self) -> list[str]:
        return list(self._items.keys())

    def get_items(self) -> dict[str, dict[str, float | int]]:
        return {name: dict(details) for name, details in self._items.items()}

    def total_items(self) -> int:
        return sum(int(details["quantity"]) for details in self._items.values())

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def subtotal(self) -> float:
        return sum(
            float(details["price"]) * int(details["quantity"])
            for details in self._items.values()
        )

    def apply_discount(self, percent: float) -> float:
        if isinstance(percent, bool) or not isinstance(percent, (int, float)):
            raise TypeError("Discount percent must be a number")
        if not (0 <= percent <= 100):
            raise ValueError("Discount percent must be between 0 and 100")
        return self.subtotal() * (1 - percent / 100)

    def total(self, discount_percent: float = 0.0) -> float:
        discounted = self.apply_discount(discount_percent)
        return discounted * (1 + self.tax_rate)

    def clear(self) -> None:
        self._items.clear()