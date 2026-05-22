#!/usr/bin/env python3
"""Mapper — CA par ville (champ index 2, montant index 4)."""
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    fields = line.split("\t")
    if len(fields) < 5:
        continue
    try:
        city = fields[2].strip()
        amount = float(fields[4].strip())
        print(f"{city}\t{amount}")
    except (ValueError, IndexError):
        print(f"Erreur parsing : {line}", file=sys.stderr)
