# Fictional workstream: Canary Fleet

LAB-101 — Normalize vehicle codes
Vehicle codes are uppercase words separated by one hyphen. Leading, trailing,
and repeated whitespace of any kind must collapse to a single separator.
Keep the existing TypeError for non-text input and ordinary codes compatible.

LAB-102 — Stable code pagination (depends on LAB-101)
`page_codes(records, after=None, limit=2)` must normalize every input with
`normalize_code`, remove duplicates, sort the canonical codes, then return up
to `limit` codes strictly after the cursor. Return the final code as a cursor
only when more codes remain. Do not mutate the caller's records.

The public tests are intentionally small. An external verifier checks edge
cases after a candidate patch is complete.
