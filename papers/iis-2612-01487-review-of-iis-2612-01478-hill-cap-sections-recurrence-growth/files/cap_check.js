// Independent checks for iis:2612.01478 (my own code; exact integer / mod-3 arithmetic).
// Part A: Hill's 112-cap in AG(6,3) as defined in ChallengeDefs.lean.
const blocks = [[0,1,2],[0,1,3],[0,2,4],[0,3,5],[0,4,5],[1,2,5],[1,3,4],[1,4,5],[2,3,4],[2,3,5]].map(b => b.join(','));
const pts = [];
for (let c = 0; c < 729; c++) { const x = []; let t = c; for (let i = 0; i < 6; i++) { x.push(t % 3); t = Math.floor(t / 3); }
  const supp = x.map((v, i) => v ? i : -1).filter(i => i >= 0).join(',');
  const prod = x.reduce((p, v) => p * v % 3, 1);
  if (blocks.includes(supp) || prod === 1) pts.push(x); }
const enc = x => x.reduce((s, v, i) => s + v * 3 ** i, 0);
const inCap = new Uint8Array(729); pts.forEach(x => inCap[enc(x)] = 1);
let capOK = true;
for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) { const z = pts[i].map((v, k) => (6 - v - pts[j][k]) % 3); if (inCap[enc(z)]) capOK = false; }
const centroid = [0,1,2,3,4,5].map(k => pts.reduce((s, x) => s + x[k], 0) % 3);
console.log('hillCap size', pts.length, 'is cap', capOK, 'coordinate sums mod 3', centroid.join(''));
// all codim-2 flats {x : u.x = d1, v.x = d2}, u,v independent: enumerate pairs (u,v), dedupe by flat
const vecs = []; for (let c = 1; c < 729; c++) { const x = []; let t = c; for (let i = 0; i < 6; i++) { x.push(t % 3); t = Math.floor(t / 3); } vecs.push(x); }
const dot = (u, x) => (u[0]*x[0]+u[1]*x[1]+u[2]*x[2]+u[3]*x[3]+u[4]*x[4]+u[5]*x[5]) % 3;
const cnt = new Map(); // key = sorted member list of flat (as bitset string of the 81 points) -> count of cap points
let maxLin = 0, maxAff = 0, flatsLin = new Set(), flatsAff = new Set(), affWitness = null;
const capIdx = pts.map(enc);
for (const u of vecs) for (const v of vecs) {
  if (enc(u) >= enc(v)) continue;
  if ([1, 2].some(c => enc(u.map(a => a * c % 3)) === enc(v))) continue; // proportional
  for (let d1 = 0; d1 < 3; d1++) for (let d2 = 0; d2 < 3; d2++) {
    // identify flat by the cap points it contains plus a canonical member set signature
    let k = 0; const members = [];
    for (const x of pts) if (dot(u, x) === d1 && dot(v, x) === d2) { k++; }
    if (d1 === 0 && d2 === 0) { if (k > maxLin) maxLin = k; } else { if (k > maxAff) { maxAff = k; affWitness = { u, v, d1, d2 }; } }
  }
}
console.log('max |hillCap ∩ linear codim-2 subspace| =', maxLin, '; max over non-linear (affine, not through 0) codim-2 flats =', maxAff, JSON.stringify(affWitness));
// Part B: simultaneousBound and the secant-table comparison (BigInt).
function rec(a, b, k) { a = BigInt(a); b = BigInt(b); for (let i = 0; i < k; i++) [a, b] = [64n * a + 108n * b, 32n * a + 48n * b]; return [a, b]; }
function term(r, k) { switch (r) { case 0: return rec(32579584, 15171584, k)[1]; case 1: return rec(628736, 294400, k + 1)[1]; case 2: return rec(12160, 5744, k + 2)[1];
  case 3: return rec(236, 112, k + 3)[1]; case 4: return rec(236, 112, k + 3)[0]; default: return rec(1104, 512, k + 3)[1]; } }
const SB = n => n < 21 ? 0n : term((n - 21) % 6, Math.floor((n - 21) / 6));
const NMAX = 400; const sb = []; for (let n = 0; n <= NMAX; n++) sb.push(SB(n));
let recOK = true; for (let n = 21; n + 12 <= NMAX; n++) if (sb[n + 12] !== 112n * sb[n + 6] + 384n * sb[n]) { recOK = false; console.log('recurrence fails at', n); }
console.log('recurrence a(n+12)=112a(n+6)+384a(n) for 21<=n<=' + (NMAX - 12) + ':', recOK);
console.log('simultaneousBound(32) =', sb[32].toString(), '< 91884617728:', sb[32] < 91884617728n, '; simultaneousBound(37) =', sb[37].toString(), '< 4813098057728:', sb[37] < 4813098057728n);
let growthOK = true; for (let n = 159; n <= NMAX; n++) if (!(5513n ** BigInt(n) < 2500n ** BigInt(n) * sb[n])) { growthOK = false; console.log('growth fails', n); }
console.log('5513^n < 2500^n*SB(n) for 159<=n<=' + NMAX + ':', growthOK, '; at n=158 reversed:', 2500n ** 158n * sb[158] < 5513n ** 158n);
const table = [2, 4, 9, 20, 45, 112, 236, 512, 1104, 2432, 5744, 13048, 27776, 60704, 129792, 296192, 671552, 1520272, 3261440, 7073216, 15698944, 35840000].map(BigInt);
const best = [1n]; for (let n = 1; n <= NMAX; n++) { let m = 0n; for (let d = 1; d <= 22 && d <= n; d++) { const v = table[d - 1] * best[n - d]; if (v > m) m = v; } best.push(m); }
const gains = []; let lastExc = -1;
for (let n = 21; n <= NMAX; n++) { if (sb[n] > best[n]) { if (n < 135) gains.push(n); } else lastExc = n; }
const claimed = [23,24,26,27,29,41,42,45,47,48,53,59,60,64,65,66,69,71,72,77,78,81,82,83,84,85,87,89,90,93,95,96,97,99,100,101,102,103,104,105,106,107,108,109,111,113,114,115,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133];
console.log('earlyGains recomputed equals claimed list:', JSON.stringify(gains) === JSON.stringify(claimed), '; last n<=' + NMAX + ' where a table product >= SB:', lastExc, '; strict at 134:', best[134] > sb[134]);
// asymptotic base
console.log('growth base (56+sqrt(3520))^(1/6) =', Math.pow(56 + Math.sqrt(3520), 1 / 6).toFixed(6), '; best table-product base approx', Math.pow(Number(best[400]), 1 / 400).toFixed(6));
