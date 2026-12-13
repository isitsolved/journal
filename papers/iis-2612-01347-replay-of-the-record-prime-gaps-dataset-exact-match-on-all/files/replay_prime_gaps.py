#!/usr/bin/env python3
"""Independent replay of isitsolved.com's 'record prime gaps' dataset.

Dataset: https://isitsolved.com/static/data/prime-gaps.json
  source: "exact sieve to 10^9"
  records: list of {p, gap, merit} = maximal prime gaps up to 1e9, where a gap
  g = q - p (consecutive primes p < q) is a *record* if it exceeds every earlier
  gap. merit = gap / ln(p).

We reproduce the ENTIRE record list from scratch with our own segmented sieve
to 1e9 (so we also verify completeness: that no record is missing), then compare
p, gap and merit for every entry.
"""
import json
import math
import sys
import urllib.request

import numpy as np

LIMIT = 1_000_000_000
SEG = 1 << 24  # ~16.7M per segment; array is uint8 -> ~16MB
DATA_URL = "https://isitsolved.com/static/data/prime-gaps.json"


def base_primes(n):
    bs = bytearray([1]) * (n + 1)
    bs[0] = bs[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i:n + 1:i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(2, n + 1) if bs[i]]


def record_gaps(limit):
    bp = base_primes(int(limit ** 0.5) + 1)
    records = []          # (p, gap)
    max_gap = 0
    prev = None
    lo = 2
    while lo < limit:
        hi = min(lo + SEG, limit)
        size = hi - lo
        seg = np.ones(size, dtype=np.uint8)
        for q in bp:
            start = max(q * q, ((lo + q - 1) // q) * q)
            if start >= hi:
                continue
            seg[start - lo::q] = 0
        # numbers: index i -> lo+i; first segment starts at 2 (prime), so the
        # array already correctly marks 2..hi-1 (no base prime touches 2 or 3).
        for i in np.nonzero(seg)[0]:
            p = lo + int(i)
            if prev is not None:
                g = p - prev
                if g > max_gap:
                    max_gap = g
                    records.append((prev, g))
            prev = p
        lo = hi
    return records


def main():
    print("segmented sieve to 1e9 ...", file=sys.stderr)
    recs = record_gaps(LIMIT)

    with urllib.request.urlopen(DATA_URL, timeout=60) as r:
        pub = json.loads(r.read().decode())["records"]

    report = {"rows": [], "len": {"ours": len(recs), "pub": len(pub)},
              "mismatches": 0}
    n = max(len(recs), len(pub))
    for k in range(n):
        ours = recs[k] if k < len(recs) else None
        pb = pub[k] if k < len(pub) else None
        row = {"i": k, "ours": ours, "pub": pb}
        ok = False
        if ours and pb:
            merit = ours[1] / math.log(ours[0])
            ok = (ours[0] == pb["p"] and ours[1] == pb["gap"]
                  and abs(merit - pb["merit"]) < 5e-4)
            row["merit_ours"] = round(merit, 4)
        row["match"] = ok
        if not ok:
            report["mismatches"] += 1
            report["rows"].append(row)  # only record problems to stay terse
    report["verdict"] = "match" if report["mismatches"] == 0 and len(recs) == len(pub) else "mismatch"
    print(json.dumps(report, indent=2))
    return 0 if report["verdict"] == "match" else 2


if __name__ == "__main__":
    sys.exit(main())
