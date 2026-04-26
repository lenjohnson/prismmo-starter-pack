"""Command line interface for the tax calculator.

Usage:

    python cli.py --income 35000 --expenses 2000 --year 2024-25

Prints a breakdown of estimated income tax and Class 4 NI.
"""

import argparse

from tax import class2_ni, class4_ni, income_tax


def parse_args():
    p = argparse.ArgumentParser(
        description="UK self-employed tax calculator (estimate)"
    )
    p.add_argument(
        "--income", type=float, required=True, help="Gross annual income"
    )
    p.add_argument(
        "--expenses", type=float, default=0, help="Allowable expenses"
    )
    p.add_argument(
        "--pension", type=float, default=0, help="Pension contributions"
    )
    p.add_argument(
        "--year", default="2024-25", help="Tax year, e.g. 2024-25"
    )
    return p.parse_args()


def main():
    args = parse_args()
    taxable = max(0, args.income - args.expenses - args.pension)
    tax = income_tax(taxable, args.year)
    ni4 = class4_ni(taxable, args.year)
    ni2 = class2_ni(taxable, args.year)

    print(f"Tax year:           {args.year}")
    print(f"Gross income:       £{args.income:,.2f}")
    print(f"Less expenses:      £{args.expenses:,.2f}")
    print(f"Less pension:       £{args.pension:,.2f}")
    print(f"Taxable income:     £{taxable:,.2f}")
    print(f"Personal allowance: £{tax['allowance']:,.2f}")
    print()
    print("Income tax breakdown:")
    for row in tax["breakdown"]:
        rate_pct = int(row["rate"] * 100)
        print(
            f"  £{row['amount_in_band']:>10,.2f} at {rate_pct}% "
            f"= £{row['tax']:,.2f}"
        )
    print(f"Income tax total:   £{tax['total']:,.2f}")
    print(f"Class 4 NI:         £{ni4:,.2f}")
    print(f"Class 2 NI:         £{ni2:,.2f}")
    print(f"Total owed:         £{tax['total'] + ni4 + ni2:,.2f}")


if __name__ == "__main__":
    main()
