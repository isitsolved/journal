// Independent check of iis:2612.01466 (Theorem 1 and Lemmas 3-4) and of Problem 2.2's count identity.
// Usage: node necklace_check.js NMAX
// All arithmetic is exact: numbers mod a small prime p (< 2^20, so products stay below 2^53).
const NMAX = +process.argv[2] || 10;
const isPrime = q => { if (q < 2) return false; for (let i = 2; i * i <= q; i++) if (q % i === 0) return false; return true; };
const pw = (b, e, p) => { let r = 1, x = b % p; e = ((e % (p - 1)) + (p - 1)) % (p - 1); while (e) { if (e & 1) r = r * x % p; x = x * x % p; e >>= 1; } return r; };
const ord = (g, p) => { let x = g, k = 1; while (x !== 1) { x = x * g % p; k++; } return k; };
function primesWithOrderN(n, howMany) { const out = []; for (let p = n + 1; out.length < howMany; p++) if (isPrime(p) && (p - 1) % n === 0) out.push(p); return out; }
function rootsOfOrder(n, p) { const r = []; for (let g = 1; g < p; g++) if (ord(g, p) === n) r.push(g); return r; }
function detMod(M, p) { const m = M.map(r => r.slice()), k = m.length; let d = 1;
  for (let c = 0; c < k; c++) { let piv = -1; for (let i = c; i < k; i++) if (m[i][c]) { piv = i; break; } if (piv < 0) return 0;
    if (piv !== c) { [m[c], m[piv]] = [m[piv], m[c]]; d = (p - d) % p; } d = d * m[c][c] % p; const inv = pw(m[c][c], p - 2, p);
    for (let i = c + 1; i < k; i++) if (m[i][c]) { const f = m[i][c] * inv % p; for (let j = c; j < k; j++) m[i][j] = ((m[i][j] - f * m[c][j]) % p + p) % p; } }
  return d; }
function rankMod(M, p) { const m = M.map(r => r.slice()), R = m.length, C = R ? m[0].length : 0; let rank = 0;
  for (let c = 0; c < C && rank < R; c++) { let piv = -1; for (let i = rank; i < R; i++) if (m[i][c]) { piv = i; break; } if (piv < 0) continue;
    [m[rank], m[piv]] = [m[piv], m[rank]]; const inv = pw(m[rank][c], p - 2, p);
    for (let i = 0; i < R; i++) if (i !== rank && m[i][c]) { const f = m[i][c] * inv % p; for (let j = c; j < C; j++) m[i][j] = ((m[i][j] - f * m[rank][j]) % p + p) % p; } rank++; }
  return rank; }
function subsets(n, k) { const out = [], cur = []; (function rec(s) { if (cur.length === k) { out.push(cur.slice()); return; } for (let i = s; i < n; i++) { cur.push(i); rec(i + 1); cur.pop(); } })(0); return out; }
const key = A => A.join(',');
const shift = (A, t, n) => A.map(a => (a + t) % n).sort((x, y) => x - y);
const lexLess = (A, B) => { for (let i = 0; i < A.length; i++) if (A[i] !== B[i]) return A[i] < B[i]; return false; };
function orbitInfo(A, n) { const seen = new Set(); let mn = A; for (let t = 0; t < n; t++) { const S = shift(A, t, n); seen.add(key(S)); if (lexLess(S, mn)) mn = S; } return { min: mn, d: seen.size, h: n / seen.size }; }
const D = (A, B, z, p) => detMod(A.map(a => B.map(b => pw(z, a * b, p))), p);
// maximum bipartite matching (Kuhn)
function maxMatching(L, R, adj) { const mateR = new Array(R).fill(-1);
  function aug(u, vis) { for (const v of adj[u]) { if (vis[v]) continue; vis[v] = 1; if (mateR[v] < 0 || aug(mateR[v], vis)) { mateR[v] = u; return true; } } return false; }
  let m = 0; for (let u = 0; u < L; u++) if (aug(u, new Array(R).fill(0))) m++; return m; }

let stats = { layers: 0, countMismatch: 0, noPerfect: 0, lemma3fail: 0, lemma4fail: 0, p22: 0, p22bad: 0, fields: 0 };
for (let n = 1; n <= NMAX; n++) {
  const primes = primesWithOrderN(n, 2);
  for (let k = 0; k <= n; k++) {
    const X = subsets(n, k), T = k * (k - 1) / 2;
    const orbits = new Map(); for (const A of X) { const o = orbitInfo(A, n); orbits.set(key(o.min), o); }
    const orbitList = [...orbits.values()].sort((a, b) => lexLess(a.min, b.min) ? -1 : 1);
    for (const p of primes) {
      const zs = rootsOfOrder(n, p); const zList = n <= 8 ? zs : [zs[0]];   // every root of order n for n<=8
      for (const z of zList) {
        stats.fields++;
        for (let r = 0; r < n; r++) {
          const S = X.filter(B => B.reduce((s, b) => s + b, 0) % n === r);
          const elig = orbitList.filter(o => (((r - T) % n) + n) % n % o.h === 0);
          stats.layers++;
          if (S.length !== elig.length) { stats.countMismatch++; console.log('COUNT MISMATCH', n, k, r, S.length, elig.length); continue; }
          const adj = S.map(B => elig.map((o, j) => D(o.min, B, z, p) ? j : -1).filter(j => j >= 0));
          if (maxMatching(S.length, elig.length, adj) !== S.length) { stats.noPerfect++; console.log('NO PERFECT MATCHING', n, k, r, p, z); }
          // Problem 2.2: n odd, r = 0 -> eligible set should be all of N(n,k)
          if (r === 0 && n % 2 === 1) { stats.p22++; if (elig.length !== orbitList.length) stats.p22bad++; }
        }
        if (n <= 9 && C(n, k) <= 130) {
          // Lemma 3: R(A+t,B) = z^{t(s(B)-T)} R(A,B), R(A,B) = D(A,B)/D(A,J)
          const J = [...Array(k).keys()];
          const R = (A, B) => D(A, B, z, p) * pw(D(A, J, z, p), p - 2, p) % p;
          for (const A of X) for (const B of X) for (let t = 1; t < n; t++) {
            const sB = B.reduce((s, b) => s + b, 0);
            if (R(shift(A, t, n), B) !== pw(z, t * (sB - T), p) * R(A, B) % p) stats.lemma3fail++; }
          // Lemma 4: masked matrix M invertible. Label A = A0 + t by T + h t mod n (A0 = orbit min).
          const lab = A => { const o = orbitInfo(A, n); for (let t = 0; t < o.d; t++) if (key(shift(o.min, t, n)) === key(A)) return (T + o.h * t) % n; };
          const M = X.map(A => { const l = lab(A); return X.map(B => (B.reduce((s, b) => s + b, 0) % n) === l ? R(A, B) : 0); });
          if (rankMod(M, p) !== X.length) { stats.lemma4fail++; console.log('LEMMA4 FAIL', n, k, p, z); }
        }
      }
    }
  }
}
function C(n, k) { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
console.log(JSON.stringify(stats));
// Worked example (n,k,r) = (6,2,1), p = 7, z = 3
{ const n = 6, p = 7, z = 3; const cols = [[0,1],[2,5],[3,4]], rows = [[0,1],[0,2],[0,3]];
  console.log('example minor array (rows 01,02,03 x cols 01,25,34):', JSON.stringify(rows.map(A => cols.map(B => D(A, B, z, p))))); }
