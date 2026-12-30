from itertools import combinations

def mycielski(n, E):
    return (
        2 * n + 1,
        E
        + [(u, n + v) for u, v in E]
        + [(v, n + u) for u, v in E]
        + [(n + i, 2 * n) for i in range(n)],
    )

def witness(n):
    N, E = mycielski(*mycielski(5, [(i, (i + 1) % 5) for i in range(5)]))
    P = (n - 6) // 2
    Q = n - 6 - P
    f = list(range(N)) + [22] * (P - 6) + [21] * (Q - 11)  # 22 = w, 21 = u_z
    S = {frozenset(e) for e in E}
    return [
        (i, j)
        for i, j in combinations(range(n), 2)
        if frozenset((f[i], f[j])) in S
    ]

def main():
    try:
        from pysat.solvers import Solver
        has_pysat = True
    except ImportError:
        has_pysat = False

    for n in range(45, 34, -1):
        E = witness(n)
        A = [set() for _ in range(n)]
        for u, v in E:
            A[u].add(v)
            A[v].add(u)
        assert all(not (A[u] & A[v]) for u, v in E), f"triangle found at n={n}"
        expected = (n - 6) ** 2 // 4 + 5
        assert len(E) == expected, f"n={n}: got {len(E)}, expected {expected}"
        sat_status = "skipped (pysat not installed)"
        if has_pysat:
            x = lambda v, c: 4 * v + c + 1
            cnf = [[x(v, c) for c in range(4)] for v in range(n)]
            cnf += [[-x(u, c), -x(v, c)] for u, v in E for c in range(4)]
            with Solver("cadical153", bootstrap_with=cnf) as s:
                assert s.solve() is False, f"4-coloring found at n={n}"
            sat_status = "UNSAT (not 4-colorable)"
        print(f"n={n}: edges={len(E)} (expected {expected}), triangle-free=OK, 4-col={sat_status}")

if __name__ == "__main__":
    main()
