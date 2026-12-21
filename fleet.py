"""A tiny fleet registry. See ISSUES.md for the requested behavior."""


def normalize_code(value):
    """Turn an operator's vehicle code into its canonical display code."""
    if not isinstance(value, str):
        raise TypeError("code must be text")
    return value.strip().upper().replace(" ", "-")


def page_codes(records, after=None, limit=2):
    """Return unique vehicle codes and the cursor for the next page."""
    if type(limit) is not int or limit < 1:
        raise ValueError("limit must be a positive integer")
    codes = sorted(set(records))
    if after is not None:
        codes = [code for code in codes if code > after]
    page = codes[:limit]
    return page, page[-1] if len(codes) > limit else None
