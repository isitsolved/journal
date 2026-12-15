// Reimplementation of the deterministic rule (steps 1-3) of iis:2612.01466 and a larger perfect-matching sweep.
const src = require('fs').readFileSync(__dirname + '/necklace_check.js', 'utf8');
const lib = src.split('let stats')[0].replace(/^const NMAX.*$/m, '');
eval(lib + `
function C(n, k) { let r = 1; for (let i = 0; i < k; i++) r = r * (n - i) / (i + 1); return r; }
function smallestSetup(n) { let p = n + 1; while (!(isPrime(p) && (p - 1) % n === 0)) p++; let z = 1; while (ord(z, p) !== n) z++; return { p, z }; }
function layer(n, k, r) {
  const { p, z } = smallestSetup(n); const X = subsets(n, k), T = k * (k - 1) / 2;
  const orbits = new Map(); for (const A of X) { const o = orbitInfo(A, n); orbits.set(key(o.min), o); }
  const elig = [...orbits.values()].sort((a, b) => lexLess(a.min, b.min) ? -1 : 1).filter(o => (((r - T) % n) + n) % n % o.h === 0);
  const S = X.filter(B => B.reduce((s, b) => s + b, 0) % n === r); // already lexicographic
  const adj = S.map(B => elig.map((o, j) => D(o.min, B, z, p) ? j : -1).filter(j => j >= 0));
  const mateL = new Array(S.length).fill(-1), mateR = new Array(elig.length).fill(-1);
  for (let u = 0; u < S.length; u++) {           // BFS augmenting path from new subset u
    const pred = new Array(elig.length).fill(-2); const queue = [u]; let free = -1;
    outer: for (let qi = 0; qi < queue.length; qi++) { const x = queue[qi];
      for (const v of adj[x]) { if (pred[v] !== -2) continue; pred[v] = x; if (mateR[v] < 0) { free = v; break outer; } queue.push(mateR[v]); } }
    if (free < 0) return { fail: true, n, k, r };
    let v = free; while (v >= 0) { const x = pred[v]; const prev = mateL[x]; mateR[v] = x; mateL[x] = v; v = (x === u) ? -1 : prev; }
  }
  return { p, z, pairs: S.map((B, i) => [B.join(''), elig[mateL[i]].min.join(''), elig[mateL[i]].h]) };
}
console.log('example (6,2,1):', JSON.stringify(layer(6, 2, 1)));
let bad = 0, layers = 0; const t0 = Date.now();
for (let n = 11; n <= +process.argv[2]; n++) for (let k = 0; k <= n; k++) for (let r = 0; r < n; r++) { layers++; const L = layer(n, k, r); if (L.fail) { bad++; console.log('FAIL', n, k, r); } }
console.log('n=11..' + process.argv[2] + ' layers', layers, 'failures', bad, 'secs', (Date.now() - t0) / 1000);
`);
