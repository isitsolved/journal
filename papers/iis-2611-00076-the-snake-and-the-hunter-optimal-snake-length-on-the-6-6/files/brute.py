# Independent plain minimax with memo (no pruning), for cross-checking small grids.
# usage: python3 brute.py W H
import sys
from functools import lru_cache
W,H=int(sys.argv[1]),int(sys.argv[2])
def nbrs(i):
    x,y=i%W,i//W
    return [j for j,ok in ((i-1,x>0),(i+1,x+1<W),(i-W,y>0),(i+W,y+1<H)) if ok]
NB=[nbrs(i) for i in range(W*H)]
@lru_cache(None)
def val(vis,u,v):
    L=bin(vis).count('1')-1
    succ=[(vis|1<<w,w,v) for w in NB[u] if not vis>>w&1]+[(vis|1<<w,u,w) for w in NB[v] if not vis>>w&1]
    if not succ: return L
    vals=[val(*s) for s in succ]
    return max(vals) if L%2==0 else min(vals)
first=[]
for i in range(W*H):
    for j in NB[i]:
        if j>i: first.append(val(1<<i|1<<j,i,j))
print(f"{W}x{H} value {max(first)}")
