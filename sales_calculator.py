"""Single-item billing exercise. Rates are in whole INR before tax."""
from decimal import Decimal


def billing(ordered, rate, invoices):
    """Return total, billed, unbilled and cumulative percentage billed."""
    if any(type(n) is not int or n <= 0 for n in (ordered, rate, *invoices)):
        raise ValueError("Use positive whole units and a positive whole-rupee rate.")
    units = sum(invoices)
    if units > ordered:
        raise ValueError("Invoiced units exceed ordered units.")
    total = ordered * rate
    billed = units * rate
    percentage = Decimal(units * 100) / ordered
    return total, billed, total - billed, percentage


if __name__ == "__main__":
    for quantities in ([], [6], [6, 4]):
        total, billed, unbilled, percent = billing(10, 50000, quantities)
        print(f"Lap-101 | {sum(quantities)} units invoiced | INR {total:,} ordered | "
              f"{billed:,} billed | {unbilled:,} unbilled | {percent:.2f}% billed")
