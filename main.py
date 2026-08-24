# CLI entry point.
# Argument parsing, orchestration.
# I/O


import csv
from clean import dedupe_rows, normalize_row


# Loading the CSV.
# Accepts the CSV in its messy state and formats it without discrimination.
# Although the input is messy, a neat list of dictionaries is created.
def read_csv(path: str) -> list[dict[str, str]]:
    with open(path, newline="") as f:               # 'newline=' prevents conflicting newline handling between Python and the csv module.
        reader = csv.DictReader(f)                  # Each row in the CSV file becomes a dictionary.
        return list(reader)                         # Unload the lazy DictReader iterator into a list so that it can be reused.
# We plant this function in main.py because it is I/O-related.


if __name__ == "__main__":
    raw_rows = read_csv("data.csv")         # List of CSV DictReader rows.
    # print(f"Loaded {len(raw_rows)} rows")
    # for row in raw_rows:                # For rows 1-5. Doesn't count the header as a row.
    #     print(row)
# DictReader orchestrates that blank rows show up as empty strings.


    # First,
    normalized_rows = [normalize_row(row) for row in raw_rows]      # We pass each raw row to the normalize_row function and load all of the returns into a list.

    # Then,
    deduped_rows = dedupe_rows(normalized_rows)

    print(deduped_rows) 