"""Independent, read-only crosswalk for the two archives. No compilation or rank solver."""
from hashlib import sha256
from itertools import accumulate,product
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import re,sys
if not __debug__:raise SystemExit('enable assertions')
base=Path(__file__).resolve().parent
def load(path,h):
    assert sha256(path.read_bytes()).hexdigest()==h
    return ZipFile(path)
def labels():
    for i in range(1,5):
        for p,c,t in product((11,13),range(1,7 if i==4 else 2),range(-1,7)):
            yield i,p,c,t
def slots(E):return {0,*list(accumulate(E))[:-1]}
def precision(E,b):
    # Smallest k passing all strict inequalities. The precision search is integral.
    cuts=list(accumulate(E))
    assert cuts[-1]==73
    k=0
    for j in range(2,74):
        d=1+sum(s<j for s in cuts)
        while 4*b**j*73**(73-j)>=(2**d*3**k)**2*j**j*(73-j)**(73-j):k+=1
    return k
def check(prev,current):
    for file in ('checked.txt','Small.hpp'):assert prev.read(file)==current.read(file)
    s=current.read('Export.cpp')
    block=s[s.index(b'\nvoid emit(const Mat& m,int tag){'):s.index(b'void run(int id')]
    assert block.count(b'\n')==11 and b'K a=u.lift();' in block
    s=s.replace(block,b'').replace(b'emit(a,0);emit(bmat,1);',b'printf("%d %d ",rank(a),rank(bmat));')
    s=s.replace(b'emit(*m,m==&a?2:3);',b'printf("%d ",rank(*m));')
    assert s==prev.read('Towers.cpp') and b'int rank(Mat a)' in s
    lines=[tuple(map(int,l.split()))for l in prev.read('checked.txt').splitlines()if l.strip()]
    raw=iter(l for l in current.read('raw.txt').splitlines() if l.strip())
    assert len(lines)==144
    counts=Counter()
    for k,label in enumerate(labels()):
        case=label[0]
        a=190 if case==1 else 226 if case==4 else 222
        assert a==(190 if k<16 else 222 if k<48 else 226)
        counts[a]+=1
        e=4 if case==4 else 2
        P=[8*e]*(8//e)+[8,1]
        Q=[64]+[e]*(8//e)+[1]
        rank=22 if a==190 else 21
        assert lines[k]==label+(rank,22,rank,22)
        masks=slots(P),slots(Q)
        mats=[]
        batch=current.read(f'Batch{k:03}.lean').decode()
        for j in range(4):
            line=list(map(int,next(raw).split()))
            assert tuple(line[:-5329])==(() if j else label)+(j,)
            m=line[-5329:]
            assert 0<=min(m) and max(m)<16384
            i=4*k+j
            dec=re.search(r'def a'+str(i)+r' : Matrix := \[\s*([0-9,\s]+)\]',batch)
            rows=[int(r) for r in dec[1].split(',')]
            assert len(rows)==73 and all(x<1<<1022 for x in rows)
            # Unpack by long division, requiring a zero remainder after 73 digits.
            for r,x in enumerate(rows):
                for col in range(73):
                    x,v=divmod(x,16384)
                    assert v==m[73*r+col]
                assert x==0
            assert f'theorem m{i} : Rank a{i} {lines[k][4+j]} :=' in batch
            mats.append(m)
        for j in (0,1):
            source,target=masks[j],masks[1-j]
            order,radical=mats[j],mats[j+2]
            for t,(x,y) in enumerate(zip(order,radical)):
                r,col=divmod(t,73)
                delta=int(col in source)-int(r in target)
                if delta==0:assert x==y
                elif delta==1:assert y==0
                else:assert x==0
            # At delta=-1 a mod-2 maximal-order entry alone cannot determine y.
    assert next(raw,None) is None
    assert counts=={190:16,222:32,226:96}
    print('All labels, ranks, basis scaling tests and 3,069,504 entries agree.')
    for a,c,v,bs in [(190,6,21,(985,980)),(222,6,20,(1315,1308)),(226,4,20,(1315,1308))]:
        e=4 if a==226 else 2
        s=a+2*(c-1+v)
        for h,b in zip((9541,9493),bs):
            assert (1000*(b-1))**72<=h**72*73*2**s*157**32<(1000*b)**72
            k=precision([8*e]*(8//e)+[8,1],b)
            l=precision([64]+[e]*(8//e)+[1],2*b)
            print(a,s,h,b,k,l)
if __name__=='__main__':
    args=list(map(Path,sys.argv[1:])) or [base/'../phalfv2/HalfSumsV2.zip',base/'../independence/halfsums/cert/RankCertificates.zip']
    if len(args)!=2:raise SystemExit('Pass the original and rank ZIP paths, in that order')
    with load(args[0],'01c7aad853c8763bc5e328efc1db307468b9a82b05134bd33e42cb67b29c3290')as prev, \
         load(args[1],'1731246e09275fc450cc3be4cdb401cb6596bab88e92234562dff774ead18e77')as current:
        check(prev,current)
