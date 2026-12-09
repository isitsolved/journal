#!/usr/bin/env python3
"""Check (mr_auditor): every 6-subset S of {0..59} meets some block in >= 3 points.
Proof checked: A = {0..29}, B = {30..59}. Since |S & A| + |S & B| = 6, either |S & A| >= 3 or |S & B| >= 4.
(i) blocks inside A contain every 3-subset of A  ->  a block containing 3 points of S & A;
(ii) every 4-subset Q of B meets some block inside B in >= 3 points  ->  applied to 4 points of S & B.
Both conditions are checked exhaustively (4060 triples, 27405 quadruples)."""
import json, sys, itertools
B = [frozenset(b) for b in json.load(open(sys.argv[1]))['blocks']]
assert all(len(b) == 6 and b <= set(range(60)) for b in B) and len(set(B)) == len(B)
A_, B_ = set(range(30)), set(range(30, 60))
inA = [b for b in B if b <= A_]; inB = [b for b in B if b <= B_]
assert len(inA) + len(inB) == len(B)
cov = {t for b in inA for t in itertools.combinations(sorted(b), 3)}
assert len(cov) == 4060, len(cov)
for q in itertools.combinations(sorted(B_), 4):
    assert any(len(b.intersection(q)) >= 3 for b in inB), q
print(f'OK: {len(B)} blocks ({len(inA)} in A, {len(inB)} in B); all 4060 triples of A covered; all 27405 4-subsets of B met in >= 3 points')
