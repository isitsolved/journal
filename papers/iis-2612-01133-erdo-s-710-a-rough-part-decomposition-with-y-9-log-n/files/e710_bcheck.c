// Rigorózní horní mez: f(n) <= h, pokud pro b=1 a každé y-drsné b<=n existuje párování
// y-hladkých a <= n/b do y-hladkých c v (n/b, (n+h)/b] s a|c.  ./bcheck n y h
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static int P[400],np; static u64 *S; static long ns,cap;
static void gen(u64 v,int i,u64 L){ if(ns>=cap){cap*=2;S=realloc(S,cap*sizeof(u64));} S[ns++]=v;
  for(int j=i;j<np;j++){ if(v>L/P[j]) break; gen(v*P[j],j,L);} }
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
static long idx(u64 v,long hi){ long lo=0; while(lo<=hi){long m=(lo+hi)/2; if(S[m]==v) return m; if(S[m]<v) lo=m+1; else hi=m-1;} return -1;}
static long *mk,*vis,*dead,*sx,*si,*sc,*so,*pool,*vl; static long stamp,nv;
static int divs(u64 x,u64 N,long nA,long*out){ static u64 ds[300000]; int m=1; ds[0]=1; u64 z=x;
  for(int i=0;i<np&&z>1;i++){int p=P[i]; if(z%p) continue; int e=0; while(z%p==0){z/=p;e++;} int cur=m; u64 pp=1;
    for(int t=1;t<=e;t++){pp*=p; for(int j=0;j<cur;j++){u64 d=ds[j]*pp; if(d<=N) ds[m++]=d;}}}
  for(int i=0;i<m;i++) out[i]=idx(ds[i],nA-1); return m; }
// vrací 1 pokud všechna a v [0,nA) lze spárovat s x v [nA, xe)
static int piece(long nA,long xe,u64 N){
  if(nA==0) return 1; if(xe-nA<nA) return 0;
  for(long i=0;i<nA;i++) mk[i]=-1; long matched=0;
  for(long xi=nA;xi<xe;xi++){ dead[xi]=0; }
  for(long xi=nA;xi<xe;xi++){
    stamp++; vis[xi]=stamp; nv=0; vl[nv++]=xi; long top=0; sx[0]=xi; so[0]=0; sc[0]=divs(S[xi],N,nA,pool); si[0]=0; int ok=0;
        while(top>=0){ if(si[top]>=sc[top]){top--;continue;} long a=pool[so[top]+si[top]++];
      if(mk[a]<0){ for(long t=top;t>=0;t--){ long aa=(t==top)?a:pool[so[t]+si[t]-1]; mk[aa]=sx[t]; } ok=1; break; }
      long z=mk[a]; if(vis[z]==stamp||dead[z]) continue; vis[z]=stamp; vl[nv++]=z; top++; sx[top]=z; so[top]=so[top-1]+sc[top-1]; sc[top]=divs(S[z],N,nA,pool+so[top]); si[top]=0; }
    if(ok){ if(++matched==nA) return 1; }
    else { /* označ navštívené jako mrtvé: projdi vis==stamp v rozsahu */ for(long t=0;t<nv;t++) dead[vl[t]]=1; }
  }
  return 0; }
int main(int argc,char**argv){ u64 n=strtoull(argv[1],0,10); int y=atoi(argv[2]); u64 h=strtoull(argv[3],0,10);
  for(int p=2;p<=y;p++){int ok=1; for(int d=2;d*d<=p;d++) if(p%d==0){ok=0;break;} if(ok) P[np++]=p;}
  cap=1<<20; S=malloc(cap*sizeof(u64)); gen(1,0,n+h); qsort(S,ns,sizeof(u64),cmp);
  mk=malloc(ns*sizeof(long)); vis=calloc(ns,sizeof(long)); dead=calloc(ns,sizeof(long)); vl=malloc(ns*sizeof(long));
  long SC=1<<20; sx=malloc(SC*sizeof(long)); si=malloc(SC*sizeof(long)); sc=malloc(SC*sizeof(long)); so=malloc(SC*sizeof(long)); pool=malloc((1L<<27)*sizeof(long));
  long pieces=0, fails=0; u64 b=1;
  if(getenv("SKIP1")) b=2;
  for(;b<=n;b++){
    if(b>1){ int rough=1; for(int i=0;i<np;i++) if(b%P[i]==0){rough=0;break;} if(!rough) continue; }
    u64 N=n/b; u64 X=(n+h)/b; // a<=floor(n/b), c v (n/b,(n+h)/b] celé ⇔ c in [N+1, X]
    long nA=0,lo=0,hi=ns; while(lo<hi){long m=(lo+hi)/2; if(S[m]<=N) lo=m+1; else hi=m;} nA=lo;
    lo=nA; hi=ns; while(lo<hi){long m=(lo+hi)/2; if(S[m]<=X) lo=m+1; else hi=m;} long xe=lo;
    pieces++; if(!piece(nA,xe,N)){ fails++; printf("SELHÁNÍ b=%llu N=%llu\n",b,N); if(fails>5) break; }
  }
  printf("n=%llu y=%d h=%llu: kusů %ld, selhání %ld ⇒ %s\n",n,y,h,pieces,fails,fails?"NEDOKÁZÁNO":"f(n) <= h RIGORÓZNĚ");
}
