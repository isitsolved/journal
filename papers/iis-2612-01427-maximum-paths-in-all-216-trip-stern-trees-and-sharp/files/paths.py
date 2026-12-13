from rules import step, pairs, maximum, perms, compose, perm
from maxima import maximum as mx
from collections import Counter, defaultdict,deque
from itertools import product
def child(f,x,b):return step(('e',*f),x,b)
def skyline(vs):
    from bisect import bisect_left,bisect_right
    B=[];C=[];ans=[]
    for a,b,c in sorted(set(vs),reverse=True):
        j=bisect_right(B,-b)
        if j and C[j-1]>=c:continue
        i=bisect_left(B,-b);k=bisect_right(C,c)
        B[i:k]=[-b];C[i:k]=[c];ans.append((a,b,c))
    return ans
def front(f,n):
    V=[(1,1,1)]
    for i in range(n+1):
        yield V
        V=skyline(child(f,v,b) for v in V for b in (0,1))
def cover_edges(f,vs,ws):
    # For each parent, choose a dominating representative, tracking exact ties.
    import bisect
    out=[]
    for v in vs:
        row=[]
        for b in (0,1):
            a,c,d=child(f,v,b)
            for i,(x,y,z) in enumerate(ws):
                if x>=a and y>=c and z>=d:break
            else:raise ArithmeticError
            row.append((i, (x==a)+2*(y==c)+4*(z==d)))
        out.append(row)
    return out
def move(f,mask,b):
    # Equality of a sum requires equality of both summands.
    x,y,z=mask&1,(mask>>1)&1,mask>>2
    i,j,k=perm(f[b],(x,y,x&z) if b else (y,z,x&z))
    return i+2*j+4*k
def masks(vs):
    m=max(map(max,vs))
    return [(x==m)+2*(y==m)+4*(z==m) for x,y,z in vs]
def layers(f,n):
    V=next(front(f,0));S={(0,7):(1,'')};moves=[[move(f,m,b) for b in (0,1)] for m in range(8)]
    for h in range(n+1):
        A=masks(V);win={s:t for s,t in S.items() if A[s[0]]&s[1]}
        yield h,V,S,win
        W=skyline(child(f,v,b) for v in V for b in (0,1));E=cover_edges(f,V,W)
        U={}
        for (i,u),(count,w) in S.items():
            for b,(j,q) in enumerate(E[i]):
                m=moves[u][b]&q
                if m:
                    old,v=U.get((j,m),(0,w+str(b)))
                    U[j,m]=(old+count,v)
        S,V=U,W

def normalize(t):
    s,l,r=t
    return (compose(l,s),compose(r,s))
def undo(s,m):
    return sum(1<<perms[s][j] for j in range(3) if m&(1<<j))
def locate(t,n):
    """Return max, vertex count, coordinate count, and a zero-based unrank function."""
    if n<0:raise ValueError(n)
    f=normalize(t);edges=[];reached=[{(0,7)}]
    V=[(1,1,1)]
    for _ in range(n):
        W=skyline(child(f,v,b) for v in V for b in (0,1))
        E=cover_edges(f,V,W)
        T={(i,u):[(j,move(f,u,b)&q) for b,(j,q) in enumerate(E[i])] for i,u in reached[-1]}
        edges.append(T)
        reached.append({s for row in T.values() for s in row if s[1]})
        V=W
    A=masks(V)
    out={(i,u):undo(t[0],A[i]&u) for i,u in reached[-1]}
    suffix=[{s:(int(bool(q)),q.bit_count()) for s,q in out.items()}]
    for T in reversed(edges):
        prev=suffix[-1]
        suffix.append({s:tuple(x+y for x,y in zip(prev.get(a,(0,0)),prev.get(b,(0,0))))
                       for s,(a,b) in T.items()})
    suffix.reverse()
    C,H=suffix[0][0,7]
    def unrank(k):
        if not 0<=k<C:raise IndexError(k)
        s=(0,7);w=''
        for j,T in enumerate(edges):
            left=suffix[j+1].get(T[s][0],(0,0))[0]
            b=int(k>=left)
            k-=b*left
            w+=str(b);s=T[s][b]
        return w,[j+1 for j in range(3) if out[s]&(1<<j)]
    return max(map(max,V)),C,H,unrank
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description='Find all maximum words, in lexicographic order.')
    parser.add_argument('triple',nargs=3,choices=list(perms))
    parser.add_argument('depth',type=int)
    parser.add_argument('--index',type=int,help='only this word, zero based')
    args=parser.parse_args()
    M,C,H,get=locate(tuple(args.triple),args.depth)
    print('maximum',M,'words',C,'entries',H)
    for k in range(C) if args.index is None else [args.index]:
        w,j=get(k);print(k,w or 'epsilon',j)

