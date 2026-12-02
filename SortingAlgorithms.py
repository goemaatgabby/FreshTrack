"""Hand-written insertion sort used by FreshTrack's Sort A-Z button."""

def insertion_sort_by_name(items):
    """Alphabetize groceries, returning a new list without modifying input."""
    result = list(items)
    for i in range(1, len(result)):
        current = result[i]
        current_key = (current.name.casefold(), current.item_id)
        j = i - 1
        while j >= 0 and (result[j].name.casefold(), result[j].item_id) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result
