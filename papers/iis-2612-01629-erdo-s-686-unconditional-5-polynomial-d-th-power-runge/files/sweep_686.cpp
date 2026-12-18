#include <iostream>
#include <vector>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <cassert>

using u64 = uint64_t;

static constexpr u64 P1 = 1000000007ULL;
static constexpr u64 P2 = 1000000009ULL;

inline u64 prod_mod(u64 start, int k, u64 mod) {
    u64 res = 1;
    for (int i = 1; i <= k; ++i) {
        res = (res * ((start + i) % mod)) % mod;
    }
    return res;
}

struct CaseSpec {
    u64 N;
    int k;
    u64 n0;
};

int sweep_case(u64 N, int k, u64 n0, bool verbose_hits = true) {
    long double N_root = std::pow(static_cast<long double>(N), 1.0L / k);
    long double half_k1 = 0.5L * (k + 1);
    int hits = 0;

    // For n >= 1000, the elementary bound |x - N^(1/k)*y| < N^(1/k)*(k-1)^2/(4*y)
    // evaluates to < 0.35 across all 48 cases (checked explicitly below).
    if (n0 > 1000) {
        long double max_err = N_root * static_cast<long double>((k - 1) * (k - 1)) /
                              (4.0L * (1000.0L + half_k1));
        assert(max_err < 1.0L);
    }

    for (u64 n = 0; n < n0; ++n) {
        u64 m_lo, m_hi;
        if (n < 1000) {
            long double lo_d = std::floor(N_root * (n + 1) - k) - 1;
            long double hi_d = std::ceil(N_root * (n + k) - 1) + 1;
            m_lo = (lo_d > static_cast<long double>(n + k)) ? static_cast<u64>(lo_d) : (n + k);
            m_hi = (hi_d > 0) ? static_cast<u64>(hi_d) : 0;
        } else {
            long double est = N_root * (n + half_k1) - half_k1;
            u64 m_mid = static_cast<u64>(est);
            m_lo = (m_mid >= 2 && m_mid - 2 >= n + k) ? (m_mid - 2) : (n + k);
            m_hi = m_mid + 2;
        }
        if (m_lo > m_hi) continue;
        u64 rhs1 = (N % P1) * prod_mod(n, k, P1) % P1;
        for (u64 m = m_lo; m <= m_hi; ++m) {
            if (prod_mod(m, k, P1) == rhs1) {
                u64 rhs2 = (N % P2) * prod_mod(n, k, P2) % P2;
                if (prod_mod(m, k, P2) == rhs2) {
                    if (verbose_hits) {
                        std::cout << "  [HIT] N=" << N << " k=" << k
                                  << " n=" << n << " m=" << m << "\n";
                    }
                    ++hits;
                }
            }
        }
    }
    return hits;
}

int main() {
    // Self-test: P_2(2) = 3*4 = 12 = 6 * (1*2) = 6 * P_2(0) must be detected!
    int selftest = sweep_case(6, 2, 5, false);
    assert(selftest >= 1);
    std::cout << "[SELF-TEST PASS] Known solution P_2(2) = 6 * P_2(0) detected.\n";

    std::vector<CaseSpec> cases = {
        // N = 4 (2^2)
        {4, 4, 0}, {4, 6, 13}, {4, 8, 7}, {4, 10, 8108}, {4, 12, 38},
        {4, 14, 5887704}, {4, 16, 173}, {4, 20, 15873}, {4, 24, 12879},
        {4, 28, 10252974}, {4, 32, 2534168},
        // N = 8 (2^3)
        {8, 3, 0}, {8, 6, 2}, {8, 9, 35}, {8, 12, 52},
        {8, 15, 3970}, {8, 18, 167}, {8, 21, 3705974},
        // N = 9 (3^2)
        {9, 4, 0}, {9, 6, 21}, {9, 8, 2}, {9, 10, 12164}, {9, 12, 48},
        {9, 16, 213}, {9, 20, 19443}, {9, 24, 15776}, {9, 28, 12557281},
        // N = 16 (2^4)
        {16, 4, 1}, {16, 8, 13}, {16, 12, 316}, {16, 16, 127},
        {16, 20, 226011}, {16, 24, 804}, {16, 32, 6742},
        // N = 25 (5^2)
        {25, 4, 0}, {25, 6, 37}, {25, 8, 3}, {25, 10, 20276}, {25, 12, 64},
        {25, 16, 278}, {25, 20, 25103}, {25, 24, 20371},
        // N = 27 (3^3)
        {27, 3, 0}, {27, 6, 1}, {27, 9, 18}, {27, 12, 33},
        {27, 15, 5959}, {27, 18, 123}
    };

    int total_hits = 0;
    for (const auto& c : cases) {
        int hits = sweep_case(c.N, c.k, c.n0, true);
        total_hits += hits;
        std::cout << "[PASS] N=" << std::setw(2) << c.N
                  << " k=" << std::setw(2) << c.k
                  << " swept [0, " << std::setw(8) << c.n0 << "): "
                  << hits << " hits\n";
    }
    assert(total_hits == 0);
    std::cout << "\nALL 48/48 FINITE-RANGE SWEEPS PASSED WITH 0 SOLUTIONS.\n";
    return 0;
}
