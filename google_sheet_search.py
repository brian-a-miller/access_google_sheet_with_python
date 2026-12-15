


# code suggested by Claude Code:
def find_matching_rows(records: list[dict], column: str, value: str,
                       exact: bool = True) -> list[dict]:
    """Return records whose `column` matches `value` (case-insensitive)."""
    value = value.strip().lower()
    results = []
    for r in records:
        cell = r.get(column, "").strip().lower()
        if (cell == value) if exact else (value in cell):
            results.append(r)
    return results