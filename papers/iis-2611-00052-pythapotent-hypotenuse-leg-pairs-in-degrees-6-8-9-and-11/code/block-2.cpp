#include <cstdint>
extern "C" void fill(int32_t *a,int M,const int32_t *pr,int count,const int32_t *bad,int nb){
 a[1]=1;
 for(int i=count-1;i>=0;--i){
  int p=pr[i]; long long ap=a[p], q=p;
  for(int j=0;j<nb;j++) if(bad[j]==p) q=0;
  for(int m=2;m<=M/p;m++){
   long long v=ap*a[m]; if(m%p==0)v-=q*a[m/p]; a[p*m]=v;
  }
 }
}
