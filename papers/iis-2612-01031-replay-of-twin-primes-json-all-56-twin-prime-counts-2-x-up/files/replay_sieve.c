/* Independent segmented sieve of Eratosthenes up to N (default 1e9).
   Outputs for each query x (sorted, from queries.txt): pi(x) and pi2(x) = #{p : p, p+2 prime, p+2 <= x};
   and every maximal prime gap record (gap = next prime - p, strictly larger than all before). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
int main(void){
  const uint64_t N = 1000000000ULL;
  uint64_t q[512]; int nq=0; FILE *f=fopen("queries.txt","r"); while(nq<512 && fscanf(f,"%lu",&q[nq])==1) nq++; fclose(f);
  uint32_t r = (uint32_t)sqrt((double)N)+1;
  char *small = calloc(r+1,1); uint32_t *bp = malloc(sizeof(uint32_t)*r); int nb=0;
  for (uint32_t i=2;i<=r;i++) if(!small[i]){ bp[nb++]=i; for(uint64_t j=(uint64_t)i*i;j<=r;j+=i) small[j]=1; }
  const uint64_t S = 1<<22; char *seg = malloc(S);
  uint64_t pi=0, pi2=0, prev=0, maxgap=0; int qi=0;
  FILE *g=fopen("gaps_out.txt","w"), *o=fopen("counts_out.txt","w");
  for (uint64_t lo=0; lo<=N; lo+=S){
    uint64_t hi = lo+S-1; if (hi>N) hi=N;
    memset(seg,1,hi-lo+1);
    if (lo==0){ seg[0]=0; if(hi>=1) seg[1]=0; }
    for (int k=0;k<nb;k++){ uint64_t p=bp[k]; if (p*p>hi) break;
      uint64_t st = p*p; if (st<lo) st = ((lo+p-1)/p)*p;
      for (uint64_t j=st;j<=hi;j+=p) seg[j-lo]=0; }
    for (uint64_t n=lo;n<=hi;n++){
      while (qi<nq && q[qi]<n){ fprintf(o,"%lu %lu %lu\n",q[qi],pi,pi2); qi++; }
      if (seg[n-lo]){
        pi++;
        if (prev){ uint64_t gp=n-prev; if (gp==2) pi2++; if (gp>maxgap){ maxgap=gp; fprintf(g,"%lu %lu\n",prev,gp);} }
        prev=n;
      }
    }
  }
  while (qi<nq){ fprintf(o,"%lu %lu %lu\n",q[qi],pi,pi2); qi++; }
  fclose(g); fclose(o); printf("pi(1e9)=%lu pi2=%lu maxgap=%lu\n",pi,pi2,maxgap); return 0;
}
