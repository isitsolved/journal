import sys
from gb1 import delta
from math import gcd
N=int(sys.argv[1]); out=[]
for n in range(4, N+1, 2):
    if n == 6: continue
    if n & (n-1) == 0: continue
    p,b,d = delta(n)
    nz={q:v for q,v in d.items() if v}
    if nz:
        m=n-2; ones=[i for i in range(m.bit_length()) if m>>i&1]
        out.append(n); print(n,'p',p,'b',b,nz,'n-2 bity',ones,flush=True)
print('pocet',len(out))
