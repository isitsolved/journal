"""Monodromy and cyclic kernel calculations for the colored branch locus."""
from pathlib import Path
import json
from math import lcm,isqrt
from collections import Counter
if not __debug__:raise SystemExit('enable assertions')
def mul(f,g):return [f[j] for j in g]
def cycles(f):
    n=len(f)
    assert sorted(f)==list(range(n))
    ids=[None]*n
    seq=[]
    for i in range(n):
        if ids[i]!=None:continue
        row=[]
        j=i
        while ids[j]==None:
            ids[j]=len(seq)
            row.append(j);j=f[j]
        assert j==i
        seq.append(row)
    return seq,ids
def power(f,n):
    r=list(range(len(f)))
    for c in cycles(f)[0]:
        for i,k in enumerate(c):r[k]=c[(i+n)%len(c)]
    return r
def down(f,g):
    seq,ids=cycles(f)
    r=[ids[g[c[0]]] for c in seq]
    assert all(r[ids[i]]==ids[g[i]] for i in range(len(f)))
    return r
def prof(g):return Counter(map(len,cycles(g)[0]))
def word(a,b,w):
    r=list(range(len(a)))
    for x in w:r=mul(r,a if x=='a' else b)
    return r
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def trans(a,b):
    s={0}
    o=[0]
    for i in o:
        for j in (a[i],b[i]):
            if j not in s:s.add(j);o.append(j)
    assert len(s)==len(a)
def rotate(f,g):
    seq,ids=cycles(f)
    assert all(len(c)==3 for c in seq)
    assert mul(f,g)==mul(g,f)
    return [seq[ids[g[i]]].index(g[i]) for i,j,k in seq]
def main(data):
    t=data['gamma']
    a,b,f=[down(t,data[k]) for k in ('q1','p2','phi')]
    assert prof(t)=={2:2277} and prof(f)=={3:759}
    assert a==down(t,data['q3'])
    trans(a,b)
    aa,bb=down(f,a),down(f,b)
    for g,h in [(a,aa),(b,bb),(mul(a,b),mul(aa,bb))]:
        print('profiles',dict(sorted(prof(g).items())),dict(sorted(prof(h).items())))
        print('rotation sum',sum(rotate(f,g))%3,'sign',(-1)**(len(h)-sum(prof(h).values())))
        z=power(g,lcm(*prof(h).keys()))
        assert down(f,z)==list(range(759))
        print('kernel',Counter(rotate(f,z)))
    assert sum(rotate(f,a))%3==sum(rotate(f,b))%3==0
    w='aaaaaabaaaabb'
    u=word(aa,bb,w)
    assert prof(u)=={739:1,17:1,2:1,1:1} and prime(739)
    assert prof(power(u,34))=={739:1,1:20}
    assert prof(power(u,12563))=={2:1,1:757}
    full=word(a,b,w)
    assert prof(full)=={2217:1,17:3,2:3,3:1}
    zz=power(full,25126)
    assert down(f,zz)==list(range(759))
    assert Counter(rotate(f,zz))=={1:739,0:19,2:1}
    print('word',w,prof(u),prof(full),Counter(rotate(f,zz)))
if __name__=='__main__':main(json.loads(Path('classes.json').read_text(encoding='utf8')))
