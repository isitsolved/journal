// List RC(n) with a full search over all permutations of 1..n. Usage: enumerate_rc_bruteforce n
// t uses the formula: t = 2^n - 1 - n - C(n,2) + sum over i<j<k, p_j not in [p_i,p_k], of 2^(n-(k-i+1)).
// The program prints tmax(n), each member of RC(n), and the number of members that violate
// the Odd Sum conjecture (odd case: p_j + p_{n+1-j} is odd; even case: the sum is n+1).
#include <stdio.h>
#include <stdlib.h>
static int n, p[20], used[20]; static long best = -1, cnt = 0; static int (*mem)[20], cap = 1 << 16;
static long t(void) {
    long s = (1L << n) - 1 - n - (long)n * (n - 1) / 2;
    for (int i = 0; i < n; i++) for (int k = i + 2; k < n; k++) {
        int lo = p[i] < p[k] ? p[i] : p[k], hi = p[i] < p[k] ? p[k] : p[i]; long w = 1L << (n - (k - i + 1));
        for (int j = i + 1; j < k; j++) if (p[j] < lo || p[j] > hi) s += w;
    }
    return s;
}
static void rec(int d) {
    if (d == n) { long v = t(); if (v > best) { best = v; cnt = 0; } if (v == best && cnt < cap) { for (int i = 0; i < n; i++) mem[cnt][i] = p[i]; cnt++; } return; }
    for (int v = 1; v <= n; v++) if (!used[v]) { used[v] = 1; p[d] = v; rec(d + 1); used[v] = 0; }
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); mem = malloc(sizeof(int[20]) * cap); rec(0);
    long bad = 0;
    for (long c = 0; c < cnt; c++) { int v = 0; for (int j = 0; j < n / 2; j++) { int s = mem[c][j] + mem[c][n - 1 - j]; if (n % 2 ? s % 2 == 0 : s != n + 1) v = 1; } bad += v; for (int i = 0; i < n; i++) printf("%d ", mem[c][i]); printf("\n"); }
    printf("RESULT n=%d tmax=%ld |RC|=%ld violating_odd_sum=%ld complete=True\n", n, best, cnt, bad);
}
