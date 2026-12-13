"""Exact checks of delay-record data and second-bit mismatch horizons.

Run python3 -I verify.py in the directory containing records.csv and
horizons.csv. Python 3.9+ suffices. No network or third-party dependencies.
The program recomputes each listed trajectory. It does not rerun the
distributed search for intervening ordinary delay records.
"""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
from functools import lru_cache
from fractions import Fraction as Q

HERE = Path(__file__).resolve().parent
RECORD_HASH = '86fd5cb157944da28c3cbca3b1caab7cd639b97cdf731d1f4c8ef1c4732c09a5'
PREVIOUS_GAPS = {56, 59, 62, 64, 65, 66, 67, 68, 70, 71, 73, 74, 78, 79, 81,
                 83, 86, 88, 89, 90, 91, 93, 94, 95, 97, 99, 101, 103, 106, 108}


def check(test, reason):
    if not test:
        raise ArithmeticError(reason)


def M(d):
    return ((3**d-1) >> d)-1


def step(u):
    z = 3*u+1
    e = (z & -z).bit_length()-1
    return z >> e, e


def trajectory(r, delay):
    """Count ordinary updates individually, including initial halvings."""
    u = r
    o = e = 0
    for _ in range(delay):
        check(u > 1, ('premature termination', r))
        if u % 2:
            u = 3*u+1
            o += 1
        else:
            u //= 2
            e += 1
    check(u == 1, ('wrong delay', r))
    check(3*(1 << e) < 4*3**o*r, ('residue', r))
    return o, e, 2*o-e


def records():
    p = HERE/'records.csv'
    check(sha256(p.read_bytes()).hexdigest() == RECORD_HASH, 'changed records.csv')
    last_r = last_d = -1
    ans = {}
    with p.open(newline='') as f:
        rows = csv.reader(f)
        check(next(rows) == ['index', 'record', 'delay'], 'column names')
        for i, row in enumerate(rows, 1):
            j, r, delay = map(int, row)
            check(i == j and r > last_r and delay > last_d, row)
            ans[r] = trajectory(r, delay)
            last_r, last_d = r, delay
    check(len(ans) == 150 and ans[1] == (0,0,0), 'records')
    check(M(108) < list(ans)[147] < M(109), 'original coverage')
    check(M(111) < last_r < M(112), 'updated coverage')
    check(M(121) < 2**71 < M(122), 'H threshold')
    return ans


def horizon(d, largest):
    """Least n such that (4/3)^n exceeds 2^(d+largest)."""
    a, b = 1, 1 << (d+largest)
    n = 0
    while a <= b:
        a *= 4
        b *= 3
        n += 1
    return n


def passage(d, t, N):
    """Direct first crossing and a symbolic check of descent along all lifts."""
    e, u, cutoff = 0, t, 0
    for m in range(N-d+1):
        a = 3**(d+m) - (1 << (d+e))
        b = (3**d*(u+1) - ((t+1) << d)) << e
        check(a != 0, 'strictness')
        cutoff = max(cutoff, e+1, (abs(b)//abs(a)).bit_length())
        if a < 0:
            return d+m, cutoff
        u, de = step(u)
        e += de
    raise ArithmeticError(('passage exceeded', d, t, N))


def exponent(d,t):
    """Lift an exponent, never constructing the potentially enormous source."""
    check((t+1)%3, ('forbidden predecessor', d, t))
    k = 0 if (t+1)%3 == 2 else 1
    order = 2
    for i in range(2, d+1):
        q = 3**i
        candidates = [k+a*order for a in range(3)
                      if (pow(2,k+a*order,q)+t+1)%q == 0]
        check(len(candidates) == 1, ('lift', i, t))
        k, order = candidates[0], 3*order
    check((pow(2,k,3**d)+t+1)%3**d == 0 and 0 <= k < order, 'residue class')
    return k,order


def actual_lift(d,t,k,p,N):
    """Small examples only. Test a literal lift above the theorem threshold."""
    while (1 << k) <= (d+3)*3**(N+d):
        k += p
    s = (((1 << k)+t+1) << d)//3**d-1
    check(s >= (d+3)*3**N and s%2, ('small source',s))
    def bit2(x):
        return (x >> max(0,x.bit_length()-2)) & 1 if x>1 else 0
    u = s
    for j in range(1,N+1):
        u, e = step(u)
        if j <= d:
            check(e == 1 and ((bit2(u)!=bit2(3**j*s)) == (j==d)), ('digit',d,j))
        check((u<s) == (j==N), ('descent',d,j))


def compute(table):
    out = []
    for d in range(2,112):
        subset = {r:row for r,row in table.items() if r <= M(d)}
        L = max(row[2] for row in subset.values())
        T = [r for r in subset if subset[r][2] == L]
        N = horizon(d,L)
        for r, (o,e,l) in subset.items():
            check(d+o <= N and (l==L or d+o < N), ('terminal time',d,r))
            if r%2:
                h, _ = passage(d,r,N)
                check((h==N) == (l==L), ('passage',d,r))
        for t in T:
            check(t%2, 'maximizer is odd')
            exponent(d,t)
        t = min(T)
        k, p = exponent(d,t)
        if d <= 10:
            actual_lift(d,t,k,p,N)
        out.append((d,M(d),L,N,t,k,p))
    data = {d:(n,t,k,p) for d,_,_,n,t,k,p in out}
    check(data[24] == (126,13255,11110219002,188286357654), data[24])
    check(data[36] == (244,1723519,28741902705225478,100063090197999414), data[36])
    check([data[d][0] for d in range(108,112)] == [1022,1029,1032,1037], 'last rows')
    check(max((Q(n,d),d) for d,_,_,n,*_ in out) == (Q(947,97),97), 'largest ratio')
    return out


def small(table, rows, depth):
    """Independent exhaustive prefix check using the ordinary integer map."""
    check(2 <= depth <= 36, 'choose a depth from 2 to 36')
    @lru_cache(maxsize=1000000)
    def oe(n):
        if n == 1:
            return (0,0)
        if n%2:
            o,e = oe((3*n+1)//2)
            return o+1, e+1
        o,e = oe(n//2)
        return o, e+1

    last = -1
    r = 0
    i = 1
    current = -1000
    ties = []
    for d,top,L,N,t,k,p in rows:
        if d>depth: break
        while i <= top:
            o,e = oe(i)
            if o+e > last:
                last,r = o+e,i
                check(table.get(i) == (o,e,2*o-e), ('missing record',i))
            lam = 2*o-e
            check(o <= table[r][0] and lam <= table[r][2], ('domination',i))
            if lam == table[r][2]:
                check(table[r][:2] == (o,e), ('tied counts',i))
            if i%2:
                if lam > current:
                    current,ties = lam,[]
                if lam == current:
                    ties.append(i)
            i += 1
        check(L==current and ties[0] == t, ('prefix',d))
        for z in ties:
            check(passage(d,z,N)[0] == N, ('direct maximizer',d,z))
    print('Direct prefix check through', M(depth), 'passed. Final maximizing offsets', ties)


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument('--write', action='store_true',help='regenerate horizons.csv')
    a.add_argument('--depth', type=int, default=24, help='exhaustive prefix test, default 24')
    args = a.parse_args()
    table = records()
    rows = compute(table)
    header = ('depth','max_admissible','Lambda_max','horizon',
              'least_maximizer','least_exponent_residue','period')
    path = HERE/'horizons.csv'
    if args.write:
        with path.open('w', newline='') as f:
            writer = csv.writer(f,lineterminator='\n')
            writer.writerow(header)
            writer.writerows(rows)
    with path.open(newline='') as f:
        reader=csv.reader(f)
        check(tuple(next(reader)) == header, 'headings')
        check([tuple(map(int,row)) for row in reader] == rows, 'horizons.csv')
    print('Checked all 150 ordinary record trajectories and residue inequalities.')
    print('Record completeness beyond the direct prefix is an external input.')
    print('Thirty previous one-step intervals, now at their lower endpoints')
    print(' '.join(f'{d}={H}' for d,_,_,H,*_ in rows if d in PREVIOUS_GAPS))
    print('H(109), H(110), H(111)', [r[3] for r in rows[-3:]])
    small(table,rows,args.depth)


if __name__ == '__main__':
    main()
