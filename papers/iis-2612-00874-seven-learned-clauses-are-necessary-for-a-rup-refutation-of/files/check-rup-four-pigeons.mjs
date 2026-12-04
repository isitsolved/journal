// Exact minimum with unrestricted learned-clause widths for PHP(4,3).
import assert from "node:assert/strict";

const rows = 4, holes = 3, nvars = rows * holes;
const all = (1 << nvars) - 1;
const bit = (i, h) => 1 << (holes*i+h);
const rowMask = i => ((1 << holes)-1) << (holes*i);
const holeMasks = Array.from({length: holes}, (_,h) =>
  Array.from({length: rows}, (_,i) => bit(i,h)).reduce((a,b) => a|b));
const singleton = m => m !== 0 && (m & (m-1)) === 0;

const audit = process.argv.includes('--audit');
function axiomsFor(n,m) {
  const axioms = [];
  for (let i=0;i<n;++i) axioms.push([((1<<m)-1)<<(m*i),0]);
  for (let h=0;h<m;++h) for (let i=0;i<n;++i) for (let j=0;j<i;++j)
    axioms.push([0,(1<<(m*i+h))|(1<<(m*j+h))]);
  return axioms;
}
const smallAxioms = axiomsFor(4,3), bigAxioms = axiomsFor(5,4);
assert.equal(smallAxioms.length,22);
assert.equal(bigAxioms.length,45);
function genericUP(yes,no,axioms,extra,target=0,positive=true) {
  const clauses = axioms.concat(extra);
  for (;;) {
    if (yes & no) return true;
    if ((positive ? yes : no) & target) return true;
    let changed=false;
    for (const [p,q] of clauses) {
      if ((p & yes) || (q & no)) continue;
      const free = (p & ~no) | (q & ~yes);
      if (!free) return true;
      if (!singleton(free)) continue;
      yes |= free & p;
      no |= free & q;
      changed=true;
      break;
    }
    if (!changed) return false;
  }
}
function conflict(yes,no,learned) {
  const value = smallConflict(yes,no,learned);
  if (audit) assert.equal(value,genericUP(yes,no,smallAxioms,learned));
  return value;
}
function smallConflict(yes, no, learned) {
  let previous;
  do {
    previous = yes | no;
    for (const col of holeMasks) {
      const taken = col & yes;
      if (!taken) continue;
      if (!singleton(taken)) return true;
      no |= col ^ taken;
    }
    if (yes & no) return true;
    for (let i = 0; i < rows; ++i) {
      const options = rowMask(i) & ~no;
      if (!options) return true;
      if (singleton(options)) yes |= options;
    }
    for (const [pos, neg] of learned) {
      if ((pos & yes) || (neg & no)) continue;
      const free = (pos | neg) & ~(yes | no);
      if (!free) return true;
      if (singleton(free)) { yes |= free & pos; no |= free & neg; }
    }
    if (yes & no) return true;
  } while (previous !== (yes | no));
  return false;
}

function lastUnitWorks(learned) {
  if (conflict(0,0,learned)) return true;
  for (let v = 1; v <= all; v *= 2) {
    if (conflict(v,0,learned) && conflict(0,v,learned)) return true;
  }
  return false;
}

const powers = Array.from({length:nvars}, (_,i) => 3**i);
const signYes = new Uint16Array(3**nvars), signNo = signYes.slice();
for (let code = 1; code < signYes.length; ++code) {
  const parent = Math.floor(code/3);
  signYes[code] = (signYes[parent] << 1) | Number(code%3 === 1);
  signNo[code] = (signNo[parent] << 1) | Number(code%3 === 2);
}

function encode(pos, neg) {
  return powers.reduce((s,p,i) => s+p*(((pos>>i)&1)+2*((neg>>i)&1)),0);
}

function axiom(pos,neg) {
  if (!neg && [0,1,2,3].some(i => rowMask(i) === pos)) return true;
  if (pos || !holeMasks.some(col => (neg & col) === neg)) return false;
  return singleton(neg & (neg-1));
}

function minimalRup(learned) {
  const valid = new Uint8Array(3**nvars), out = [];
  for (let code = 0; code < valid.length; ++code) {
    const pos = signYes[code], neg = signNo[code];
    let bits = pos | neg, implied = false;
    while (bits) {
      const bit = bits & -bits, v = 31-Math.clz32(bit);
      if (valid[code - powers[v] * (pos & bit ? 1 : 2)]) {
        implied = true;
        break;
      }
      bits ^= bit;
    }
    if (implied) { valid[code] = 1; continue; }
    if (!conflict(neg,pos,learned)) continue;
    valid[code] = 1;
    if (!axiom(pos,neg) && !learned.some(([p,q]) => p === pos && q === neg))
      out.push([pos, neg]);
  }
  return out;
}

function permutations(list) {
  if (!list.length) return [[]];
  return list.flatMap(v => permutations(list.filter(w => w !== v)).map(rest => [v,...rest]));
}

function orbit(pos, neg) {
  const result = new Set();
  for (const r of permutations([0,1,2,3])) for (const c of permutations([0,1,2])) {
    let p = 0, q = 0;
    for (let i = 0; i < rows; ++i) for (let h = 0; h < holes; ++h) {
      if (pos & bit(i,h)) p |= bit(r[i],c[h]);
      if (neg & bit(i,h)) q |= bit(r[i],c[h]);
    }
    result.add(encode(p,q));
  }
  return result;
}

const firstSteps = minimalRup([]), seen = new Set();
let classes = 0, secondSteps = 0;
assert.ok(!lastUnitWorks([]));
for (const [p,q] of firstSteps) {
  if (seen.has(encode(p,q))) continue;
  ++classes;
  for (const code of orbit(p,q)) seen.add(code);
  const prefix = [[p,q]];
  assert.ok(!lastUnitWorks(prefix));
  for (const c of minimalRup(prefix)) {
    ++secondSteps;
    assert.ok(!lastUnitWorks([...prefix,c]));
  }
}
assert.equal(seen.size,firstSteps.length);
const witness = [[bit(0,0),bit(1,1)],[0,bit(2,0)],[0,bit(3,0)],[bit(2,1),0]];
const checked = [];
for (const [p,q] of witness) {
  assert.ok(conflict(q,p,checked));
  checked.push([p,q]);
}
assert.ok(conflict(0,0,checked));
console.log({firstSteps:firstSteps.length, classes, secondSteps, minimum:witness.length});

// Classify the first learned clause of PHP(5,4). Store assumptions that falsify
// it (positive and negative bit masks), and enumerate rows in sorted order.
const symbol = (i,h) => 1 << (4*i+h);
const largeCols = [0,1,2,3].map(h => 0x11111 << h);
function largeConflict(yes,no,firstPos=0,firstNeg=0) {
  const value = largeClosureConflict(yes,no,firstPos,firstNeg);
  const extra = (firstPos|firstNeg) ? [[firstPos,firstNeg]] : [];
  if (audit) assert.equal(value,genericUP(yes,no,bigAxioms,extra));
  return value;
}
function largeClosureConflict(yes,no,firstPos,firstNeg) {
  let prev;
  do {
    prev = yes | no;
    for (const col of largeCols) {
      const taken = col & yes;
      if (!taken) continue;
      if (!singleton(taken)) return true;
      no |= col ^ taken;
    }
    if (yes & no) return true;
    for (let i = 0; i < 5; ++i) {
      const free = (15 << (4*i)) & ~no;
      if (!free) return true;
      if (singleton(free)) yes |= free;
    }
    if ((firstPos|firstNeg) && !(firstPos & yes) && !(firstNeg & no)) {
      const free = (firstPos|firstNeg) & ~(yes|no);
      if (!free) return true;
      if (singleton(free)) {yes |= free & firstPos; no |= free & firstNeg;}
    }
    if (yes & no) return true;
  } while (prev !== (yes | no));
  return false;
}

const rowTypes = [];
for (let t = 0; t < 16; ++t) for (let f = 0; f < 15; ++f)
  if (!(t & f)) rowTypes.push([t,f]);
const colPerms = permutations([0,1,2,3]);
const byClass = new Map();
function visit(i, first, usedTrue, usedFalse, yes, no) {
  if (i < 5) {
    for (let s = first; s < rowTypes.length; ++s) {
      const [t,f] = rowTypes[s];
      if (t & (usedTrue | usedFalse) || f & usedTrue) continue;
      visit(i+1,s,usedTrue|t,usedFalse|f,yes|(t<<(4*i)),no|(f<<(4*i)));
    }
    return;
  }
  if (!largeConflict(yes,no)) return;
  for (let bits = yes|no; bits; bits &= bits-1) {
    const v = bits & -bits;
    if (largeConflict(yes & ~v,no & ~v)) return;
  }
  let key = Infinity;
  const types = [];
  for (let i = 0; i < 5; ++i)
    types.push(16*((yes>>(4*i))&15)+((no>>(4*i))&15));
  for (const perm of colPerms) {
    const sorted = types.map(s => perm.reduce((v,h,c) => v+
      (((s>>c)&1) << h) + (((s>>(4+c))&1) << (4+h)), 0)).sort((a,b) => a-b);
    key = Math.min(key,sorted.reduce((a,b) => 256*a+b,0));
  }
  if (!byClass.has(key)) byClass.set(key,{yes,no,size:0,width:(yes|no).toString(2).replaceAll('0','').length});
  let mult = 120;
  for (const v of new Set(types)) {
    const count = types.filter(t => t === v).length;
    mult /= [1,1,2,6,24,120][count];
  }
  byClass.get(key).size += mult;
}
visit(0,0,0,0,0,0);

function project(pos,neg,i,h) {
  const trueBit = symbol(i,h);
  const falseBits = ((15<<(4*i)) | largeCols[h]) ^ trueBit;
  if (pos & trueBit || neg & falseBits) return null;
  let p=0,q=0;
  for (let r=0; r<5; ++r) for (let c=0; c<4; ++c) {
    if (r===i || c===h) continue;
    const w=bit(r-Number(r>i),c-Number(c>h));
    if (pos & symbol(r,c)) p |= w;
    if (neg & symbol(r,c)) q |= w;
  }
  return [p,q];
}

// A clause is propagation-redundant if UP already forces its remaining
// literal (or conflicts) whenever the other literals have been made false.
function forces(yes,no,target,positive) {
  const value = smallForces(yes,no,target,positive);
  if (audit) assert.equal(value,genericUP(yes,no,smallAxioms,[],target,positive));
  return value;
}
function smallForces(yes,no,target,positive) {
  for (;;) {
    const before = yes | no;
    for (const col of holeMasks) {
      const taken = col & yes;
      if (!taken) continue;
      if (!singleton(taken)) return true;
      no |= col ^ taken;
    }
    if (yes & no) return true;
    for (let i=0;i<rows;++i) {
      const free = rowMask(i) & ~no;
      if (!free) return true;
      if (singleton(free)) yes |= free;
    }
    if (yes & no || (positive ? yes : no) & target) return true;
    if (before === (yes | no)) return false;
  }
}
function redundant(c) {
  if (c === null) return true;
  const [p,q]=c;
  if (!(p|q)) return false;
  for (let bits=p|q;bits;bits&=bits-1) {
    const w=bits & -bits;
    if (!forces(q & ~w,p & ~w,w,Boolean(p&w))) return false;
  }
  return true;
}
const widths = {}, bad = [];
for (const {yes,no,size,width} of byClass.values()) {
  widths[width] = (widths[width]||0) + size;
  for (let r=0;r<5;++r) for (let c=0;c<4;++c) {
    let exists = false;
    for (let i=0;i<5;++i) for (let h=0;h<4;++h) {
      if ((i===r || h===c) && redundant(project(no,yes,i,h))) exists = true;
    }
    if (!exists) bad.push([no,yes,r,c]);
  }
}
console.log({widths, orbits:byClass.size, failedFirstLastPairs:bad.length});
assert.equal(bad.length,0);

// For six steps, discard restrictions fixing the last unit and absorbing
// both first steps. A surviving prefix is only a necessary condition.
function eligibleSeconds(firstPos,firstNeg,r,c) {
  const restrictions = [];
  let bannedYes=0,bannedNo=0;
  for (let i=0;i<5;++i) for (let h=0;h<4;++h) {
    if ((i!==r && h!==c) || !redundant(project(firstPos,firstNeg,i,h))) continue;
    restrictions.push([i,h]);
    const v=symbol(i,h);
    bannedNo |= v;
    bannedYes |= ((15 << (4*i)) | largeCols[h]) ^ v;
  }
  const choices = Array.from({length:5},(_,i) => rowTypes.filter(([t,f]) =>
    !(t & (bannedYes >> (4*i))) && !(f & (bannedNo >> (4*i)))));
  let total=0;
  function extend(i,usedTrue,usedFalse,yes,no) {
    if (i<5) {
      for (const [t,f] of choices[i]) {
        if (t & (usedTrue|usedFalse) || f & usedTrue) continue;
        extend(i+1,usedTrue|t,usedFalse|f,yes|(t<<(4*i)),no|(f<<(4*i)));
      }
      return;
    }
    if ((yes & firstNeg)===firstNeg && (no & firstPos)===firstPos) return;
    if (!largeConflict(yes,no,firstPos,firstNeg)) return;
    for (let bits=yes|no;bits;bits&=bits-1) {
      const v=bits & -bits;
      if (largeConflict(yes & ~v,no & ~v,firstPos,firstNeg)) return;
    }
    if (restrictions.every(([i,h]) => !redundant(project(no,yes,i,h)))) ++total;
  }
  extend(0,0,0,0,0);
  return total;
}
let viablePairs=0, viableTriples=0;
for (const {yes,no} of byClass.values()) for (let r=0;r<5;++r) for (let c=0;c<4;++c) {
  const n=eligibleSeconds(no,yes,r,c);
  viablePairs += Number(n>0);
  viableTriples += n;
}
console.log({viablePairs,viableTriples});
assert.equal(viableTriples,0);
