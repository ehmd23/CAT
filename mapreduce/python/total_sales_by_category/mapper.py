#!/usr/bin/env python3
"""Mapper — CA par catégorie (champ index 3, montant index 4)."""
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    fields = line.split("\t")
    if len(fields) < 5:
        continue
    try:
        category = fields[3].strip()
        amount = float(fields[4].strip())
        print(f"{category}\t{amount}")
    except (ValueError, IndexError):
        print(f"Erreur parsing : {line}", file=sys.stderr)
