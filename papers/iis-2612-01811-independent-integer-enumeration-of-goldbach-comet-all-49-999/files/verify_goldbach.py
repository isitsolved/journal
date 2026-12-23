#!/usr/bin/env python3
"""Independent integer-only replay of Is it solved? goldbach-comet.json."""
import hashlib, json, math, pathlib, sys
def sieve(limit):
    p=bytearray(b'\1')*(limit+1)
    p[0:2]=b'\0\0'
    for k in range(2, math.isqrt(limit)+1):
        if p[k]:
            p[k*k:limit+1:k]=b'\0'*((limit-k*k)//k+1)
    return p
def pairs(limit):
    p=sieve(limit)
    G=[0]*((limit-4)//2+1)
    primes=[i for i,b in enumerate(p) if b]
    for i,a in enumerate(primes):
        if a*2>limit: break
        for j in range(i,len(primes)):
            b=primes[j]
            n=a+b
            if n>limit: break
            if n>=4 and n%2==0: G[(n-4)//2]+=1
    return G
def trial(n):
    def prime(q):
        return q>=2 and all(q%d for d in range(2,math.isqrt(q)+1))
    return sum(prime(a) and prime(n-a) for a in range(2,n//2+1))
def verify(path):
    raw=pathlib.Path(path).read_bytes(); d=json.loads(raw)
    g=d["G"]
    assert d["n0"]==4 and d["step"]==2 and len(g)==49999
    assert all(type(x)==int and x>=0 for x in g)
    actual=pairs(100000)
    mismatches=[(4+2*i,e,a) for i,(e,a) in enumerate(zip(g,actual)) if e!=a]
    samples=list(range(4,102,2))+[998,1000,10000,99998,100000]
    assert all(actual[(n-4)//2]==trial(n) for n in samples)
    maximum=max(actual)
    return {"source_sha256":hashlib.sha256(raw).hexdigest(),"count":len(g),"range":[4,100000],"min":min(actual),"max":max(actual),"max_at":[4+2*i for i,v in enumerate(actual) if v==maximum],"sum":sum(actual),"source_sum":sum(g),"mismatch_count":len(mismatches),"first_mismatches":mismatches[:10],"trial_division_samples":len(samples),"last_count":actual[-1]}
if __name__=='__main__':
    r=verify(sys.argv[1]);print(json.dumps(r,indent=2));sys.exit(bool(r["mismatch_count"]))
