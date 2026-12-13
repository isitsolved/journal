"""Generate all multiplicity sequences and their reduced rational series."""
from regular import dfa,periods
from paths import *
from polys import add,mul,exact,gcd,bez,trim,F
import json,csv,sys
from pathlib import Path
six,eight='A271486','A271488'
special={six:(('13','23'),100,168),eight:(('23','e'),19,24)}
def law(name,n):
    if name==six:
        r=n%14
        if r in [1,3,5,7,8,9,11,13]:return 4
        if r==4 or r==12:return 2
        # The free run total g in the four symmetric shapes.
        g=(n-{0:14,2:58,6:34,10:24}[r])//14
        return 2+2*(g%3==1 if r==10 else g%2)
    return 2+2*(n%4==2 or n%8==4 or n%12==7)
def hard(name):
    f,N,p=special[name]
    seq=[]
    for n,V,S,win in layers(f,N-1):
        a=sum(k for k,w in win.values())
        b=sum(k*(u&masks(V)[i]).bit_count() for (i,u),(k,w) in win.items())
        assert a==b or n==0
        seq.append((a,b))
    return seq+[(law(name,n),)*2 for n in range(N,N+p)],p
def shortest(S,p):
    a=S[-p:]
    r=next(i for i in range(1,p+1) if a==a[i:]+a[:i])
    s=max([i+1 for i in range(len(S)-r) if S[i]!=S[i+r]]+[0])
    return S[:s],S[s:s+r]
def rational(pre,cycle):
    p=len(cycle)
    D=[1]+[0]*(p-1)+[-1]
    N=add(mul(pre,D),[0]*len(pre)+cycle)
    # Cancel cyclotomic factors by exact small polynomial divisions.
    cycl={}
    from polys import div
    for d in range(1,p+1):
        if p%d:continue
        z=[1]+[0]*(d-1)+[-1]
        for k,r in cycl.items():
            if d%k==0:z=exact(z,r)
        cycl[d]=z
        if not div(N,z)[1]:
            N=exact(N,z);D=exact(D,z)
    return N,D

def catalogue():
    data={};labels={};names={}
    for f in pairs:
        name=maximum(*f)
        if name in special:pre,cycle=shortest(*hard(name))
        else:pre,cycle=periods(*dfa(f))
        key=str((pre,cycle))
        tag=names.setdefault(key,'M'+str(len(names)+1))
        labels[f]=tag
        if tag in data:continue
        row=dict(families=[],pairs=[],pre=pre,cycle=cycle,period=len(cycle),start=len(pre),
                 mean=str(F(sum(x for x,y in cycle),len(cycle))))
        for j,mode in enumerate(('C','H')):
            u,v=shortest([x[j] for x in pre+cycle],len(cycle))
            a,b=rational(u,v)
            row[mode]=dict(s=len(u),p=len(v),pre=u,cycle=v,P=a,Q=b,order=len(b)-1,
                           first=max(len(a),len(b)-1),bez=bez(a,b))
        data[tag]=row
    for f,tag in labels.items():
        name=maximum(*f)
        data[tag]['pairs'].append(f)
        if name not in data[tag]['families']:data[tag]['families'].append(name)
    return data,labels
def value(record,n):
    if n<0:raise ValueError(n)
    return record['pre'][n] if n<record['s'] else record['cycle'][(n-record['s'])%record['p']]
def save(out,data,labels):
    out.mkdir(exist_ok=True)
    (out/'laws.json').write_bytes((json.dumps(data,indent=1)+'\n').encode())
    with (out/'trees.csv').open('w',newline='') as h:
        w=csv.writer(h);w.writerow('sigma left right p q family law mean C_start C_period C_order C_first H_start H_period H_order H_first'.split())
        for t in product(perms,repeat=3):
            f=normalize(t);tag=labels[f];v=data[tag]
            w.writerow([*t,*f,maximum(*f),tag,v['mean'],*[v[x][y] for x in ('C','H') for y in ('s','p','order','first')]])
if __name__=='__main__':
    data,labels=catalogue()
    if len(sys.argv)==5:
        t=tuple(sys.argv[1:4]);n=int(sys.argv[4])
        tag=labels[normalize(t)]
        print(tag,'words',value(data[tag]['C'],n),'coordinates',value(data[tag]['H'],n))
    else:
        for t,d in data.items():
            print(t,len(d['pairs'])*6,d['families'],d['mean'],d['C']['pre'], d['C']['cycle'][:6],[[d[m][k] for k in ('s','p','order','first')] for m in ['C','H']])
        save(Path('results'),data,labels)

