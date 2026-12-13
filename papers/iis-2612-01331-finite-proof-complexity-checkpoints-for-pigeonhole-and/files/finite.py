from itertools import combinations,product
from functools import cache
F=frozenset
def up(db,c):
    v={-x for x in c}
    while True:
        n=len(v)
        for a in db:
            if a&v:continue
            w=[x for x in a if -x not in v]
            if not w:return True
            if len(w)==1:v.add(w[0])
        if len(v)==n:return False
def replay(skip):
    db=[F(1+10*i+j for j in range(4)) for i in range(5)]
    db+=[F((-1-10*i-j,-1-10*k-j)) for i,k in combinations(range(5),2) for j in range(4)]
    assert len(db)==45
    for i,s in enumerate('-00 11 -22;-00 -31;-00 -41;-00 32;-00;-01 10 -22;-01 -30;-01 -40;-01 32;-01;-02 10 -21;-02 -30;-02 -40;-02 31;-02;-03 10 -21;-03 -30;-03 -40;-03 31'.split(';'),1):
        if i==skip:continue
        c=F((-1 if x.startswith('-') else 1)*(1+abs(int(x))) for x in s.split())
        assert not up(db,[])
        if not up(db,c):return i
        db.append(c)
    return 'pass' if up(db,[]) else '-'
print(replay(0),[replay(i) for i in range(1,20)])
def fixture(order,W):
    e=order.split()
    adj=[sum(1<<j for j,y in enumerate(e) if x!=y and set(x)&set(y)) for x in e]
    @cache
    def tw(m):
        if not m:return 0
        best=15
        for i in range(15):
            if not m>>i&1:continue
            seen=1<<i
            a=adj[i]
            while a&~m&~seen:
                bit=(a&~m&~seen)&-(a&~m&~seen)
                seen|=bit
                a|=adj[bit.bit_length()-1]
            best=min(best,max((a&m&~(1<<i)).bit_count(),tw(m^(1<<i))))
        return best
    print(tw(32767),tw.cache_info())
    vs=[[j+1 for j,x in enumerate(e) if str(i) in x] for i in range(10)]
    print([sum(all(sum((m>>(j-1))&1 for j in v)%2==(i==0 and odd) for i,v in enumerate(vs)) for m in range(32768)) for odd in [0,1]])
    db={F(j*s for j,s in zip(v,r)) for i,v in enumerate(vs) for r in product([-1,1],repeat=3) if (r.count(-1)%2)!=(i==0)}
    assert len(db)==40
    def resolve(a,b,x):
        c=(a|b)-{x,-x}
        if not any(-y in c for y in c):return c
    parents={a:() for a in db}
    live=set(db)
    width=3
    for x in range(1,16):
        pos=[a for a in live if x in a]
        neg=[a for a in live if -x in a]
        live.difference_update(pos+neg)
        for a,b in product(pos,neg):
            c=resolve(a,b,x)
            if c is not None:
                live.add(c)
                parents.setdefault(c,(a,b))
                width=max(width,len(c))
    seen=set()
    def visit(c):
        if c in seen:return
        seen.add(c)
        for a in parents[c]:visit(a)
    visit(F())
    print('width, nodes',width,len(seen))
    by={i:[] for i in range(-15,16)}
    q=list(db)
    for a in q:
        for x in a:
            for b in by[-x]:
                if len(a|b)>W+1:continue
                c=resolve(a,b,x)
                if c is not None and c not in db:
                    db.add(c);q.append(c)
            by[x].append(a)
    print('closure',len(db),F() in db)
fixture('01 23 56 78 05 16 40 95 27 38 12 34 67 89 49',5)
fixture('01 12 23 34 40 05 27 57 38 96 16 49 79 68 85',6)