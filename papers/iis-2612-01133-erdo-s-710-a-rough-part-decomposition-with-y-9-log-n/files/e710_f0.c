// f0(n) (Erdős–Pomerance 1980, s. 160): jen a <= n bez prvočinitele > log n, cíle libovolná celá čísla v (n, n+h]. ./f0 n hmax
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef long long ll;
static int P[64],np; static ll *A; static long na,cap;
static void gen(ll v,int i,ll L){ if(na>=cap){cap*=2;A=realloc(A,cap*sizeof(ll));} A[na++]=v; for(int j=i;j<np;j++){ if(v>L/P[j]) break; gen(v*P[j],j,L);} }
static long *mA,*mX,*dist,*q,*itp; static const long INF=1L<<60;
static int ok_h(ll n,ll h){ // HK, sousedé generovány aritmeticky
  for(long i=0;i<na;i++) mA[i]=-1; for(ll i=0;i<=h;i++) mX[i]=-1; long M=0;
  while(1){ long qh=0,qt=0,found=INF;
    for(long a=0;a<na;a++){ if(mA[a]<0){dist[a]=0;q[qt++]=a;} else dist[a]=INF; }
    while(qh<qt){ long a=q[qh++]; if(dist[a]>=found) continue; ll k=A[a];
      for(ll x=(n/k+1)*k;x<=n+h;x+=k){ long a2=mX[x-n]; if(a2<0){ if(found==INF) found=dist[a]+1; } else if(dist[a2]==INF){dist[a2]=dist[a]+1;q[qt++]=a2;} } }
    if(found==INF) break; long aug=0;
    for(long a=0;a<na;a++) itp[a]=(n/A[a]+1)*A[a];
    for(long a0=0;a0<na;a0++){ if(mA[a0]>=0) continue; long sp=0; q[sp++]=a0; int ok=0;
      while(sp>0){ long a=q[sp-1]; int adv=0; ll k=A[a];
        while(itp[a]<=n+h){ ll x=itp[a]; long a2=mX[x-n];
          if(a2<0 && dist[a]+1==found){ ll xx=x; for(long s=sp-1;s>=0;s--){ long aa=q[s]; long prev=mA[aa]; mA[aa]=xx; mX[xx-n]=aa; xx=prev; } ok=1; break; }
          if(a2>=0 && dist[a2]==dist[a]+1){ q[sp++]=a2; adv=1; break; }
          itp[a]+=k; }
        if(ok) break; if(!adv){ dist[a]=INF; sp--; if(sp>0) itp[q[sp-1]]+=A[q[sp-1]]; } }
      if(ok){aug++;M++;} }
    if(!aug) break; }
  return M==na; }
int main(int argc,char**argv){ ll n=atoll(argv[1]), hmax=atoll(argv[2]); double y=log((double)n);
  for(int p=2;p<=y;p++){int ok=1; for(int d=2;d*d<=p;d++) if(p%d==0){ok=0;break;} if(ok) P[np++]=p;}
  cap=1<<16; A=malloc(cap*sizeof(ll)); gen(1,0,n);
  mA=malloc(na*sizeof(long)); mX=malloc((hmax+1)*sizeof(long)); dist=malloc(na*sizeof(long)); q=malloc(na*sizeof(long)); itp=malloc(na*sizeof(long));
  ll lo=0,hi=hmax; while(lo<hi){ ll m=(lo+hi)/2; if(ok_h(n,m)) hi=m; else lo=m+1; }
  printf("%lld y=%.2f (P+<=%d) |A|=%ld f0=%lld\n",n,y,P[np-1],na,lo); }
