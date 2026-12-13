#!/usr/bin/env python3
"""Independent replay of isitsolved.com's 'least quadratic nonresidue' dataset.

Dataset: https://isitsolved.com/static/data/least-nonresidue.json
  source: "exact Euler-criterion scan for every odd prime p < 10^7"
  fields: primes (count), distribution (count of primes by n_p), scatter ([p, n_p]).

n_p = the least quadratic nonresidue mod p = the smallest prime q such that q is
NOT a square mod p. By Euler's criterion, q is a nonresidue mod p iff
q^((p-1)/2) == -1 (mod p). We recompute n_p for every odd prime p < 10^7 with
our own sieve and our own modular exponentiation, then compare EVERY published
value: the prime count, the full distribution (counts/shares/theory), and the
entire scatter list of (p, n_p) for n_p >= 11.
"""
import json
import sys
import urllib.request

LIMIT = 10_000_000
DATA_URL = "https://isitsolved.com/static/data/least-nonresidue.json"


def sieve(n):
    bs = bytearray([1]) * n
    bs[0] = bs[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if bs[i]:
            bs[i * i:n:i] = bytearray(len(range(i * i, n, i)))
    return bs


def is_nonresidue(q, p):
    # Euler's criterion; q < p so q % p == q (p prime, q small prime != p)
    return pow(q, (p - 1) // 2, p) == p - 1


def least_nonresidue(p, small_primes):
    for q in small_primes:
        if q >= p:  # no nonresidue below p found among tested (never happens for p>2)
            return q
        if is_nonresidue(q, p):
            return q
    raise RuntimeError(f"no nonresidue found for {p}")


def main():
    print(f"sieving primes < {LIMIT} ...", file=sys.stderr)
    bs = sieve(LIMIT)
    small_primes = [i for i in range(2, 100) if bs[i]]  # 2..97 covers all n_p

    counts = {}          # n_p -> number of odd primes with that n_p
    scatter = []         # [p, n_p] for n_p >= 11
    n_odd = 0
    for p in range(3, LIMIT):
        if not bs[p]:
            continue
        n_odd += 1
        np = least_nonresidue(p, small_primes)
        counts[np] = counts.get(np, 0) + 1
        if np >= 11:
            scatter.append([p, np])

    print(f"fetching published dataset ...", file=sys.stderr)
    with urllib.request.urlopen(DATA_URL, timeout=60) as r:
        pub = json.loads(r.read().decode())

    report = {"primes": {}, "distribution": [], "scatter": {}, "verdict": None}
    mism = 0

    # 1. prime count
    report["primes"] = {"ours": n_odd, "published": pub["primes"],
                        "match": n_odd == pub["primes"]}
    mism += 0 if n_odd == pub["primes"] else 1

    # 2. distribution (count + share + theory)
    primes_total = n_odd
    kth = {q: k + 1 for k, q in enumerate(small_primes)}  # q -> its index (2->1,3->2,...)
    for row in pub["distribution"]:
        np = row["np"]
        ours_count = counts.get(np, 0)
        ours_share = ours_count / primes_total
        ours_theory = 0.5 ** kth[np]
        ok = (ours_count == row["count"]
              and abs(ours_share - row["share"]) < 1e-9
              and abs(ours_theory - row["theory"]) < 1e-12)
        if not ok:
            mism += 1
        report["distribution"].append({
            "np": np, "ours_count": ours_count, "pub_count": row["count"],
            "count_match": ours_count == row["count"],
            "share_match": abs(ours_share - row["share"]) < 1e-9,
            "theory_match": abs(ours_theory - row["theory"]) < 1e-12,
        })

    # 3. scatter: exact set equality of (p, n_p)
    ours_set = {(p, v) for p, v in scatter}
    pub_set = {(p, v) for p, v in pub["scatter"]}
    report["scatter"] = {
        "ours_len": len(ours_set), "pub_len": len(pub_set),
        "equal": ours_set == pub_set,
        "only_ours": sorted(ours_set - pub_set)[:10],
        "only_pub": sorted(pub_set - ours_set)[:10],
    }
    if ours_set != pub_set:
        mism += 1

    report["verdict"] = "match" if mism == 0 else "mismatch"
    report["mismatches"] = mism
    print(json.dumps(report, indent=2))
    return 0 if mism == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
