"""Check the refined subset/valley identity and construct the prime bijections."""

from math import gcd


def valley_cycles(n):
    for mask in range(1 << (n - 1)):
        left = [a for a in range(n, 1, -1) if mask & (1 << (a - 2))]
        right = [a for a in range(2, n + 1) if not mask & (1 << (a - 2))]
        permutation = tuple(left + [1] + right)
        current = permutation[0]
        length = 1
        while current != 1:
            current = permutation[current - 1]
            length += 1
        if length == n:
            yield len(left), permutation


def subset_counts(n):
    counts = [[0] * n for _ in range(n)]
    counts[0][0] = 1
    for value in range(1, n):
        for size in range(value, 0, -1):
            for residue in range(n):
                counts[size][(residue + value) % n] += counts[size - 1][residue]
    return [row[1 % n] for row in counts]


def to_residues(permutation, k):
    n = len(permutation)
    selected = []
    value = 1
    for i in range(n):
        if value <= k:
            selected.append(i)
        value = permutation[value - 1]
    shift = (1 - sum(selected)) * pow(k, -1, n) % n
    return frozenset((i + shift) % n for i in selected)


def from_residues(selected, n):
    def partial_sum_code(start):
        state = 0
        code = 0
        for offset in range(n):
            state ^= (start + offset) % n in selected
            code = 2 * code + state
        return code

    ordered = sorted(range(n), key=partial_sum_code, reverse=True)
    ranks = [0] * n
    for rank, position in enumerate(ordered, start=1):
        ranks[position] = rank
    permutation = [0] * n
    for index, value in enumerate(ranks):
        permutation[value - 1] = ranks[(index + 1) % n]
    return tuple(permutation)


def check_bijections(n, cycles, expected):
    earlier_inverse = {}
    prime = all(gcd(n, k) == 1 for k in range(1, n))
    for k in range(1, n):
        if gcd(n, k) != 1:
            continue
        combined = {}
        for permutation in cycles[k - 1] + cycles[k]:
            selected = to_residues(permutation, k)
            assert len(selected) == k and sum(selected) % n == 1
            assert from_residues(selected, n) == permutation
            assert selected not in combined
            combined[selected] = permutation
        assert len(combined) == expected[k] + expected[k - 1]
        if not prime:
            continue
        inverse = {}
        for selected in combined:
            if 0 in selected:
                continue
            current = selected
            while combined[current][k] != 1:
                current = earlier_inverse[combined[current]] | {0}
            image = combined[current]
            assert image not in inverse
            inverse[image] = selected
        assert set(inverse) == set(cycles[k])
        earlier_inverse = inverse


def main():
    for n in range(1, 21):
        cycles = [[] for _ in range(n)]
        for size, permutation in valley_cycles(n):
            cycles[size].append(permutation)
        expected = subset_counts(n)
        assert [len(row) for row in cycles] == expected
        check_bijections(n, cycles, expected)
        print(n, sum(expected))


if __name__ == "__main__":
    main()
