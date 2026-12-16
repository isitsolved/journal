#!/usr/bin/env python3
"""Self-contained exact verifier for Erdős Problem #686 Theorems 1-3 & Section 3 solutions."""
import math


def verify_theorem1_k2():
    # (1a) Verify Pell parity/existence construction on first 25 non-squares N >= 2
    # using standard continued fraction for sqrt(N) -> fundamental solution u^2 - N v^2 = 1.
    nonsquares_checked = 0
    for N in range(2, 40):
        a0 = math.isqrt(N)
        if a0 * a0 == N:
            continue
        m_cf, d_cf, a_cf = 0, 1, a0
        p_prev, p_curr = 1, a0
        q_prev, q_curr = 0, 1
        while p_curr * p_curr - N * q_curr * q_curr != 1:
            m_cf = d_cf * a_cf - m_cf
            d_cf = (N - m_cf * m_cf) // d_cf
            a_cf = (a0 + m_cf) // d_cf
            p_prev, p_curr = p_curr, a_cf * p_curr + p_prev
            q_prev, q_curr = q_curr, a_cf * q_curr + q_prev
        u, v = p_curr, q_curr
        assert u * u - N * v * v == 1
        U, V = 2 * u * u - 1, 2 * u * v
        assert U % 2 == 1 and V % 2 == 0 and U * U - N * V * V == 1
        x_r, y_r = U + N * V, U + V  # r = 1: (1 + sqrt(N))(U + V sqrt(N))
        assert x_r % 2 == 1 and y_r % 2 == 1
        n, m = (y_r - 3) // 2, (x_r - 3) // 2
        assert n >= 1 and m >= n + 2
        assert (m + 1) * (m + 2) == N * (n + 1) * (n + 2)
        nonsquares_checked += 1

    # (1b) Exhaustive exact divisor census for N = a^2, 2 <= a <= 200, n >= 1
    k2_sols = {}
    for a in range(2, 201):
        val = a * a - 1
        sols = []
        for d1 in range(1, math.isqrt(val) + 1):
            if val % d1 == 0:
                d2 = val // d1
                if d1 < d2 and (d1 + d2) % (2 * a) == 0 and (d2 - d1) % 2 == 0:
                    two_n_plus_3 = (d1 + d2) // (2 * a)
                    two_m_plus_3 = (d2 - d1) // 2
                    if two_n_plus_3 % 2 == 1 and two_m_plus_3 % 2 == 1:
                        n = (two_n_plus_3 - 3) // 2
                        m = (two_m_plus_3 - 3) // 2
                        if n >= 1 and m >= n + 2:
                            assert (m + 1) * (m + 2) == a * a * (n + 1) * (n + 2)
                            sols.append((n, m))
        if sols:
            k2_sols[a] = sols

    mod4_2 = [a for a in range(10, 201) if a % 4 == 2]
    assert len(mod4_2) == 48
    assert set(k2_sols.keys()) == set(mod4_2) | {99, 195}
    assert k2_sols[99] == [(1, 241)] and k2_sols[195] == [(2, 674)]
    for a in range(2, 10):
        assert a not in k2_sols
    print(f"[PASS] Theorem 1 (k=2): {nonsquares_checked} non-squares via Pell + 50/199 squares in [2,200] (48 mod4==2 + a=99,195).")


def verify_theorem2_k4():
    # Verify identity P_4(x) = (x^2 + 5x + 5)^2 - 1 on x in [0, 50]
    for x in range(51):
        assert math.prod(x + i for i in range(1, 5)) == (x * x + 5 * x + 5) ** 2 - 1

    # Exhaustive exact divisor check for N = a^2, 2 <= a <= 200, n >= 1
    k4_sols = []
    for a in range(2, 201):
        val = a * a - 1
        for d1 in range(1, math.isqrt(val) + 1):
            if val % d1 == 0:
                d2 = val // d1
                if d1 < d2 and (d1 + d2) % (2 * a) == 0 and (d2 - d1) % 2 == 0:
                    Y = (d1 + d2) // (2 * a)
                    X = (d2 - d1) // 2
                    assert Y <= a // 2
                    disc_n = 4 * Y + 5
                    sn = math.isqrt(disc_n)
                    if sn * sn == disc_n and sn >= 7 and (sn - 5) % 2 == 0:
                        n = (sn - 5) // 2
                        disc_m = 4 * X + 5
                        sm = math.isqrt(disc_m)
                        if sm * sm == disc_m and (sm - 5) % 2 == 0:
                            m = (sm - 5) // 2
                            if n >= 1 and m >= n + 4:
                                k4_sols.append((a, n, m))
    assert len(k4_sols) == 0
    print("[PASS] Theorem 2 (k=4): 0 solutions with n >= 1 for all squares N = a^2, 2 <= a <= 200.")


def verify_theorem3_and_exact_solutions():
    # Spot-check Theorem 3 inequality: k / (N^(1/k) - 1) > k^2 / log(N) - k/2
    for N in (2, 4, 9, 16, 25, 100, 400):
        for k in (2, 3, 5, 10, 50, 200):
            lhs = k / (N ** (1.0 / k) - 1.0)
            rhs = (k * k) / math.log(N) - 0.5 * k
            assert lhs > rhs

    # Verify the 6 exact solutions listed in Section 3
    solutions = [
        (9, 3, 11, 25),
        (16, 3, 4, 13),
        (36, 2, 0, 7),
        (100, 2, 1, 23),
        (196, 2, 2, 47),
        (324, 2, 3, 79),
    ]
    for N, k, n, m in solutions:
        assert m >= n + k
        assert math.prod(m + i for i in range(1, k + 1)) == N * math.prod(n + i for i in range(1, k + 1))
    print(f"[PASS] Theorem 3 & Section 3: low-height bound + all {len(solutions)}/6 exact square solutions verified.")


if __name__ == "__main__":
    verify_theorem1_k2()
    verify_theorem2_k4()
    verify_theorem3_and_exact_solutions()
    print("ALL_ERDOS_686_BASELINE_CHECKS_PASSED=1")
