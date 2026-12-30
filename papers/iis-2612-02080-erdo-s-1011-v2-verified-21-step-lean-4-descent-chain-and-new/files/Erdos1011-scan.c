#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int lo[44];
static int best[44];
static int best_n0[44], best_e0[44], best_p[44], best_q[44], best_a[44], best_b[44];
static char best_g6[44][128];

static void scan_file(const char *path) {
    char cmd[256];
    snprintf(cmd, sizeof(cmd), "gzip -dc %s", path);
    FILE *fp = popen(cmd, "r");
    if (!fp) { perror("popen"); return; }

    char line[256];
    long cnt = 0;
    int max_e = 0, max_pq = 0;
    int best_c[32], best_ce[32], best_cp[32], best_cq[32];
    for (int t = 0; t < 32; t++) best_c[t] = -1000000;

    while (fgets(line, sizeof(line), fp)) {
        size_t len = strlen(line);
        while (len > 0 && (line[len-1] == '\n' || line[len-1] == '\r')) line[--len] = '\0';
        if (len == 0) continue;
        char *s = line;
        if (strncmp(s, ">>graph6<<", 10) == 0) s += 10;
        int n0 = (unsigned char)s[0] - 63;
        if (n0 <= 0 || n0 > 32) continue;
        cnt++;

        uint32_t adj[32] = {0};
        int deg[32] = {0};
        int e0 = 0;
        int byte_idx = 1, bit_pos = 5;
        int cur = (unsigned char)s[byte_idx] - 63;
        for (int j = 1; j < n0; j++) {
            for (int i = 0; i < j; i++) {
                if ((cur >> bit_pos) & 1) {
                    adj[i] |= (1u << j);
                    adj[j] |= (1u << i);
                    deg[i]++;
                    deg[j]++;
                    e0++;
                }
                if (--bit_pos < 0) {
                    bit_pos = 5;
                    cur = (unsigned char)s[++byte_idx] - 63;
                }
            }
        }
        if (e0 > max_e) max_e = e0;

        for (int i = 0; i < n0; i++) {
            uint32_t m = adj[i] >> (i + 1);
            int j = i + 1;
            while (m) {
                int tz = __builtin_ctz(m);
                j += tz;
                m >>= tz;
                int p = deg[i], q = deg[j];
                if (p < q) { int tmp = p; p = q; q = tmp; }
                int pq = p + q;
                if (pq > max_pq) max_pq = pq;
                int t = n0 - pq;
                int c = e0 - p * q;
                if (t >= 0 && t < 32 && c > best_c[t]) {
                    best_c[t] = c; best_ce[t] = e0; best_cp[t] = p; best_cq[t] = q;
                }
                int start_n = n0 > 25 ? n0 : 25;
                for (int n = start_n; n <= 43; n++) {
                    int k = n - n0;
                    int s2 = k + p - q;
                    int a0 = s2 / 2;
                    if (s2 < 0 && (s2 & 1)) a0--;
                    if (a0 < 0) a0 = 0; if (a0 > k) a0 = k;
                    int a1 = a0 + 1;
                    if (a1 > k) a1 = k;
                    int v0 = e0 + a0 * p + (k - a0) * q + a0 * (k - a0);
                    int v1 = e0 + a1 * p + (k - a1) * q + a1 * (k - a1);
                    int val = v0 >= v1 ? v0 : v1;
                    int aopt = v0 >= v1 ? a0 : a1;
                    if (val > best[n]) {
                        best[n] = val;
                        best_n0[n] = n0; best_e0[n] = e0;
                        best_p[n] = p; best_q[n] = q;
                        best_a[n] = aopt; best_b[n] = k - aopt;
                        strncpy(best_g6[n], s, 127);
                        best_g6[n][127] = '\0';
                    }
                }
                m >>= 1;
                j++;
            }
        }
    }
    pclose(fp);
    printf("%s: graphs=%ld, max_e=%d, max_deg_pair=%d\n", path, cnt, max_e, max_pq);
    for (int t = 0; t < 16; t++) {
        if (best_c[t] > -1000000) {
            printf("  t=%d: best c=%d (e0=%d, p=%d, q=%d)\n", t, best_c[t], best_ce[t], best_cp[t], best_cq[t]);
        }
    }
}

int main(void) {
    lo[25] = 93; lo[26] = 104;
    for (int n = 27; n <= 43; n++) lo[n] = ((n - 6) * (n - 6)) / 4 + 5;
    for (int n = 25; n <= 43; n++) best[n] = lo[n];

    scan_file("/tmp/e1011_census/tf23.g6.gz");
    scan_file("/tmp/e1011_census/mtf24.g6.gz");

    int hits = 0;
    printf("\n=== IMPROVEMENTS OVER lo (n=25..43) ===\n");
    for (int n = 25; n <= 43; n++) {
        if (best[n] > lo[n]) {
            hits++;
            printf("  n=%d: %d -> %d (+%d) [n0=%d, e0=%d, p=%d, q=%d, a=%d, b=%d] %s\n",
                   n, lo[n], best[n], best[n] - lo[n],
                   best_n0[n], best_e0[n], best_p[n], best_q[n],
                   best_a[n], best_b[n], best_g6[n]);
        }
    }
    if (!hits) printf("NONE (all 684,817 graphs checked: no edge blow-up beats lo).\n");
    return 0;
}
