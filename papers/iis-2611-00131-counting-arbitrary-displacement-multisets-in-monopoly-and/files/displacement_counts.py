"""Exact displacement-multiset counters for both games of Clifton, Harris and Khaqan.
Question 5.3 of arXiv:2611.29890. Python 3; all arithmetic is integral.
"""
from collections import Counter
from itertools import product


def monopoly(n, r):
    states = Counter({(frozenset(), ()): 1})
    spots = frozenset(range(n))
    for _ in range(n):
        nxt = Counter()
        for (occupied, displacements), ways in states.items():
            vacant = spots - occupied
            first = min(vacant)
            for j in vacant:
                nxt[occupied | {j}, displacements] += ways
            if len(displacements) < r:
                for p in occupied:
                    y = tuple(sorted((*displacements, abs(p-first))))
                    nxt[occupied | {first}, y] += ways
        states = nxt
    return Counter({y: v for (_, y), v in states.items()})


def backgammon(n, r):
    # The pairs in tags record only cars parked away from their preference.
    states = Counter({(frozenset(), ()): 1})
    spots = frozenset(range(n))
    for _ in range(n):
        nxt = Counter()
        for (seen, tags), ways in states.items():
            old = dict(tags)
            vacant = spots - seen - old.keys()
            e = min(vacant)
            for p in spots:
                if p in seen:
                    if len(tags) < r:
                        updated = dict(tags)
                        updated[e] = p
                        nxt[seen, tuple(sorted(updated.items()))] += ways
                elif p in old:
                    updated = dict(tags)
                    updated[e] = updated.pop(p)
                    nxt[seen | {p}, tuple(sorted(updated.items()))] += ways
                else:
                    nxt[seen | {p}, tags] += ways
        states = nxt
    hist = Counter()
    for (_, tags), ways in states.items():
        hist[tuple(sorted(abs(u-p) for u, p in tags))] += ways
    return hist


def direct(n):
    combined = [Counter(), Counter()]
    for word in product(range(n), repeat=n):
        for bump, counts in enumerate(combined):
            board = [None]*n
            for car, p in enumerate(word):
                if board[p] is None:
                    board[p] = car
                else:
                    e = board.index(None)
                    if bump:
                        board[e], board[p] = board[p], car
                    else:
                        board[e] = car
            counts[tuple(sorted(abs(j-word[i]) for j, i in enumerate(board) if j != word[i]))] += 1
    return combined


if __name__ == '__main__':
    for n in range(1,7):
        reference = direct(n)
        for algorithm, expected in zip((monopoly, backgammon),reference):
            assert algorithm(n,n-1) == expected
            clipped = Counter({y:v for y,v in expected.items() if len(y)<=2})
            assert algorithm(n,2) == clipped
        print(n, n**n, 'preference lists checked under each rule.')
    m,b = monopoly(6,5),backgammon(6,5)
    for y in [(1,1,1),(1,2,3),(1,1,2,2,3),(1,2,3,4,5)]: print('n=6, Y=',y,'M=',m[y],'B=',b[y])
