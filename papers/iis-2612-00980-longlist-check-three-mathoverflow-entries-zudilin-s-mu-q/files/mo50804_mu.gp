default(parisizemax, 4000000000);
P=2147483647; N=900;
F(s)=s*(4+s)^5/(1+4*s)^5;
G(s)=s^5*(4+s)/(1+4*s);
p=Mod(4,P)*q+O(q^(N+5));
{for(k=2,N-1,
  r = polcoef(F(subst(p,q,q^5)),k+4) - polcoef(G(p),k+4);
  p = p + r/Mod(5120,P)*q^k;
);}
p = p + O(q^N);
mu = F(p);
\\ sanity vs exact first coefficients
print(vector(6,i,lift(polcoef(mu,i))));
test(n,d)={my(m2=subst(mu,q,q^n)+O(q^N), cols=N-1, rows=(d+1)^2, M=matrix(rows,cols), r=0, a=vector(d+1), b=vector(d+1));
  a[1]=1+O(q^N); b[1]=1+O(q^N); for(i=2,d+1,a[i]=a[i-1]*mu; b[i]=b[i-1]*m2);
  for(i=1,d+1,for(j=1,d+1,r++; my(t=a[i]*b[j]); for(c=1,cols,M[r,c]=lift(polcoef(t,c-1)))));
  matsize(matkermod(M~,P));}
{for(n=2,7, for(d=1,28, if((d+1)^2 >= N-60, break); my(k=test(n,d)); print("n=",n," bidegree<=",d," kernel dim ",k[2]); if(k[2]>0, break)));}
