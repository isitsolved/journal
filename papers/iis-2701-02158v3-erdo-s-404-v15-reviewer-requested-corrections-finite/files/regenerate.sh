#!/usr/bin/env bash
# No project files are read. C++17, GMP C++ headers, Python 3.8+ and Bash.
# Usage: bash regenerate.sh [new-output-directory]
set -euo pipefail
out=${1:-regenerated}
mkdir -- "$out"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cat > "$d/main.cpp" <<'CPP'
// Recompute suffix holes and prefix multiplicity without division by a modular unit.
// The last 18 products are inserted with their actual multiplier after division by 81.
#include <cstdint>
#include <vector>
#include <algorithm>
#include <iostream>
#include <cassert>
#include <gmpxx.h>
using namespace std;
constexpr int M=19683,Q=81*M;
mpz_class rot(const mpz_class &x,int h,int d){
    mpz_class y;
    mpz_mul_2exp(y.get_mpz_t(),x.get_mpz_t(),h);
    mpz_fdiv_r_2exp(y.get_mpz_t(),y.get_mpz_t(),d);
    y|=(x>>(d-h));
    return y;
}
struct Split {
    vector<int> groups[81];mpz_class tail=1;
    Split(int w,int d){
        int x=1;
        vector<int> left{0};
        for(int j=0;j<27;j++){
            if(j<9){
                int n=left.size();
                for(int i=0;i<n;i++)left.push_back((left[i]+x)%(81*d));
            }else{
                assert(x%81==0);
                tail|=rot(tail,x/81,d);
            }
            x=int64_t(x)*(w-26+j)%(81*d);
        }
        for(int t:left)groups[t%81].push_back(t/81);
    }
};
// Flag 1 = full, 2 = stable under +Q/3, 4 = holes are in one mod-9 class.
// r+81*b indexes residue r in the full support. Q/3 adds M/3 to b.
int classify(int w){
    Split a(w,M);
    int hole=-1;
    bool stable=true,one=true;
    for(int r=0;r<81;r++){
        mpz_class b=0;
        for(int x:a.groups[r]) b|=rot(a.tail,x,M);
        if(mpz_popcount(b.get_mpz_t())==M)continue;
        if(hole>=0 && hole!=r%9)one=false;
        hole=r%9;
        if(stable && rot(b,M/3,M)!=b)stable=false;
    }
    return (hole<0?1:0)|(stable?2:0)|(one?4:0);
}
bool check(int z){
    Split a(z,M*9);
    // Under a translation, every low column that already has >=2 lifts is safe.
    // Compute the complement of those columns using bit operations.
    mpz_class multi=0,any=0;
    for(int j=0;j<9;j++){
        mpz_class col=a.tail>>(M*j);
        mpz_fdiv_r_2exp(col.get_mpz_t(),col.get_mpz_t(),M);
        multi|=col&any;any|=col;
    }
    vector<int> rare;
    for(int i=mpz_scan0(multi.get_mpz_t(),0);i<M;i=mpz_scan0(multi.get_mpz_t(),i+1))rare.push_back(i);
    for(auto &v:a.groups){
        if(v.empty())continue;
        for(int i:rare){
            int y=(i+v[0])%M;
            bool safe=false;
            for(int x:v)if(mpz_tstbit(multi.get_mpz_t(),(y+9*M-x)%M)){safe=true;break;}
            if(safe)continue;
            int n=0;
            for(int j=0;j<9&&n<2;j++)for(int x:v)
                if(mpz_tstbit(a.tail.get_mpz_t(),(y+M*j+9*M-x)%(9*M))){n++;break;}
            if(n==1)return false;
        }
    }
    return true;
}
int main(){
    int dots=0,eligible=0,pairs=0;
    for(int w=27;w<=Q;w+=27){
        int f=classify(w);
        cout<<(f&1?'F':f&2?'S':'.');
        if(f&2)continue;
        ++dots;
        if(w%81==27)continue;
        ++eligible;
        if(!(f&4))continue;
        int mask=0;
        for(int i=0;i<9;i++){
            if(check(w-27+i*Q)){ mask|=1<<i; ++pairs; }
        }
        if(mask) cerr<<w<<" "<<mask<<"\n";
    }
    cout<<"\n";
    return 0;
}
CPP
"${CXX:-g++}" -std=c++17 -O3 "$d/main.cpp" -lgmpxx -lgmp -o "$d/run"
"$d/run" >"$out/split.txt" 2>"$out/passes.txt"
python3 - "$out" <<'PY'
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys
p=Path(sys.argv[1])
s=(p/'split.txt').read_text().strip()
rows=[tuple(map(int,l.split())) for l in (p/'passes.txt').read_text().splitlines()]
hits=sum(bin(mask).count('1') for w,mask in rows)
print('endpoints',len(s),'dots',s.count('.'),'eligible',sum(v=='.' and i%3!=1 for i,v in enumerate(s,1)))
print('nonempty masks',len(rows),'passing pairs',hits)
extra=F(2*hits,27*9*len(s))
# Prior offset-zero, offset-one and offset-two contributions, respectively.
total=F(2,3)+F(2,9)*F(8,9)+F(2,27)*F(len(s)-s.count('.'),len(s))+extra
print('increment',extra,'combined',total)
for name,expected in [('split.txt','5d29d80abf1ba69590db5f731836cb2d203f3a89e18fe9f995d989d5be7d1451'),
 ('passes.txt','aa57e11809e4c1cdd0520c11ce9b60cad1f1c207520d8fc981159c67aa3765c3')]:
    actual=sha256((p/name).read_bytes()).hexdigest()
    print(name,actual)
    if actual!=expected:raise SystemExit('hash mismatch')
PY
