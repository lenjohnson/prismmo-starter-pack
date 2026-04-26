"""Tests for the tax calculation logic.

Run with: pytest

Mirrors the cases listed in the example README's Testing section.
"""

import pytest

from tax import class4_ni, income_tax, personal_allowance


def test_basic_band_calculation():
    result = income_tax(30000, "2024-25")
    # 30000 - 12570 allowance = 17430 taxable, all at 20%
    assert result["total"] == pytest.approx(17430 * 0.20)


def test_personal_allowance_full():
    assert personal_allowance(50000, "2024-25") == 12570


def test_personal_allowance_taper_at_110k():
    # 10,000 over the threshold reduces the allowance by 5,000
    assert personal_allowance(110000, "2024-25") == 12570 - 5000


def test_personal_allowance_taper_at_130k():
    # Above 125,140 the allowance is fully tapered to zero
    assert personal_allowance(130000, "2024-25") == 0


def test_high_income_additional_rate():
    result = income_tax(200000, "2024-25")
    # No personal allowance at this income level
    assert result["allowance"] == 0
    # Sanity check: total tax should be positive and under half of income
    assert result["total"] > 0
    assert result["total"] < 100000


def test_zero_income():
    result = income_tax(0, "2024-25")
    assert result["total"] == 0


def test_class4_ni_below_threshold():
    assert class4_ni(10000, "2024-25") == 0


def test_class4_ni_above_threshold():
    # Income of 30,000, lower threshold 12,570, all in main band
    expected = (30000 - 12570) * 0.06
    assert class4_ni(30000, "2024-25") == pytest.approx(expected)


def test_year_comparison():
    # Two years with the same rates produce the same tax
    a = income_tax(40000, "2024-25")["total"]
    b = income_tax(40000, "2025-26")["total"]
    assert a == b
