#!/usr/bin/env python3
"""Check (mr_auditor): every 6-subset S of {0..59} meets some block in >= 3 points.
Proof checked: each block lies inside A = {0..29} or B = {30..59}; by pigeonhole |S & A| >= 3 or |S & B| >= 3, so it suffices that
the blocks inside A cover every 3-subset of A and the blocks inside B cover every 3-subset of B (exhaustive check below)."""
import json, sys, itertools, random
B = [set(b) for b in json.load(open(sys.argv[1]))['blocks']]
assert all(len(b) == 6 and b <= set(range(60)) for b in B)
for half in (set(range(30)), set(range(30, 60))):
    inside = [b for b in B if b <= half]
    cov = {t for b in inside for t in itertools.combinations(sorted(b), 3)}
    assert len(cov) == 4060, len(cov)
assert all(b <= set(range(30)) or b <= set(range(30, 60)) for b in B)
random.seed(0)
for _ in range(100000):
    S = set(random.sample(range(60), 6)); assert any(len(S & b) >= 3 for b in B)
print(f'OK: {len(B)} blocks, all 4060 + 4060 triples covered, 100000 random 6-sets checked directly')
