#!/usr/bin/env python3
"""Independent exact verifier for the 5 Erdős transfer baselines (#390, #458, #679, #684, #1094/#1095)."""
import math
import statistics


def sieve_primes(limit):
    is_p = bytearray(b"\x01") * (limit + 1)
    is_p[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(limit) + 1):
        if is_p[i]:
            is_p[i * i : limit + 1 : i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, v in enumerate(is_p) if v]


def verify_390():
    # (1) Verify all 12 reported optimal factorizations f(3..14) AND check minimality for n <= 11
    expected = {
        3: (6, [6]),
        4: (24, [24]),
        5: (12, [10, 12]),
        6: (10, [8, 9, 10]),
        7: (20, [14, 18, 20]),
        8: (16, [12, 14, 15, 16]),
        9: (28, [20, 24, 27, 28]),
        10: (25, [16, 18, 21, 24, 25]),
        11: (22, [15, 16, 18, 20, 21, 22]),
        12: (33, [20, 27, 28, 30, 32, 33]),
        13: (30, [20, 22, 24, 26, 27, 28, 30]),
        14: (28, [16, 21, 22, 24, 25, 26, 27, 28]),
    }
    for n, (fn, sol) in expected.items():
        assert len(sol) == len(set(sol))
        assert min(sol) > n and max(sol) == fn
        assert math.prod(sol) == math.factorial(n)

    # Exact backtracking minimality proof for n = 3..14
    def can_pack(n, m):
        target = math.factorial(n)
        cands = [x for x in range(m, n, -1) if target % x == 0]
        # suffix products for pruning
        suf = [1] * (len(cands) + 1)
        for i in range(len(cands) - 1, -1, -1):
            suf[i] = suf[i + 1] * cands[i]

        def dfs(idx, rem):
            if rem == 1:
                return True
            if idx == len(cands) or suf[idx] < rem:
                return False
            x = cands[idx]
            if rem % x == 0 and dfs(idx + 1, rem // x):
                return True
            return dfs(idx + 1, rem)

        return dfs(0, target)

    for n, (fn, _) in expected.items():
        assert not can_pack(n, fn - 1), f"Found smaller packing for n={n} below {fn}"

    # (2) Verify smooth log-volume M_min(n) for n in {1000, 10000, 50000}
    expected_mmin = {1000: 1940, 10000: 19557, 50000: 98155}
    for n, exp_m in expected_mmin.items():
        target_log = math.lgamma(n + 1)
        # Mark n-smooth numbers in (n, 2n]: an integer x <= 2n is NOT n-smooth iff x is prime > n
        is_p = bytearray(b"\x01") * (2 * n + 1)
        is_p[0:2] = b"\x00\x00"
        for i in range(2, math.isqrt(2 * n) + 1):
            if is_p[i]:
                is_p[i * i : 2 * n + 1 : i] = b"\x00" * ((2 * n - i * i) // i + 1)
        s = 0.0
        m_min = None
        for x in range(n + 1, 2 * n + 1):
            if not is_p[x]:  # composite <= 2n => largest prime factor <= 2n/2 = n
                s += math.log(x)
                if s >= target_log:
                    m_min = x
                    break
        assert m_min == exp_m, f"n={n}: got {m_min} vs {exp_m}"
    print("[PASS] #390: f(3..14) exact & minimal + M_min(1000, 10000, 50000) = (1940, 19557, 98155).")


def verify_458():
    primes = sieve_primes(1350000)
    assert primes[99999] == 1299709
    p_end = primes[100000]  # p_{100,001}

    # Build map of proper prime powers p^a (a >= 2) <= p_end
    pp_map = {}
    for p in primes:
        pw = p * p
        if pw > p_end:
            break
        while pw <= p_end:
            pp_map[pw] = p
            pw *= p

    # (1) Dual-route exact math.lcm identity check for k = 1..200
    lcm_cur = 1
    for k in range(1, 201):
        pk = primes[k - 1]
        pk1 = primes[k]
        lcm_pk = math.lcm(*range(1, pk + 1))
        lcm_pk1_m1 = math.lcm(*range(1, pk1))
        prod_pp = 1
        for x in range(pk + 1, pk1):
            if x in pp_map:
                prod_pp *= pp_map[x]
        assert lcm_pk1_m1 == lcm_pk * prod_pp

    # (2) Full scan k = 1..100,000
    multi_gaps = []
    for k in range(1, 100001):
        pk = primes[k - 1]
        pk1 = primes[k]
        pps = [(x, pp_map[x]) for x in range(pk + 1, pk1) if x in pp_map]
        prod_p = math.prod(p for _, p in pps)
        assert prod_p < pk, f"Violation at k={k}"
        if len(pps) >= 2:
            multi_gaps.append((k, pk, pk1, pps, prod_p))

    assert len(multi_gaps) == 5
    assert [g[0] for g in multi_gaps] == [4, 9, 30, 327, 3512]
    assert [g[4] for g in multi_gaps] == [6, 15, 55, 39, 362]
    print(f"[PASS] #458: dual-route lcm identity (k=1..200) + k=1..100,000 (0 violations, 5 multi-power gaps).")


def verify_684():
    gamma = 0.57721566490153286060651209008240243
    assert abs(2.0 / (1.0 - gamma) - 4.730544237) < 1e-8
    primes = sieve_primes(2000)

    def v_p_binom_kummer(n, k, p):
        # Count base-p carries when adding k and n-k
        c = 0
        carry = 0
        a, b = k, n - k
        while a > 0 or b > 0 or carry > 0:
            s = (a % p) + (b % p) + carry
            if s >= p:
                c += 1
                carry = 1
            else:
                carry = 0
            a //= p
            b //= p
        return c

    ratios = []
    max_ratio = (-1.0, -1, -1)
    for n in range(100, 1501):
        n2 = n * n
        fn = None
        for k in range(1, n + 1):
            u = 1
            for p in primes:
                if p > k:
                    break
                e = v_p_binom_kummer(n, k, p)
                if e:
                    u *= p ** e
            if u > n2:
                fn = k
                break
        assert fn is not None
        r = fn / math.log(n)
        ratios.append(r)
        if r > max_ratio[0]:
            max_ratio = (r, n, fn)

    med = statistics.median(ratios)
    assert abs(med - 3.0298) < 1e-3, med
    assert max_ratio[1] == 1322 and max_ratio[2] == 48 and abs(max_ratio[0] - 6.6788) < 1e-3, max_ratio
    print(f"[PASS] #684: n in [100, 1500] median f(n)/log(n)={med:.4f}, max={max_ratio[0]:.4f} at n={max_ratio[1]} (f={max_ratio[2]}).")


def verify_679():
    primes = sieve_primes(100)
    expected = {3: (5, 3.401, 1.07973), 5: (11, 7.745, 1.32153), 8: (19, 16.088, 1.38146),
                9: (23, 19.223, 1.38401), 12: (37, 29.635, 1.37227), 15: (47, 40.960, 1.35959)}
    best = (0.0, 0)
    for t in range(3, 16):
        pt = primes[t - 1]
        log_qt = sum(math.log(p) for p in primes[:t])
        ratio = t / (log_qt / math.log(log_qt))
        if ratio > best[0]:
            best = (ratio, t)
        if t in expected:
            ep, el, er = expected[t]
            assert pt == ep and abs(log_qt - el) < 2e-3 and abs(ratio - er) < 2e-5, (t, pt, log_qt, ratio)
    assert best[1] == 9
    print("[PASS] #679: Primorial Q_t envelope table (t=3..15, peak 1.38401 at t=9) verified.")


def verify_1094_1095():
    primes = sieve_primes(3000)

    def v_p_legendre(n, k, p):
        s = 0
        pw = p
        while pw <= n:
            s += (n // pw) - (k // pw) - ((n - k) // pw)
            pw *= p
        return s

    def v_p_kummer(n, k, p):
        c, carry, a, b = 0, 0, k, n - k
        while a > 0 or b > 0 or carry > 0:
            s = (a % p) + (b % p) + carry
            if s >= p:
                c += 1
                carry = 1
            else:
                carry = 0
            a //= p
            b //= p
        return c

    # (1) Exhaustive scan of #1094 for 2k <= n <= 1000 via both routes
    exc = []
    for n in range(4, 1001):
        for k in range(2, n // 2 + 1):
            B = max(n // k, k)  # floor(n/k) suffices since primes are integers
            ok = True
            for p in primes:
                if p > B:
                    break
                vl = v_p_legendre(n, k, p)
                vk = v_p_kummer(n, k, p)
                assert vl == vk
                if vl > 0:
                    ok = False
                    break
            if ok:
                exc.append((n, k))

    expected_exc = [
        (7, 3), (13, 4), (14, 4), (23, 5), (44, 8), (46, 10), (47, 10),
        (47, 11), (62, 6), (74, 10), (94, 10), (95, 10), (241, 16), (284, 28),
    ]
    assert exc == expected_exc, f"Got {exc}"

    # (2) Verify OEIS A003458 g(k) for k = 2..16
    expected_g = {
        2: 6, 3: 7, 4: 7, 5: 23, 6: 62, 7: 143, 8: 44, 9: 159,
        10: 46, 11: 47, 12: 174, 13: 2239, 14: 239, 15: 719, 16: 241,
    }
    for k, eg in expected_g.items():
        n = k + 2
        while True:
            if all(v_p_legendre(n, k, p) == 0 for p in primes if p <= k):
                assert n == eg, f"g({k}): got {n} vs {eg}"
                break
            n += 1
    print("[PASS] #1094/#1095: 14/14 ELS exceptions (2k <= n <= 1000) + OEIS A003458 g(2..16) dual-verified.")


if __name__ == "__main__":
    verify_390()
    verify_458()
    verify_684()
    verify_679()
    verify_1094_1095()
    print("ALL_5_TRANSFER_BASELINES_VERIFIED=1")
