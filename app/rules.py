"""Deterministic helpers for this product, built stage by stage by the coding agent from the mold.

Each helper is a pure function registered in HELPERS with a one-line doc. The runtime model calls them
for every calculation instead of doing arithmetic itself. A helper is registered only after it passed
the examiner's checks (which the builder never sees). This file starts empty on purpose.
"""

from __future__ import annotations

from typing import Any, Callable

HELPERS: dict[str, dict[str, Any]] = {}


def helper(doc: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def wrap(fn: Callable[..., Any]) -> Callable[..., Any]:
        HELPERS[fn.__name__] = {"fn": fn, "doc": doc}
        return fn
    return wrap

import datetime  # noqa: E402,F401
import math  # noqa: E402,F401


# --- stage: determine_return_eligibility ---
@helper("Returns the policy category based on time elapsed and defect status.")
def determine_return_eligibility(days_since_delivery: int, is_defective: bool) -> str:
    if is_defective and days_since_delivery <= 365:
        return "replacement_or_refund"
    elif days_since_delivery <= 30:
        return "full_refund"
    elif 31 <= days_since_delivery <= 60:
        return "store_credit_or_exchange"
    else:
        return "denied"
