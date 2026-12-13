"""Rebuild the catalogue from scratch, including independent full binary tree checks."""
import csv,json,sys
from pathlib import Path
from regular import *
from rigidity import X,Y,WY,WX,poly,verify
def direct(s,v):
    # Apply each cycle to the source positions rather than using the permutation table.
    if s=='e':return v
    t=list(v)
    for i,c in enumerate(s):t[int(c)-1]=v[int(s[i-1])-1]
    return tuple(t)
def brute(t,end,auto):
    s,l,r=t;row=[(1,1,1)];states=[0]
    for n in range(end+1):
        m=max(map(max,row));hits=[]
        for i,v in enumerate(row):
            h=[j+1 for j,x in enumerate(v) if x==m]
            if h:hits.append((format(i,'0%db'%n) if n else '',h))
            if auto:
                A,E=auto
                assert undo(s,A[states[i]])==sum(1<<(j-1) for j in h)
        a,b,c,get=locate(t,n)
        assert (a,b,c)==(m,len(hits),sum(len(h) for w,h in hits))
        assert [get(i) for i in range(b)]==hits
        if n==end:break
        nex=[]
        for v in row:
            x,y,z=direct(s,v)
            nex.extend([direct(l,(y,z,x+z)),direct(r,(x,y,x+z))])
        row=nex
        if auto:states=[j for i in states for j in E[i]]
def cover_every(A,E):
    # Tree of prefixes of accepted words. Its minimal ray cover is the supremum
    # of finite antichain sizes (including terminal accepted prefixes).
    good={i for i,x in enumerate(A) if x}
    while True:
        t=good|{i for i,row in enumerate(E) if any(j in good for j in row)}
        if t==good:break
        good=t
    def dfs(v):
        i=v[-1]
        if i in v[:-1]:
            return None if any(sum(j in good for j in E[x])>1 for x in v[v.index(i):-1]) else 1
        z=[dfs(v+[j]) for j in E[i] if j in good]
        return None if None in z else sum(z) or 1
    return dfs([0]) or 'aleph0'
def table():
    data={};catalogue=[];autos={};counts=Counter()
    for f in pairs:
        name=maximum(*f);tag=','.join(f)
        failure=4 if name in ('A271486','A271487') else 5 if name[0]=='A' else None
        if name in ('A271486','A271488'):
            densities=['0','1/14'] if name=='A271486' else ['0','1/4','1/2']
            data[tag]=dict(name=name,first_failure=failure,regular=False,cover='aleph0',cover_all='aleph0',
                densities=densities,perfect=[],selector='paths.locate')
            continue
        A,E=dfa(f);autos[f]=(A,E)
        a,e=boolean(A,E)
        rays=perfect(a,e)
        if name=='A271487':
            terminal(a,e);k='aleph0';example=[]
        else:
            k={'A271485':2,'A271489':3}.get(name,1)
            assert all(not cover(a,e,n) for n in range(1,k))
            example=cover(a,e,k)
            assert len(example)==k
        assert bool(rays)==(k==1)
        if rays:counts[len(rays)]+=6
        s,p=periods(A,E)
        for n,(b,c) in enumerate(s+p):
            if n>0:assert b%2==0 and (b==c or (name=='Padovan' and n==2 and (b,c)==(4,8)))
        assert all(b==c and b%2==0 for b,c in p)
        cert=None
        if name!='Fibonacci':
            n,d,co,V,_,_=gather(f)
            cert=dict(start=n,period=d,coefficients=co,initial_fronts=V[n:n+3*d])
        data[tag]=dict(name=name,first_failure=failure,regular=True,cover=k,cover_all=cover_every(a,e),cover_example=example,
            densities=list(map(str,cycles(a,e))),perfect=rays,Moore=[A,E],DFA=[a,e],
            count_prefix=s,count_cycle=p,certificate=cert)
    for t in product(perms,repeat=3):
        f=normalize(t);tag=','.join(f);rec=data[tag]
        brute(t,10 if t[0]=='e' else 7,autos.get(f))
        catalogue.append([*t,*f,rec['name'],rec['first_failure'] or 'never',len(rec['perfect']),
            ' '.join(rec['perfect']),rec['regular'],len(rec['DFA'][0]) if rec['regular'] else '',
            rec['cover'],' '.join(rec['densities']),rec['densities'][-1],
            ' '.join(rec.get('cover_example',[])),len(rec['count_prefix']) if rec['regular'] else '',
            ' '.join(str(x) for x,y in rec.get('count_cycle',[])),rec['cover_all']])
    print('all tie covers',Counter(x[-1] for x in catalogue))
    print('perfect ray counts',counts,'covers',Counter(x[11] for x in catalogue))
    print('automata',len(autos),'count patterns',len({str((v['count_prefix'],v['count_cycle'])) for v in data.values() if v['regular']}))
    return data,catalogue
def save(out):
    data,rows=table()
    out.mkdir(exist_ok=True)
    (out/'automata.json').write_bytes((json.dumps(data,indent=1)+'\n').encode())
    with (out/'catalogue.csv').open('w',newline='') as h:
        w=csv.writer(h);w.writerow('sigma left right p q family first_failure perfect_count perfect regular dfa_size cover densities best_density cover_example cycle_start word_count_cycle cover_all'.split())
        w.writerows(rows)
    with (out/'counts.csv').open('w',newline='') as h:
        w=csv.writer(h);w.writerow(['p','q','depth','words','entries'])
        for f in pairs:
            rec=data[','.join(f)]
            if rec['regular']:
                for n,(a,b) in enumerate(series(*rec['Moore'],337)):
                    u=rec['count_prefix'];v=rec['count_cycle']
                    assert (a,b)==(u[n] if n<len(u) else v[(n-len(u))%len(v)])
                    w.writerow([*f,n,a,b])
            else:
                name=maximum(*f);values=[]
                for n,V,S,win in layers(f,336):
                    a=sum(x for x,y in win.values())
                    b=sum(x*(masks(V)[j]&m).bit_count() for (j,m),(x,y) in win.items())
                    assert n==0 or a==b and a%2==0
                    if name!='A271486' or n>=100:assert max(map(max,V))==mx(name,n)
                    w.writerow([*f,n,a,b]);values.append(a)
                p=168 if name=='A271486' else 24
                # Descriptive data only. No extrapolation used in the proof.
                print(f,'last observed discrepancy at lag',p,max(i for i in range(len(values)-p) if values[i]!=values[i+p]))
    for f,P,W,L,bad in [(('13','23'),Y,WY,168,6),(('23','e'),X,WX,24,3)]:
        poly(f,P,W);verify(f,P,L,bad)
    print('All checks passed')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Please run without -O')
    save(Path(sys.argv[1] if len(sys.argv)>1 else 'replay'))

