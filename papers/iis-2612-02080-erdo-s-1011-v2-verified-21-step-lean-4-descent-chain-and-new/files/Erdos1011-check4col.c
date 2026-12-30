#include <stdio.h>
#include <stdint.h>
#include <string.h>

static int n;
static uint32_t adj[32];
static int col[32];
static long long nodes = 0;

static int dfs(int placed, uint32_t uncol, int used_colors) {
    if (placed == n) return 1;
    nodes++;
    // MRV: pick uncolored vertex with fewest available colors
    int best_v = -1, best_cnt = 5, best_mask = 0;
    uint32_t u = uncol;
    while (u) {
        int v = __builtin_ctz(u);
        u &= u - 1;
        uint32_t nb = adj[v];
        int forb = 0;
        while (nb) {
            int w = __builtin_ctz(nb);
            nb &= nb - 1;
            if (col[w] >= 0) forb |= (1 << col[w]);
        }
        int avail = (~forb) & 0xF;
        int cnt = __builtin_popcount(avail);
        if (cnt == 0) return 0;
        if (cnt < best_cnt) {
            best_cnt = cnt; best_v = v; best_mask = avail;
            if (cnt == 1) break;
        }
    }
    int maxc = used_colors < 4 ? used_colors + 1 : 4;
    for (int c = 0; c < maxc; c++) {
        if ((best_mask >> c) & 1) {
            col[best_v] = c;
            if (dfs(placed + 1, uncol ^ (1u << best_v), c == used_colors ? used_colors + 1 : used_colors))
                return 1;
            col[best_v] = -1;
        }
    }
    return 0;
}

int main(void) {
    const char *s = "V?OWMagWad[_IQApAAs?q{_@C_ts?K_eIcH_IoKOBGv?";
    n = (unsigned char)s[0] - 63;
    memset(adj, 0, sizeof(adj));
    memset(col, -1, sizeof(col));
    int bi = 1, bp = 5, cur = (unsigned char)s[bi] - 63;
    int e = 0;
    for (int j = 1; j < n; j++) {
        for (int i = 0; i < j; i++) {
            if ((cur >> bp) & 1) {
                adj[i] |= 1u << j; adj[j] |= 1u << i; e++;
            }
            if (--bp < 0) { bp = 5; cur = (unsigned char)s[++bi] - 63; }
        }
    }
    // Check triangle-free
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if ((adj[i] >> j) & 1)
                if (adj[i] & adj[j]) { printf("TRIANGLE %d %d\n", i, j); return 1; }
    // Print blow-up sizes
    int x = -1, y = -1;
    for (int i = 0; i < n && x < 0; i++)
        for (int j = i + 1; j < n; j++)
            if (((adj[i] >> j) & 1) && __builtin_popcount(adj[i]) == 8 && __builtin_popcount(adj[j]) == 8) {
                x = i; y = j; break;
            }
    printf("Seed: n=%d, e=%d, triangle-free=OK, edge=(%d,%d) with deg=(8,8)\n", n, e, x, y);
    int c4 = dfs(0, (1u << n) - 1, 0);
    printf("4-colorable: %s (search nodes: %lld)\n", c4 ? "YES (BUG!)" : "NO (PROVED UNSAT, chi >= 5)", nodes);
    if (!c4) {
        int pairs[][2] = {{1,1}, {1,2}, {2,2}};
        for (int k = 0; k < 3; k++) {
            int a = pairs[k][0], b = pairs[k][1];
            printf("  blow-up (a=%d, b=%d): n=%d, edges=%d\n", a, b, n + a + b, e + 8*a + 8*b + a*b);
        }
    }
    return c4;
}
