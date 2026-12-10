// f(n): nejmenší h, že (n, n+h] obsahuje různá a_k s k | a_k (k=1..n).
// Inkrementální bipartitní párování (Kuhn) z pravé strany x = n+1, n+2, ...
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int *spf;
static int ndiv(int x,int n,int *out){ // out musí mít místo pro všechny dělitele (<= 20000) // dělitele x, které jsou <= n
  int pr[32],ex[32],c=0,y=x; while(y>1){int p=spf[y],e=0; while(y%p==0){y/=p;e++;} pr[c]=p;ex[c]=e;c++;}
  int m=1; out[0]=1;
  for(int i=0;i<c;i++){int cur=m; long pp=1; for(int e=1;e<=ex[i];e++){pp*=pr[i]; for(int j=0;j<cur;j++){long d=out[j]*pp; out[m++]=(int)d;}}}
  int k=0; for(int i=0;i<m;i++) if(out[i]<=n) out[k++]=out[i]; return k;
}
int main(int argc,char**argv){
  int n0=atoi(argv[1]), n1=atoi(argv[2]), st=argc>3?atoi(argv[3]):1; long HL=argc>4?atol(argv[4]):-1;
  long M=(long)n1*12+100; spf=calloc(M+1,sizeof(int));
  for(long i=2;i<=M;i++) if(!spf[i]) for(long j=i;j<=M;j+=i) if(!spf[j]) spf[j]=i;
  for(int n=n0;n<=n1;n+=st){
    long W=(long)n*12+100; if(W>M){fprintf(stderr,"M malé\n");return 1;}
    int *mk=malloc((n+1)*sizeof(int)); for(int i=0;i<=n;i++) mk[i]=-1; // mk[k]=x
    int *vis=calloc(W+1,sizeof(int)); int stamp=0; char *dead=calloc(W+1,1); int *vl=malloc((W+1)*sizeof(int)); int nv;
    // pro DFS: zásobník (x, seznam dělitelů, index)
    int cap=1<<20; int *sx=malloc(cap*sizeof(int)), *si=malloc(cap*sizeof(int)), *sc=malloc(cap*sizeof(int)); long *so=malloc(cap*sizeof(long)); long PC=1L<<27; int *pool=malloc(PC*sizeof(int)); int tmpd[20000];
    int matched=0; long x=n;
    while(matched<n && !(HL>=0 && x-n>=HL)){
      x++; stamp++;
      nv=0; vl[nv++]=x-n; int top=0; sx[0]=x; so[0]=0; sc[0]=ndiv(x,n,pool); si[0]=0; vis[x-n]=stamp; int ok=0;
      while(top>=0){
        if(si[top]>=sc[top]){top--; continue;}
        int k=pool[so[top]+si[top]++];
        if(mk[k]<0){ // augment
          for(int t=top;t>=0;t--){ int kk=(t==top)?k:pool[so[t]+si[t]-1]; mk[kk]=sx[t]; }
          ok=1; break;
        }
        int y=mk[k]; if(vis[y-n]==stamp||dead[y-n]) continue; vis[y-n]=stamp; vl[nv++]=y-n;
        top++; if(top>=cap){fprintf(stderr,"cap\n");return 1;}
        sx[top]=y; so[top]=so[top-1]+sc[top-1]; if(so[top]+20000>PC){fprintf(stderr,"pool\n");return 1;} sc[top]=ndiv(y,n,pool+so[top]); si[top]=0;
      }
      if(ok) matched++; else for(int i=0;i<nv;i++) dead[vl[i]]=1;
    }
    if(HL>=0){ // Hallův svědek: alternující BFS z volných k
      int *mr=malloc((W+1)*sizeof(int)); for(long i=0;i<=W;i++) mr[i]=-1; for(int k=1;k<=n;k++) if(mk[k]>=0) mr[mk[k]-n]=k;
      char *inK=calloc(n+1,1); int *q=malloc((n+1)*sizeof(int)); int qh=0,qt=0; char *inN=calloc(W+1,1); long nN=0;
      for(int k=1;k<=n;k++) if(mk[k]<0){inK[k]=1;q[qt++]=k;}
      while(qh<qt){int k=q[qh++]; for(long y=((long)n/k+1)*k;y<=x;y+=k){ if(!inN[y-n]){inN[y-n]=1;nN++; int k2=mr[y-n]; if(k2>0&&!inK[k2]){inK[k2]=1;q[qt++]=k2;}}}}
      printf("n=%d h=%ld matched=%d |K|=%d |N(K)|=%ld\n",n,x-n,matched,qt,nN);
      FILE*fo=fopen("svedek.txt","w"); for(int k=1;k<=n;k++) if(inK[k]) fprintf(fo,"%d\n",k); fclose(fo);
    } else printf("%d %ld\n",n,x-n); fflush(stdout);
    free(mk);free(vis);free(dead);free(vl);free(sx);free(si);free(pool);free(so);free(sc);
  }
}
