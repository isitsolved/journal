// Brute-force cost(n) exactly as the Lean defines it: min sum of a finite set A of positive integers
// such that every 0<=j<=n is a+b with a,b in A ∪ {0} (a=b allowed). Compare with OEIS A165885 data.
const oeis = [0,1,1,3,3,6,6,8,8,12,12,15,15,19,20,24,24,30,30,34,35,41,42,47,47,52,52,60,60,64,65,72,72,77,78,86,88,91,92,100];
function cost(n) {
  let best = n * (n + 1) / 2 + 1;
  function covered(A) { const c = new Uint8Array(n + 1); const B = [0, ...A];
    for (const a of B) for (const b of B) if (a + b <= n) c[a + b] = 1; let u = 0; while (u <= n && c[u]) u++; return u; } // smallest uncovered
  function dfs(A, sum, last) {
    if (sum >= best) return; const u = covered(A); if (u > n) { best = sum; return; }
    for (let x = u; x > last; x--) dfs([...A, x], sum + x, x);   // next element must be <= u (elements added in increasing order)
  }
  dfs([], 0, 0); return best;
}
const N = +process.argv[2] || 30; let bad = 0;
for (let n = 0; n <= N; n++) { const c = cost(n); if (c !== oeis[n]) { bad++; console.log('mismatch', n, c, oeis[n]); } }
console.log('checked n=0..' + N + ', mismatches:', bad);
