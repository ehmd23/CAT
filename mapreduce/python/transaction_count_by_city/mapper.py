#!/usr/bin/env python3
"""Mapper — nombre de transactions par ville (champ index 2, valeur 1)."""
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    fields = line.split("\t")
    if len(fields) < 3:
        continue
    try:
        city = fields[2].strip()
        print(f"{city}\t1")
    except IndexError:
        print(f"Erreur parsing : {line}", file=sys.stderr)
