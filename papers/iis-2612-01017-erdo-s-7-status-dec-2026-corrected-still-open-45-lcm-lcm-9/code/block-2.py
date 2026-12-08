N=10**4; sig=[0]*N
for d in range(1,N):
    for m in range(d,N,d): sig[m]+=d
c=[n for n in range(3,N,2) if sig[n]>=2*n]   # 23 values
