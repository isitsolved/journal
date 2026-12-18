/* Breadth first search in a pure braid orbit, C99. */
typedef unsigned char bb;
typedef unsigned short ss;
typedef unsigned int ui;
extern int printf(const char *,...);
extern int fflush(void *);
extern void abort(void);
#include "Nielsen.h"
#define CHECK(c) do { if(!(c)){printf("failed at line %d\n",__LINE__);fflush(0);abort();}}while(0)
static bb visited[12*72*72*72*72/8];
static ui queue[TOTAL/504+1];
static ui tail=0;
static inline void add(ui v){
    ui k=v>>3;
    bb j=1u<<(v&7);
    if(!(visited[k]&j)){
        visited[k]|=j;
        CHECK(tail<TOTAL/504);
        queue[tail++]=v;
    }
}
static inline ui code(bb *a){
    return (((a[1]*72u+a[2])*72u+a[3])*72u+a[4])*72u+a[5];
}
static inline ui normalize(bb *a){
    ui x=ab[a[0]][0],y=ab[a[0]][1];
    for(ui j=1;j<6;j++)for(ui k=0;k<2;k++){
        ui z=ab[a[j]][k];
        if(z==x||z==y) continue;
        const bb *p=act[nm[a[0]][z]];
        CHECK(p[a[0]]==0 && p[a[1]]<12);
        return (((p[a[1]]*72u+p[a[2]])*72u+p[a[3]])*72u+p[a[4]])*72u+p[a[5]];
    }
    abort();
}
int main(void){
    bb a[6];
    for(ui i=0;i<6;i++)a[i]=init[i];
    add(normalize(a));
    for(ui r=0;r<tail;r++){
        ui u=queue[r];
        a[0]=0;
        for(ui i=5;i;i--){a[i]=u%72;u/=72;}
        CHECK(normalize(a)==queue[r]);
        if(!(r%1000000u)){
            printf("processed %u reached %u\n",r,tail);
            fflush(0);
        }
        ui v=0;
        for(ui j=0;j<5;j++)v=mul[v][gen[j][a[j]]];
        ui g=mul[v][gen[5][a[5]]];
        CHECK(g && mul[g][g]==0);
        for(ui j=0;j<5;j++){
            bb x=a[j],y=a[j+1];
            ui t=tw[j][x][y];
            a[j]=t/72;a[j+1]=t%72;
            add((j<2||a[1]==0||a[1]==10)?normalize(a):code(a));
            a[j]=x;a[j+1]=y;
        }
        a[5]=act[rev[v]][a[5]];
        add((a[1]==0||a[1]==10)?normalize(a):code(a));
    }
    CHECK(tail==34512896u && TOTAL-504ULL*tail==20643840ULL);
    printf("final %u labelled %llu residual %llu\n",tail,504ULL*tail,TOTAL-504ULL*tail);
    return 0;
}
