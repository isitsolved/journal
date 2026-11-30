"""Count length-k factors of the odd-prime residue word (1 mod 4 -> 0, 3 -> 1)."""
import argparse
from math import isqrt


def odd_primes(limit):
    """Segmented Eratosthenes sieve over odd candidates."""
    root = isqrt(limit)
    small = bytearray(b'\x01') * (root + 1)
    for p in range(2, isqrt(root) + 1):
        if small[p]:
            small[p*p::p] = bytes((root - p*p)//p + 1)
    base = [p for p in range(3, root + 1, 2) if small[p]]
    block = 1 << 18
    for low in range(3, limit + 1, 2 * block):
        count = min(block, (limit-low)//2 + 1)
        high = low + 2*(count-1)
        live = bytearray(b'\x01') * count
        for p in base:
            if p*p > high:
                break
            start = max(p*p, ((low+p-1)//p)*p)
            if start%2 == 0:
                start += p
            if start <= high:
                pos = (start-low)//2
                live[pos::p] = bytes((count-1-pos)//p + 1)
        for j, flag in enumerate(live):
            if flag:
                yield low + 2*j


def scan(limit, width):
    # Record only the longest windows, then project their prefixes.
    seen = bytearray(1 << width)
    mask = len(seen) - 1
    code = count = 0
    previous = None
    transitions = [0]*4
    for p in odd_primes(limit):
        bit = (p >> 1) & 1
        code = ((code << 1) | bit) & mask
        count += 1
        if count >= width:
            seen[code] = 1
        if previous is not None:
            transitions[2*previous+bit] += 1
        previous = bit
    if count < width:
        raise ValueError("need at least width odd primes")
    out = {}
    for k in range(width,0,-1):
        seen[code & ((1 << k)-1)] = 1
        out[k] = sum(seen)
        if k > 1:
            seen = bytearray(x | y for x,y in zip(seen[::2],seen[1::2]))
    return count, transitions, dict(sorted(out.items()))


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--first-complete',action='store_true',help='stop at the first prefix containing every word of the chosen width')
    parser.add_argument('--limit',type=int,default=100_000_000)
    parser.add_argument('--width',type=int,default=20)
    args=parser.parse_args()
    if args.width<1 or args.limit<3:
        parser.error('need positive width and limit at least 3')
    if args.first_complete:
        seen = bytearray(1 << args.width)
        missing = len(seen)
        word = 0
        for i, prime in enumerate(odd_primes(args.limit), start=1):
            word = ((word << 1) | int(prime % 4 == 3)) & (len(seen) - 1)
            if i >= args.width and not seen[word]:
                seen[word] = 1
                missing -= 1
                if missing == 0:
                    print('first complete odd-prime index and prime:', i, prime)
                    print('last new word:', format(word, '0' + str(args.width) + 'b'))
                    break
        else:
            print('missing at limit:', missing)
        raise SystemExit()
    n, transitions, histogram=scan(args.limit,args.width)
    print('odd primes:',n)
    print('pair counts (00,01,10,11):',transitions)
    print('length, distinct blocks:')
    for k,c in histogram.items():
        print(k,c)
