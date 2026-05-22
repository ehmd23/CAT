#!/usr/bin/env python3
"""Mapper — CA par moyen de paiement (champ index 5, montant index 4)."""
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    fields = line.split("\t")
    if len(fields) < 6:
        continue
    try:
        payment = fields[5].strip()
        amount = float(fields[4].strip())
        print(f"{payment}\t{amount}")
    except (ValueError, IndexError):
        print(f"Erreur parsing : {line}", file=sys.stderr)
