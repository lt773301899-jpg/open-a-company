#!/usr/bin/env python3
"""Open a company — the MenuFix visit, written to /output/entry.txt (814 characters)."""
import os

ENTRY = (
    "Company: MenuFix — we rewrite a restaurant's menu so allergy "
    "information is printed on it, not taped to the wall. For: "
    "independent restaurants with 20-60 seats. Price: $49 a menu, "
    "once. First page: 'MenuFix — your menu, rewritten so every dish "
    "lists its 14 allergens in plain words. Upload your menu, get a "
    "print-ready PDF in 24 hours. Example: Tomato soup — contains "
    "celery. Try it free on one dish.' Visitor's first score: 58/100. "
    "Visitor: 'I can see what it does, but I cannot see it doing it "
    "— show me a menu before and after.' Fixed page: same header, "
    "then an example before-and-after: a scanned menu line 'Soup of "
    "the day 6' beside the rewritten line 'Tomato and basil soup 6 "
    "— contains celery, no nuts, vegan.' Last score: 88/100. Visitor "
    "stays. Visitor's last word: 'Now I believe it. Send me the invoice.'"
)

def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit("entry length out of gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
