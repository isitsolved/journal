"""Exact test for a fixed orbital across the 73 roots. No plane assumption.
The decision concerns a graph. Its interpretation as a group test requires
a verified plane and, for the three-element orbital, linearity.
"""
from Plane import *
def precision(f,d):
    B=73*2**(72+d)*sum(c*c for c in f)
    k=2
    while 3**k<=2*B:k+=1
    return k
def orbital(f,offsets=(1,8,64)):
    monic(f)
    if not (0<len(offsets)<73 and len(set(offsets))==len(offsets)
        and all(type(i)==int and 0<i<73 for i in offsets)):raise ValueError('bad offsets')
    d=len(offsets)
    k=precision(f,d)
    j=precision(f,73-d)
    m=3**k
    rs=roots3(f)
    xs=frobenius(f,rs,k)
    r=Ring(f,m)
    a=[one]
    for i in offsets:
        a=[one]+[center(plus(v,scale(r.mul(w,xs[i]),-1)),m) for w,v in zip(a,a[1:]+[Z])]
    h=deriv(f)[::-1]
    A=[r.mul(h,v) for v in a]
    # The interpolating variable is the point itself.  The scaled element
    # already lies in the standard power basis. No linear system is needed.
    assert A[0]==h
    s=Ring(f,3)
    for i in offsets:
        v=A[0]
        for t in A[1:]:v=center(plus(s.mul(v,rs[i]),t),3)
        assert v==Z
    try:recover_complement(f,f,A,j)
    except ValueError as e:
        if str(e) not in ('nonintegral or oversized cofactor','nonzero division remainder'):raise
        return False
    return True
def linear_group(f):
    """Call only after verification of a plane AND exclusion of the field automorphism."""
    if not orbital(f):return 'PSL(3,8)'
    if orbital(f,(1,)):return 'C73'
    return 'C73:C3'
def reps():
    return [u for u in range(1,73)if u==min(u*pow(2,i,73)%73 for i in range(9))]
def main():
    c=json.loads(Path('control1u1.json').read_bytes())
    f=c['f']
    assert len(reps())==8
    print('multipliers',reps(),flush=True)
    print('trits',[(d,precision(f,d)) for d in (1,3,70,72)],flush=True)
    # This control is cyclic by its construction, independently of the test.
    assert linear_group(f)=='C73'
    print('C73 positive control: both orbitals verified',flush=True)
    f[-1]+=3
    assert not orbital(f)
    print('Three-offset graph rejected on perturbation. No group inference.',flush=True)
if __name__=='__main__':main()
