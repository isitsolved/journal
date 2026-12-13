"""Audit certificates and check the actual addresses independently."""
from counts import *
from grammar import certify, F as tree6,G as tree8,Z,T,A6,A8,root
from regular import series
from mat import A,B,Y,Q,J,Z as vectors,mv,tr,mul as mm,dot,sub
from bisect import bisect_left,bisect_right
def strict_matrix():
    # Chronological slide. Test Q, Y and the three generators preceded by Y.
    unit=((1,0,0),(0,1,0),(0,0,1))
    rays=vectors+[x for a in [Y,A,B] for x in tr(a)]
    for m,i in [(A,1),(B,0)]:
        for g in [Y,Q]+[mm(Y,v) for v in [unit,Y,Q]]:
            d=mv(J,mv(sub(mm(g,m),mm(m,g)),vectors[i]))
            assert [j for j,z in enumerate(vectors) if dot(d,z)<=0]==[i]
            assert dot(d,vectors[i])==0
            assert all(dot(d,mv(a,z))>0 for a in [Y,A,B] for z in rays)
    D=((2,1),(1,1));X=((3,1),(2,1));q=((2,1),(2,0));I=((1,0),(0,1))
    def act(x,ls):
        for m in ls:x=mv(m,x)
        return x
    for U,V,W in product((I,q),repeat=3):
        for x in [(1,1),(2,1)]:
            a=act(x,[X,X,X,U,V,W]);b=act(x,[D,U,D,V,D,W,D])
            assert all(dot((k,1),a)>dot((k,1),b) for k in (1,4))
    for g,c in [(I,1),(q,3)]:
        for x in I:assert dot((2,1),act(x,[X,g]))-dot((3,1),act(x,[D,g]))==c*(x[0]-x[1])
def win6(n):
    i,w,order=[(0,'aAb','a'),(2,'aB',''),(0,'BaBbB','a'),(1,'Aa',''),
        (0,'a',''),(2,'aBbB','a'),(0,'aAbAcAd','adb'),(1,'a',''),(0,'aB',''),
        (1,'AaAbAc','cb'),(0,'aAbAc','ac'),(2,'a',''),(0,'BaB',''),(1,'AaAb','b')][n%14]
    g,rem=divmod(n-4-len(Z[i])-w.count('A')*10-w.count('B')*18,14)
    assert rem==0 and g>=0
    k,r=divmod(g,1+len(order))
    blocks=[{'A':A6[0],'B':A6[2]}.get(c,A6[1]*(k+int(c in order[:r]))) for c in w]
    return {Z[u]+''.join(ls)+'01'+T[v]+'0'+b for u,v,ls in ((i,0,blocks),(0,i,blocks[::-1])) for b in '01'}
def win8(n):
    D,X=A8
    for d,offset,extra in [(4,2,()),(4,5,(0,)),(8,8,(0,0)),(8,12,(0,1)),
                              (12,11,(0,0,0)),(12,15,(0,1,0)),(12,19,(0,1,1))]:
        k,r=divmod(n-offset,d)
        if r or k<0:continue
        if not extra:return {s+b for s in [X*k+'1',D+X*(k-1)+'11'] for b in '01'}
        return {''.join(D+X*(k+j) for j in runs)+'1'+b for runs in [extra,extra[::-1]] for b in '01'}
    raise ValueError(n)
def raw(name,N):
    # No cone or mask code. Keep all words not strictly dominated. A Fenwick
    # tree stores max third coordinate for strictly larger first and second.
    V=[(1,1,1,'')]
    for n in range(N+1):
        m=max(max(x,y,z) for x,y,z,w in V)
        hits={w:sum(t==m for t in (x,y,z)) for x,y,z,w in V if m in (x,y,z)}
        yield n,m,hits
        U=[]
        for a,b,c,w in V:
            if name==six:U.extend([(a+c,c,b,w+'0'),(a,a+c,b,w+'1')])
            else:U.extend([(b,a+c,c,w+'0'),(a,b,a+c,w+'1')])
        U.sort(reverse=True)
        B=sorted({-b for a,b,c,w in U})
        mxs=[0]*(len(B)+1);V=[]
        i=0
        while i<len(U):
            j=i
            while j<len(U) and U[j][0]==U[i][0]:
                a,b,c,w=U[j];k=bisect_left(B,-b);v=0
                while k:
                    v=max(v,mxs[k]);k-=k&-k
                if v<=c:V.append(U[j])
                j+=1
            while i<j:
                a,b,c,w=U[i];k=bisect_right(B,-b)
                while k<len(mxs):
                    mxs[k]=max(mxs[k],c);k+=k&-k
                i+=1
def check(out):
    data,labels=catalogue()
    save(out,data,labels)
    # Least common denominator, with a matching lower bound from summing two series.
    a,b=data['M8']['C']['Q'],data['M10']['C']['Q']
    lc=exact(mul(a,b),gcd(a,b))
    assert len(lc)==65 and exact(lc,a)==[1,0,-1,0,2,0,-1,0,1]
    result={'denominator':lc}
    for mode in ('C','H'):
        P={k:mul(d[mode]['P'],exact(lc,d[mode]['Q'])) for k,d in data.items()}
        assert max(map(len,P.values()))==len(P['M8'])==87
        assert P['M8'][-1]==2
        u=add(P['M8'],P['M10'])
        result[mode]=dict(numerators=P,bez_sum=bez(u,lc))
    (out/'common.json').write_bytes((json.dumps(result,indent=1)+'\n').encode())
    strict_matrix()
    cert=certify()
    (out/'cuts.json').write_bytes((json.dumps(cert,indent=1)+'\n').encode())
    print('strict cuts',[(len(d['final']),len(d['tails'])) for d in cert])
    assert len(data)==12 and len(labels)==36
    for h in ('C','H'):
        assert len({tuple(value(u[h],n) for n in range(15)) for u in data.values()})==12
        for row in data.values():
            r=row[h];a,b,c=r['bez'];p,q=r['P'],r['Q']
            assert add(mul(a,p),mul(b,q))==add([1],[17*t for t in c])
            assert abs(q[-1])==1 and p[-1] and q[0]==1
            for n in range(2*r['p']+len(p)+len(q)+r['s']):
                assert sum(k*value(r,n-i) for i,k in enumerate(q) if i<=n)==(p[n] if n<len(p) else 0)
    for f,tag in labels.items():
        name=maximum(*f);row=data[tag]
        if name in special:continue
        for n,v in enumerate(series(*dfa(f),400)):
            assert v==tuple(value(row[k],n) for k in ('C','H'))
    for name,(f,N,p) in special.items():
        row=data[labels[f]]
        with (out/(name+'.csv')).open('w',newline='') as h:
            writer=csv.writer(h);writer.writerow(['n','max','C','H','all_winning_words'])
            for n,m,hits in raw(name,420):
                if n>=N:
                    assert hits.keys()==(win6 if name==six else win8)(n)
                    assert m==mx(name,n)
                c,t=len(hits),sum(hits.values())
                assert (c,t)==tuple(value(row[k],n) for k in ('C','H'))
                writer.writerow([n,m,c,t,' '.join(sorted(hits))])
        print(name,'strict independent enumeration OK, n=0..420')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    check(Path(sys.argv[1] if len(sys.argv)>1 else 'replay'))
    print('All checks passed')

