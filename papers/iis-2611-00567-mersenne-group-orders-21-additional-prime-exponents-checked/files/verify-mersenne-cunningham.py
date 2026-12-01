import collections, hashlib, math, re, sys
from sympy import isprime, primerange

raw=open(sys.argv[1],'rb').read()
rows={}
p=None
for line in raw.decode('ascii').splitlines()[1:]:
    if re.match(r'^\s*Table 2\+',line): break
    head=re.match(r'^ {1,4}(\d{1,4}) +(.+)',line)
    if head:
        p=int(head[1]); rows[p]=head[2]
    elif p and line.strip():
        rows[p]+=line.strip()
complete={2:[3]}
partial=[]
failure=[]
relations=0
for p in primerange(3,1500):
    s=rows[p].replace('\\','').replace(' ','')
    if not re.fullmatch(r'[.0-9PC*]+',s):
        failure.append((p,s)); continue
    parts=[w for w in s.split('.') if w]
    primes=[]; co=[]
    for token in parts:
        if re.fullmatch(r'[PC]\d+',token): co.append(token)
        else:
            assert token.isdecimal(),(p,s,token)
            primes.append(int(token))
    M=2**int(p)-1
    prod=math.prod(primes)
    assert M%prod==0,(p,s)
    if co:
        assert len(co)==1,(p,s)
        q=M//prod
        assert len(str(q))==int(co[0][1:]),(p,s)
        if co[0].startswith('C'):
            assert not isprime(q)
            partial.append((p,len(primes),len(str(q))))
            continue
        primes.append(q)
    assert math.prod(primes)==M and all(isprime(q) for q in primes),(p,s)
    complete[p]=primes
assert not failure,failure
for p,fs in complete.items():
    counter=collections.Counter(fs)
    for r,k in counter.items():
        assert k<=2,(p,r,k)
        for q in counter.keys()-{r}:
            assert pow(r,k,q)!=1,(p,r,k,q)
            relations+=1
print('sha256',hashlib.sha256(raw).hexdigest())
print('complete',len(complete),'new over 1201',sum(p>1201 for p in complete),'not squarefree',[p for p,f in complete.items() if len(f)!=len(set(f))])
print('partial',len(partial),partial,'comparisons',relations)
print('complete p above 1201',[p for p in complete if p>1201])
