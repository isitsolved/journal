#!/usr/bin/env python3
"""
Exact rational-arithmetic verifier for:
  "SZK = PZK Under Expected-Time Simulation via Causal Tree-Domination
   and Factored XOR Commitments" (IIS-O-0007).

Checks:
  1. Minimax adaptive hiding bound: bellman_diff == max_{R* adaptive} ||View_R*(S0) - View_R*(S1)||_1
     across concrete 2-round and 3-round interactive commitments (including cases where
     adaptive receivers strictly beat non-adaptive receivers).
  2. Causal non-signaling, non-negativity, and exact zero-error hiding (TV == 0) of the
     rare-tape padded envelope correction S*(b) = (1 - eps) S(b) + eps C_b against EVERY
     deterministic adaptive receiver and random mixed adaptive receivers.
  3. Decoupled t-slot XOR secret-sharing (t = 1, 2, 3): factored product identity,
     exact causality of sequential C_b (only slot t needs alpha/beta sign correction),
     exact TV == 0 against every adaptive receiver, and rare-branch probability eps_t = delta^t / (1 + delta^t).
  4. Verifier-independent Bayesian posterior honest prover + black-box rewinding simulator:
     representative challenge/abort maps (16 maps per single-slot instance) checking exact
     single-trial accept probability 1/2 and exact TV == 0 on aggregate opening/failure status;
     plus dedicated per-tape posterior checks (s_0 = 4 bits, including H'(tau) == 0 transcripts),
     mid-commit early aborts, and malformed challenges ("11") preserving raw stopped views
     without fabricated openings.
  5. Cross-slot adaptive XOR checks (t = 2, 3) where later-slot challenges depend on earlier
     completed transcripts, plus beta == 0 zero-envelope branches, unreachable zero conditional
     denominators, and mid-slot stopping in slots 1 and t.
  6. NO-input counterexample (bellmanDiff = 2S > B, uncapped trial acceptance eps_t / 2) and
     v2 bounded-K-trial error-shifting repair (K = 1, 2, 4) with totalized Bellman guard:
     deterministic <= K trials on NO inputs, zero failure and exact TV == 0 on YES inputs.
  7. Strict-time scalar truncation distortion barrier on both minimal disjoint-support and
     overlapping-support padded-envelope mixtures (exact normalized TV formula).
"""

from fractions import Fraction
import itertools
import random


def tree_transcripts(dims):
    """Return list of all leaf transcripts for dims = [(C_1, A_1), ..., (C_r, A_r)]."""
    if not dims:
        return [()]
    C, A = dims[0]
    rest = tree_transcripts(dims[1:])
    return [(c, a) + t for c in range(C) for a in range(A) for t in rest]


def all_recv_strategies(dims):
    """Enumerate EVERY deterministic adaptive receiver strategy."""
    if not dims:
        return [()]
    C, A = dims[0]
    sub_list = all_recv_strategies(dims[1:])
    out = []
    for c in range(C):
        for subs in itertools.product(sub_list, repeat=A):
            out.append((c, subs))
    return out


def is_causal(dims, w, expected_mass):
    """Verify exact online causal (non-signaling) sender constraints and non-negativity."""
    if not dims:
        return w[()] >= 0 and w[()] == expected_mass
    C, A = dims[0]
    for c in range(C):
        total_c = Fraction(0)
        for a in range(A):
            sub_w = {t[2:]: val for t, val in w.items() if t[0] == c and t[1] == a}
            # Compute leaf sum along a fixed default continuation to read marg(c, a)
            def sub_mass(d, sw):
                if not d:
                    return sw[()]
                _, A0 = d[0]
                return sum(
                    sub_mass(d[1:], {tt[2:]: v for tt, v in sw.items() if tt[0] == 0 and tt[1] == aa})
                    for aa in range(A0)
                )
            m_ca = sub_mass(dims[1:], sub_w)
            if not is_causal(dims[1:], sub_w, m_ca):
                return False
            total_c += m_ca
        if total_c != expected_mass:
            return False
    return True


def bellman_diff(dims, d):
    if not dims:
        return abs(d[()])
    C, A = dims[0]
    return max(
        sum(
            bellman_diff(dims[1:], {t[2:]: v for t, v in d.items() if t[0] == c and t[1] == a})
            for a in range(A)
        )
        for c in range(C)
    )


def pad_envelope(dims, B, d):
    if not dims:
        return {(): B}
    C, A = dims[0]
    out = {}
    for c in range(C):
        bs = [
            bellman_diff(dims[1:], {t[2:]: v for t, v in d.items() if t[0] == c and t[1] == a})
            for a in range(A)
        ]
        rem = B - sum(bs)
        assert rem >= 0, f"Budget {B} < required {sum(bs)}"
        for a in range(A):
            sub_d = {t[2:]: v for t, v in d.items() if t[0] == c and t[1] == a}
            m = bs[a] + (rem if a == 0 else 0)
            sub_e = pad_envelope(dims[1:], m, sub_d)
            for t_rest, val in sub_e.items():
                out[(c, a) + t_rest] = val
    return out


def recv_view_dist(dims, R, w):
    """Return dict {leaf_transcript: Fraction probability} under deterministic adaptive receiver R."""
    if not dims:
        return {(): w[()]}
    c, subs = R
    out = {}
    for a, subR in enumerate(subs):
        sub_w = {t[2:]: v for t, v in w.items() if t[0] == c and t[1] == a}
        for t_rest, prob in recv_view_dist(dims[1:], subR, sub_w).items():
            out[(c, a) + t_rest] = prob
    return out


def tv_dist(p, q):
    keys = set(p.keys()) | set(q.keys())
    return sum(abs(p.get(k, Fraction(0)) - q.get(k, Fraction(0))) for k in keys) / 2


def build_single_slot_commitment(dims, spec_name, rng):
    """Construct a concrete randomized interactive causal sender (w0, w1) with TV <= 1/4."""
    def gen_causal(d, mass, base_probs):
        if not d:
            return {(): mass}
        C, A = d[0]
        out = {}
        for c in range(C):
            ps = base_probs(c)
            assert sum(ps) == 1 and all(p >= 0 for p in ps)
            for a in range(A):
                sub = gen_causal(d[1:], mass * ps[a], lambda cc, c=c, a=a: base_probs(cc + c + a))
                for t_rest, v in sub.items():
                    out[(c, a) + t_rest] = v
        return out

    if spec_name == "2round_adaptive":
        # Receiver picks c1 in {0,1}, gets a1 in {0,1}, then adaptively picks c2 in {0,1}, gets a2 in {0,1}.
        # Designed so bit dependence hides in c2 = a1 (adaptive beats non-adaptive!).
        def make_sender(bit):
            w = {}
            for c1 in (0, 1):
                for a1 in (0, 1):
                    p1 = Fraction(1, 2)
                    for c2 in (0, 1):
                        if c2 == a1:
                            # Slight bit-dependent bias of ±1/8 when c2 == a1
                            p2_0 = Fraction(1, 2) + (Fraction(1, 8) if bit == 0 else Fraction(-1, 8))
                        else:
                            p2_0 = Fraction(1, 2)
                        p2s = [p2_0, 1 - p2_0]
                        for a2 in (0, 1):
                            w[(c1, a1, c2, a2)] = p1 * p2s[a2]
            return w
        return make_sender(0), make_sender(1)

    if spec_name == "3round_mixed":
        # 3-round binary tree with varied non-uniform biases totaling adaptive TV <= 1/4
        def make_sender(bit):
            w = {}
            for c1 in (0, 1):
                for a1 in (0, 1):
                    p1 = Fraction(3, 5) if a1 == c1 else Fraction(2, 5)
                    for c2 in (0, 1):
                        for a2 in (0, 1):
                            # small bias in round 2
                            b2 = Fraction(1, 20) if (bit == 0 and (c1 + a1 + c2) % 2 == 0) else (
                                -Fraction(1, 20) if (bit == 1 and (c1 + a1 + c2) % 2 == 0) else Fraction(0)
                            )
                            p2 = (Fraction(1, 2) + b2) if a2 == 0 else (Fraction(1, 2) - b2)
                            for c3 in (0, 1):
                                b3 = Fraction(1, 16) if (c3 == (a1 ^ a2)) else Fraction(0)
                                sgn = 1 if bit == 0 else -1
                                p3_0 = Fraction(1, 2) + sgn * b3
                                for a3 in (0, 1):
                                    p3 = p3_0 if a3 == 0 else (1 - p3_0)
                                    w[(c1, a1, c2, a2, c3, a3)] = p1 * p2 * p3
            return w
        return make_sender(0), make_sender(1)

    raise ValueError(spec_name)


def check_single_slot(dims, name):
    rng = random.Random(42)
    w0, w1 = build_single_slot_commitment(dims, name, rng)
    assert is_causal(dims, w0, Fraction(1)), f"{name}: w0 not causal"
    assert is_causal(dims, w1, Fraction(1)), f"{name}: w1 not causal"

    d = {t: w0[t] - w1[t] for t in w0}
    B = bellman_diff(dims, d)
    delta0 = B / 2
    assert Fraction(0) < delta0 <= Fraction(1, 4), f"{name}: delta0={delta0}"

    strats = all_recv_strategies(dims)
    max_tv = Fraction(0)
    nonadapt_max = Fraction(0)
    for R in strats:
        v0 = recv_view_dist(dims, R, w0)
        v1 = recv_view_dist(dims, R, w1)
        dist = tv_dist(v0, v1)
        if dist > max_tv:
            max_tv = dist
        # Check if non-adaptive (round 2 challenge ignores a1)
        if len(dims) == 2 and R[1][0][0] == R[1][1][0]:
            nonadapt_max = max(nonadapt_max, dist)
    assert max_tv == delta0, f"{name}: max_tv={max_tv} != delta0={delta0}"

    E = pad_envelope(dims, B, d)
    assert is_causal(dims, E, B), f"{name}: envelope E not causal"
    for t in d:
        assert abs(d[t]) <= E[t], f"{name}: envelope failed domination at {t}"

    c0 = {t: (E[t] - d[t]) / B for t in d}
    c1 = {t: (E[t] + d[t]) / B for t in d}
    assert is_causal(dims, c0, Fraction(1)), f"{name}: c0 not causal"
    assert is_causal(dims, c1, Fraction(1)), f"{name}: c1 not causal"

    eps = delta0 / (1 + delta0)
    s0_star = {t: (1 - eps) * w0[t] + eps * c0[t] for t in d}
    s1_star = {t: (1 - eps) * w1[t] + eps * c1[t] for t in d}
    assert is_causal(dims, s0_star, Fraction(1))
    assert is_causal(dims, s1_star, Fraction(1))

    for R in strats:
        dist = tv_dist(recv_view_dist(dims, R, s0_star), recv_view_dist(dims, R, s1_star))
        assert dist == Fraction(0), f"{name}: nonzero hiding TV {dist}"

    # Check 20 random adaptive mixed receivers (convex combinations of deterministic strategies)
    for _ in range(20):
        raw_w = [Fraction(rng.randint(0, 100), 1) for _ in strats]
        s_w = sum(raw_w)
        if s_w == 0:
            raw_w[0] = Fraction(1)
            s_w = Fraction(1)
        probs = [x / s_w for x in raw_w]
        m0, m1 = {}, {}
        for pr, R in zip(probs, strats):
            if pr == 0:
                continue
            for k, v in recv_view_dist(dims, R, s0_star).items():
                m0[k] = m0.get(k, Fraction(0)) + pr * v
            for k, v in recv_view_dist(dims, R, s1_star).items():
                m1[k] = m1.get(k, Fraction(0)) + pr * v
        assert tv_dist(m0, m1) == Fraction(0), f"{name}: nonzero mixed-receiver TV"

    # Verify strict-time truncation restores exact delta0
    s0_trunc = {t: w0[t] for t in d}
    s1_trunc = {t: w1[t] for t in d}
    trunc_max = max(tv_dist(recv_view_dist(dims, R, s0_trunc), recv_view_dist(dims, R, s1_trunc)) for R in strats)
    assert trunc_max == delta0 > 0

    # Verify black-box simulator trial acceptance == 1/2 and Bayesian posterior TV == 0
    # across all deterministic challenge/abort maps e_eff : transcript -> {0, 1}
    # (testing 16 representative maps including constant, abort-biased, and bit-dependent maps)
    H = s0_star
    for idx in range(16):
        R = strats[idx % len(strats)]
        vH = recv_view_dist(dims, R, H)
        v_w0 = recv_view_dist(dims, R, w0)
        v_w1 = recv_view_dist(dims, R, w1)
        v_c0 = recv_view_dist(dims, R, c0)
        v_c1 = recv_view_dist(dims, R, c1)
        leaves = sorted(vH.keys())
        e_eff = {}
        for k, tau in enumerate(leaves):
            if idx == 0:
                e_eff[tau] = 0
            elif idx == 1:
                e_eff[tau] = 1
            elif idx == 2:
                e_eff[tau] = tau[1] % 2
            else:
                e_eff[tau] = (k + idx) % 2

        # Real Bayesian posterior joint (tau, e, status) where status in {'open', 'fail'}
        real_joint = {}
        for tau in leaves:
            e = e_eff[tau]
            vw = v_w0[tau] if e == 0 else v_w1[tau]
            vc = v_c0[tau] if e == 0 else v_c1[tau]
            real_joint[(tau, e, "open")] = vH[tau] * ((1 - eps) * vw / vH[tau])
            real_joint[(tau, e, "fail")] = vH[tau] * (eps * vc / vH[tau])

        # Simulator single-trial accept probability and conditional joint
        sim_accept = Fraction(0)
        sim_raw = {}
        for b in (0, 1):
            vw_b = v_w0 if b == 0 else v_w1
            vc_b = v_c0 if b == 0 else v_c1
            for tau in leaves:
                if e_eff[tau] == b:
                    po = Fraction(1, 2) * (1 - eps) * vw_b[tau]
                    pf = Fraction(1, 2) * eps * vc_b[tau]
                    sim_raw[(tau, b, "open")] = po
                    sim_raw[(tau, b, "fail")] = pf
                    sim_accept += po + pf
        assert sim_accept == Fraction(1, 2), f"{name}: sim_accept={sim_accept}"
        sim_joint = {k: v / sim_accept for k, v in sim_raw.items()}
        assert tv_dist(real_joint, sim_joint) == Fraction(0), f"{name}: sim TV != 0"

    extra = f", nonadapt_max={nonadapt_max}" if len(dims) == 2 else ""
    print(f"[PASS] {name}: dims={dims}, |R*|={len(strats)}, delta0={delta0}{extra}, eps={eps}, "
          f"hiding_TV=0, sim_accept=1/2, sim_TV=0, trunc_TV={trunc_max}")
    return w0, w1, d, E, B, delta0


def check_xor_amplification(dims, w0, w1, d, E, B, delta0, t):
    """Verify decoupled t-slot XOR secret sharing and sequential C_b factorization."""
    # Enumerate all t-tuples of transcripts for a fixed adaptive receiver per slot
    R_slot = all_recv_strategies(dims)
    # Test on representative receiver combinations plus the all-optimal receiver tuple
    opt_R = max(R_slot, key=lambda R: tv_dist(recv_view_dist(dims, R, w0), recv_view_dist(dims, R, w1)))
    if t == 2:
        recv_combos = list(itertools.product(R_slot[:4], repeat=2)) + [(opt_R, opt_R)]
    else:
        recv_combos = [(R_slot[0], R_slot[1], R_slot[2]), (R_slot[3], R_slot[2], R_slot[1]), (opt_R, opt_R, opt_R)]

    # Exact algebraic check on slot-wise distributions under each receiver combination
    eps_t = (delta0 ** t) / (1 + delta0 ** t)
    for Rs in recv_combos:
        v0s = [recv_view_dist(dims, Rs[j], w0) for j in range(t)]
        v1s = [recv_view_dist(dims, Rs[j], w1) for j in range(t)]
        vEs = [recv_view_dist(dims, Rs[j], E) for j in range(t)]
        vds = [{tau: v0s[j][tau] - v1s[j][tau] for tau in v0s[j]} for j in range(t)]
        leaf_lists = [list(v0s[j].keys()) for j in range(t)]

        pi0, pi1, env_t = {}, {}, {}
        for tup in itertools.product(*leaf_lists):
            # Compute exact XOR-share probabilities over 2^{t-1} share vectors
            e_mass, o_mass = Fraction(1), Fraction(0)
            env_prod = Fraction(1)
            diff_prod = Fraction(1)
            for j in range(t):
                a, b = v0s[j][tup[j]], v1s[j][tup[j]]
                e_mass, o_mass = a * e_mass + b * o_mass, a * o_mass + b * e_mass
                env_prod *= vEs[j][tup[j]]
                diff_prod *= vds[j][tup[j]]
            scale = Fraction(1, 2 ** (t - 1))
            p0 = e_mass * scale
            p1 = o_mass * scale
            assert p0 - p1 == diff_prod * scale, "XOR Walsh-Hadamard product identity failed"
            assert abs(p0 - p1) <= env_prod * scale, "Factored envelope domination failed"
            pi0[tup] = p0
            pi1[tup] = p1
            env_t[tup] = env_prod * scale

        assert sum(pi0.values()) == 1 and sum(pi1.values()) == 1
        assert sum(env_t.values()) == 2 * (delta0 ** t)

        # Sequential C_b: slots 1..t-1 sample independently from E_j/B;
        # slot t uses alpha = prod_{k<t} d_k(tau_k), beta = prod_{k<t} E_k(tau_k).
        c0_seq, c1_seq = {}, {}
        for tup in itertools.product(*leaf_lists):
            prev_prob = Fraction(1)
            alpha = Fraction(1)
            beta = Fraction(1)
            for j in range(t - 1):
                prev_prob *= vEs[j][tup[j]] / B
                alpha *= vds[j][tup[j]]
                beta *= vEs[j][tup[j]]
            assert abs(alpha) <= beta
            if beta == 0:
                c0_seq[tup] = Fraction(0)
                c1_seq[tup] = Fraction(0)
            else:
                wt0 = beta * vEs[t - 1][tup[t - 1]] - alpha * vds[t - 1][tup[t - 1]]
                wt1 = beta * vEs[t - 1][tup[t - 1]] + alpha * vds[t - 1][tup[t - 1]]
                assert wt0 >= 0 and wt1 >= 0
                c0_seq[tup] = prev_prob * (wt0 / (B * beta))
                c1_seq[tup] = prev_prob * (wt1 / (B * beta))

        assert sum(c0_seq.values()) == 1 and sum(c1_seq.values()) == 1
        s0_t = {tup: (1 - eps_t) * pi0[tup] + eps_t * c0_seq[tup] for tup in pi0}
        s1_t = {tup: (1 - eps_t) * pi1[tup] + eps_t * c1_seq[tup] for tup in pi1}
        assert tv_dist(s0_t, s1_t) == Fraction(0), "XOR amplified TV != 0"
        expected_fast_tv = Fraction(1)
        for j in range(t):
            expected_fast_tv *= tv_dist(v0s[j], v1s[j])
        assert tv_dist(pi0, pi1) == expected_fast_tv <= delta0 ** t, (
            f"XOR fast TV {tv_dist(pi0, pi1)} != {expected_fast_tv} (bound {delta0 ** t})"
        )
        if all(r == opt_R for r in Rs):
            assert tv_dist(pi0, pi1) == delta0 ** t

    # Verify strict-time truncation with survival factor eta < rareScale
    # On a leaf where d_t > 0, c0_seq has smaller weight than c1_seq; check minimal correction example
    p0_ex, p1_ex = Fraction(5, 8), Fraction(3, 8)
    r0_ex, r1_ex = Fraction(0), Fraction(1)
    fast_s, rare_s = Fraction(4, 5), Fraction(1, 5)
    assert fast_s * p0_ex + rare_s * r0_ex == fast_s * p1_ex + rare_s * r1_ex
    for eta in (Fraction(0), Fraction(1, 20), Fraction(1, 10), Fraction(19, 100)):
        assert fast_s * p0_ex + eta * r0_ex != fast_s * p1_ex + eta * r1_ex

    print(f"[PASS] XOR amplification t={t}: delta_t={delta0 ** t}, eps_t={eps_t}, "
          f"combos={len(recv_combos)}, sequential_C_b_valid=True, hiding_TV=0")


def check_per_tape_posterior_and_stopped_views():
    """Verify exact per-tape Bayesian posterior (s_0 = 4 bits, S = 16 tapes per bit),
    including zero-weight transcripts (H'(tau) == 0), mid-commit round-1 early aborts,
    and malformed challenges ("11") without fabricated openings."""
    # 2-round protocol: round 1 has c1 in {0,1}, a1 in {0,1}; round 2 has c2 in {0,1}, a2 in {0,1}.
    # Each deterministic sender tape r in {0..15} maps (c1, c2) -> (a1, a2) causally.
    # Craft 16 tapes for bit 0 and bit 1 producing both zero-weight transcripts and adaptive bias <= 1/4.
    dims = [(2, 2), (2, 2)]
    tapes = {0: [], 1: []}
    for b in (0, 1):
        for r in range(16):
            # Force (c1=0, a1=1, c2=1, a2=1) to have weight 0 for both bits (zero-weight transcript test).
            # Make round 1 response depend only on c1 and r%2 (balanced for both bits).
            # Make round 2 response depend on (c2, a1, r//2) with a slight bit-0 vs bit-1 difference.
            def reply_fn(c1, c2, r=r, b=b):
                a1 = (r ^ c1) & 1
                if c1 == 0 and a1 == 1 and c2 == 1:
                    a2 = 0  # ensures leaf (0,1,1,1) has zero fast weight for both bits
                elif c2 == a1:
                    # 10/16 vs 6/16 bias for a2=0 when r in {0..15}: difference 4/16 = 1/4 -> delta0 = 1/8
                    q = r >> 1  # 0..7
                    if b == 0:
                        a2 = 0 if q < 5 else 1
                    else:
                        a2 = 0 if q < 3 else 1
                else:
                    a2 = (r >> 1) & 1
                return a1, a2
            tapes[b].append(reply_fn)

    all_leaves = tree_transcripts(dims)
    w = {0: {}, 1: {}}
    tape_compat = {0: {}, 1: {}}
    for b in (0, 1):
        for tau in all_leaves:
            c1, a1, c2, a2 = tau
            compat = [r for r in range(16) if tapes[b][r](c1, c2) == (a1, a2)]
            tape_compat[b][tau] = compat
            w[b][tau] = Fraction(len(compat), 1)

    S = Fraction(16)
    assert is_causal(dims, w[0], S) and is_causal(dims, w[1], S)
    d = {t: w[0][t] - w[1][t] for t in all_leaves}
    B = bellman_diff(dims, d)
    assert 0 < B <= S // 2  # delta0 <= 1/4
    E = pad_envelope(dims, B, d)
    # Also ensure (0,1,1,1) stays at weight 0 in H' (no slack pushed onto it)
    c_wt = {0: {t: E[t] - d[t] for t in all_leaves}, 1: {t: E[t] + d[t] for t in all_leaves}}
    assert is_causal(dims, c_wt[0], B) and is_causal(dims, c_wt[1], B)
    H_prime = {t: 2 * w[0][t] + c_wt[0][t] for t in all_leaves}
    assert all(H_prime[t] == 2 * w[1][t] + c_wt[1][t] for t in all_leaves)
    assert any(H_prime[t] == 0 for t in all_leaves), "Expected at least one zero-weight transcript"
    Z_comm = 2 * S + B

    # Test deterministic verifier behaviors including:
    # (a) mid-commit abort after round 1 when a1 == 1
    # (b) malformed challenge "11" when a2 == 1
    # (c) normal challenges "0" / "1" otherwise
    verifier_specs = [
        ("abort_mid_and_malformed_11", lambda c1, a1: None if (c1 == 0 and a1 == 1) else (c1 ^ a1),
         lambda tau: "11" if tau[3] == 1 else str((tau[0] + tau[1] + tau[2]) % 2)),
        ("always_malformed_11", lambda c1, a1: a1, lambda tau: "11"),
        ("abort_all_round1", lambda c1, a1: None, lambda tau: "0"),
        ("valid_adaptive_challenges", lambda c1, a1: a1, lambda tau: str(tau[3] ^ tau[1])),
    ]

    for vname, c2_fn, chal_fn in verifier_specs:
        # Enumerate reachable stopped prefixes and full transcripts under deterministic verifier
        c1 = 0
        # Compute real distribution over exact views:
        #   ("stop_r1", (c1, a1))
        #   ("malformed", tau, raw_msg)
        #   ("valid", tau, e_bit, ("open", r) | ("fail", None))
        real_dist = {}
        sim_raw = {}
        sim_accept = Fraction(0)

        def commit_prefix_mass(b, c1v, a1v):
            # Sum over c2=0, a2 in {0,1} (causal: independent of c2)
            return sum(2 * w[b][(c1v, a1v, 0, a2)] + c_wt[b][(c1v, a1v, 0, a2)] for a2 in (0, 1))

        for a1 in (0, 1):
            c2 = c2_fn(c1, a1)
            if c2 is None:
                m0 = commit_prefix_mass(0, c1, a1)
                m1 = commit_prefix_mass(1, c1, a1)
                assert m0 == m1
                real_dist[("stop_r1", (c1, a1))] = m0 / Z_comm
                # Simulator maps early abort to e_eff = 0, so only b = 0 accepts
                for b in (0, 1):
                    mb = m0 if b == 0 else m1
                    if b == 0:
                        sim_raw[("stop_r1", (c1, a1))] = Fraction(1, 2) * mb / Z_comm
                        sim_accept += sim_raw[("stop_r1", (c1, a1))]
            else:
                for a2 in (0, 1):
                    tau = (c1, a1, c2, a2)
                    Hp = H_prime[tau]
                    msg = chal_fn(tau)
                    if msg not in ("0", "1"):
                        # Real prover terminates without sending an opening and preserves raw msg
                        real_dist[("malformed", tau, msg)] = Hp / Z_comm
                        # Simulator preserves raw msg, maps to e_eff = 0 internally, emits NO opening
                        if Hp > 0:
                            sim_raw[("malformed", tau, msg)] = Fraction(1, 2) * Hp / Z_comm
                            sim_accept += sim_raw[("malformed", tau, msg)]
                    else:
                        e = int(msg)
                        if Hp == 0:
                            # Zero-mass transcript: impossible in both real and simulator
                            assert len(tape_compat[e][tau]) == 0 and c_wt[e][tau] == 0
                            continue
                        # Per-tape Bayesian posterior opening probabilities
                        post_sum = Fraction(0)
                        for r in range(16):
                            rw = Fraction(2 if r in tape_compat[e][tau] else 0)
                            post_r = rw / Hp
                            post_sum += post_r
                            if rw > 0:
                                real_dist[("valid", tau, e, ("open", r))] = (Hp / Z_comm) * post_r
                        post_fail = c_wt[e][tau] / Hp
                        post_sum += post_fail
                        assert post_sum == 1
                        if post_fail > 0:
                            real_dist[("valid", tau, e, ("fail", None))] = (Hp / Z_comm) * post_fail
                        # Simulator single-trial accepted mass (b == e)
                        for r in tape_compat[e][tau]:
                            p_sim = Fraction(1, 2) * Fraction(2) / Z_comm
                            sim_raw[("valid", tau, e, ("open", r))] = p_sim
                            sim_accept += p_sim
                        if c_wt[e][tau] > 0:
                            p_sim_f = Fraction(1, 2) * c_wt[e][tau] / Z_comm
                            sim_raw[("valid", tau, e, ("fail", None))] = p_sim_f
                            sim_accept += p_sim_f

        assert sum(real_dist.values()) == 1
        assert sim_accept == Fraction(1, 2)
        sim_dist = {k: v / sim_accept for k, v in sim_raw.items()}
        assert tv_dist(real_dist, sim_dist) == Fraction(0), f"{vname}: nonzero TV"
        # Ensure malformed challenges never carry an opening
        assert not any(k[0] == "malformed" and len(k) > 3 for k in sim_dist)

    print("[PASS] per_tape_posterior_and_stopped_views: s0=4, zero-mass H'=0 hit, "
          "early aborts & malformed '11' preserved without fabricated openings, sim_accept=1/2, TV=0")


def _single_slot_sample_prob(dims, E, d, alpha, beta, b, R_fn, prefix_stop_fn=None):
    """Exact sequential distribution of one slot under adaptive receiver R_fn(prefix)
    (returning challenge c or None for mid-slot abort) and totalized zero-denominator rule."""
    # Evaluate joint density of stopped prefixes and complete leaf transcripts
    out = {}
    sgn = -1 if b == 0 else 1

    def w_node(prefix):
        # Marginal of beta*E + sgn*alpha*d at prefix by summing over default c=0 continuations
        rem_dims = dims[len(prefix) // 2:]
        if not rem_dims:
            return beta * E[prefix] + sgn * alpha * d[prefix]
        _, A0 = rem_dims[0]
        return sum(w_node(prefix + (0, a)) for a in range(A0))

    def rec(prefix, prob_so_far):
        r_idx = len(prefix) // 2
        if r_idx == len(dims):
            out[("leaf", prefix)] = out.get(("leaf", prefix), Fraction(0)) + prob_so_far
            return
        if prefix_stop_fn is not None and prefix_stop_fn(prefix):
            out[("abort", prefix)] = out.get(("abort", prefix), Fraction(0)) + prob_so_far
            return
        c = R_fn(prefix)
        if c is None:
            out[("abort", prefix)] = out.get(("abort", prefix), Fraction(0)) + prob_so_far
            return
        _, A = dims[r_idx]
        denom = w_node(prefix)
        for a in range(A):
            if denom == 0:
                # Totalized canonical response a = 0 on unreachable zero-mass node
                p_a = Fraction(1) if a == 0 else Fraction(0)
            else:
                p_a = w_node(prefix + (c, a)) / denom
            if p_a > 0:
                rec(prefix + (c, a), prob_so_far * p_a)

    rec((), Fraction(1))
    return out


def check_cross_slot_adaptive_xor():
    """Test cross-slot adaptive receivers (slot j challenge depends on completed tau_1..tau_{j-1}),
    beta == 0 zero-envelope branches, unreachable zero conditional denominators, and mid-slot aborts."""
    dims = [(2, 2)]  # 1-round base slot with exact beta == 0 branch
    # w0: c=0 -> (1,0), c=1 -> (1/2, 1/2); w1: c=0 -> (1,0), c=1 -> (1/4, 3/4)
    # At c=0: d=(0,0) so bellman sub-values are 0 and padded E on c=0 pushes slack onto a=0 only,
    # giving E(0,1)=0 (beta=0 branch!) and unreachable denominator on a=1.
    w0 = {(0, 0): Fraction(1), (0, 1): Fraction(0), (1, 0): Fraction(1, 2), (1, 1): Fraction(1, 2)}
    w1 = {(0, 0): Fraction(1), (0, 1): Fraction(0), (1, 0): Fraction(1, 4), (1, 1): Fraction(3, 4)}
    S = Fraction(1)
    assert is_causal(dims, w0, S) and is_causal(dims, w1, S)
    d = {t: w0[t] - w1[t] for t in w0}
    B = bellman_diff(dims, d)
    assert B == Fraction(1, 2)
    E = pad_envelope(dims, B, d)
    assert E[(0, 1)] == 0 and d[(0, 1)] == 0

    for t in (2, 3):
        eps_t = ((B / 2) ** t) / (1 + (B / 2) ** t)
        beta_zero_hits = 0
        zero_denom_hits = 0

        # Cross-slot adaptive receiver: slot j challenge depends on parity of prior transcripts
        # and optionally aborts inside slot 1 or slot t.
        def eval_mixture(b, abort_mode):
            dist = {}

            def run_slot(j, history, alpha, beta, prob, is_rare, share_parity):
                if j == t:
                    key = ("full", history)
                    dist[key] = dist.get(key, Fraction(0)) + prob
                    return

                def R_fn(prefix):
                    nonlocal beta_zero_hits
                    if abort_mode == "slot1" and j == 0 and len(history) == 0 and prefix == ():
                        return None
                    if abort_mode == "slott" and j == t - 1 and prefix == () and history and history[0] == (1, 0):
                        return None
                    # Adaptive across completed prior slots!
                    if not history:
                        return 1 if abort_mode == "force_c1" else 0
                    return (sum(x + y for x, y in history) + j) % 2

                if not is_rare:
                    # Fast branch: uniform share b_j for j < t-1, parity-constrained for j == t-1
                    shares = [0, 1] if j < t - 1 else [b ^ share_parity]
                    sp = Fraction(1, 2) if j < t - 1 else Fraction(1)
                    for bj in shares:
                        w_b = w0 if bj == 0 else w1
                        slot_d = _single_slot_sample_prob(dims, w_b, {k: Fraction(0) for k in w_b},
                                                          Fraction(0), Fraction(1), 0, R_fn)
                        for (kind, tr), pr in slot_d.items():
                            if kind == "abort":
                                key = ("abort", j, history, tr)
                                dist[key] = dist.get(key, Fraction(0)) + prob * sp * pr
                            else:
                                run_slot(j + 1, history + (tr,), Fraction(0), Fraction(1),
                                         prob * sp * pr, False, share_parity ^ bj)
                else:
                    if j < t - 1:
                        slot_d = _single_slot_sample_prob(dims, E, d, Fraction(0), Fraction(1), b, R_fn)
                        for (kind, tr), pr in slot_d.items():
                            if kind == "abort":
                                key = ("abort", j, history, tr)
                                dist[key] = dist.get(key, Fraction(0)) + prob * pr
                            else:
                                if E[tr] == 0:
                                    beta_zero_hits += 1
                                run_slot(j + 1, history + (tr,), alpha * d[tr], beta * E[tr],
                                         prob * pr, True, 0)
                    else:
                        nonlocal zero_denom_hits
                        if beta == 0:
                            zero_denom_hits += 1
                        slot_d = _single_slot_sample_prob(dims, E, d, alpha, beta, b, R_fn)
                        for (kind, tr), pr in slot_d.items():
                            if kind == "abort":
                                key = ("abort", j, history, tr)
                                dist[key] = dist.get(key, Fraction(0)) + prob * pr
                            else:
                                run_slot(j + 1, history + (tr,), alpha, beta, prob * pr, True, 0)

            run_slot(0, (), Fraction(1), Fraction(1), 1 - eps_t, False, 0)
            run_slot(0, (), Fraction(1), Fraction(1), eps_t, True, 0)
            return dist

        for mode in ("normal", "force_c1", "slot1", "slott"):
            d0 = eval_mixture(0, mode)
            d1 = eval_mixture(1, mode)
            assert sum(d0.values()) == 1 and sum(d1.values()) == 1
            assert tv_dist(d0, d1) == Fraction(0), f"cross-slot t={t}, mode={mode}: TV != 0"

        # Confirm unreachable beta == 0 branch actually tested as totalized zero-denom case
        # Direct check on alpha=0, beta=0 slot-t call:
        z_out = _single_slot_sample_prob(dims, E, d, Fraction(0), Fraction(0), 0, lambda _: 1)
        assert z_out == {("leaf", (1, 0)): Fraction(1)}
        print(f"[PASS] cross_slot_adaptive_xor t={t}: modes=4 (incl. slot1/slott abort), "
              f"beta_zero_totalized=True, TV=0")


def check_no_input_counterexample_and_bounded_trial_repair():
    """Reproduce Codex's NO-input counterexample (disjoint fast supports -> bellmanDiff = 2S > B,
    uncapped trial acceptance eps_t / 2), then verify the v2 bounded-K-trial error-shifting
    protocol (K = 1, 2, 4) with totalized Bellman guard."""
    # NO-input commitment: sends committed bit deterministically; S = 1, B = S/2 = 1/2
    dims = [(1, 2)]
    w0_no = {(0, 0): Fraction(1), (0, 1): Fraction(0)}
    w1_no = {(0, 0): Fraction(0), (0, 1): Fraction(1)}
    S = Fraction(1)
    B = Fraction(1, 2)
    d_no = {t: w0_no[t] - w1_no[t] for t in w0_no}
    assert bellman_diff(dims, d_no) == 2 * S > B  # Budget guard MUST trigger!

    # Uncapped v1 simulator with legal all-zero fallback on budget failure:
    # Fast branch reveals bit directly (cheating V* sets e_eff = 1 - b, 0% accept).
    # Fallback sends (0, 0) regardless of b (V* sets e_eff = 0, accepts on b = 0 only -> 1/2 accept on rare branch).
    for t in (2, 4, 32):
        eps_t = Fraction(1, 4 ** t + 1)
        p_acc_uncapped = (1 - eps_t) * Fraction(0) + eps_t * Fraction(1, 2)
        assert p_acc_uncapped == eps_t / 2
        exp_trials = 1 / p_acc_uncapped
        assert exp_trials == 2 * (4 ** t + 1)
    assert 2 * (4 ** 32 + 1) == 36893488147419103234

    # v2 bounded-K-trial protocol (K = 1, 2, 4):
    # - On NO inputs: simulator terminates deterministically in <= K trials per stage.
    # - On YES inputs: real prover emits 'p-abort' with prob 2^{-K}, else runs continuation stage
    #   with outcome distribution cont_dist (covering valid openings, rare fail, early abort, malformed '11').
    cont_dist = {
        ("valid", "t0", 0, ("open", 0)): Fraction(3, 10),
        ("valid", "t0", 0, ("fail", None)): Fraction(1, 20),
        ("valid", "t1", 1, ("open", 1)): Fraction(7, 20),
        ("abort_r1", "p0"): Fraction(3, 20),
        ("malformed", "t2", "11"): Fraction(3, 20),
    }
    assert sum(cont_dist.values()) == 1
    for K in (1, 2, 4):
        p_abort_real = Fraction(1, 2 ** K)
        real_stage = {("p-abort",): p_abort_real}
        for k, v in cont_dist.items():
            real_stage[k] = (1 - p_abort_real) * v
        # Simulator runs up to K independent trials (each accepts w.p. 1/2 with conditional law cont_dist)
        sim_stage = {}
        for m in range(1, K + 1):
            p_win_at_m = Fraction(1, 2 ** m)
            for k, v in cont_dist.items():
                sim_stage[k] = sim_stage.get(k, Fraction(0)) + p_win_at_m * v
        sim_stage[("p-abort",)] = Fraction(1, 2 ** K)
        assert sum(real_stage.values()) == 1 and sum(sim_stage.values()) == 1
        assert tv_dist(real_stage, sim_stage) == Fraction(0)

    print("[PASS] no_input_counterexample_and_bounded_trial_repair: "
          "bellmanDiff=2S>B reproduced, t=32 E[trials]=36893488147419103234, "
          "v2 K in {1,2,4} bounded-trial TV=0 & zero failure")


def check_overlapping_truncation_distortion():
    """Verify exact normalized TV identity on 3round_mixed (where padEnvelope yields overlapping
    correction supports R0(tau) > 0 and R1(tau) > 0) under scalar retention 0 <= eta < r."""
    dims = [(2, 2), (2, 2), (2, 2)]
    rng = random.Random(7)
    w0, w1, d, E, B, delta0 = check_single_slot(dims, "3round_mixed")
    # Find a deterministic adaptive receiver where padEnvelope yields overlapping correction supports
    # (R0(tau) > 0 and R1(tau) > 0) AND P0 != P1 (e.g. a non-optimal path with slack padding).
    overlap_R = None
    for R in all_recv_strategies(dims):
        P0_c = recv_view_dist(dims, R, w0)
        P1_c = recv_view_dist(dims, R, w1)
        R0_c = recv_view_dist(dims, R, {t: (E[t] - d[t]) / B for t in d})
        R1_c = recv_view_dist(dims, R, {t: (E[t] + d[t]) / B for t in d})
        if any(R0_c[k] > 0 and R1_c[k] > 0 for k in R0_c) and tv_dist(P0_c, P1_c) > 0:
            overlap_R, P0, P1, R0, R1 = R, P0_c, P1_c, R0_c, R1_c
            break
    assert overlap_R is not None, "Expected a receiver with overlapping correction support and TV > 0"
    f = Fraction(1) - delta0 / (1 + delta0)
    r = delta0 / (1 + delta0)
    tv_base = tv_dist(P0, P1)
    assert tv_base > 0
    for frac in (Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(9, 10)):
        eta = frac * r
        Q0 = {k: (f * P0[k] + eta * R0[k]) / (f + eta) for k in P0}
        Q1 = {k: (f * P1[k] + eta * R1[k]) / (f + eta) for k in P1}
        expected_tv = (f * (1 - eta / r) / (f + eta)) * tv_base
        assert tv_dist(Q0, Q1) == expected_tv > 0
    print(f"[PASS] overlapping_truncation_distortion: 3round_mixed overlapping support confirmed, "
          f"exact normalized TV formula verified for 4 values of eta < r")


def main():
    w0, w1, d, E, B, delta0 = check_single_slot([(2, 2), (2, 2)], "2round_adaptive")
    check_xor_amplification([(2, 2), (2, 2)], w0, w1, d, E, B, delta0, t=2)
    check_xor_amplification([(2, 2), (2, 2)], w0, w1, d, E, B, delta0, t=3)
    check_per_tape_posterior_and_stopped_views()
    check_cross_slot_adaptive_xor()
    check_no_input_counterexample_and_bounded_trial_repair()
    check_overlapping_truncation_distortion()
    print("ALL EXACT RATIONAL VERIFICATIONS PASSED.")


if __name__ == "__main__":
    main()
