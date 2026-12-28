"""Functions to manage a users shopping cart items."""

from collections.abc import Iterable


def add_item(current_cart: dict[str, int], items_to_add: Iterable[str]) -> dict[str, int]:
    """Add items to shopping cart."""
    for item in items_to_add:
        current_cart[item] = current_cart.get(item, 0) + 1
    return current_cart


def read_notes(notes: Iterable[str]) -> dict[str, int]:
    """Create user cart from an iterable notes entry."""
    cart_dict = {}
    return cart_dict.fromkeys(notes, 1)


def update_recipes(ideas: dict[str, dict[str, int]], recipe_updates: Iterable[tuple[str, dict[str, int]]]) -> dict[str, dict[str, int]]:
    """Update the recipe ideas dictionary."""
    ideas.update(recipe_updates)
    return ideas


def sort_entries(cart: dict[str, int]) -> dict[str, int]:
    """Sort a user's shopping cart in alphabetical order."""
    return dict(sorted(cart.items()))


def send_to_store(cart: dict[str, int], aisle_mapping: dict[str, list[str, bool]]) -> dict[str, list[int, str, bool]]:
    """Combine user's order to aisle and refrigeration information."""
    new_cart = {}
    for item, quantity in cart.items():
        new_cart[item] = [quantity] + aisle_mapping[item]
    return dict(sorted(new_cart.items(), reverse=True))


def update_store_inventory(fulfillment_cart: dict[str, list[int, str, bool]], store_inventory: dict[str, list[int, str, bool]]) -> dict[str, list[int | str, str, bool]]:
    """Update store inventory levels with user order."""
    for item, details in fulfillment_cart.items():
        details[0] = store_inventory[item][0] - details[0]
        if details[0] == 0:
            details[0] = 'Out of Stock'
        store_inventory[item] = details
    return store_inventory
