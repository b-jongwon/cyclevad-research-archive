"""Verify the 66 scene counts without distributing any video or labels."""
import csv
from pathlib import Path

with Path(__file__).with_name("strict-v1.csv").open(encoding="utf-8-sig") as f:
    rows = list(csv.DictReader(f))
accepted = [r for r in rows if int(r["frames"]) == int(r["labels"])]
assert len({(r["scene"], r["sequence"]) for r in rows}) == 66
assert all((r in accepted) == (r["include_strict_v1"] == "True") for r in rows)
assert (len(accepted), sum(int(r["frames"]) for r in accepted)) == (63, 31550)
assert sum(int(r["frames"]) for r in rows) == 33462
print("66 / 33462 -> 63 / 31550")
