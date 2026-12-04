import assert from 'node:assert/strict';

function* permutations(values) {
  if (values.length === 0) {
    yield [];
    return;
  }
  for (const [i, first] of values.entries()) {
    for (const tail of permutations(values.filter((_, j) => j !== i))) {
      yield [first, ...tail];
    }
  }
}

function patternMask(word, patterns) {
  let mask = 0;
  for (let i = 0; i < word.length; i++) {
    for (let j = i + 1; j < word.length; j++) {
      for (let k = j + 1; k < word.length; k++) {
        const triple = [word[i], word[j], word[k]];
        const pattern = triple.map((x) => 1 + triple.filter((y) => y < x).length).join('');
        mask |= 1 << patterns.indexOf(pattern);
      }
    }
  }
  return mask;
}

function pix(word) {
  let prefix = 0;
  while (prefix < word.length) {
    let firstNonDescent = 1;
    while (prefix + firstNonDescent < word.length &&
           word[prefix + firstNonDescent - 1] > word[prefix + firstNonDescent]) {
      firstNonDescent++;
    }
    if (firstNonDescent % 2 === 0) return prefix;
    if (prefix + 1 < word.length && word[prefix] > word[prefix + 1]) return prefix + 1;
    prefix++;
  }
  return prefix;
}

const patterns = ['123', '132', '213', '231', '312', '321'];
const forbiddenSets = [];
for (let mask = 1; mask < 64; mask++) {
  const name = patterns.filter((_, i) => mask & (1 << i));
  if (name.length <= 3) forbiddenSets.push({ mask, name: name.join(','), witness: null });
}

for (let n = 0; n <= 8; n++) {
  const tables = forbiddenSets.map(() => Array(n + 1).fill(0));
  for (const word of permutations(Array.from({ length: n }, (_, i) => i + 1))) {
    const present = patternMask(word, patterns);
    const fixed = word.filter((x, i) => x === i + 1).length;
    const prefix = pix(word);
    forbiddenSets.forEach(({ mask }, i) => {
      if ((present & mask) !== 0) return;
      tables[i][fixed]++;
      tables[i][prefix]--;
    });
  }
  tables.forEach((table, i) => {
    const entry = forbiddenSets[i];
    const k = table.findIndex((difference) => difference !== 0);
    if (!entry.witness && k >= 0) entry.witness = { n, k, difference: table[k] };
  });
}
const expected = [
  '132,312', '132,321', '213,231', '123,132,312', '123,213,231',
  '123,312,321', '132,312,321', '213,231,312', '213,231,321',
].sort();
assert.deepEqual(forbiddenSets.filter((entry) => !entry.witness).map((entry) => entry.name).sort(), expected);
console.table(forbiddenSets.filter(({ witness }) => witness).map(({ name, witness }) => ({ name, ...witness })));

