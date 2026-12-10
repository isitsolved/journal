# test per-k coefficientwise: (1+x^k)*O_k(x) <= x^{2k} prod_{i>=k} 1/(1-x^i)
import sys
S=int(sys.argv[1])  # max x-power
def unres(a,j):
    for s in range(j,len(a)): a[s]+=a[s-j]
bad=[]
for k in range(1,S//2+1):
    # O_k: partitions in q of weight 2s, odd parts >=2k+1, at least one = 2k+1; index by q-weight
    W=2*S
    b=[0]*(W+1); b[0]=1
    for o in range(2*k+1,W+1,2): unres(b,o)
    # at least one 2k+1: multiply by q^{2k+1}
    O=[0]*(W+1)
    for w in range(W+1-(2*k+1)): O[w+2*k+1]=b[w]
    Ox=[O[2*s] for s in range(S+1)]
    L=Ox[:]
    for s in range(k,S+1): L[s]+=Ox[s-k]
    r=[0]*(S+1); r[0]=1
    for i in range(k,S+1): unres(r,i)
    R=[0]*(S+1)
    for s in range(2*k,S+1): R[s]=r[s-2*k]
    for s in range(S+1):
        if L[s]>R[s]: bad.append((k,s,L[s],R[s]))
print('violations',len(bad),bad[:20])
