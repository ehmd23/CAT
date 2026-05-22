#!/usr/bin/env python3
"""Reducer Hadoop Streaming : comptage (somme de 1) par clé."""
import sys

current_key = None
current_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split("\t", 1)
    if len(parts) != 2:
        continue
    key, value_str = parts[0], parts[1]
    try:
        value = int(float(value_str))
    except ValueError:
        continue

    if current_key == key:
        current_count += value
    else:
        if current_key is not None:
            print(f"{current_key}\t{current_count}")
        current_key = key
        current_count = value

if current_key is not None:
    print(f"{current_key}\t{current_count}")
