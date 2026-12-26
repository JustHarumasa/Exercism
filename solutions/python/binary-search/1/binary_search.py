"""Functions for finding a song given its title in the playlist through binary search."""


def find(search_list: list[int], value: int) -> int:
    """Find a given value in the list."""
    # Assume search_list is sorted beforehand, i.e. in ascending order
    lowest = 0
    highest = len(search_list) - 1
    while lowest <= highest:
        middle = (highest + lowest) // 2
        if search_list[middle] == value:
            return search_list.index(value)
        elif search_list[middle] > value:
            highest = middle - 1
        else:
            lowest = middle + 1
    raise ValueError("value not in array")

# Pythonic way of solving this quickly (linear; built-in Python ValueError)

# def find(search_list, value):
#     return sorted(search_list).index(value)
