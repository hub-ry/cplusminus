def top_category(records):
    # A (store, category) tuple is a unique dict key, so every sale for that
    # pair lands on the same running total.
    totals = {}
    for record in records:
        parts = record.split(",")
        key = (parts[0], parts[1])
        if key not in totals:
            totals[key] = 0
        totals[key] += int(parts[2])

    # Keep a store's category when the store is new, or this total is higher,
    # or the totals tie and this category comes first alphabetically.
    best = {}
    for (store, category), total in totals.items():
        if (
            store not in best
            or total > best[store][1]
            or (total == best[store][1] and category < best[store][0])
        ):
            best[store] = (category, total)

    # First sum amounts by store-category pair. Then pick each store's top
    # category, breaking ties alphabetically. Return store -> (category, total).
    result = {}
    for store, pair in best.items():
        result[store] = pair
    return result
