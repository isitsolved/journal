// Standalone recheck of the ordered coefficient using signed Laurent series.
// No input files, Python calls, or dependencies. Only exact BigInt arithmetic.
import assert from "node:assert/strict";

function gcd(a, b) {
  if (a < 0n) a = -a;
  while (b) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}

class Q {
  constructor(n, d = 1n) {
    n = BigInt(n);
    d = BigInt(d);
    assert(d !== 0n);
    const g = (d < 0n ? -1n : 1n) * gcd(n, d);
    this.n = n / g;
    this.d = d / g;
  }
  plus(b) { return new Q(this.n*b.d + this.d*b.n, this.d*b.d); }
  times(b) { return new Q(this.n*b.n, this.d*b.d); }
  scale(n, d = 1) { return new Q(this.n*BigInt(n), this.d*BigInt(d)); }
  toString() { return this.d === 1n ? String(this.n) : String(this.n)+"/"+String(this.d); }
}
const zero = new Q(0);
const get = (p, k) => p.get(k) ?? zero;
function accumulate(p, k, q) {
  const a = get(p, k).plus(q);
  if (a.n === 0n) p.delete(k);
  else p.set(k, a);
}
function conv(p, q) {
  const r = new Map();
  for (const [i, x] of p) for (const [j, y] of q) accumulate(r, i+j, x.times(y));
  return r;
}
function mode(m, a) { return new Map([[m, a], [-m, a.scale(-1)]]); }
function sum(...pairs) {
  const out = new Map();
  for (const [p, weight] of pairs) for (const [k, x] of p) accumulate(out, k, x.scale(weight));
  return out;
}

// P represents P(exp(i*pi*t))/(i*sqrt(2)). A cubic is -conv/2 in this
// convention. Build the change term by term instead of subtracting two cubes.
function coefficient(steps, low, high) {
  let f = new Map(), g = new Map();
  const u = new Map();
  const active = k => Math.abs(k) >= low && Math.abs(k) <= high;
  for (const [m, a] of steps) {
    const b = mode(m, a);
    const ff = conv(f, f);
    const bb = conv(b, b);
    const diff3 = sum([conv(ff, b), 3], [conv(f, bb), 3], [conv(bb, b), 1]);
    const dg = new Map();
    for (const [k, v] of diff3) if (active(k)) dg.set(k, v.scale(-1, m*m + k*k));
    const diff2 = sum([conv(f, b), 2], [bb, 1]);
    f = sum([f, 1], [b, 1]);
    const change = sum([conv(diff2, g), 1], [conv(conv(f, f), dg), 1]);
    for (const [k, v] of change) {
      if (active(k) && Math.abs(k) !== m) accumulate(u, k, v.scale(3, k*k - m*m));
    }
    g = sum([g, 1], [dg, 1]);
  }
  // Constant Fourier coefficient of each term of the action.
  function laplace(p) { return new Map([...p].map(([k, v]) => [k, v.scale(k*k)])); }
  const r = get(conv(laplace(f), u), 0).scale(1, 2);
  const s = get(conv(laplace(g), g), 0).scale(-1, 4);
  const t = get(conv(conv(f, f), conv(f, g)), 0).scale(-1, 2);
  return [r, s, t, r.plus(s).plus(t)];
}

assert.equal(coefficient([[1, new Q(1)]], 1, Infinity)[3].toString(), "-343/100");
const steps = [[1000, new Q(1)], [3001, new Q(1)], [3002, new Q(1, 30)]];
const results = {};
for (const [key, low, high, floor] of [
  ["all", 1, Infinity, 37986n],
  ["high", 1000, Infinity, 43986n],
  ["band", 1000, 3002, 34438n],
]) {
  const terms = coefficient(steps, low, high);
  const v = terms[3].scale(1000000000);
  assert(floor*v.d < v.n && v.n < (floor+1n)*v.d);
  results[key] = terms.map(String);
  if (!process.argv.includes("--json")) console.log(key, String(floor)+" < 10^9 C < "+String(floor+1n));
}
if (process.argv.includes("--json")) console.log(JSON.stringify(results));
