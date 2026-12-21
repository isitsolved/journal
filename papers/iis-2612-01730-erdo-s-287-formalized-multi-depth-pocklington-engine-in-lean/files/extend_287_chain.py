#!/usr/bin/env python3
"""Extend the deterministic Pocklington lower frontier for Erdos #287 past 4.0475e1096.

Uses k=2 (P = 2*q^e + 1, q > 137, depth K <= 5, exact P_max(6)=137)
and  k=4 (P = 4*q^e + 1, q > 7129, depth K <= 10, exact P_max(10)=7129)
with rational harmonic stretch 543/200 = 2.715 < e = 2.7182818...
Every link is deterministically Pocklington-certified (w = a^(k*q^(e-1)) mod P,
w^q == 1 mod P, gcd(w-1, P) == 1, (q^e)^2 > P).
"""
import json, time, sys
from concurrent.futures import ProcessPoolExecutor, as_completed
import gmpy2
from gmpy2 import mpz, is_prime, powmod, gcd

SMALL_PRIMES = [int(p) for p in range(3, 1500) if is_prime(p)]

def search_worker(args):
    cur_str, k_e_list, max_back = args
    cur = mpz(cur_str)
    q_tops = []
    for k_mul, e in k_e_list:
        target_h = cur // k_mul
        qt = int(gmpy2.iroot(target_h, e)[0])
        # Compute minimum q so that new_end > cur * 2.5 (keep strong stretch!)
        q_tops.append((k_mul, e, qt))
    for back in range(0, max_back):
        for k_mul, e, qt in q_tops:
            q = qt - back
            min_q = 138 if k_mul == 2 else 7130
            if q < min_q or (q & 1) == 0:
                continue
            if not is_prime(q):
                continue
            # Fast small-prime filter on P = k_mul * q^e + 1
            bad = False
            for sp in SMALL_PRIMES:
                if (k_mul * pow(q % sp, e, sp) + 1) % sp == 0:
                    bad = True
                    break
            if bad:
                continue
            h = mpz(q) ** e
            P = k_mul * h + 1
            if P > cur + 1:
                continue
            # Quick Fermat base-2 filter before full BPSW
            if powmod(2, P - 1, P) != 1:
                continue
            if not is_prime(P):
                continue
            # Deterministic Pocklington witness
            exp_base = k_mul * (mpz(q) ** (e - 1))
            for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
                w = powmod(a, exp_base, P)
                if powmod(w, q, P) == 1 and gcd(w - 1, P) == 1:
                    if h * h > P:
                        new_end = (543 * k_mul * h) // 200
                        if new_end > (cur * 26) // 10:  # ensure >= 2.6x jump!
                            return (k_mul, q, e, a, str(new_end))
    return None

def main():
    target_digits = int(sys.argv[1]) if len(sys.argv) > 1 else 1201
    # Starting point: Ahraz Arifuddin's Dec 18, 2026 endpoint
    q0 = mpz(425535101)
    e0 = 127
    cur = (27 * (q0 ** e0)) // 5
    out_path = "/home/antigravity/erdos-835-287-progress/erdos287_chain_extension.json"

    links = []
    t0 = time.time()
    print(f"Start: {len(str(cur))} digits (~{float(cur / mpz(10)**(len(str(cur))-1)):.4f}e{len(str(cur))-1}); target >= {target_digits} digits", flush=True)

    # Split (k, e) pairs across 2 workers
    all_ke = [(k_mul, e) for e in range(95, 360) for k_mul in (2, 4)]
    ke_part0 = all_ke[0::2]
    ke_part1 = all_ke[1::2]

    with ProcessPoolExecutor(max_workers=2) as ex:
        hop = 0
        while len(str(cur)) < target_digits:
            hop += 1
            cur_str = str(cur)
            futs = [
                ex.submit(search_worker, (cur_str, ke_part0, 4000)),
                ex.submit(search_worker, (cur_str, ke_part1, 4000)),
            ]
            best = None
            for fut in as_completed(futs):
                res = fut.result()
                if res is not None:
                    if best is None or mpz(res[4]) > mpz(best[4]):
                        best = res
            if best is None:
                print(f"Hop {hop} failed!", flush=True)
                break
            k_mul, q, e, a, new_end_str = best
            new_end = mpz(new_end_str)
            ratio = float(new_end / cur)
            links.append({"k": k_mul, "q": q, "e": e, "a": a})
            cur = new_end
            d = len(str(cur))
            if hop % 10 == 0 or d >= target_digits or hop <= 3:
                lead = float(cur / mpz(10)**(d - 1))
                print(f"Hop {hop:3d}: k={k_mul} q={q} e={e} a={a} ratio={ratio:.4f} -> {lead:.4f}e{d-1} ({d} digits) [t={time.time()-t0:.1f}s]", flush=True)
                with open(out_path, "w") as f:
                    json.dump({
                        "start_anchor": {"author": "Ahraz Arifuddin (Foundation-0/math0#165, 2026-12-18)", "q": 425535101, "e": 127, "formula": "27 * q^e // 5"},
                        "stretch_rational": "543/200",
                        "hop_count": len(links),
                        "final_digits": d,
                        "final_approx": f"{lead:.6f}e{d-1}",
                        "links": links,
                    }, f, indent=2)

    print(f"DONE: {len(links)} hops, final = {len(str(cur))} digits in {time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
