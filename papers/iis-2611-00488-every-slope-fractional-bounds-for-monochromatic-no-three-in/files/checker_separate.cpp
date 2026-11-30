#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <tuple>
#include <utility>
#include <vector>
using i64 = std::int64_t;
struct Point { int x, y; i64 w; };

int main() {
    int n;
    i64 denom;
    if (!(std::cin >> n >> denom)) return 1;
    std::vector<Point> pts(n);
    for (auto &p : pts) std::cin >> p.x >> p.y >> p.w;
    std::set<std::tuple<int,int,int>> cuts;
    i64 maximum = 0;
    for (int i=0; i<n; ++i) {
        auto p=pts[i];
        std::map<std::pair<int,int>,i64> lines;
        for (int j=i+1; j<n; ++j) {
            int a=pts[j].y-p.y, b=p.x-pts[j].x;
            int g=std::gcd(a,b);
            a/=g;
            b/=g;
            if (a<0 || (a==0 && b<0)) { a=-a; b=-b; }
            lines[{a,b}]+=pts[j].w;
        }
        for (const auto& [normal, others] : lines) {
            auto [a,b]=normal;
            i64 sum=p.w+others;
            maximum=std::max(maximum,sum);
            if (sum<=2*denom) continue;
            int c=std::abs(a*p.x+b*p.y);
            a=std::abs(a);
            b=std::abs(b);
            cuts.emplace(std::min(a,b),std::max(a,b),c);
        }
    }
    std::cout << maximum << '\n';
    for (auto [a,b,c]:cuts) std::cout<<a<<' '<<b<<' '<<c<<'\n';
}
