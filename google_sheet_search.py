


# code suggested by Claude Code:
def find_matching_rows(records: list[dict], column: str, value: str,
                       exact: bool = True,
                       sort_by: str | None = None,
                       descending: bool = False) -> list[dict]:
    """Return records whose `column` matches `value` (case-insensitive),
    optionally sorted by the values in the `sort_by` column."""
    value = value.strip().lower()
    results = []
    for r in records:
        cell = r.get(column, "").strip().lower()
        if (cell == value) if exact else (value in cell):
            results.append(r)

    if sort_by is not None:
        results.sort(key=lambda r: r.get(sort_by, "").strip(),
                     reverse=descending)

    return results