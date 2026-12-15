// |S_r(n,k)| (k-subsets of Z/n with sum r) vs #{necklaces with k ones whose co-period h divides r - C(k,2)}, by enumeration of bitmasks.
let bad = 0, n22 = 0;
for (let n = 1; n <= 16; n++) {
  const rot = m => ((m << 1) | (m >> (n - 1))) & ((1 << n) - 1);
  const S = {}, N = {}; const seen = new Set();
  for (let m = 0; m < (1 << n); m++) {
    let k = 0, s = 0; for (let i = 0; i < n; i++) if (m >> i & 1) { k++; s += i; }
    S[k + ',' + (s % n)] = (S[k + ',' + (s % n)] || 0) + 1;
    if (seen.has(m)) continue; let x = m, d = 0; const orb = []; do { orb.push(x); seen.add(x); x = rot(x); d++; } while (x !== m);
    const h = n / d; for (let r = 0; r < n; r++) { const T = k * (k - 1) / 2; if ((((r - T) % n) + n) % n % h === 0) N[k + ',' + r] = (N[k + ',' + r] || 0) + 1; }
  }
  for (let k = 0; k <= n; k++) for (let r = 0; r < n; r++) { if ((S[k + ',' + r] || 0) !== (N[k + ',' + r] || 0)) { bad++; console.log('mismatch', n, k, r); } }
  if (n % 2) { // Problem 2.2: |S_0(n,k)| = |N(n,k)|
    for (let k = 0; k <= n; k++) { let all = 0; const s2 = new Set(); for (let m = 0; m < (1 << n); m++) { let kk = 0; for (let i = 0; i < n; i++) kk += m >> i & 1; if (kk !== k || s2.has(m)) continue; let x = m; do { s2.add(x); x = rot(x); } while (x !== m); all++; }
      if ((S[k + ',0'] || 0) !== all) { bad++; console.log('P2.2 mismatch', n, k); } n22++; } }
}
console.log('count mismatches', bad, 'Problem 2.2 (n odd) cases checked', n22);
