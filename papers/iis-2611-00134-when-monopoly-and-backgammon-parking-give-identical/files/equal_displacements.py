"""Count and independently verify the answer to Clifton--Harris--Khaqan Q5.4."""
from collections import Counter
from itertools import product


def by_distinct(n):
    a = [1] + [0]*n
    for t in range(n):
        a = [d*a[d] + ((n-t)*a[d-1] if d else 0) for d in range(n+1)]
    return a


def equal_criterion(n, word):
    occupied, seen = set(), set()
    for p in word:
        if p in occupied and p not in seen:
            return False
        e = next(j for j in range(n) if j not in occupied) if p in occupied else p
        occupied.add(e)
        seen.add(p)
    return True


def distances(n, word, bump):
    street = [None]*n
    for car, p in enumerate(word):
        if street[p] is None:
            street[p] = car
        else:
            e = street.index(None)
            if bump: street[e], street[p] = street[p], car
            else: street[e] = car
    return sorted(abs(j-word[i]) for j,i in enumerate(street) if j!=word[i])


if __name__ == '__main__':
    for n in range(1,8):
        counts=by_distinct(n)
        if n<=6:
            observed=Counter()
            for word in product(range(n),repeat=n):
                equal=(distances(n,word,False)==distances(n,word,True))
                assert equal == equal_criterion(n,word)
                if equal: observed[len(set(word))]+=1
            assert [observed[d] for d in range(n+1)] == counts
        print(n,counts[1:],sum(counts))
