// Exact (BigInt) checks for the Jin–Nebel statement as formalized in Statement.lean.
const M = +process.argv[2] || 40;
const mul = (a, b) => { const r = Array(a.length + b.length - 1).fill(0n); a.forEach((x, i) => b.forEach((y, j) => r[i + j] += x * y)); return r; };
const add = (a, b) => { const r = Array(Math.max(a.length, b.length)).fill(0n); a.forEach((x, i) => r[i] += x); b.forEach((x, i) => r[i] += x); return r; };
const shift = (a, k) => [...Array(k).fill(0n), ...a];
// Lean's gauss via q-Pascal: gauss _ 0 = 1; gauss 0 (k+1) = 0; gauss (m+1)(k+1) = gauss m k + X^(k+1) gauss m (k+1)
const memo = new Map();
function gauss(m, k) { const key = m + ',' + k; if (memo.has(key)) return memo.get(key);
  let r; if (k === 0) r = [1n]; else if (m === 0) r = [0n]; else r = add(gauss(m - 1, k - 1), shift(gauss(m - 1, k), k)); memo.set(key, r); return r; }
// product formula prod_{i=1..k} (1-q^{m-k+i})/(1-q^i) via exact polynomial division
function divExact(a, b) { a = a.slice(); const q = Array(a.length - b.length + 1).fill(0n); for (let i = a.length - 1; i >= b.length - 1; i--) { const c = a[i] / b[b.length - 1]; q[i - b.length + 1] = c; for (let j = 0; j < b.length; j++) a[i - b.length + 1 + j] -= c * b[j]; } if (a.some(x => x !== 0n)) throw 'nonexact'; return q; }
function gaussProd(m, k) { if (k > m) return [0n]; let num = [1n], den = [1n]; for (let i = 1; i <= k; i++) { const e = m - k + i; const t = Array(e + 1).fill(0n); t[0] = 1n; t[e] = -1n; num = mul(num, t); const u = Array(i + 1).fill(0n); u[0] = 1n; u[i] = -1n; den = mul(den, u); } return divExact(num, den); }
const trim = a => { a = a.slice(); while (a.length > 1 && a[a.length - 1] === 0n) a.pop(); return a; };
const eq = (a, b) => JSON.stringify(trim(a).map(String)) === JSON.stringify(trim(b).map(String));
const qint = j => Array(j).fill(1n);
function unimodal(p) { p = trim(p); let i = 0; while (i + 1 < p.length && p[i] <= p[i + 1]) i++; while (i + 1 < p.length && p[i] >= p[i + 1]) i++; return i === p.length - 1; }
let gaussOK = true; for (let m = 0; m <= 30; m++) for (let k = 0; k <= m + 2; k++) if (!eq(gauss(m, k), gaussProd(m, k))) { gaussOK = false; console.log('gauss mismatch', m, k); }
console.log('Lean q-Pascal gauss equals product formula for m<=30, k<=m+2:', gaussOK);
const ce = mul(add([1n], shift([1n], 4)), gauss(5, 3)); console.log('(1+q^4)[5,3] coeffs deg 4..6:', ce.slice(4, 7).map(String).join(','), 'unimodal:', unimodal(ce), '; with [2]_q:', unimodal(mul(ce, qint(2))));
let checked = 0, fails = 0;
for (let m = 1; m <= M; m++) for (let n = 1; n <= m; n++) {
  const base = mul(add([1n], shift([1n], n)), gauss(m, n - 1));
  if (n % 2 === 1) { checked++; if (!unimodal(base)) { fails++; console.log('FAIL odd', m, n); } }
  else for (let j = 2; j <= 12; j += 2) { checked++; if (!unimodal(mul(base, qint(j)))) { fails++; console.log('FAIL even', m, n, j); } }
}
console.log('Conjecture checked for 1<=n<=m<=' + M + ' (even j in 2..12):', checked, 'cases,', fails, 'failures');
// the hypothesis n <= m matters? test n = m+1 (gauss m m = 1 -> (1+q^n) has internal zeros)
console.log('n=m+1 example (m=3,n=4,j=2):', unimodal(mul(mul(add([1n], shift([1n], 4)), gauss(3, 3)), qint(2))), '(1+q^4)[2]_q =', mul(add([1n], shift([1n], 4)), qint(2)).map(String).join(','));
