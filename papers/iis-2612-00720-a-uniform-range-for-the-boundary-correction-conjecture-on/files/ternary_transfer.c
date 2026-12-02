/* Contract a column transition one lattice square at a time. The states
   use exactly m-1 ternary digits, independently of the height sign. */
typedef unsigned long long U64;
typedef __SIZE_TYPE__ Size;
extern int printf(const char *, ...);
extern int atoi(const char *);
extern void *calloc(Size, Size);
extern void *malloc(Size);
extern void free(void *);
extern void exit(int);

static void add(U64 *to,U64 v) {
    U64 before=*to; *to+=v;
    if(*to<before) {printf("integer overflow\n");exit(2);}
}

/* Original digit 0 means l is constant and x=l; digit 1 means l is
   constant and x=-l; digit 2 means l flips and x=-l. A global sign
   reversal leaves this encoding unchanged. A channel records the signs
   of the outgoing offset and the preceding vertical step relative to l. */
typedef struct {unsigned char to,cost;} Arc;

int main(int argc,char **argv) {
    if(argc!=4)return 1;
    int m=atoi(argv[1]),maxn=atoi(argv[2]),degree=atoi(argv[3]);
    if(m<2||m>16||maxn<2||degree<2||degree>28)return 1;
    int stride=degree+1,powers[17]; powers[0]=1;
    for(int i=1;i<m;i++)powers[i]=3*powers[i-1];
    int states=powers[m-1];
    U64 *main=calloc((U64)states*4*stride,sizeof(U64));
    unsigned char *finish=malloc(states);
    if(!main||!finish) return 6;
    /* Read both endpoints on the adjacent pair of columns directly. */
    for(int s=0;s<states;s++) {
        int id=s,lr=1,xprev=0,lastprev=0,leftcount=0,rightcount=0;
        for(int i=0;i<m;i++) {
            int digit=id%3; id/=3;
            int x=(digit==0?lr:-lr), xp=(digit==2?-x:x);
            if(i==m-1 || (lr==1?xp==1:xp==-1))
                if(i==0 || (lr==1?lastprev==-1:lastprev==1))leftcount++;
            if(i==m-1 || (lr==-1?x==1:x==-1))
                if(i==0 || (lr==-1?xprev==-1:xprev==1))rightcount++;
            if(digit==2)lr=-lr;
            xprev=x;lastprev=xp;
        }
        if(leftcount<=degree)main[(U64)s*4*stride+leftcount]=2;
        finish[s]=rightcount;
    }
    Arc arcs[12][2]; int na[12];
    for(int digit=0;digit<3;digit++)for(int ch=0;ch<4;ch++) {
        int in=digit*4+ch,r=(ch>>1)?1:-1,prev=(ch&1)?1:-1;
        int x=(digit==0?1:-1), lnext=(digit==2?-1:1);
        int cost=(r==-1 && prev==1 && x==-1); na[in]=0;
        for(int flip=0;flip<=(x==r);flip++) {
            int outdigit=flip?2:(x==r?0:1);
            int rnext=flip?-r:r;
            int outch=2*(rnext==lnext)+(x==lnext);
            arcs[in][na[in]++]=(Arc){4*outdigit+outch,cost};
        }
    }
    printf("height %d ternary states %d\n",m,states);
    for(int n=2;n<=maxn;n++) {
        U64 sums[32]={0};
        for(int s=0;s<states;s++)for(int k=0;k+finish[s]<=degree;k++)
            add(sums+k+finish[s],main[(U64)s*4*stride+k]);
        printf("%d",n);for(int k=0;k<stride;k++)printf(" %llu",sums[k]);printf("\n");
        if(n==maxn) break;
        for(int s=0;s<states;s++){
            U64 *v=main+(U64)s*4*stride;
            for(int k=0;k<stride;k++){
                U64 z=v[k];v[k]=0;v[stride+k]=z;v[2*stride+k]=0;v[3*stride+k]=z;
            }
        }
        for(int row=0;row<m-1;row++) {
            int jump=powers[row];
            for(int start=0;start<states;start+=3*jump)for(int off=0;off<jump;off++) {
                U64 temp[12][32]={0};
                for(int i=0;i<12;i++) {
                    U64 *orig=main+((U64)(start+off+i/4*jump)*4+i%4)*stride;
                    for(int k=0;k<stride;k++) {
                        U64 value=orig[k]; if(!value)continue;
                        int cost=arcs[i][0].cost; if(k+cost==stride)continue;
                        add(&temp[arcs[i][0].to][k+cost],value);
                        if(na[i]==2)add(&temp[arcs[i][1].to][k+cost],value);
                    }
                }
                for(int i=0;i<12;i++) {
                    U64 *dest=main+((U64)(start+off+i/4*jump)*4+i%4)*stride;
                    for(int k=0;k<stride;k++)dest[k]=temp[i][k];
                }
            }
        }
        for(int s=0;s<states;s++) {
            U64 *v=main+(U64)s*4*stride, packed[32]={0};
            for(int ch=0;ch<4;ch++) {
                int cost=(ch==1);
                for(int k=0;k+cost<stride;k++)add(packed+k+cost,v[ch*stride+k]);
            }
            for(int k=0;k<stride;k++)v[k]=packed[k];
        }
    }
    free(main);free(finish);return 0;
}
