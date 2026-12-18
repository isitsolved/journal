"""Produce a polynomial certificate modulo 73 using schoolbook division."""
from pathlib import Path
p=73
def trim(a):
    while a and not a[-1]:a.pop()
    return a
def plus(a,b):return trim([(a[i]if i<len(a)else 0)+(b[i]if i<len(b)else 0)for i in range(max(len(a),len(b)))])
def sc(c,a):return trim([x*c for x in a])
def diff(a,b):return plus(a,sc(-1,b))
def times(*L):
    r=[1]
    for a in L:
        t=[0]*(len(a)+len(r))
        for i,x in enumerate(a):
            for j,y in enumerate(r):t[i+j]+=x*y
        r=trim(t)
    return r
def power(a,k):return times(*[a]*k)
def red(a):return trim([(v+36)%73-36 for v in a])
def div(a,b):
    a=red(a);b=red(b)
    Q=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        i=len(a)-len(b);Q[i]=a[-1]*pow(b[-1],-1,p)%p
        a=red(diff(a,[0]*i+sc(Q[i],b)))
    return red(Q),a
def inv(a,b):
    m,n=[1],[]
    while b:
        q,r=div(a,b)
        a,b=b,r
        m,n=n,red(diff(m,times(q,n)))
    assert len(a)==1
    return red(sc(pow(a[0],-1,p),m))
R=times([2,2,-3],[2,-5,4],[-5,9,-3],[25,175,224,56,140,-224,672,-96])
A=power([1,4,-14,0,35,-56,42,-12,1],3)
D=times([0]*7+[1],power([-1,1],7),[1,5,-8,1])
def expr(a):
    return '('+(' + '.join('('+str(v)+')'+('*x^'+str(i) if i else '')for i,v in enumerate(a)if v) or '0')+')'
assert R[-1]%p
for j in range(p):
    assert div(times(diff(A,sc(j,D)),inv(diff(A,sc(j,D)),R)),R)[1]==[1]
src=['import Tate','namespace Tate77','set_option maxHeartbeats 6000000','set_option maxRecDepth 8192',
     'variable {K : Type} [Lean.Grind.CommRing K]',
     'def rad (x : K) := (2+2*x-3*x^2)*(2-5*x+4*x^2)*(-5+9*x-3*x^2)*septic x',
     'def num (x : K) := (x^8-12*x^7+42*x^6-56*x^5+35*x^4-14*x^2+4*x+1)^3',
     'def den (x : K) := x^7*(x-1)^7*(x^3-8*x^2+5*x+1)']
names=[]
def equation(n,lhs,d,defs):
    q,r=div(d,R)
    assert not r
    a=diff(d,times(q,R))
    assert all(v%p==0 for v in a)
    rhs=expr(q)+'*rad x + 73*'+expr([v//p for v in a])
    src.extend(['theorem '+n+' (x : K) : '+lhs+' = '+rhs+' := by','  unfold rad septic '+defs,'  grind'])
    names.append(n)
H=inv(D,R)
equation('unitDen',expr(H)+'*den x-1',diff(times(H,D),[1]),'den')
g=div(times(A,H),R)[1]
eqs=[]
def define(n,r):
    src.append('def g'+str(n)+' (x : K) := '+expr(r))
define(1,g)
equation('ratio','num x-den x*g1 x',diff(A,times(D,g)),'num den g1')
P={1:g}
for a,b in [(1,1),(2,2),(4,4),(8,1),(8,8),(16,16),(32,32),(64,9)]:
    z=times(P[a],P[b]);n=a+b
    P[n]=div(z,R)[1]
    define(n,P[n])
    equation('step'+str(n),f'g{a} x*g{b} x-g{n} x',diff(z,P[n]),' '.join(dict.fromkeys([f'g{a}',f'g{b}',f'g{n}'])))
f=diff(P[73],g)
equation('unitGap',expr(inv(f,R))+'*(g73 x-g1 x)-1',diff(times(inv(f,R),f),[1]),'g73 g1')
src.extend(['#print axioms '+n for n in names]+['end Tate77'])
if __name__=='__main__':
    Path('Residue.lean').write_bytes(('\n'.join(src)+'\n').encode())
    print('All 73 finite values excluded, denominator invertible. Generated',len(names),'identities.')
