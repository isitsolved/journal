#include <stdio.h>
#include <stdlib.h>
int main(int argc,char**argv){ int n=atoi(argv[1]); long W=(long)n*40; char*u=calloc(W+1,1); long mx=0;
  for(int k=n;k>=1;k--){ long x=((long)n/k+1)*k; while(u[x-n]) x+=k; u[x-n]=1; if(x-n>mx) mx=x-n; }
  printf("%d greedy_h=%ld\n",n,mx); }
