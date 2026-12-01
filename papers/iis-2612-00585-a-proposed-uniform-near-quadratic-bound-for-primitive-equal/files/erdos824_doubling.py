"""Generate and independently verify primitive equal-sigma pairs with repeated labels."""
from functools import lru_cache
from math import gcd, isqrt, prod


@lru_cache(maxsize=None)
def prime(n):
    if n < 2 or n%2==0:
        return n==2
    return all(n%d for d in range(3,isqrt(n)+1,2))


def make_template(h):
    # Each tuple is (arc, copies, second-colour tail, second-colour head,
    # third-colour tail, third-colour head). First-colour label equals arc ID.
    out = []
    for j in range(h):
        prev_a = ("A",j-1) if j else "O"
        prev_b = ("B",j-1) if j else "O"
        level = 2**j
        out += [(("a",j),level,("x",j),("y",j),prev_a,("A",j)),
                (("b",j),level,("y",j),("x",j),("B",j),("A",j)),
                (("c",j),level,("c",j),("c",j),("B",j),prev_b)]
    out.append(("apex",2**h,"apex","apex",("A",h-1),("B",h-1)))
    return out


def labels(h):
    arcs=make_template(h)
    available=iter(p for p in range(5,2000) if prime(p))
    def assign(items):
        return {key:next(available) for key in dict.fromkeys(items)}
    one=assign(z[0] for z in arcs)
    two=assign(key for z in arcs for key in z[2:4])
    three=assign(key for z in arcs for key in z[4:6])
    reserved=set(one.values()) | set(two.values()) | set(three.values())
    A,B=[],[]
    for arc,capacity,l2,r2,l3,r3 in arcs:
        for i in range(capacity):
            A.append(one[arc]*two[l2]*three[l3])
            B.append(one[arc]*two[r2]*three[r3])
    assert len(A)==len(B)==4*2**h-3 and set(A).isdisjoint(B)
    return A,B,reserved


def subset_products(primes):
    values={1}
    for p in primes:
        values |= {v*(p+1) for v in values}
    return values


def check(h):
    A,B,reserved=labels(h)
    used=set()
    left,right=[],[]
    # A fixed pairing of residuals suffices to test the rigidity lemma.
    for a,b in zip(A,B):
        for u in range(2,100000,2):
            if u in used or any(u%q==0 for q in reserved):
                continue
            p,q=a*u-1,b*u-1
            if prime(p) and prime(q):
                left.append(p)
                right.append(q)
                used.add(u)
                break
        else:
            raise AssertionError("bounded example search exhausted")
    assert len(set(left+right))==2*len(left) and gcd(prod(left),prod(right))==1
    common=prod(p+1 for p in left)
    assert common==prod(p+1 for p in right)
    left_values,right_values=subset_products(left),subset_products(right)
    assert left_values & right_values=={1,common}
    print(f"h={h}, primes per side={len(left)}, tested {2**len(left)} subsets per side, "
          f"common subset-products=2, digits of larger member={len(str(max(prod(left),prod(right))))}")
    if h==1:
        print(f"left primes={left}; right primes={right}; sigma={common}")


if __name__=="__main__":
    for h in (1,2):
        check(h)
