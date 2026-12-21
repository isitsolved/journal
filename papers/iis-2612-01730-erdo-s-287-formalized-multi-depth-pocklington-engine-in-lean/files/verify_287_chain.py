#!/usr/bin/env python3
"""Independent zero-dependency deterministic verifier for the Erdos #287 Pocklington chain extension.

Uses ONLY Python standard library exact integer arithmetic (zero floats, zero gmpy2).
Verifies:
  1. Ahraz Arifuddin's Dec 18, 2026 starting anchor (q=425535101, e=127, end = 27*q^127//5).
  2. Exact primality of every base q by deterministic trial division up to isqrt(q).
  3. Exact depth threshold (q > 137 for k=2; q > 7129 for k=4) and exact subset-sum ceilings
     P_max(6) = 137 and P_max(10) = 7129 by direct enumeration of all 2^6 - 1 and 2^10 - 1 masks.
  4. Deterministic Pocklington primality certificate for every P = k*q^e + 1:
     w = a^(k*q^(e-1)) mod P, w^q == 1 (mod P), gcd(w - 1, P) == 1, (q^e)^2 > P.
  5. Exact contiguity of consecutive excluded intervals [k*q^e + 1, 543*k*q^e // 200].
"""
import json, math, sys

def is_prime_trial(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0 or n % 3 == 0:
        return n in (2, 3)
    d = 5
    r = math.isqrt(n)
    while d <= r:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True

def verify_exact_Pmax(K: int, expected_pmax: int) -> None:
    L = 1
    for j in range(1, K + 1):
        L = math.lcm(L, j)
    terms = [L // j for j in range(1, K + 1)]
    max_p = 0
    for mask in range(1, 1 << K):
        s = sum(terms[i] for i in range(K) if (mask >> i) & 1)
        m = s
        d = 2
        while d * d <= m:
            while m % d == 0:
                if d > max_p:
                    max_p = d
                m //= d
            d += 1 if d == 2 else 2
        if m > 1 and m > max_p:
            max_p = m
    if max_p != expected_pmax:
        raise AssertionError(f"P_max({K}) mismatch: got {max_p}, expected {expected_pmax}")

def verify_chain(path: str) -> None:
    # 1. Verify exact depth ceilings P_max(6) = 137 and P_max(10) = 7129
    verify_exact_Pmax(6, 137)
    verify_exact_Pmax(10, 7129)
    print("Depth ceilings verified exactly: P_max(6) = 137, P_max(10) = 7129")

    # 2. Verify rational Taylor lower bound 543/200 < 1957/720 < e
    # 1957/720 = sum_{i=0}^6 1/i!
    if not (543 * 720 < 1957 * 200):
        raise AssertionError("Stretch bound failed")
    print("Harmonic stretch verified: 543/200 = 2.715 < 1957/720 < e")

    with open(path) as f:
        data = json.load(f)

    # 3. Verify Ahraz Arifuddin's Dec 18 starting anchor
    anchor = data["start_anchor"]
    q0, e0 = int(anchor["q"]), int(anchor["e"])
    if not is_prime_trial(q0) or q0 <= 137:
        raise AssertionError("Anchor base q0 invalid")
    h0 = q0 ** e0
    p0 = 2 * h0 + 1
    w0 = pow(2, 2 * (q0 ** (e0 - 1)), p0)
    if pow(w0, q0, p0) != 1 or math.gcd(w0 - 1, p0) != 1 or h0 * h0 <= p0:
        raise AssertionError("Anchor Pocklington certificate failed")
    cur = (27 * h0) // 5
    start_digits = len(str(cur))
    print(f"Start anchor verified: q={q0}, e={e0}, end = {str(cur)[:7]}... ({start_digits} digits)")

    # 4. Verify every extension link deterministically
    links = data["links"]
    for idx, row in enumerate(links, 1):
        k = int(row["k"])
        q = int(row["q"])
        e = int(row["e"])
        a = int(row["a"])
        if k == 2:
            if q <= 137:
                raise AssertionError(f"Link {idx}: q={q} <= 137")
        elif k == 4:
            if q <= 7129:
                raise AssertionError(f"Link {idx}: q={q} <= 7129")
        else:
            raise AssertionError(f"Link {idx}: unsupported k={k}")
        if e < 1 or not is_prime_trial(q):
            raise AssertionError(f"Link {idx}: invalid prime base q={q}, e={e}")
        h = q ** e
        P = k * h + 1
        if P > cur + 1:
            raise AssertionError(f"Link {idx}: gap detected! P > cur + 1")
        if h * h <= P:
            raise AssertionError(f"Link {idx}: h^2 <= P")
        w = pow(a, k * (q ** (e - 1)), P)
        if pow(w, q, P) != 1 or math.gcd(w - 1, P) != 1:
            raise AssertionError(f"Link {idx}: Pocklington certificate failed for k={k}, q={q}, e={e}, a={a}")
        new_end = (543 * k * h) // 200
        if new_end <= cur:
            raise AssertionError(f"Link {idx}: non-advancing endpoint")
        cur = new_end

    s = str(cur)
    print(f"ALL {len(links)} POCKLINGTON LINKS VERIFIED DETERMINISTICALLY (ZERO FLOATS)!")
    print(f"New certified lower frontier: {s[0]}.{s[1:7]} x 10^{len(s)-1} ({len(s)} digits)")

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "/home/antigravity/erdos-835-287-progress/erdos287_chain_extension.json"
    verify_chain(path)
