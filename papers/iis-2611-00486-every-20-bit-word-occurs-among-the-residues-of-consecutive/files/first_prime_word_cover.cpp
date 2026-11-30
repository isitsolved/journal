// Find the first odd-prime prefix containing every binary word of length 20.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

int main() {
    using integer = std::int64_t;
    constexpr int width = 20;
    constexpr int target = 1 << width;
    constexpr integer limit = 6000000000LL;
    constexpr integer segment_odds = 1 << 19;
    std::vector<int> primes;
    for (int p = 3; integer(p) * p <= limit; p += 2) {
        bool prime = true;
        for (int q : primes) {
            if (q * q > p) break;
            if (p % q == 0) { prime = false; break; }
        }
        if (prime) primes.push_back(p);
    }
    std::vector<bool> seen(target);
    int window = 0, distinct = 0;
    integer index = 0;
    for (integer low = 3; low <= limit; low += 2 * segment_odds) {
        integer count = std::min(segment_odds, (limit - low)/2 + 1);
        std::vector<bool> composite(count);
        integer high = low + 2*(count-1);
        for (int p : primes) {
            if (integer(p)*p > high) break;
            integer start = std::max(integer(p)*p, ((low+p-1)/p)*p);
            if (start % 2 == 0) start += p;
            for (integer j = (start-low)/2; j < count; j += p)
                composite[j] = true;
        }
        for (integer j = 0; j < count; ++j) {
            if (composite[j]) continue;
            integer p = low + 2*j;
            ++index;
            window = (window >> 1) | (int(p % 4 == 3) << (width-1));
            if (index >= width && !seen[window]) {
                seen[window] = true;
                if (++distinct == target) {
                    std::cout << "First complete prefix: " << index
                              << " odd primes, ending at " << p << "\nLast new word: ";
                    for (int bit = 0; bit < width; ++bit)
                        std::cout << ((window >> bit) & 1);
                    std::cout << '\n';
                    return 0;
                }
            }
        }
    }
    std::cout << "Only " << distinct << " distinct words through " << limit << '\n';
    return 1;
}
