# Normalization and Deduping.


# 2. Dedupe. 

# 'Duplicates' means the dictionaries match exactly.
# Can't just throw the dicts in a set to get rid of duplicates. Dicts are mutable and therefore unhashable.
# The fix is to make a tuple of dict.values.

# Start with an empty set. You'll add values to this gradually.
# Walk through the list. 
# For each item, convert it to the tuple of dict.values.
# Check if this tuple is already in the set.
    # If it is, then it's a duplicate. Skip it.
    # If it isn't, add it to the result and add it to the set, since it has now been seen.

# You should be left with a deduplicated list.

def dedupe_rows(rows: list[dict]) -> list[dict]:
    # [{'name': 'John', 'age': '29', 'price': '42.50'}
    # {'name': 'john', 'age': '29', 'price': '42.50'}
    # ...]
    seen_values = set()
    deduped_rows = []
    
    for each_row in rows:
        edible_for_seen_values = tuple(each_row.values())
    
        if edible_for_seen_values in seen_values:
            continue
        else:
            seen_values.add(edible_for_seen_values)
            deduped_rows.append(each_row)
            
    return deduped_rows





# 1. Normalization

# The deduping function will only remove EXACT duplicates.
# So, we need to normalize values that are not exact but very similar.
# Normalization must therefore come BEFORE deduping!

# Remove whitespace with .strip().
# Casing conventions.
    # .title() for names, .lower() for emails, etc.

def normalize_row(row: dict) -> dict:
    # Pass one raw row at a time to be normalized.
    # {'name': 'John', 'age': '29', 'price': '42.50'}, {'age': '29', 'name': 'john', 'price': '42.50'}
    for key in row:
        row[key] = row[key].strip()

        if "@" in row[key]:
            row[key] = row[key].lower()
        if " " in row[key]:
            row[key] = row[key].title()

    return row


    # return {'name': 'John', ...}