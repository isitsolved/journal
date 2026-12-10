"""Opakovaná Abelova sumace pro Σ_{ν≥1} χ(ν) g(ν), χ periodický (mod P) se střední hodnotou 0.
Σ χ g = Σ_{k=1}^{K} m_k (∇^{k-1} g)(1) + Σ_ν Y_K(ν)(∇^K g)(ν),  ∇h(ν)=h(ν)−h(ν+1),  |zbytek| ≤ B_K ∫_1^∞ |g^{(K)}|."""
from fractions import Fraction as Fr
def chi0(nu):
    r=nu%24; return 1 if r in (1,5,7,11) else (-1 if r in (13,17,19,23) else 0)
def abel(chi,P,K):
    L=P*(K+3)
    a=[Fr(0)]+[Fr(chi(nu)) for nu in range(1,L+1)]
    ms=[]
    for k in range(K):
        A=[Fr(0)]
        for nu in range(1,L+1): A.append(A[-1]+a[nu])
        m=sum(A[1:P+1])/P
        assert all(A[nu]==A[nu+P] for nu in range(1,L-P+1)), 'neperiodické'
        ms.append(m); a=[Fr(0)]+[A[nu]-m for nu in range(1,L+1)]
    B=max(abs(x) for x in a[1:P+1])
    return ms,B
if __name__=='__main__':
    ms,B=abel(chi0,24,5)
    print('m_k =',[str(x) for x in ms],' B_5 =',B)
