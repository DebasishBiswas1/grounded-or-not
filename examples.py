"""Three hand-written examples: supported, unsupported, and mixed evidence."""

from grounded_check import check

REFERENCE = (
    "Customers may return unused items within 30 days of delivery. "
    "Refunds are issued to the original payment method within 5 business days "
    "after the return is received."
)

CASES = {
    "supported": "Customers may return unused items within 30 days of delivery.",
    "unsupported": "Customers receive free worldwide shipping on every purchase.",
    "in_between": "Unused items may be returned within 30 days, and refunds arrive within 2 days.",
}

if __name__ == "__main__":
    for name, answer in CASES.items():
        print(f"{name}: {check(REFERENCE, answer)[0].verdict}")
