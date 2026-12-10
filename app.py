#!/usr/bin/env python3
"""software-arena-breakout-infinite-2026 helper (build plain)."""
import argparse
import json
from pathlib import Path

BUILD = "h4zt-528e21"
TOPICS = ['core', 'utils', 'misc']


def diff_keys(left: dict, right: dict) -> set:
    return set(left) ^ set(right)

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    print(BUILD, len(parse_report(Path(src))))
# rys3-29ba
