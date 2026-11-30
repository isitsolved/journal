#!/usr/bin/env python3
"""Fit growth laws to data/stage3_hermite_pade.jsonl (diagonal family n1 = n2 = n)."""
import json, math, os
rows = [json.loads(l) for l in open(os.path.join(os.path.dirname(__file__), "..", "data", "stage3_hermite_pade.jsonl"))]
fam = {}
for r in rows:
    if "e_first" in r: continue
    key = "1:1" if r["n1"] == r["n2"] else ("1:2" if r["n2"] == 2*r["n1"] else ("1:4" if r["n2"] == 4*r["n1"] else "2:1"))
    fam.setdefault(key, []).append(r)
def lsq(xs, ys):  # y = c1*x1 + c2*x2, two basis functions
    a11=sum(x[0]*x[0] for x in xs); a12=sum(x[0]*x[1] for x in xs); a22=sum(x[1]*x[1] for x in xs)
    b1=sum(x[0]*y for x,y in zip(xs,ys)); b2=sum(x[1]*y for x,y in zip(xs,ys)); det=a11*a22-a12*a12
    return ((b1*a22-b2*a12)/det, (a11*b2-a12*b1)/det)
for key, rs in fam.items():
    rs = [r for r in rs if r["N"] >= 12]
    N = [r["N"] for r in rs]
    h = [r["log10|A0|"] for r in rs]
    rel = [r["log10|L| (before clearing)"] - r["log10|A(1)|"] for r in rs]
    c = lsq([(n*n, n) for n in N], h)
    slope = (rel[-1]-rel[0])/(N[-1]-N[0])
    worst = max(abs(c[0]*n*n+c[1]*n - y) for n,y in zip(N,h))
    expo = [-(x)/y for x,y in zip(rel,h)]     # effective exponent: |alpha - B0/A0| = A0^{-expo}
    print(f"family {key}: log10|A0| ~ {c[0]:.3f} N^2 + {c[1]:.3f} N (max resid {worst:.1f});"
          f" log10 rel.error slope {slope:.3f} per unit N; effective exponent mu_eff at N={N[-1]}: {expo[-1]:.4f} (certificate needs > 1)")
