import numpy as np
N=1<<23  # ~8.4e6
# S = positive integers all of whose prime factors are 1 mod 4 (1 included)
spf=np.zeros(N,dtype=np.int32)
ok=np.ones(N,dtype=bool); ok[0]=False
is_p=np.ones(N,dtype=bool); is_p[:2]=False
for p in range(2,int(N**0.5)+1):
    if is_p[p]: is_p[p*p::p]=False
ps=np.nonzero(is_p)[0]
for p in ps:
    if p%4!=1: ok[p::p]=False
S=ok.astype(np.float64)
c=np.fft.irfft(np.fft.rfft(S,2*N)**2,2*N)[:N]
n=np.arange(N); target=(n%4==2)
bad=n[target & (c<0.5)]
print('checked n=2 mod 4 up to',N-1,' failures:',bad[:20], 'min reps among n>10^6:', int(round(c[target & (n>10**6)].min())))
