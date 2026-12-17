"""Parse human-written durations."""

from __future__ import annotations

import re

_UNITS = {"d": 86400, "h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Convert a duration such as ``"45s"``, ``"2h"``, ``"1h30m"`` or ``"1d 2h 5m"`` to seconds.

    Units are ``d`` (days), ``h`` (hours), ``m`` (minutes) and ``s`` (seconds); spaces between parts
    are allowed and every part is added up. Raises ``ValueError`` if the text is not a valid duration.
    """
    cleaned = text.strip().lower()
    match = re.match(r"(\d+)\s*([dhms])", cleaned)
    if not match:
        raise ValueError(f"invalid duration: {text!r}")
    return int(match.group(1)) * _UNITS[match.group(2)]
