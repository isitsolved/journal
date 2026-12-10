// f přes y-hladká čísla: binární hledání h + Hopcroft–Karp. ./hk N y Lmax [svedek]
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
static int P[400],np; static u64 *S; static long ns,cap;
static void gen(u64 v,int i,u64 L){ if(ns>=cap){cap*=2;S=realloc(S,cap*sizeof(u64));} S[ns++]=v;
  for(int j=i;j<np;j++){ if(v>L/P[j]) break; gen(v*P[j],j,L);} }
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
static long idx(u64 v){ long lo=0,hi=ns-1; while(lo<=hi){long m=(lo+hi)/2; if(S[m]==v) return m; if(S[m]<v) lo=m+1; else hi=m-1;} return -1;}
static long nA,*adjS,*adj; // CSR: pro x-index (od nA) seznam a-indexů
static long *mA,*mX,*dist,*q,*itp;
static long INF=1L<<60;
static int bfs(long xhi){ // vrstvy od volných a; graf a->x přes reverzní CSR
  return 0; }
int main(int argc,char**argv){
  u64 N=strtoull(argv[1],0,10); int y=atoi(argv[2]); double Lm=atof(argv[3]); int sv=argc>4;
  for(int p=2;p<=y;p++){int ok=1; for(int d=2;d*d<=p;d++) if(p%d==0){ok=0;break;} if(ok) P[np++]=p;}
  cap=1<<20; S=malloc(cap*sizeof(u64)); ns=0; u64 L=(u64)(N*Lm); gen(1,0,L); qsort(S,ns,sizeof(u64),cmp);
  nA=0; while(nA<ns && S[nA]<=N) nA++; long nX=ns-nA;
  // a-strana CSR: pro a seznam x-indexů (vzestupně) = hladké násobky a v (N, L]
  long *deg=calloc(nA+1,sizeof(long)); long E=0;
  // generuj dělitele každého x a přidej hranu
  long *ea=NULL,*ex=NULL; long ecap=1<<22; ea=malloc(ecap*sizeof(long)); ex=malloc(ecap*sizeof(long));
  static u64 ds[200000];
  for(long xi=nA;xi<ns;xi++){ u64 z=S[xi]; int m=1; ds[0]=1;
    for(int i=0;i<np&&z>1;i++){int p=P[i]; if(z%p) continue; int e=0; while(z%p==0){z/=p;e++;} int cur=m; u64 pp=1;
      for(int t=1;t<=e;t++){pp*=p; for(int j=0;j<cur;j++){u64 d=ds[j]*pp; if(d<=N) ds[m++]=d;}}}
    for(int i=0;i<m;i++){ if(E>=ecap){ecap*=2; ea=realloc(ea,ecap*sizeof(long)); ex=realloc(ex,ecap*sizeof(long));} ea[E]=idx(ds[i]); ex[E]=xi; deg[ea[E]]++; E++; } }
  long *st=calloc(nA+1,sizeof(long)); for(long i=0;i<nA;i++) st[i+1]=st[i]+deg[i];
  long *ad=malloc(E*sizeof(long)); long *fill=calloc(nA,sizeof(long));
  for(long e=0;e<E;e++){ long a=ea[e]; ad[st[a]+fill[a]++]=ex[e]; } // ex vzestupně ⇒ seznamy seřazené
  free(ea);free(ex);
  fprintf(stderr,"|A|=%ld |X|=%ld hran=%ld\n",nA,nX,E);
  mA=malloc(nA*sizeof(long)); mX=malloc(ns*sizeof(long)); dist=malloc(nA*sizeof(long)); q=malloc(nA*sizeof(long)); itp=malloc(nA*sizeof(long));
  long lo=nA, hi=ns-1; // hledáme nejmenší index xmax, že párování existuje s x<=S[xmax]
  long best=-1;
  while(lo<=hi){ long mid=(lo+hi)/2; long xm=mid;
    for(long i=0;i<nA;i++) mA[i]=-1; for(long i=0;i<ns;i++) mX[i]=-1; long M=0;
    while(1){ // BFS
      long qh=0,qt=0; long found=INF;
      for(long a=0;a<nA;a++){ if(mA[a]<0){dist[a]=0;q[qt++]=a;} else dist[a]=INF; }
      while(qh<qt){ long a=q[qh++]; if(dist[a]>=found) continue;
        for(long e=st[a];e<st[a+1];e++){ long x=ad[e]; if(x>xm) break; long a2=mX[x];
          if(a2<0){ if(found==INF) found=dist[a]+1; } else if(dist[a2]==INF){ dist[a2]=dist[a]+1; q[qt++]=a2; } } }
      if(found==INF) break; long M0=M;
      // DFS iterativně
      for(long a=0;a<nA;a++) itp[a]=st[a];
      for(long a0=0;a0<nA;a0++){ if(mA[a0]>=0) continue;
        // zásobník a-ček
        long sp=0; q[sp++]=a0; int ok=0;
        while(sp>0){ long a=q[sp-1]; int adv=0;
          while(itp[a]<st[a+1]){ long x=ad[itp[a]]; if(x>xm){itp[a]=st[a+1];break;} long a2=mX[x];
            if(a2<0 && dist[a]+1==found){ // augment podél zásobníku
              long xx=x; for(long s=sp-1;s>=0;s--){ long aa=q[s]; long prev=mA[aa]; mA[aa]=xx; mX[xx]=aa; xx=prev; } ok=1; break; }
            if(a2>=0 && dist[a2]==dist[a]+1){ q[sp++]=a2; adv=1; break; }
            itp[a]++; }
          if(ok) break; if(!adv){ dist[a]=INF; sp--; if(sp>0) itp[q[sp-1]]++; } }
        if(ok) M++; }
      if(M==M0){fprintf(stderr,"fáze bez augmentace!\n");return 2;}
    }
    if(M==nA){ best=mid; hi=mid-1; } else lo=mid+1;
  }
  if(best<0){ printf("N=%llu y=%d: nestačí Lmax\n",N,y); return 0; }
  printf("N=%llu y=%d h=%llu h/N=%.6f |A|=%ld |X|=%ld\n",N,y,S[best]-N,(double)(S[best]-N)/N,nA,nX); fflush(stdout);
  if(sv){ long xm=best-1; // maximální párování pro x <= S[best-1] (jednoduchý Kuhn přes HK fáze znovu)
    for(long i=0;i<nA;i++) mA[i]=-1; for(long i=0;i<ns;i++) mX[i]=-1;
    while(1){ long qh=0,qt=0; long found=INF;
      for(long a=0;a<nA;a++){ if(mA[a]<0){dist[a]=0;q[qt++]=a;} else dist[a]=INF; }
      while(qh<qt){ long a=q[qh++]; if(dist[a]>=found) continue;
        for(long e=st[a];e<st[a+1];e++){ long x=ad[e]; if(x>xm) break; long a2=mX[x];
          if(a2<0){ if(found==INF) found=dist[a]+1; } else if(dist[a2]==INF){ dist[a2]=dist[a]+1; q[qt++]=a2; } } }
      if(found==INF) break; long aug=0;
      for(long a=0;a<nA;a++) itp[a]=st[a];
      for(long a0=0;a0<nA;a0++){ if(mA[a0]>=0) continue; long sp=0; q[sp++]=a0; int ok=0;
        while(sp>0){ long a=q[sp-1]; int adv=0;
          while(itp[a]<st[a+1]){ long x=ad[itp[a]]; if(x>xm){itp[a]=st[a+1];break;} long a2=mX[x];
            if(a2<0 && dist[a]+1==found){ long xx=x; for(long s2=sp-1;s2>=0;s2--){ long aa=q[s2]; long prev=mA[aa]; mA[aa]=xx; mX[xx]=aa; xx=prev; } ok=1; break; }
            if(a2>=0 && dist[a2]==dist[a]+1){ q[sp++]=a2; adv=1; break; }
            itp[a]++; }
          if(ok) break; if(!adv){ dist[a]=INF; sp--; if(sp>0) itp[q[sp-1]]++; } }
        if(ok) aug++; }
      if(!aug) break; }
    // alternující BFS z volných a
    char *inK=calloc(nA,1); char *inN=calloc(ns,1); long qh=0,qt=0,nN=0; u64 mn=~0ULL;
    for(long a=0;a<nA;a++) if(mA[a]<0){inK[a]=1;q[qt++]=a;}
    while(qh<qt){ long a=q[qh++]; if(S[a]<mn) mn=S[a];
      for(long e=st[a];e<st[a+1];e++){ long x=ad[e]; if(x>xm) break; if(!inN[x]){inN[x]=1;nN++; long a2=mX[x]; if(a2>=0&&!inK[a2]){inK[a2]=1;q[qt++]=a2;}}}}
    int qn=y+1; while(1){int ok=1; for(int d=2;d*d<=qn;d++) if(qn%d==0){ok=0;break;} if(ok)break; qn++;}
    u64 hlow=S[best-1]-N; double lim=(double)(N+hlow)/qn;
    { FILE*fw=fopen("svedek_hk.txt","w"); for(long a=0;a<nA;a++) if(inK[a]) fprintf(fw,"%llu\n",S[a]); fclose(fw); }
    printf("SVĚDEK pro h=%llu: |K|=%ld |N(K)|=%ld min K=%llu, práh (N+h)/q=%.1f (q=%d) ⇒ %s\n",hlow,qt,nN,mn,lim,qn,
      (double)mn>lim? "RIGORÓZNÍ: f(N) > h": "NErigorózní (svědek má prvky pod prahem)");
    // pozn.: K má jen hladké násobky v (N,N+h] když k*q > N+h
  }
  return 0;
}
