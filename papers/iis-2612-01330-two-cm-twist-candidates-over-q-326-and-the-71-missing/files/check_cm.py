"""Run python check_cm.py with the two LMFDB HTML downloads full and conj."""
import re
from pathlib import Path
A,B=-2174420,4936546769
assert -64*A**3-27*B**2==-163**3
assert A%163==B%163**2==0
assert 163**2+326*100==489*11**2
assert (163-10*4)%9==6 and (163+10*4)%3!=0
assert (163-(1-326))%4==(10-2)%4==0
for filename,s in [('full',1),('conj',-1)]:
    text=' '.join(re.sub('<.*?>',' ',Path(filename).read_text(encoding='utf8')).split())
    text=text.split('Hecke eigenvalues')[-1].split('Display number')[0]
    rows=re.findall(r'(\d+)\.\d+ = (.*?) \\\) \\\( (-?\d+) \\\)',text)
    assert len(rows)==25,len(rows)
    for n,ideal,target in rows:
        p=int(n)
        if p==2:
            # y^2+u^3*y=x^3+A*d^2*x+(B*d^3-u^6)/4, u=1+s*a
            k=(B*(163**3-3*163*100*326)-(1-15*326+15*326**2-326**3))//4
            t=2-sum((y*y+y-x**3-A*x-k)%2==0 for x in range(2) for y in range(2))
        elif p==49:
            # point count using norm character on F_7[a]
            def mul(z,w):
                x,y=z
                u,v=w
                return (x*u-326*y*v)%7,(x*v+y*u)%7
            d=(163,s*10)
            t=0
            for i in range(7):
                for j in range(7):
                    x=(i,j)
                    xx=mul(mul(x,x),x)
                    dx=mul(mul(d,d),x)
                    dd=mul(mul(d,d),d)
                    u,v=[4*r+4*A*q+B*w for r,q,w in zip(xx,dx,dd)]
                    t-=(pow(u*u+326*v*v,3,7)+1)%7-1
        else:
            c=int(ideal.split('a + ')[1].split('\\')[0])
            assert (c*c+326)%p==0
            d=(163-s*10*c)%p
            if not d:
                assert p==11
                d=489*pow(163+s*10*c,-1,p)%p
            assert d
            t=-sum((pow(4*x**3+4*A*d*d*x+B*d**3,(p-1)//2,p)+1)%p-1 for x in range(p))
        print(filename,n,ideal,target,t)
        assert t==int(target)
print('50/50 good-prime comparisons passed')