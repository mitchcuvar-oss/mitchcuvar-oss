"""Summarize the redacted firewall excerpt using only the standard library."""
import csv
from collections import Counter
from pathlib import Path


def summarize(path):
    with path.open(newline="", encoding="utf-8") as stream:
        rows = [row for row in csv.DictReader(stream) if row["tcp_flags"] == "SYN"]
    if not rows:
        return "No SYN records"
    offsets = [int(row["elapsed_seconds"]) for row in rows]
    ports = Counter(int(row["destination_port"]) for row in rows)
    sources = {row["source_id"] for row in rows}
    return (
        f"{len(rows)} SYN packets, {len(sources)} sources, {len(ports)} ports, "
        f"{max(offsets) - min(offsets)} seconds between first and last\n"
        + "Port counts: " + ", ".join(f"{p}={ports[p]}" for p in sorted(ports))
    )


if __name__ == "__main__":
    print(summarize(Path(__file__).with_name("sample.csv")))
