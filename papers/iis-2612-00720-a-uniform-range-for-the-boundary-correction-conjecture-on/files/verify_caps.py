"""Prove fixed (degree, height) instances by two exact Newton differences.

Run as `python verify_caps.py path/to/height-transfer.exe 12 13`.
Arguments after the executable are the largest transfer height and degree.
"""

from functools import lru_cache
from pathlib import Path
import subprocess
import sys


def difference(values):
    while len(values) > 1:
        values = [v - u for u, v in zip(values, values[1:])]
    return values[0]


def extrapolate(values, offset):
    # The binomial polynomials extend to negative integer arguments.
    factor, result = 1, 0
    for j in range(len(values)):
        result += factor * values[0]
        factor = factor * (offset-j) // (j+1)
        values = [v-u for u, v in zip(values, values[1:])]
    return result


def verify(binary, max_height, max_degree):
    max_width = 2 * max_degree - 3
    tables = {}
    for h in range(5, max_height+1):
        raw = subprocess.check_output([str(binary), str(h), str(max_width), str(max_degree)],
                                      text=True).splitlines()
        result = [list(map(int, text.split())) for text in raw[1:]]
        tables[h] = {row[0]: row[1:] for row in result}
        assert set(tables[h]) == set(range(2, max_width+1))
        assert all(len(row) == max_degree+1 for row in tables[h].values())
    for h, table in tables.items():
        for w, row in table.items():
            if w in tables:
                assert tables[w][h] == row

    @lru_cache(maxsize=None)
    def at(d, h, j):
        return difference([tables[h][n][d] for n in range(d-1, d+j)])

    for d in range(10, max_degree+1):
        for s in range(5, d-4):
            cap = d-s-1
            prior = min(d-5, d-2-s//2)
            if s not in tables:
                continue
            checks = []
            for j in range(cap+1, prior+1):
                degree = max(0, d-3-j)
                base = d-4
                if base+degree not in tables:
                    break
                samples = [at(d, h, j) for h in range(base, base+degree+1)]
                predicted = extrapolate(samples, s-base)
                observed = at(d,s,j)
                print(f'd={d} s={s} j={j} base={base} samples={samples} '
                      f'predicted={predicted} observed={observed}', flush=True)
                assert observed == predicted, f'counterexample {(d,s,j)}'
                checks.append(j)
            if len(checks) == prior-cap:
                print(f'ESTABLISHED d={d} s={s} degree<={cap}', flush=True)


if __name__ == '__main__':
    verify(Path(sys.argv[1]).resolve(), int(sys.argv[2]), int(sys.argv[3]))
