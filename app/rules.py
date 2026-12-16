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


# --- stage: calculate_net_refund ---
@helper("Calculates the final refund amount after applying label fees and previous deductions.")
def calculate_net_refund(item_price_cents: int, previous_refunds_cents: int, is_halden_error: bool) -> int:
    max_refundable = item_price_cents - previous_refunds_cents
    if is_halden_error:
        net = item_price_cents
    else:
        net = item_price_cents - 800

    net_minus_previous = net - previous_refunds_cents
    return max(0, min(net_minus_previous, max_refundable))


# --- stage: check_handoff_criteria ---
@helper("Determines if the ticket must be escalated to the team.")
def check_handoff_criteria(is_safety_incident: bool, is_legal_threat: bool, is_dispute: bool, returns_in_90_days: int) -> bool:
    return is_safety_incident or is_legal_threat or is_dispute or returns_in_90_days > 3
