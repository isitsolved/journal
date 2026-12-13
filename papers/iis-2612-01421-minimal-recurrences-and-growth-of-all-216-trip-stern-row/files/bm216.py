"""Optional independent finite check of the minimal orders.
Put next to verify.py and coefficients.json from trip216.zip. Run python bm216.py.
Only the direct tree, not the recurrence data, is used to generate input.
This script tests the conclusion. The infinite proof is in the Lean project.
"""
from pathlib import Path
import json
from verify import maxima, ROWS

def berlekamp_massey(s,p=17):
    c,b=[1],[1]
    ell=0
    shift=1
    prev=1
    for n,x in enumerate(s):
        discrepancy=sum(c[j]*s[n-j] for j in range(ell+1))%p
        if not discrepancy:
            shift+=1
            continue
        old=c[:]
        a=discrepancy*pow(prev,-1,p)%p
        needed=shift+len(b)
        if needed>len(c):
            c.extend([0]*(needed-len(c)))
        for j,y in enumerate(b):
            c[j+shift]=(c[j+shift]-a*y)%p
        if 2*ell<=n:
            ell=n+1-ell
            b=old
            prev=discrepancy
            shift=1
        else:
            shift+=1
    return c[:ell+1]

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cert=json.loads(Path(__file__).with_name('coefficients.json').read_text(encoding='utf-8'))
    for name,pairs in ROWS.items():
        # A fixed common cut, independent of the family and of the proposed order.
        seq=maxima(pairs[0],2111)
        modseq=[x%17 for x in seq]
        recovered=berlekamp_massey(modseq[32:2080])
        assert all(sum(a*modseq[i-j] for j,a in enumerate(recovered))%17==0
                   for i in range(2080,2112))
        Q=cert['families'][name]['Q']
        assert recovered==[x%17 for x in Q],name
        terms=[(i,x) for i,x in enumerate(Q) if x]
        residuals=[sum(x*seq[n-i] for i,x in terms if i<=n) for n in range(len(seq))]
        P=cert['families'][name]['P']
        assert residuals==P+[0]*(len(seq)-len(P))
        print(name,'order',len(recovered)-1,'first output',len(P),'checked through',len(seq)-1,flush=True)
    print('All eight recovered polynomials and integer residuals agree.')

if __name__=='__main__':main()

