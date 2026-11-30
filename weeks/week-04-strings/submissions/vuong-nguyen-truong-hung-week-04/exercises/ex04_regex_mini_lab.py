"""Exercise 04 — A small regular-expression lab."""

import re

text = "Tickets PJ-101 and PJ-205 are open; XX-999 is unrelated."

# TODO 1: extract all PJ- followed by exactly three digits.
codes = re.findall(r"PJ-\d{3}", text)

# TODO 2: find the first number sequence.
match = re.search(r"\d+", text)
first_number = match.group() if match else None

# TODO 3: validate the entire week code.
candidate = "W04"
is_week_code = re.fullmatch(r"W\d{2}", candidate) is not None

print(codes)
print(first_number)
print(is_week_code)
