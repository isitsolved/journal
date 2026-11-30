"""Check the endpoint states against permutations, and the published m=2,3 series."""
from collections import defaultdict
from itertools import permutations
from math import comb


def avoids_132(word):
    if len(word) < 3:
        return True
    smallest = word[0]
    for j in range(1, len(word)-1):
        if any(smallest < value < word[j] for value in word[j+1:]):
            return False
        smallest = min(smallest, word[j])
    return True


def bounded_jumps(word, m):
    return all(abs(x-y) <= m for x,y in zip(word, word[1:]))


def prefix_state(n, prefix, m):
    """The caller supplies at most the first 2m-1 values."""
    first_defect = min(m, n-prefix[0])
    consumed = 0
    while consumed < m:
        high = n-consumed
        look = prefix[consumed:consumed+m]
        if high not in look:
            break
        block = look.index(high)+1
        if consumed+block == n:
            break
        consumed += block
    return first_defect, min(m, consumed)


def blocks(m):
    choices = []
    for size in range(1,m+1):
        for short in permutations(range(1,size)):
            if avoids_132(short):
                block = short+(size,)
                choices.append((size, size-block[0]))
    return choices


def state_counts(m, limit):
    rows = [defaultdict(int) for _ in range(limit+1)]
    rows[1][0,0] = 1
    choices = blocks(m)
    for n in range(1,limit):
        for (f,l),value in rows[n].items():
            if l < m:
                rows[n+1][min(m,f+1),0] += value
            for size,d in choices:
                if n+size <= limit and f+size <= m:
                    rows[n+size][d,min(m,l+size)] += value
    return rows


def series(num,den,limit):
    out = []
    for n in range(limit+1):
        out.append((num[n] if n < len(num) else 0) -
                   sum(v*out[n-j] for j,v in enumerate(den[1:],1) if j <= n))
    return out


def run():
    limit = 40
    tables = {m:state_counts(m,limit) for m in range(1,6)}
    for n in range(1,10):
        counts = {m:defaultdict(int) for m in tables}
        for word in permutations(range(1,n+1)):
            if not avoids_132(word):
                continue
            for m,row in counts.items():
                if bounded_jumps(word,m):
                    state = min(m,n-word[0]), min(m,n-word[-1])
                    assert prefix_state(n,word[:2*m-1],m) == state
                    row[state] += 1
        for m,row in counts.items():
            assert row == tables[m][n]
    values = {m:[1]+[sum(row.values()) for row in rows[1:]] for m,rows in tables.items()}
    # Mayama-Akita equations (36)-(38) for m=3.
    assert values[3] == series([1,-1,-1,1,4,0,-4,-3,-3,-5,-3,2,2],
                               [1,-2,-1,1,1,2,2,2,-4,-2,1,-2,0,1],limit)
    # Nadler counts nonempty permutations in the displayed m=2 fraction.
    # Express its denominator (1-x)^2(1-x-x^3), then add the empty word.
    den = [1,-3,3,-2,2,-1]
    nonempty = series([0,1,-1,2,-3,1,-1],den,limit)
    assert values[2] == [1]+nonempty[1:]
    for m,row in values.items():
        assert row[:m+2] == [comb(2*i,i)//(i+1) for i in range(m+2)]
    print('Exact endpoint and prefix states agree for n=1..9, m=1..5.')
    print('Published rational series agree through length 40 for m=2 and 3.')


if __name__ == '__main__':
    run()
