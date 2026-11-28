// q3_check.c : independent check for isitsolved question IIS-Q-0003 (28 November 2026).
// The program builds the 112-caps from the design of Edel and Bierbrauer.
// It uses no file of the author.  Build: clang -O3 -o q3_check q3_check.c
// Revision 2 (28 November 2026): the last report line prints the count of the candidates.  In
// revision 1 that count stayed 0.  No other output changed.
// Modes (L = 0 or 1 selects the thick layer of the 236-cap that is the cap A):
//   dump236                           the 236 points, sorted
//   facts L                           structural facts of the cap and of its dual set
//   tables L TYPE BUDGETS [PART/N]   with TYPE = intact | dual | p1w | p1s | p2 | p3
//   masks L TYPE a [b [c]]           prints 308 masks, one per line
//   cross L                           S is the other thick layer of the 236-cap
//   mono L [K]                        all 23040 signed permutation matrices; K prints the first matrix with overlap K
//   one L M [D] [DLIM]             one invertible matrix M (36 digits, row by row); D = 1 prints a trace;
//                                      DLIM sets the limit for the full enumeration
//   pairs L SEED NSAMP [NDIR] [V] [DLIM] [MINC]   NSAMP random matrices; NDIR prints the first NDIR samples;
//                                      V = 2 prints the matrix and the two methods; DLIM sets the limit for the
//                                      full enumeration; MINC keeps only the samples with at least MINC candidates
//   climb L SEED NCLIMB STEPS [K]    local search for a large overlap; K is the least overlap
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef uint64_t u64;
#define NV 729
#define MAXC 366

static int co[NV][6];
static int addt[NV][NV];
static int negt[NV];
static int repOf[NV], clsIdx[NV], reps[364], nrep;
static int inB[NV], Bv[112], bIdx[NV], nb;
static int R[56], Ridx[NV];
static int isD[NV], Dv[112], nd, DR[56], DRidx[NV];
static int EXT[308], extIdx[NV], next_;
static int E1[308][10], E2[308][10], ne[308];
static u64 PM[308];
static const int blk[10][3] = {{0,1,2},{0,1,3},{0,2,4},{0,3,5},{0,4,5},{1,2,5},{1,3,4},{1,4,5},{2,3,4},{2,3,5}};

static int lead(int v){ int i=0; while(co[v][i]==0) i++; return i; }
static int dot(int a,int b){ int s=0; for(int i=0;i<6;i++) s+=co[a][i]*co[b][i]; return s%3; }
static int eq(const char *a,const char *b){ return strcmp(a,b)==0; }

static void init(void)
{
    for(int v=0;v<NV;v++){ int t=v; for(int i=0;i<6;i++){ co[v][i]=t%3; t/=3; } }
    for(int v=0;v<NV;v++){ int r=0,w=1; for(int i=0;i<6;i++){ r+=((3-co[v][i])%3)*w; w*=3; } negt[v]=r; }
    for(int a=0;a<NV;a++) for(int b=0;b<NV;b++){ int r=0,w=1; for(int i=0;i<6;i++){ r+=((co[a][i]+co[b][i])%3)*w; w*=3; } addt[a][b]=r; }
    nrep=0;
    for(int v=1;v<NV;v++) if(co[v][lead(v)]==1){ repOf[v]=v; clsIdx[v]=nrep; reps[nrep++]=v; }
    for(int v=1;v<NV;v++) if(repOf[v]!=v){ repOf[v]=negt[v]; clsIdx[v]=clsIdx[repOf[v]]; }
}

static int inDesign(const int *s){ for(int b=0;b<10;b++) if(blk[b][0]==s[0]&&blk[b][1]==s[1]&&blk[b][2]==s[2]) return 1; return 0; }

/* L = 0 or 1 : the two thick layers of the 236-cap.  L = 2 : the thin layer. */
static int inCapSuffix(int L,const int *x)
{
    int w=0,n2=0,s[6],n=0;
    for(int i=0;i<6;i++){ if(x[i]){ w++; s[n++]=i; } if(x[i]==2) n2++; }
    if(L==2) return w==1;
    if(w==6) return n2%2==0;
    if(w==3) return inDesign(s)==(L==0);
    return 0;
}

static void buildCap(int L)
{
    nb=0; memset(inB,0,sizeof inB); memset(bIdx,-1,sizeof bIdx);
    for(int v=0;v<NV;v++) if(inCapSuffix(L,co[v])){ inB[v]=1; bIdx[v]=nb; Bv[nb++]=v; }
}

static void setup(int L)
{
    buildCap(L);
    int n=0; memset(Ridx,-1,sizeof Ridx);
    for(int v=1;v<NV;v++) if(inB[v]&&repOf[v]==v){ Ridx[v]=n; R[n]=v; n++; }
    for(int v=1;v<NV;v++) if(inB[v]) Ridx[v]=Ridx[repOf[v]];
    nd=0; memset(isD,0,sizeof isD);
    for(int xi=1;xi<NV;xi++){ int n0=0; for(int i=0;i<nb;i++) if(dot(Bv[i],xi)==0) n0++; if(3*n0-112==-46){ isD[xi]=1; Dv[nd++]=xi; } }
    n=0; memset(DRidx,-1,sizeof DRidx);
    for(int v=1;v<NV;v++) if(isD[v]&&repOf[v]==v){ DRidx[v]=n; DR[n++]=v; }
    for(int v=1;v<NV;v++) if(isD[v]) DRidx[v]=DRidx[repOf[v]];
    next_=0; memset(extIdx,-1,sizeof extIdx);
    for(int z=1;z<NV;z++){
        if(repOf[z]!=z||inB[z]) continue;
        extIdx[z]=next_; EXT[next_]=z; int m=0;
        for(int i=0;i<56;i++){
            int x=R[i];
            for(int sg=0;sg<2;sg++){
                int y=sg?addt[x][negt[z]]:addt[x][z];
                if(!inB[y]) continue;
                int j=Ridx[y], a=i<j?i:j, b=i<j?j:i, old=0;
                for(int t=0;t<m;t++) if(E1[next_][t]==a&&E2[next_][t]==b) old=1;
                if(!old){ E1[next_][m]=a; E2[next_][m]=b; m++; }
            }
        }
        ne[next_]=m; next_++;
    }
}

static void facts(int L)
{
    setup(L);
    printf("layer %d size %d\n",L,nb);
    int ant=0; for(int i=0;i<nb;i++) if(inB[negt[Bv[i]]]) ant++;
    printf("points with the negative in the cap: %d of %d\n",ant,nb);
    int coll=0; for(int i=0;i<nb;i++) for(int j=i+1;j<nb;j++) if(inB[negt[addt[Bv[i]][Bv[j]]]]) coll++;
    printf("collinear triples in the cap: %d\n",coll);
    int f4=0,f0=0,fo=0;
    for(int xi=1;xi<NV;xi++){ int n0=0; for(int i=0;i<nb;i++) if(dot(Bv[i],xi)==0) n0++; int F=3*n0-112; if(F==8) f4++; else if(F==-46) f0++; else fo++; }
    printf("spectrum: value 4 count %d, value -23 count %d, other count %d\n",f4,f0,fo);
    int dant=0; for(int i=0;i<nd;i++) if(isD[negt[Dv[i]]]) dant++;
    int dcoll=0; for(int i=0;i<nd;i++) for(int j=i+1;j<nd;j++) if(isD[negt[addt[Dv[i]][Dv[j]]]]) dcoll++;
    printf("exceptional set D: size %d, points with the negative in D %d, collinear triples %d\n",nd,dant,dcoll);
    int inE=0,diff=0;
    for(int z=1;z<NV;z++){ int m0=0; for(int i=0;i<nd;i++) if(dot(Dv[i],z)==0) m0++; int e=(3*m0-112==-46); if(e) inE++; if(e!=inB[z]) diff++; }
    printf("set where the transform of D takes value -23: size %d, vectors that differ from the cap: %d\n",inE,diff);
    int pin[64],pex[64],sin[64],sex[64];
    memset(pin,0,sizeof pin); memset(pex,0,sizeof pex); memset(sin,0,sizeof sin); memset(sex,0,sizeof sex);
    for(int z=1;z<NV;z++){
        int m0=0; for(int i=0;i<nd;i++) if(dot(Dv[i],z)==0) m0++;
        int c=0; for(int i=0;i<nb;i++) if(inB[addt[z][negt[Bv[i]]]]) c++;
        if(inB[z]){ pin[m0]++; sin[c]++; } else { pex[m0]++; sex[c]++; }
    }
    printf("internal directions: D vectors perpendicular to z:");
    for(int i=0;i<64;i++) if(pin[i]) printf(" %d x%d",i,pin[i]);
    printf("\ninternal directions: ordered pairs of cap points with sum z:");
    for(int i=0;i<64;i++) if(sin[i]) printf(" %d x%d",i,sin[i]);
    printf("\nexternal directions: D vectors perpendicular to z:");
    for(int i=0;i<64;i++) if(pex[i]) printf(" %d x%d",i,pex[i]);
    printf("\nexternal directions: ordered pairs of cap points with sum z:");
    for(int i=0;i<64;i++) if(sex[i]) printf(" %d x%d",i,sex[i]);
    printf("\nexternal projective directions: %d, edge count histogram:",next_);
    int eh[16]; memset(eh,0,sizeof eh); for(int e=0;e<next_;e++) eh[ne[e]]++;
    for(int i=0;i<16;i++) if(eh[i]) printf(" %d x%d",i,eh[i]);
    printf("\n");
}

static void mkmask(int a,int b,int c,int weak)
{
    for(int e=0;e<next_;e++){
        u64 m=0;
        for(int t=0;t<ne[e];t++){
            int x=E1[e][t],y=E2[e][t];
            int px=(x==a)||(b>=0&&x==b)||(c>=0&&x==c), py=(y==a)||(b>=0&&y==b)||(c>=0&&y==c);
            if(a<0){ m|=(1ULL<<x)|(1ULL<<y); }
            else if(weak){ if(!px&&!py) m|=(1ULL<<x)|(1ULL<<y); }
            else { if(!px) m|=1ULL<<y; if(!py) m|=1ULL<<x; }
        }
        PM[e]=m;
    }
}

static void mkdual(void)
{
    for(int e=0;e<next_;e++){ u64 m=0; int z=EXT[e]; for(int i=0;i<56;i++) if(dot(DR[i],z)==0) m|=1ULL<<i; PM[e]=m; }
}

static int Bud,Maxd; static u64 cnt[24]; static int Q[24][308];
static void fc(const int *c,int n,u64 u,int d,int lv)
{
    cnt[d]++;
    if(d>=Maxd||n==0) return;
    int *q=Q[lv];
    for(int i=0;i<n;i++){
        u64 v=u|PM[c[i]];
        int m=0;
        for(int j=i+1;j<n;j++) if(__builtin_popcountll(v|PM[c[j]])<=Bud) q[m++]=c[j];
        fc(q,m,v,d+1,lv+1);
    }
}

static void runtables(int budget)
{
    Bud=budget; Maxd=12; memset(cnt,0,sizeof cnt);
    int c[308],n=0; for(int e=0;e<next_;e++) if(__builtin_popcountll(PM[e])<=Bud) c[n++]=e;
    fc(c,n,0,0,0);
    printf(" %d:",budget);
    for(int d=1;d<=Maxd;d++){ printf(" %llu",(unsigned long long)cnt[d]); if(!cnt[d]) break; }
}

static u64 rs;
static u64 rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }

static int rank6(int T[6][6])
{
    int M[6][6]; memcpy(M,T,sizeof M); int r=0;
    for(int c=0;c<6;c++){
        int p=-1; for(int i=r;i<6;i++) if(M[i][c]){ p=i; break; }
        if(p<0) continue;
        if(p!=r) for(int j=0;j<6;j++){ int t=M[r][j]; M[r][j]=M[p][j]; M[p][j]=t; }
        int inv=(M[r][c]==1)?1:2;
        for(int j=c;j<6;j++) M[r][j]=M[r][j]*inv%3;
        for(int i=0;i<6;i++) if(i!=r&&M[i][c]){ int f=M[i][c]; for(int j=c;j<6;j++) M[i][j]=((M[i][j]-f*M[r][j])%3+3)%3; }
        r++;
    }
    return r;
}

static int applyT(int T[6][6],int v){ int r=0,w=1; for(int i=0;i<6;i++){ int s=0; for(int j=0;j<6;j++) s+=T[i][j]*co[v][j]; r+=(s%3)*w; w*=3; } return r; }
static int overlap(int T[6][6]){ int k=0; for(int i=0;i<112;i++) if(inB[applyT(T,Bv[i])]) k++; return k; }
static void randT(int T[6][6]){ for(;;){ for(int i=0;i<6;i++) for(int j=0;j<6;j++) T[i][j]=(int)(rnd()%3); if(rank6(T)==6) return; } }

static int DLIM=60;
struct Stat {
    long ns[114],ms[114],mu[114];
    long kept,ftested,fbad,kbad,lT,lD,lS,oldmax,ncmax,ndirect,disagree,nskip,same,nfew;
    int rec;
};
static int Nn[NV];
static int cz[MAXC],cN[MAXC],cn[2][MAXC],cna[2][MAXC][3],cns[2][MAXC][3];
static int k0[2][MAXC],need[2][MAXC],originCand;
static int inS[NV],Sv[112],sIdx[NV];

static void printvec(int z){ for(int i=0;i<6;i++) putchar('0'+co[z][i]); }

/* next m-subset of {0,..,n-1} in lexicographic order.  The result is 0 at the end. */
static int nextComb(int *idx,int m,int n)
{
    int i=m-1;
    while(i>=0&&idx[i]==n-m+i) i--;
    if(i<0) return 0;
    idx[i]++;
    for(int j=i+1;j<m;j++) idx[j]=idx[j-1]+1;
    return 1;
}

/* representations of z after the punctures U in A and V in S */
static int rem(int z,const int *U,int nu,const int *V,int nv)
{
    int r=Nn[z];
    for(int t=0;t<nu;t++) r-=inS[addt[z][negt[U[t]]]];
    for(int t=0;t<nv;t++) r-=inB[addt[z][negt[V[t]]]];
    for(int a=0;a<nu;a++) for(int b=0;b<nv;b++) r+=(addt[U[a]][V[b]]==z);
    return r;
}

/* Method 1.  It tests every puncture set of the four forms (2,1), (1,2), (3,0), (0,3). */
static int Zc[NV],nz;
static void directAll(int *out)
{
    nz=0; for(int z=0;z<NV;z++) if(Nn[z]<=3) Zc[nz++]=z;
    for(int f=0;f<4;f++){
        int nu=(f==0)?2:(f==1)?1:(f==2)?3:0,nv=3-nu,best=0;
        if(nz==0){ out[f]=0; continue; }
        int ia[3],is[3],U[3],V[3];
        for(int t=0;t<nu;t++) ia[t]=t;
        do {
            for(int t=0;t<nu;t++) U[t]=Bv[ia[t]];
            for(int t=0;t<nv;t++) is[t]=t;
            do {
                for(int t=0;t<nv;t++) V[t]=Sv[is[t]];
                int h=0;
                for(int t=0;t<nz;t++) h+=(rem(Zc[t],U,nu,V,nv)==0);
                if(h>best) best=h;
            } while(nv&&nextComb(is,nv,112));
        } while(nu&&nextComb(ia,nu,112));
        out[f]=best;
    }
}

/* Method 2.  A position that the punctures make empty must be a class with one to three
   representations.  Only the punctures that are endpoints of these representations change the
   result.  The structural side is A (forms (2,1) and (3,0)), then S (forms (1,2) and (0,3)). */
static int XA[2][MAXC][3],XS[2][MAXC][3];
static int LX[112],LS[112],eX,eS,roomX,roomS,nc,bests,bestu,lTb,lDb,lSb,lTbu;
static const int *Bside;
static int statsOn,Dbg;

static void statusX(const int *U,int nu)
{
    for(int c=0;c<nc;c++) for(int sg=0;sg<2;sg++){
        int alive=0,sneed=-1,ok=1;
        for(int r=0;r<cn[sg][c];r++){
            int a=XA[sg][c][r],hit=0;
            for(int t=0;t<nu;t++) if(U[t]==a){ hit=1; break; }
            if(hit) continue;
            int s=XS[sg][c][r];
            if(alive==0) sneed=s; else if(sneed!=s) ok=0;
            alive++;
        }
        k0[sg][c]=(alive==0);
        need[sg][c]=ok?sneed:-1;
    }
    /* the origin is its own negative: it has one sign only */
    if(originCand>=0&&originCand<nc){ k0[1][originCand]=0; need[1][originCand]=-1; }
}

static void evalSplitX(const int *U,int sz)
{
    statusX(U,sz);
    long base=0; int nonant=(sz==2&&Bside[U[0]]!=negt[Bside[U[1]]]);
    for(int c=0;c<nc;c++) base+=k0[0][c]+k0[1][c];
    if(roomS>=1){
        if(base>bests) bests=(int)base;
        if(nonant&&statsOn){ int d3=0,d2=0,d1=0;
            for(int c=0;c<nc;c++) if(k0[0][c]&&k0[1][c]){ if(cN[c]==3) d3++; else if(cN[c]==2) d2++; else if(cN[c]==1) d1++; }
            lTb+=d3; if(d2>lDb) lDb=d2; if(d1>lSb) lSb=d1; }
    }
    for(int t=0;t<eS;t++){
        int s=LS[t]; long tot=0; int d3=0,d2=0,d1=0;
        for(int c=0;c<nc;c++){
            int a0=k0[0][c]+(need[0][c]==s),a1=k0[1][c]+(need[1][c]==s);
            tot+=a0+a1;
            if(nonant&&statsOn&&a0&&a1){ if(cN[c]==3) d3++; else if(cN[c]==2) d2++; else if(cN[c]==1) d1++; }
        }
        if(tot>bests){
            if(Dbg){ printf("  split: A punctures"); for(int q=0;q<sz;q++){ putchar(' '); printvec(Bside[U[q]]); }
                printf(" and S puncture "); printvec(Sv[s]); printf(" : %ld\n",tot); }
            bests=(int)tot;
        }
        lTb+=d3; if(d2>lDb) lDb=d2; if(d1>lSb) lSb=d1;
    }
}

static void evalUnsplitX(const int *U,int sz)
{
    statusX(U,sz);
    long tot=0; int d3=0;
    for(int c=0;c<nc;c++){ tot+=k0[0][c]+k0[1][c]; if(cN[c]==3&&k0[0][c]&&k0[1][c]) d3++; }
    if(tot>bestu) bestu=(int)tot;
    if(statsOn) lTbu+=d3;
}

static void smart(int k)
{
    nc=0; originCand=-1;
    if(k>=26) for(int z=1;z<NV;z++) if(repOf[z]==z&&Nn[z]>=1&&Nn[z]<=3){
        cz[nc]=z; cN[nc]=Nn[z]; int m=0;
        for(int a=0;a<112;a++){ int s=addt[z][negt[Bv[a]]]; if(inS[s]){ cna[0][nc][m]=a; cns[0][nc][m]=sIdx[s]; m++; } }
        cn[0][nc]=m;
        int z2=negt[z]; m=0;
        for(int a=0;a<112;a++){ int s=addt[z2][negt[Bv[a]]]; if(inS[s]){ cna[1][nc][m]=a; cns[1][nc][m]=sIdx[s]; m++; } }
        cn[1][nc]=m; nc++;
    }
    if(k>=1&&k<=3){
        /* the origin has k representations (a,-a) with a in A and S */
        originCand=nc; cz[nc]=0; cN[nc]=k; int m=0;
        for(int a=0;a<112;a++) if(inS[Bv[a]]){ cna[0][nc][m]=a; cns[0][nc][m]=sIdx[negt[Bv[a]]]; m++; }
        cn[0][nc]=m; cn[1][nc]=0; nc++;
    }
    bests=0; bestu=0; lTb=0; lDb=0; lSb=0; lTbu=0;
    for(int side=0;side<2;side++){
        char mx[112],msv[112]; memset(mx,0,sizeof mx); memset(msv,0,sizeof msv);
        eX=0; eS=0;
        for(int c=0;c<nc;c++) for(int sg=0;sg<2;sg++) for(int r=0;r<cn[sg][c];r++){
            int x=side?cns[sg][c][r]:cna[sg][c][r], y=side?cna[sg][c][r]:cns[sg][c][r];
            XA[sg][c][r]=x; XS[sg][c][r]=y;
            if(!mx[x]){ mx[x]=1; LX[eX++]=x; }
            if(!msv[y]){ msv[y]=1; LS[eS++]=y; }
        }
        roomX=112-eX; roomS=112-eS; Bside=side?Sv:Bv; statsOn=!side;
        int U[3];
        if(2<=roomX){ U[0]=-1; U[1]=-1; evalSplitX(U,0); }
        if(1<=roomX) for(int i=0;i<eX;i++){ U[0]=LX[i]; U[1]=-1; evalSplitX(U,1); }
        for(int i=0;i<eX;i++) for(int j=i+1;j<eX;j++){ U[0]=LX[i]; U[1]=LX[j]; evalSplitX(U,2); }
        if(3<=roomX) evalUnsplitX(U,0);
        if(2<=roomX) for(int i=0;i<eX;i++){ U[0]=LX[i]; evalUnsplitX(U,1); }
        if(1<=roomX) for(int i=0;i<eX;i++) for(int j=i+1;j<eX;j++){ U[0]=LX[i]; U[1]=LX[j]; evalUnsplitX(U,2); }
        for(int i=0;i<eX;i++) for(int j=i+1;j<eX;j++) for(int l=j+1;l<eX;l++){ U[0]=LX[i]; U[1]=LX[j]; U[2]=LX[l]; evalUnsplitX(U,3); }
    }
}

static struct Stat *cur;
static int Tcur[6][6];
static int isDSg[NV];

static void showOne(int k,int old,int *r)
{
    printf("matrix"); for(int i=0;i<6;i++) for(int j=0;j<6;j++) printf(" %d",Tcur[i][j]);
    printf("\nk %d intact missing %d forms (2,1) %d, (1,2) %d, (3,0) %d, (0,3) %d\n",k,old,r[0],r[1],r[2],r[3]);
    printf("positions with at most three representations before the punctures: %d\n",nz);
    for(int f=0;f<4;f++){
        int nu=(f==0)?2:(f==1)?1:(f==2)?3:0,nv=3-nu,best=0;
        int ia[3],is[3],U[3],V[3],ba[3],bs[3];
        if(nz==0) continue;
        for(int t=0;t<nu;t++) ia[t]=t;
        do {
            for(int t=0;t<nu;t++) U[t]=Bv[ia[t]];
            for(int t=0;t<nv;t++) is[t]=t;
            do {
                for(int t=0;t<nv;t++) V[t]=Sv[is[t]];
                int h=0;
                for(int t=0;t<nz;t++) h+=(rem(Zc[t],U,nu,V,nv)==0);
                if(h>best){ best=h; for(int t=0;t<3;t++){ ba[t]=ia[t]; bs[t]=is[t]; } }
            } while(nv&&nextComb(is,nv,112));
        } while(nu&&nextComb(ia,nu,112));
        printf("form (%d,%d) maximum %d with A punctures",nu,nv,best);
        for(int t=0;t<nu;t++){ putchar(' '); printvec(Bv[ba[t]]); }
        printf(" and S punctures");
        for(int t=0;t<nv;t++){ putchar(' '); printvec(Sv[bs[t]]); }
        for(int t=0;t<nu;t++) U[t]=Bv[ba[t]];
        for(int t=0;t<nv;t++) V[t]=Sv[bs[t]];
        for(int t=0;t<nz;t++){
            int z=Zc[t];
            if(rem(z,U,nu,V,nv)) continue;
            int h=0; for(int d=0;d<nd;d++) if(isDSg[Dv[d]]&&dot(Dv[d],z)==0) h++;
            printf("\n   lost position "); printvec(z);
            printf(" : representations %d, in A %d, in S %d, shared frequencies perpendicular %d",Nn[z],inB[z],inS[z],h/2);
        }
        printf("\n");
    }
}


static int Lcur,crossFlag,MinC;

static void analyze(int T[6][6],struct Stat *st,int verbose,int dosmart)
{
    int ns=0,k=0;
    memset(inS,0,sizeof inS);
    if(crossFlag){
        for(int v=0;v<NV;v++) if(inCapSuffix(1-Lcur,co[v])){ Sv[ns]=v; sIdx[v]=ns; ns++; inS[v]=1; }
    } else {
        for(int i=0;i<112;i++){ int v=applyT(T,Bv[i]); Sv[ns]=v; sIdx[v]=ns; ns++; inS[v]=1; }
    }
    for(int v=0;v<NV;v++) k+=inB[v]&&inS[v];
    memcpy(Tcur,T,sizeof Tcur); cur=st;
    memset(Nn,0,sizeof Nn);
    for(int a=0;a<112;a++){ int x=Bv[a]; for(int s=0;s<112;s++) Nn[addt[x][Sv[s]]]++; }
    int cand=0; for(int z=1;z<NV;z++) if(Nn[z]>=1&&Nn[z]<=3) cand++;
    if(cand<MinC){ st->nfew++; return; }
    st->ns[k]++; st->kept++;
    if(verbose>=2){ printf("matrix "); for(int i=0;i<6;i++) for(int j=0;j<6;j++) putchar('0'+T[i][j]); printf("\n"); }
    memset(isDSg,0,sizeof isDSg); int kd=0;
    for(int xi=1;xi<NV;xi++){ int n0=0; for(int s=0;s<112;s++) if(dot(Sv[s],xi)==0) n0++; if(3*n0-112==-46){ isDSg[xi]=1; if(isD[xi]) kd++; } }
    if(kd!=k) st->kbad++;
    for(int z=1;z<NV;z++){
        int h=0; for(int d=0;d<nd;d++) if(isDSg[Dv[d]]&&dot(Dv[d],z)==0) h++;
        if(h&1) st->fbad+=1000000;
        st->ftested++;
        if(16-k/2+4*(inB[z]+inS[z])+3*(h/2)!=Nn[z]) st->fbad++;
    }
    /* the direct method counts the origin also when it has no representation */
    int old=0; for(int z=1;z<NV;z++) if(Nn[z]==0) old++;
    if(k==0) old++;
    if(old>st->oldmax) st->oldmax=old;
    (void)dosmart;
    int low=0; for(int z=0;z<NV;z++) if(Nn[z]<=3) low++;
    int r[4]={0,0,0,0},done=(low<=DLIM),ts,tu;
    if(done){ directAll(r); st->ndirect++; } else st->nskip++;
    /* method 2 gives the result and the statistics for the signs */
    smart(k);
    if(nc>st->ncmax) st->ncmax=nc;
    st->lT+=lTb+lTbu; if(lDb>st->lD) st->lD=lDb; if(lSb>st->lS) st->lS=lSb;
    if(done){
        /* the direct method counts the intact missing positions also */
        int n01=((r[0]>r[1])?r[0]:r[1])-old,n23=((r[2]>r[3])?r[2]:r[3])-old;
        if(bests!=n01||bestu!=n23) st->disagree++;
        if(verbose>=2) printf("direct %d %d %d %d, method 2 %d %d\n",r[0],r[1],r[2],r[3],n01,n23);
        if(verbose>=3) printf("method 2 internal %d %d\n",bests,bestu);
        ts=(r[0]>r[1])?r[0]:r[1]; tu=(r[2]>r[3])?r[2]:r[3];
    } else { ts=old+bests; tu=old+bestu; }
    if(ts>st->ms[k]) st->ms[k]=ts;
    if(tu>st->mu[k]) st->mu[k]=tu;
    int m=ts>tu?ts:tu;
    if(m>st->rec){
        st->rec=m;
        printf("record %d : ",m);
        if(done) showOne(k,old,r);
        else { printf("matrix"); for(int i=0;i<6;i++) for(int j=0;j<6;j++) printf(" %d",Tcur[i][j]);
               printf("\nk %d intact missing %d, split %d, unsplit %d, full enumeration not done (%d positions with at most three representations)\n",k,old,ts,tu,low); }
    }
    if(verbose) printf("k %d intact missing %d split %d unsplit %d\n",k,old,ts,tu);
}

static void report(struct Stat *st)
{
    printf("samples %ld, direct method %ld, disagreements between the two methods %ld, full enumeration not done %ld\n",st->kept,st->ndirect,st->disagree,st->nskip);
    if(st->nfew) printf("samples with fewer candidates than the limit: %ld\n",st->nfew);
    if(st->same) printf("maps with S = A: %ld\n",st->same);
    for(int k=0;k<114;k++) if(st->ns[k]) printf("k %d samples %ld max split %ld max unsplit %ld\n",k,st->ns[k],st->ms[k],st->mu[k]);
    printf("formula tested %ld mismatches %ld overlap mismatches %ld\n",st->ftested,st->fbad,st->kbad);
    printf("triples with two signs lost (split and unsplit) %ld\n",st->lT);
    printf("max doubled doubleton directions for one nonantipodal pair %ld\n",st->lD);
    printf("max doubled singleton directions for one nonantipodal pair %ld\n",st->lS);
    printf("max intact missing positions %ld, max candidate count %ld\n",st->oldmax,st->ncmax);
    printf("record %d\n",st->rec);
}

static char rows[236][8];
static int cmpstr(const void *a,const void *b){ return strcmp((const char *)a,(const char *)b); }

/* next permutation.  The result is 0 at the end. */
static int nextPerm(int *p,int n)
{
    int i=n-2; while(i>=0&&p[i]>p[i+1]) i--;
    if(i<0) return 0;
    int j=n-1; while(p[j]<p[i]) j--;
    int t=p[i]; p[i]=p[j]; p[j]=t;
    for(int l=i+1,r=n-1;l<r;l++,r--){ t=p[l]; p[l]=p[r]; p[r]=t; }
    return 1;
}

static int parseT(const char *s,int T[6][6])
{
    for(int i=0;i<36;i++) if(s[i]<'0'||s[i]>'2') return 0;
    for(int i=0;i<6;i++) for(int j=0;j<6;j++) T[i][j]=s[6*i+j]-'0';
    return 1;
}

int main(int argc,char **argv)
{
    if(argc<2) return 2;
    init();
    if(eq(argv[1],"dump236")){
        int n=0;
        for(int L=0;L<3;L++) for(int v=0;v<NV;v++) if(inCapSuffix(L,co[v])){ rows[n][0]=(char)('0'+L); for(int i=0;i<6;i++) rows[n][1+i]=(char)('0'+co[v][i]); rows[n][7]=0; n++; }
        qsort(rows,n,8,cmpstr);
        for(int i=0;i<n;i++) printf("%s\n",rows[i]);
        return 0;
    }
    if(eq(argv[1],"facts")){ facts(atoi(argv[2])); return 0; }
    if(eq(argv[1],"tables")&&argc>=5){
        int L=atoi(argv[2]),part=0,nparts=1; setup(L);
        const char *type=argv[3];
        if(argc>=6&&sscanf(argv[5],"%d/%d",&part,&nparts)!=2) return 2;
        int bud[16],nbud=0; { const char *p=argv[4]; while(*p){ bud[nbud++]=atoi(p); while(*p&&*p!=',') p++; if(*p) p++; } }
        if(eq(type,"intact")){ mkmask(-1,-1,-1,0); for(int b=0;b<nbud;b++) runtables(bud[b]); printf("\n"); }
        else if(eq(type,"dual")){ mkdual(); for(int b=0;b<nbud;b++) runtables(bud[b]); printf("\n"); }
        else if(eq(type,"p1w")||eq(type,"p1s")){ int weak=eq(type,"p1w");
            for(int a=part;a<56;a+=nparts){ mkmask(a,-1,-1,weak); printf("%s %d |",type,a); for(int b=0;b<nbud;b++) runtables(bud[b]); printf("\n"); } }
        else if(eq(type,"p2")){ int idx=0;
            for(int a=0;a<56;a++) for(int c=a+1;c<56;c++){ if(idx%nparts==part){ mkmask(a,c,-1,0); printf("p2 %d %d |",a,c); for(int b=0;b<nbud;b++) runtables(bud[b]); printf("\n"); } idx++; } }
        else if(eq(type,"p3")){ int idx=0;
            for(int a=0;a<56;a++) for(int c=a+1;c<56;c++) for(int d=c+1;d<56;d++){ if(idx%nparts==part){ mkmask(a,c,d,0); printf("p3 %d %d %d |",a,c,d); for(int b=0;b<nbud;b++) runtables(bud[b]); printf("\n"); } idx++; } }
        else return 2;
        return 0;
    }
    if(eq(argv[1],"masks")&&argc>=4){
        int L=atoi(argv[2]); setup(L); const char *type=argv[3];
        int a=argc>=6?atoi(argv[5]):-1,b=argc>=7?atoi(argv[6]):-1,c=argc>=8?atoi(argv[7]):-1;
        if(eq(type,"intact")) mkmask(-1,-1,-1,0);
        else if(eq(type,"dual")) mkdual();
        else if(eq(type,"p1w")) mkmask(a,-1,-1,1);
        else mkmask(a,b,c,0);
        for(int e=0;e<next_;e++) printf("%llu\n",(unsigned long long)PM[e]);
        return 0;
    }
    if(eq(argv[1],"cross")&&argc>=3){
        int L=atoi(argv[2]); setup(L); Lcur=L; crossFlag=1; struct Stat st; memset(&st,0,sizeof st);
        int T[6][6]; memset(T,0,sizeof T); for(int i=0;i<6;i++) T[i][i]=1;
        analyze(T,&st,1,0); report(&st); return 0;
    }
    if(eq(argv[1],"mono")&&argc>=3){
        int L=atoi(argv[2]); setup(L); Lcur=L; struct Stat st; memset(&st,0,sizeof st);
        int perm[6]; for(int i=0;i<6;i++) perm[i]=i; long n=0;
        int want=argc>=4?atoi(argv[3]):-1;
        do {
            /* the sign of row 0 is fixed, because the cap contains the negative of each of its points */
            for(int sgn=0;sgn<32;sgn++){
                int T[6][6]; memset(T,0,sizeof T);
                for(int i=0;i<6;i++) T[i][perm[i]]=(i&&((sgn>>(i-1))&1))?2:1;
                if(want>=0){ if(overlap(T)==want){ for(int i=0;i<6;i++) for(int j=0;j<6;j++) putchar('0'+T[i][j]); printf("\n"); return 0; } continue; }
                if(overlap(T)==112){ st.same++; n++; continue; }
                analyze(T,&st,0,0); n++;
            }
        } while(nextPerm(perm,6));
        printf("signed permutation matrices tested %ld\n",n); report(&st);
        { struct Stat s2; memset(&s2,0,sizeof s2); int T[6][6]; memset(T,0,sizeof T); for(int i=0;i<6;i++) T[i][i]=1; DLIM=1000; analyze(T,&s2,0,0); printf("identity map\n"); report(&s2); }
        return 0;
    }
    if(eq(argv[1],"one")&&argc>=4){
        int L=atoi(argv[2]); setup(L); struct Stat st; memset(&st,0,sizeof st);
        int T[6][6];
        if(!parseT(argv[3],T)){ printf("the matrix must have 36 digits 0, 1, 2\n"); return 2; }
        if(rank6(T)!=6){ printf("the matrix is not invertible\n"); return 2; }
        Dbg=argc>=5; if(argc>=6) DLIM=atoi(argv[5]); analyze(T,&st,argc>=5?3:2,0); report(&st); return 0;
    }
    if(eq(argv[1],"pairs")&&argc>=5){
        int L=atoi(argv[2]); setup(L); rs=(u64)atoll(argv[3])*2862933555777941757ULL+3037000493ULL;
        int nsamp=atoi(argv[4]),ndir=argc>=6?atoi(argv[5]):0,verbose=argc>=7?atoi(argv[6]):0; struct Stat st; memset(&st,0,sizeof st);
        if(argc>=8) DLIM=atoi(argv[7]);
        if(argc>=9) MinC=atoi(argv[8]);
        for(int i=0;i<nsamp;i++){ int T[6][6]; randT(T); if(overlap(T)>=26) analyze(T,&st,verbose,i<ndir); }
        report(&st); return 0;
    }
    if(eq(argv[1],"climb")&&argc>=6){
        int L=atoi(argv[2]); setup(L); rs=(u64)atoll(argv[3])*6364136223846793005ULL+1442695040888963407ULL;
        int nclimb=atoi(argv[4]),steps=atoi(argv[5]),kstart=argc>=7?atoi(argv[6]):0; struct Stat st; memset(&st,0,sizeof st);
        for(int i=0;i<nclimb;i++){
            int T[6][6]; randT(T); int k=overlap(T);
            for(int s=0;s<steps;s++){
                int T2[6][6]; memcpy(T2,T,sizeof T2);
                int r=(int)(rnd()%6),c=(int)(rnd()%6); if(r==c) continue;
                int f=1+(int)(rnd()%2); for(int j=0;j<6;j++) T2[r][j]=(T2[r][j]+f*T2[c][j])%3;
                int k2=overlap(T2);
                if(k2>=k){ memcpy(T,T2,sizeof T2); k=k2; }
            }
            if(k>=kstart) analyze(T,&st,1,0);
        }
        report(&st); return 0;
    }
    return 2;
}
