def t(p):
    n=len(p); s=2**n-1-n-n*(n-1)//2
    for i in range(n):
        for k in range(i+2,n):
            a,c=p[i],p[k]; lo,hi=(a,c) if a<c else (c,a); w=1<<(n-(k-i+1))
            for j in range(i+1,k):
                if p[j]<lo or p[j]>hi: s+=w
    return s
