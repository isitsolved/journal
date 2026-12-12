from collections import Counter

word = "012021344506046621254653305016331264412264605405653312330554112532240161464230"
assert len(word) == 78 and set(word) == set("0123456")
counts = Counter()
for step in range(1, 26):
    for start in range(78 - 3 * step):
        row = {word[start + j * step] for j in range(4)}
        counts[len(row)] += 1
assert sum(counts.values()) == 975
assert counts == {3: 679, 4: 296}
