#!/usr/bin/env python3
"""Generate the Lean monomial models lean/LinSinghal/Model{34*,33,42,52}.lean (Python 3.9+, standard library).

Usage, from the repository root:  python3 verify/gen_lean_models.py [lean/LinSinghal]

For each certified (m,d) and k <= m it lists the Hilbert functions of the monomial algebras
k[x_1..x_k]/J with x_i^d in J (order ideals of the box {0..d-1}^k, encoded by column heights), checks
in Python that they satisfy every field of the corrected hypothesis package (a mirror of
lean/LinSinghal/Defs.lean), and writes Lean files in which the kernel re-checks everything.  The
generator is not trusted: the Lean kernel checks the witnesses and every hypothesis field itself.
The quartic model is split into several files so that each fits in memory.
"""
import sys, itertools
from math import comb
from collections import Counter

def sub(a, b): return a - b if a >= b else 0          # Lean Nat subtraction
def choose(n, k): return comb(n, k) if 0 <= k <= n else 0
def get(a, i): return a[i] if i < len(a) else 0
def strip(a):
    a = list(a)
    while a and a[-1] == 0: a.pop()
    return tuple(a)
def pad(a, n): return tuple(a) + (0,) * sub(n, len(a))
def top_index(v, k):
    n = k
    for _ in range(v + 1):
        if choose(n + 1, k) <= v: n += 1
        else: break
    return n
def mac_up(v, i):
    def go(v, k, fuel):
        if fuel == 0 or v == 0 or k == 0: return 0
        n = top_index(v, k)
        return choose(n + 1, k + 1) + go(sub(v, choose(n, k)), sub(k, 1), fuel - 1)
    return go(v, i, i + 1)
def ci_hf(T):
    if not T: return (1,)
    e, es = T[0], T[1:]
    p = ci_hf(es)
    return tuple(sum(get(p, sub(i, j)) for j in range(e) if j <= i) for i in range(sub(len(p) + e, 1)))
def sum_to(a, d): return sum(get(a, i) for i in range(d + 1))
def digit_sum(d, n):
    s = 0
    for _ in range(n):
        if n == 0 or d <= 1: break
        s += n % d; n //= d
    return s
def c_of(m, d, L):
    if d ** m <= L: return sub(choose(m + d, d), m)
    return sum(1 for n in range(L) if digit_sum(d, n) <= d)
def bound(m, d, a): return c_of(m, d, sum(a)) <= sum_to(a, d)
def growth_at(d, a, i):
    u = mac_up(get(a, i), i)
    return get(a, i + 1) <= u and (i + 1 < d or get(a, i) == 0 or get(a, i + 1) < u)
def growth_ok(d, a): return all(i == 0 or len(a) <= i + 1 or growth_at(d, a, i) for i in range(len(a)))
def lemma2_ok(d, a): return d < 3 or get(a, d + 1) + 1 < d or sub(sub(choose(d + 2, 2), 2) + 2 * d, 1) <= sum_to(a, d)
def ci_types(m, d, a, fixed=True):
    out = [tuple([d] * m)]
    if fixed and m == 0: return out
    for e in range(2, d):
        full = choose(sub(e + m, 1), sub(m, 1))
        if get(a, e) < full:
            out.append(tuple([e] + [d] * sub(m, 1)))
            if 2 <= m and choose(sub(e + m, 2), sub(m, 1)) < sub(full, get(a, e)):
                out.append(tuple([e, e] + [d] * sub(m, 2)))
    return out
def link(D, a): return tuple(get(D, j) - get(a, len(D) - 1 - j) for j in range(len(D)))
def all_links(m, d, a, fixed=True):
    out = []
    for T in ci_types(m, d, a, fixed):
        D = ci_hf(T); aa = pad(a, len(D))
        if aa == D: continue
        out.append(link(D, aa))
        for t in range(len(D)):
            tr = pad(aa[:t + 1], len(D))
            if tr != aa: out.append(link(D, tr))
    return out
def ci_bound_ok(m, d, a, fixed=True):
    return all(len(a) <= len(ci_hf(T)) and all(get(a, i) <= get(ci_hf(T), i) for i in range(len(a))) for T in ci_types(m, d, a, fixed))
def local_ok(m, d, a, fixed=True): return growth_ok(d, a) and lemma2_ok(d, a) and ci_bound_ok(m, d, a, fixed)
def dec_top(a):
    s = list(strip(a))
    if not s: return ()
    s[-1] = sub(s[-1], 1)
    return tuple(s)

# ---- monomial models via column heights over {0..d-1}^(m-1)
def height_models(m, d):
    """dict HF -> one height list (lex order of u in {0..d-1}^(m-1)), for down-sets in {0..d-1}^m."""
    if m == 0: return {(1,): ()}
    cube = list(itertools.product(range(d), repeat=m - 1))
    idx = {u: i for i, u in enumerate(cube)}
    preds = [[idx[u[:j] + (u[j] - 1,) + u[j + 1:]] for j in range(m - 1) if u[j] > 0] for u in cube]
    deg = [sum(u) for u in cube]
    s = m * (d - 1)
    res = {}
    h = [0] * len(cube)
    def rec(i):
        if i == len(cube):
            if h[0] == 0: return
            hf = [0] * (s + 1)
            for k, hu in enumerate(h):
                for t in range(deg[k], deg[k] + hu): hf[t] += 1
            key = strip(hf)
            if key not in res: res[key] = tuple(h)
            return
        cap = min([d] + [h[p] for p in preds[i]])
        for v in range(cap + 1):
            h[i] = v; rec(i + 1)
        h[i] = 0
    rec(0)
    return res

def check_facts(d, M, mmax, fixed=True, guard=True, verbose=True):
    """M: dict m -> set of stripped HFs (P m a := strip a in M[m], P false for m > mmax)."""
    bad = Counter(); nlinks = 0
    for m in range(mmax + 1):
        D = ci_hf(tuple([d] * m))
        for b in M[m]:
            if get(b, 0) != 1: bad['head'] += 1
            if get(b, 1) > m: bad['vars'] += 1
            if b not in M.get(get(b, 1), set()): bad['eff'] += 1
            if not all(get(b, i) <= get(D, i) for i in range(len(b))): bad['ci'] += 1
            if not len(b) <= len(D): bad['ciLen'] += 1
            if not growth_ok(d, pad(b, len(D))): bad['growth(n=|D|)'] += 1
            if not local_ok(m, d, b, fixed): bad['loc'] += 1
            if not sum(b) <= d ** m: bad['len'] += 1
            if len(b) >= 2 and strip(dec_top(b)) not in M[m]: bad['socle'] += 1
            if len(b) >= 2 or not guard:
                for ap in all_links(m, d, b, fixed):
                    if strip(ap) == (): continue
                    nlinks += 1
                    if strip(ap) not in M[m]:
                        bad['links'] += 1
                        if verbose and bad['links'] <= 3: print('  link escapes model:', m, b, '->', strip(ap))
    return bad, nlinks

CHUNK = 10

def lean_list(xs):
    return '[' + ', '.join('[' + ','.join(map(str, x)) + ']' for x in xs) + ']'

def gen(m, d, extremal=None, split=False):
    md = f'{m}{d}'
    models = {k: height_models(k, d) for k in range(m + 1)}
    M = {k: set(models[k]) for k in models}
    bad, nlinks = check_facts(d, M, m, fixed=True, guard=True, verbose=False)
    assert not bad, bad
    side = {}
    out = [f'import LinSinghal.ModelV' if d == 2 and m == 5 else f'import LinSinghal.ModelBasic',
           '/-!',
           f'# The monomial model for `(m,d) = ({m},{d})`',
           '',
           f'`M{md} k` lists the Hilbert functions (trailing zeros removed) of the monomial algebras',
           f'`𝕜[x₁,…,x_k]/J` with `x₁^{d},…,x_k^{d} ∈ J`, for `k ≤ {m}`; it is empty for `k > {m}`.  Each list',
           f'entry for `k ≥ 1` is the Hilbert function of the order ideal described by the column heights in',
           f'`H{md}_k` at the same position; `M{md}_monomial_k` checks this in the kernel.  The theorem',
           f'`facts{md}` shows that the corrected hypotheses `Facts {d}` hold for this model.',
           f'Sizes: {[len(M[k]) for k in range(m + 1)]} for k = 0..{m}; {nlinks} guarded links are checked.',
           '-/',
           'namespace LS', '']
    order = {k: sorted(M[k], key=lambda b: (sum(b), b)) for k in M}
    chunk_names = {}
    for k in range(1, m + 1):
        bs = order[k]
        chunks = [bs[i:i + CHUNK] for i in range(0, len(bs), CHUNK)]
        names = []
        for ci, ch in enumerate(chunks):
            nm = f'M{md}_{k}_{ci}'
            names.append(nm)
            out.append(f'def H{md}_{k}_{ci} : List (List Nat) :=')
            out.append('  ' + lean_list([models[k][b] for b in ch]))
            out.append(f'def {nm} : List (List Nat) :=')
            out.append('  ' + lean_list(ch))
            out.append('')
        out.append(f'/-- Column heights over `cube {d} {k - 1}` of the order ideals for `k = {k}`, aligned with `M{md} {k}`. -/')
        out.append(f'def H{md}_{k} : List (List Nat) := ' + ' ++ '.join(f'H{md}_{k}_{ci}' for ci in range(len(chunks))))
        out.append('')
        chunk_names[k] = names
    out.append(f'/-- The model: Hilbert functions of monomial algebras in `k ≤ {m}` variables. -/')
    out.append(f'def M{md} : Nat → List (List Nat)')
    out.append(f'  | 0 => [[1]]')
    for k in range(1, m + 1):
        out.append(f'  | {k} => ' + ' ++ '.join(chunk_names[k]))
    out.append(f'  | _ => []')
    out.append('')
    out.append(f'/-- `M{md} k` bucketed by length (the sum of the Hilbert function), for fast membership tests. -/')
    out.append(f'def Mb{md} : Nat → List (List (List Nat))')
    for k in range(0, m + 1):
        buckets = [[b for b in order[k] if sum(b) == t] for t in range(d ** k + 1)]
        out.append(f'  | {k} => [' + ', '.join(lean_list(bk) for bk in buckets) + ']')
    out.append(f'  | _ => []')
    out.append('')
    out.append(f'theorem Mb{md}_flatten : ∀ k, (Mb{md} k).flatten = M{md} k')
    for k in range(0, m + 1):
        out.append(f'  | {k} => by decide +kernel')
    out.append(f'  | _+{m + 1} => rfl')
    out.append('')
    out.append(f'/-- Membership in `M{md} k`, looked up in the bucket of the right length. -/')
    out.append(f'def mem{md} (k : Nat) (x : List Nat) : Bool := ((Mb{md} k).getD (total x) []).contains x')
    out.append('')
    out.append(f'theorem mem{md}_sound : ∀ k x, mem{md} k x = true → x ∈ M{md} k := fun k _ h => by')
    out.append(f'  rw [← Mb{md}_flatten k]; exact mem_flatten_of_getD h')
    out.append('')
    for k in range(1, m + 1):
        s = k * (d - 1)
        f = f'(fun h => strip (hfOfHeights {d} {k - 1} {s} h))'
        n = len(chunk_names[k])
        for ci in range(n):
            tgt = side.setdefault(('W', ci // 9), []) if (split and k == m) else out
            tgt.append(f'theorem mono_M{md}_{k}_{ci} : (H{md}_{k}_{ci}.all (isDownHeights {d} {k - 1}) &&')
            tgt.append(f'    H{md}_{k}_{ci}.map {f} == M{md}_{k}_{ci}) = true := by decide +kernel')
        if split and k == m:
            out.append('@@COMBINE@@')
        out.append(f'/-- Every entry of `M{md} {k}` is the Hilbert function of the order ideal of `{{0,…,{d - 1}}}^{k}` with')
        out.append(f'the column heights at the same position of `H{md}_{k}`. -/')
        out.append(f'theorem M{md}_monomial_{k} : H{md}_{k}.all (isDownHeights {d} {k - 1}) = true ∧')
        out.append(f'    H{md}_{k}.map {f} = M{md} {k} := by')
        for ci in range(n):
            out.append(f'  have h{ci} := mono_M{md}_{k}_{ci}')
        out.append(f'  simp only [Bool.and_eq_true, beq_iff_eq] at {" ".join(f"h{ci}" for ci in range(n))}')
        if n == 1:
            out.append(f'  exact h0')
        else:
            allp = ', '.join(f'h{ci}.1' for ci in range(n))
            mapp = ', '.join(f'h{ci}.2' for ci in range(n))
            out.append(f'  refine ⟨?_, ?_⟩')
            out.append(f'  · show ({" ++ ".join(f"H{md}_{k}_{ci}" for ci in range(n))}).all _ = true')
            out.append(f'    simp only [List.all_append, {allp}, Bool.and_self]')
            out.append(f'  · show ({" ++ ".join(f"H{md}_{k}_{ci}" for ci in range(n))}).map _ = {" ++ ".join(chunk_names[k])}')
            out.append(f'    simp only [List.map_append, {mapp}]')
        out.append('')
    for k in range(0, m + 1):
        if k == 0:
            out.append(f'theorem checks{md}_0 : (M{md} 0).all (checkAll {d} mem{md} 0) = true := by decide +kernel')
            out.append('')
            continue
        for ci, nm in enumerate(chunk_names[k]):
            tgt = side.setdefault(('C', ci // 3), []) if (split and k == m) else out
            tgt.append(f'theorem ck_{nm} : {nm}.all (checkAll {d} mem{md} {k}) = true := by decide +kernel')
        if len(chunk_names[k]) == 1:
            out.append(f'theorem checks{md}_{k} : (M{md} {k}).all (checkAll {d} mem{md} {k}) = true := ck_{chunk_names[k][0]}')
        else:
            out.append(f'theorem checks{md}_{k} : (M{md} {k}).all (checkAll {d} mem{md} {k}) = true := by')
            out.append(f'  show ({" ++ ".join(chunk_names[k])}).all _ = true')
            out.append(f'  simp only [List.all_append, {", ".join("ck_" + n for n in chunk_names[k])}, Bool.and_self]')
        out.append('')
    out.append(f'theorem checks{md} : ∀ k, (M{md} k).all (checkAll {d} mem{md} k) = true')
    for k in range(0, m + 1):
        out.append(f'  | {k} => checks{md}_{k}')
    out.append(f'  | _+{m + 1} => rfl')
    out.append('')
    out.append(f'/-- The model predicate. -/')
    out.append(f'def P{md} (k : Nat) (a : List Nat) : Prop := strip a ∈ M{md} k')
    out.append('')
    out.append(f'/-- **Non-vacuity.**  The monomial model satisfies the corrected hypotheses `Facts {d}`. -/')
    out.append(f'theorem facts{md} : Facts {d} P{md} := facts_of_checks mem{md}_sound checks{md}')
    out.append('')
    if d == 2 and m == 5:
        out.append(f'theorem vchecks{md} : ∀ k, (M{md} k).all (vcheck M{md} k) = true')
        for k in range(0, m + 1):
            out.append(f'  | {k} => by decide +kernel')
        out.append(f'  | _+{m + 1} => rfl')
        out.append('')
        out.append(f'theorem vmono{md} : ∀ e, e ≤ 4 → (M{md} e).all (fun b => (M{md} 4).contains b) = true')
        for k in range(0, 5):
            out.append(f'  | {k}, _ => by decide +kernel')
        out.append(f'  | _+5, h => absurd h (by omega)')
        out.append('')
        out.append(f'/-- **Non-vacuity of rule V.**  The monomial model also satisfies `VFacts`. -/')
        out.append(f'theorem vfacts{md} : VFacts P{md} := vfacts_of_checks vchecks{md} vmono{md}')
        out.append('')
    if extremal:
        ext = '[' + ','.join(map(str, extremal)) + ']'
        out.append(f'/-- The extremal quartic Hilbert function (`J = (x⁴, y⁴, z⁴, yz³)`, length 52) is in the model. -/')
        out.append(f'theorem extremal{md} : P{md} {m} {ext} := List.contains_iff_mem.mp (by decide +kernel)')
        out.append('')
        out.append(f'/-- Regression test for the vacuity of version 1: the corrected hypotheses `Facts {d}` admit a')
        out.append(f'predicate with the extremal instance, so they cannot refute their own instances. -/')
        out.append(f'theorem not_vacuous{md} : ¬ ∀ P : Nat → List Nat → Prop, Facts {d} P → ∀ {{k a}}, P k a → False :=')
        out.append(f'  fun h => h P{md} facts{md} extremal{md}')
        out.append('')
    out.append('end LS')
    out.append('')
    if not split:
        return '\n'.join(out), [len(M[k]) for k in range(m + 1)], nlinks, {}
    # data file: everything before the first k == m witness theorem, i.e. up to the @@COMBINE@@ marker
    text = '\n'.join(out)
    cut = text.index('@@COMBINE@@')
    # the data file ends just before the combined theorem for k == m
    pre = text[:cut]
    start_comb = pre.rindex('/-- Every entry of')
    data = pre[:start_comb] + 'end LS\n'
    rest = text[start_comb:].replace('@@COMBINE@@\n', '')
    files = {}
    files[f'Model{md}Data'] = data
    imports = []
    for (kind, j), lines in sorted(side.items()):
        name = f'Model{md}{kind}{j}'
        imports.append(name)
        files[name] = (f'import LinSinghal.Model{md}Data\n/-! Kernel checks for `Model{md}` ({"order-ideal witnesses" if kind == "W" else "hypothesis fields"}, part {j}). -/\n'
                       'namespace LS\n\n' + '\n'.join(lines) + '\n\nend LS\n')
    # the main file: header comment from data, then imports of all parts
    hdr_end = data.index('namespace LS')
    header_doc = data[data.index('/-!'):hdr_end]
    main = ''.join(f'import LinSinghal.{n}\n' for n in imports) + header_doc + 'namespace LS\n\n' + rest
    files[f'Model{md}'] = main
    return None, [len(M[k]) for k in range(m + 1)], nlinks, files

if __name__ == '__main__':
    dest = sys.argv[1] if len(sys.argv) > 1 else 'lean/LinSinghal'
    for (m, d, ext, split) in [(3, 4, (1, 3, 6, 10, 11, 10, 7, 3, 1), True), (3, 3, None, False), (4, 2, None, False), (5, 2, None, False)]:
        text, sizes, n, files = gen(m, d, ext, split)
        if text is not None:
            open(f'{dest}/Model{m}{d}.lean', 'w').write(text)
            print(f'Model{m}{d}.lean', sizes, n, len(text), 'bytes')
        for name, body in files.items():
            open(f'{dest}/{name}.lean', 'w').write(body)
        if files:
            print('split files:', sorted(files))
