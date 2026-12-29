from collections import Counter
def step(M):
    c=Counter(M); v=sorted(c)
    return tuple(sorted(v+[c[x] for x in v]))
