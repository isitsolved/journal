import ctypes, math, subprocess
import numpy as np
T=np.ctypeslib.ndpointer(dtype=np.int32,ndim=1,flags='C_CONTIGUOUS')
fill=ctypes.CDLL('./hecke.so').fill
fill.argtypes=[T,ctypes.c_int,T,ctypes.c_int,T,ctypes.c_int]; fill.restype=None
def coefficients(c,d,h,N,H):
    A,B=c**(2*h),d**(2*h); M=20*H
    init=f'E=ellinit([0,{A-B},0,{-A*B},0]);'
    def gp(s):
        r=subprocess.run(['gp','-fq','-s','64M','--default','nbthreads=1'],input=init+s+'\n',text=True,capture_output=True,check=True)
        assert not r.stderr; return r.stdout.strip()
    assert int(gp('print(ellglobalred(E)[1])'))==N
    assert int(gp('print(ellrootno(E))'))==-1
    bad=np.fromstring(gp('print(Vec(factor(ellglobalred(E)[1])[,1]))')[1:-1],sep=',',dtype=np.int64)
    bad=bad[bad<=M].astype(np.int32)
    a=np.zeros(M+1,dtype=np.int32); small=[]
    for l in range(2,M+1,250000):
        r=min(M,l+249999)
        s=gp(f'P=primes([{l},{r}]);print(Vecsmall(concat(P,apply(p->ellap(E,p),P))))')
        p,v=np.split(np.fromstring(s[len('Vecsmall(['):-2],sep=',',dtype=np.int32),2)
        a[p]=v; small.extend(p[p<=math.isqrt(M)])
    fill(a,M,np.array(small,dtype=np.int32),len(small),bad,len(bad))
    assert np.array_equal(a[1:10001],np.fromstring(gp('print(ellan(E,10000))')[1:-1],sep=',',dtype=np.int32))
    return a
