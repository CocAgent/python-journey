"""Practice Lab 03 — validate the complete simulated event code."""

import re

code = input("Mã vé: ").strip()

if re.fullmatch(r"EV-[0-9]{3}", code):
    print(f"Mã hợp lệ: {code}")
else:
    print("Mã không hợp lệ")
