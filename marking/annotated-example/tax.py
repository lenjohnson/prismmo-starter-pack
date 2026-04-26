"""UK self-employed tax and NI calculation.

Worked example for the PRISM Starter Pack annotated submission.
Rule data is held inline. Adding a new tax year is one dictionary
entry, not a code change.

This file mirrors what a competent Level 5 student submission would
contain. It is not legal or financial advice.
"""

TAX_RULES = {
    "2024-25": {
        "personal_allowance": 12570,
        "taper_threshold": 100000,
        "income_bands": [
            (12570, 50270, 0.20),         # basic rate
            (50270, 125140, 0.40),        # higher rate
            (125140, float("inf"), 0.45), # additional rate
        ],
        "ni_class4_lower": 12570,
        "ni_class4_upper": 50270,
        "ni_class4_main_rate": 0.06,
        "ni_class4_upper_rate": 0.02,
    },
    "2025-26": {
        "personal_allowance": 12570,
        "taper_threshold": 100000,
        "income_bands": [
            (12570, 50270, 0.20),
            (50270, 125140, 0.40),
            (125140, float("inf"), 0.45),
        ],
        "ni_class4_lower": 12570,
        "ni_class4_upper": 50270,
        "ni_class4_main_rate": 0.06,
        "ni_class4_upper_rate": 0.02,
    },
}


def personal_allowance(income: float, year: str) -> float:
    """Apply the personal allowance taper."""
    rules = TAX_RULES[year]
    base = rules["personal_allowance"]
    threshold = rules["taper_threshold"]
    if income <= threshold:
        return base
    excess = income - threshold
    return max(0, base - (excess / 2))


def income_tax(income: float, year: str) -> dict:
    """Calculate income tax. Returns total and per-band breakdown."""
    rules = TAX_RULES[year]
    allowance = personal_allowance(income, year)
    taxable = max(0, income - allowance)

    breakdown = []
    total = 0.0
    remaining = taxable
    band_floor = allowance

    for band_lower, band_upper, rate in rules["income_bands"]:
        if remaining <= 0:
            break
        effective_lower = max(band_lower, band_floor)
        effective_upper = min(band_upper, income)
        band_size = max(0, effective_upper - effective_lower)
        amount_in_band = min(remaining, band_size)
        if amount_in_band <= 0:
            continue
        tax = amount_in_band * rate
        breakdown.append(
            {
                "band_lower": effective_lower,
                "band_upper": effective_upper,
                "rate": rate,
                "amount_in_band": amount_in_band,
                "tax": tax,
            }
        )
        total += tax
        remaining -= amount_in_band

    return {"total": total, "breakdown": breakdown, "allowance": allowance}


def class4_ni(income: float, year: str) -> float:
    """Class 4 National Insurance for self-employed users."""
    rules = TAX_RULES[year]
    if income <= rules["ni_class4_lower"]:
        return 0.0
    main_band = max(
        0,
        min(income, rules["ni_class4_upper"]) - rules["ni_class4_lower"],
    )
    upper_band = max(0, income - rules["ni_class4_upper"])
    return (
        main_band * rules["ni_class4_main_rate"]
        + upper_band * rules["ni_class4_upper_rate"]
    )


def class2_ni(income: float, year: str) -> float:
    """Class 2 NI. Zero by default for 2024/25 onwards.

    Kept as a function so the rule can be re-enabled with a single
    edit if HMRC reverses the change.
    """
    return 0.0
