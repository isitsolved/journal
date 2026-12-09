import sys
sys.setrecursionlimit(10000)
P=set(3**k for k in range(0,12))
def solve(n):
    used=[False]*(n+1)
    # always handle the largest unused element first (fewest options)
    def rec(top):
        while top>0 and used[top]: top-=1
        if top==0: return True
        used[top]=True
        # singleton
        if top in P and rec(top-1): return True
        # pairs / triples with smaller unused elements
        for p in sorted(P):
            if p<=top: continue
            r=p-top
            # pair
            if r<top and r>=1 and not used[r]:
                used[r]=True
                if rec(top-1): return True
                used[r]=False
            # triple: a<b<top with a+b=r
            for b in range(min(top-1,r-1),0,-1):
                a=r-b
                if a>=b: break
                if not used[b] and not used[a]:
                    used[a]=used[b]=True
                    if rec(top-1): return True
                    used[a]=used[b]=False
        used[top]=False
        return False
    return rec(n)
bad=[n for n in range(1,int(sys.argv[1])+1) if not solve(n)]
print('n up to',sys.argv[1],'failures:',bad)
