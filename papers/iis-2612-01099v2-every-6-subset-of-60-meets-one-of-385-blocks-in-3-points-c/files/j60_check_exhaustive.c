#include <stdio.h>
#include <stdint.h>
int main(int c,char**v){uint64_t bl[2000];int n=0,x[6];FILE*f=fopen(v[1],"r");
while(fscanf(f,"%d %d %d %d %d %d",x,x+1,x+2,x+3,x+4,x+5)==6){uint64_t m=0;for(int i=0;i<6;i++){if(x[i]<0||x[i]>59)return 2;m|=1ULL<<x[i];}if(__builtin_popcountll(m)!=6)return 3;bl[n++]=m;}
long tot=0,bad=0;
for(int a=0;a<60;a++)for(int b=a+1;b<60;b++)for(int cc=b+1;cc<60;cc++)for(int d=cc+1;d<60;d++)for(int e=d+1;e<60;e++)for(int g=e+1;g<60;g++){
uint64_t s=(1ULL<<a)|(1ULL<<b)|(1ULL<<cc)|(1ULL<<d)|(1ULL<<e)|(1ULL<<g);int ok=0;for(int i=0;i<n;i++)if(__builtin_popcountll(s&bl[i])>=3){ok=1;break;}tot++;if(!ok)bad++;}
printf("blocks=%d sixsets=%ld uncovered=%ld\n",n,tot,bad);return bad!=0;}
