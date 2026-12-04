// Exhaustive two-prime CRT cover. Run: node check-binomial-prime-window.mjs 1000000
import assert from "node:assert/strict";

const limit = Number(process.argv[2] || 1_000_000);
assert(Number.isSafeInteger(limit) && 239 <= limit && limit <= 50_000_000);
const sieveLimit = Math.min(limit, Math.ceil(limit / 2) + 20000);
const composite = new Uint8Array(sieveLimit + 1);
for (let p = 2; p * p <= sieveLimit; ++p) {
  if (!composite[p]) {
    for (let t = p * p; t <= sieveLimit; t += p) composite[t] = 1;
  }
}
const primes = [];
for (let t = 2; t <= sieveLimit; ++t) if (!composite[t]) primes.push(t);

function inverse(a, modulus) {
  let r = modulus, s = a, u = 0, v = 1;
  while (s) {
    const q = Math.floor(r / s);
    [r, s] = [s, r - q * s];
    [u, v] = [v, u - q * v];
  }
  assert.equal(r, 1);
  return (u % modulus + modulus) % modulus;
}

function divides(n, k, p) {
  return n % p < k - p || Math.floor(n / p) % p === 0;
}

function brute(k) {
  let worst = 0;
  for (let n = 2*k; n < k*k; ++n) {
    const p = primes.find(t => 2*t > k && t <= k && divides(n, k, t));
    assert.ok(p);
    worst = Math.max(worst, p);
  }
  return worst;
}

// Cover the enlarged rectangle at its lowest k. All primes must be eligible
// at both ends. A prime that passes the digit test at lo also passes at k>=lo.
function cover(lo, hi, index) {
  const p = primes[index], q = primes[index + 1];
  assert.ok(2*p > hi && q <= lo);
  const period = p*q, inv = inverse(p, q);
  let worst = q, witness = null, candidates = 0;
  for (let i = 1; i <= 2*p-lo; ++i) {
    for (let j = 1; j <= 2*q-lo; ++j) {
      let a = ((i-j)*inv % q + q) % q;
      let n = a*p-i;
      if (n < 0) n += period;
      if (n < 2*lo) n += Math.ceil((2*lo-n)/period)*period;
      for (; n < hi*hi; n += period) {
        ++candidates;
        if (divides(n, lo, p) || divides(n, lo, q)) continue;
        let z = index+2;
        while (z < primes.length && primes[z] <= lo && !divides(n, lo, primes[z])) ++z;
        assert.ok(z < primes.length && primes[z] <= lo, 'Insufficient prime cover');
        if (primes[z] > worst) {
          worst = primes[z];
          witness = n;
        }
      }
    }
  }
  return {worst, witness, candidates};
}

let blockCount = 0, totalCandidates = 0;
let widthRecord = {width: 0}, scaledRecord = {width: 0, lo: 1};
let index = primes.findIndex(p => 2*p > 239);
for (let lo = 239; lo <= limit;) {
  while (2*primes[index] <= lo) ++index;
  const hi = Math.min(2*primes[index]-1, limit);
  const {worst, witness, candidates} = cover(lo, hi, index);
  const width = 2*worst-lo;
  const record = {lo, hi, width, p: worst, n: witness};
  if (width > widthRecord.width) widthRecord = record;
  if (BigInt(width)**2n * BigInt(scaledRecord.lo) >
      BigInt(scaledRecord.width)**2n * BigInt(lo)) scaledRecord = record;
  if (lo === 239 || lo === 254 || lo === 262) {
    assert.equal(cover(lo, lo, index).worst, brute(lo));
  }
  totalCandidates += candidates;
  ++blockCount;
  lo = hi+1;
}
assert.ok(Number.isSafeInteger(totalCandidates));
// Record endpoints may come from enlarged rectangles. Check any claim of
// attainment by testing its extremal witness in the original domain.
function attained({lo, n, p}) {
  return n !== null && n >= 2*lo && n < lo*lo &&
    primes.find(t => 2*t > lo && t <= lo && divides(n, lo, t)) === p;
}
// Independent endpoint check using trial division and Legendre valuations.
function factorialValuation(n,p) {
  let total = 0;
  for (let q = Math.floor(n/p); q; q = Math.floor(q/p)) total += q;
  return total;
}
function trialPrime(n) {
  for (let d = 2; d*d <= n; ++d) if (n%d === 0) return false;
  return n >= 2;
}
function checkEndpoint(record) {
  const {lo, n, p} = record;
  for (let t = Math.floor(lo/2)+1; t <= p; ++t) {
    if (!trialPrime(t)) continue;
    const v = factorialValuation(n,t) - factorialValuation(lo,t) - factorialValuation(n-lo,t);
    assert.equal(v > 0, t === p);
  }
}
for (const record of [widthRecord,scaledRecord]) if (attained(record)) checkEndpoint(record);
console.log(JSON.stringify({limit, blockCount, totalCandidates, widthRecord,
  widthAttained: attained(widthRecord), scaledRecord, scaledAttained: attained(scaledRecord)}));
