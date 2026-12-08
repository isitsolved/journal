# float evaluator of the two-shift certificate: returns N, D, N/D
import numpy as np
from math import factorial
def ND(scale, c, L, R, zmax=64.0, nz=400000, nu=20000):
    L=np.asarray(L,float); R=np.asarray(R,float); m=len(L)
    n=np.arange(1,m+1)
    full=2*scale*np.exp(c)*np.sum(L/(1+scale)**(2*n)) + 2*scale*np.sum(R/(1+scale)**(2*n))
    U=c/scale; u=np.linspace(0,U,nu+1)
    y=sum(L[k]*u**(2*k+1)/factorial(2*k+1) for k in range(m))
    f=np.exp(-(1+scale)*u)*2*np.maximum(y,0)
    integ=np.trapezoid(f,u)
    N=full-2*scale*np.exp(c)*integ
    z=np.linspace(0,zmax,nz+1); v=1/(1+1j*z)**2
    PL=np.polyval(L[::-1],v); PR=np.polyval(R[::-1],v)
    H=v*(PL+np.exp(-1j*c*z/scale)*PR)
    tail=sum(abs(b)/((2*k-1)*zmax**(2*k-1)) for row in (L,R) for k,b in enumerate(row,1))
    D=(np.trapezoid(np.abs(H),z)+tail)/np.pi
    return N,D,N/D
if __name__=='__main__':
    import json
    p=json.load(open('top_payload.json'))
    print(ND(float(p['scale']),float(p['shifts'][0]),[float(x) for x in p['coefficients'][0]],[float(x) for x in p['coefficients'][1]]))
