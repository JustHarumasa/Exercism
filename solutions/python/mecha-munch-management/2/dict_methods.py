"""Functions to manage a users shopping cart items."""


def add_item(current_cart, items_to_add):
    """Add items to shopping cart."""
    for item in items_to_add:
        current_cart[item] = current_cart.get(item, 0) + 1
    return current_cart


def read_notes(notes):
    """Create user cart from an iterable notes entry."""
    return add_item({}, notes)


def update_recipes(ideas, recipe_updates):
    """Update the recipe ideas dictionary."""
    return ideas | dict(recipe_updates)


def sort_entries(cart):
    """Sort a user's shopping cart in alphabetical order."""
    return dict(sorted(cart.items()))


def send_to_store(cart, aisle_mapping):
    """Combine user's order to aisle and refrigeration information."""
    for item, quantity in cart.items():
        cart[item] = [quantity] + aisle_mapping[item]
    return dict(sorted(cart.items(), reverse=True))


def update_store_inventory(fulfillment_cart, store_inventory):
    """Update store inventory levels with user order."""
    for item, details in fulfillment_cart.items():
        details[0] = store_inventory[item][0] - details[0]
        if details[0] == 0:
            details[0] = "Out of Stock"
        store_inventory[item] = details
    return store_inventory