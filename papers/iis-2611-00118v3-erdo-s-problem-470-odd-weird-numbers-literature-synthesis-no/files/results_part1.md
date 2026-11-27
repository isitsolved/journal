# Theoretical Results on Erdős Problem #470 (Part 1)

## Theorem 1 (No Odd Squarefree Weird Numbers with $\omega(n) \le 6$)
**Statement.** Let $n$ be an odd squarefree positive integer with $\omega(n) \le 6$ distinct prime factors. Then $n$ is not weird (i.e., if $\sigma(n) \ge 2n$, then $n$ is pseudoperfect).

**Proof.**
Write $n = p_1 p_2 \cdots p_r$ with odd primes $3 \le p_1 < p_2 < \dots < p_r$ and $r \le 6$. Assume $\sigma(n) \ge 2n$, so $\prod_{i=1}^r \frac{p_i+1}{p_i} \ge 2$.
1. **$r \le 4$:** Since $\frac{p+1}{p}$ is strictly decreasing in $p$,
   $$\frac{\sigma(n)}{n} \le \frac{4}{3}\cdot\frac{6}{5}\cdot\frac{8}{7}\cdot\frac{12}{11} = \frac{768}{385} < 2,$$
   so no odd squarefree number with $\omega(n) \le 4$ is abundant.
2. **$r = 5$:** If $p_1 \ge 5$, $\frac{\sigma(n)}{n} \le \frac{6}{5}\frac{8}{7}\frac{12}{11}\frac{14}{13}\frac{18}{17} < 2$, so $p_1 = 3$. Monotonicity of $\frac{p+1}{p}$ bounds $p_2, p_3, p_4$, and $p_5 \le \frac{\sigma(p_1 p_2 p_3 p_4)}{2 p_1 p_2 p_3 p_4 - \sigma(p_1 p_2 p_3 p_4)}$. Exact rational (`Fraction`) enumeration (`verify_sf6_exact.py`) finds all $87$ odd squarefree abundant $5$-tuples $(p_1, p_2, p_3, p_4, p_5)$ and confirms all $87$ are pseudoperfect.
3. **$r = 6$:** If $n$ has an abundant proper divisor $d \mid n$ with $\omega(d) \le 5$, then by (1)-(2) $d$ is pseudoperfect, hence $n$ is pseudoperfect. Assume therefore that $m = p_1 p_2 p_3 p_4 p_5$ is deficient ($\sigma(m) < 2m$).
   - If $p_1 \ge 5$, $\frac{\sigma(n)}{n} \le \frac{6}{5}\frac{8}{7}\frac{12}{11}\frac{14}{13}\frac{18}{17}\frac{20}{19} = \frac{82944}{46189} < 2$, contradiction. So $p_1 = 3$.
   - If $p_2 \ge 7$, $\frac{\sigma(n)}{n} \le \frac{4}{3}\frac{8}{7}\frac{12}{11}\frac{14}{13}\frac{18}{17}\frac{20}{19} = \frac{92160}{46189} < 2$, contradiction. So $p_2 = 5$.
   - Monotonicity of $\frac{p+1}{p}$ then bounds $p_3, p_4, p_5$ (in particular $\frac{\sigma(m)}{m}\left(\frac{p_5+1}{p_5}\right)^2 > 2$ bounds $p_5$ for each deficient $(p_1,\dots,p_4)$), and $\frac{\sigma(m)}{m}\frac{p_6+1}{p_6} \ge 2$ gives $p_6 \le \frac{\sigma(m)}{2m - \sigma(m)} \le 29952$.
   - Using exact rational (`Fraction`) bounds, there are exactly $14{,}172$ primitive abundant $6$-tuples $(p_1,\dots,p_6)$. Exact subset-sum verification (`verify_sf6_exact.py`) confirms all $14{,}172$ are pseudoperfect. $\blacksquare$

---

## Theorem 2 (Obstruction to Kravitz-Type $mQR$ Constructions)
**Statement.** Let $m \ge 1$ be a deficient integer with $2m - \sigma(m) \ge 2$. Then there do not exist primes $R > Q > \sigma(m)$ (with $\gcd(m, QR) = 1$) such that $n = mQR$ is abundant.

**Proof.**
Since $Q > \sigma(m)$ and $2m - \sigma(m) \ge 2$, we have
$$2mQ - \sigma(m)(Q+1) = (2m - \sigma(m))Q - \sigma(m) \ge 2Q - \sigma(m) > Q.$$
Since $R \ge Q + 2$,
$$2mQR - \sigma(m)(Q+1)R > QR \ge Q(Q+2) > \sigma(m)(Q+1).$$
Hence $\sigma(mQR) = \sigma(m)(Q+1)(R+1) < 2mQR$, so $mQR$ is deficient. $\blacksquare$

*Remark.* In Kravitz's even construction $m = 2^{k-1}$, we have $2m - \sigma(m) = 1$. For odd $m > 1$, $2m - \sigma(m) = 1$ requires $m$ to be an odd almost-perfect number ($\sigma(m) = 2m - 1$, hence an odd square $> 1$), none of which are known.

---

## Lemma 3 (Odd Divisor Gap-Free Coverage)
**Statement.** Let $n$ be an odd integer with $15 \mid n$, and let $1 = d_1 < d_2 < \dots < d_m < n$ be its smallest $m \ge 3$ proper divisors, with partial sums $S_k = \sum_{i=1}^k d_i$. Suppose that for every $3 \le k < m$, $d_{k+1} \le S_k - 2$ and $d_{k+1} \ne S_k - 4$ (in particular, $d_{k+1} \le S_k - 5$ suffices). Then every integer in $[0, S_m] \setminus \{2, S_m - 2\}$ is a subset sum of $\{d_1, \dots, d_m\}$. Consequently, if $n$ is abundant with abundance $A(n) = \sigma(n) - 2n \le S_m$ and $A(n) \notin \{2, S_m - 2\}$, then $n$ is pseudoperfect.

**Proof.**
By induction on $k \ge 3$.
- *Base case ($k=3$):* $\{d_1, d_2, d_3\} = \{1, 3, 5\}$, $S_3 = 9$, and its subset sums are $\{0, 1, 3, 4, 5, 6, 8, 9\} = [0, S_3] \setminus \{2, S_3 - 2\}$.
- *Inductive step:* Assume $\{d_1, \dots, d_k\}$ represents $[0, S_k] \setminus \{2, S_k - 2\}$ (with $S_k \ge 9$). Adding $d_{k+1}$ yields all sums in $[0, S_k] \setminus \{2, S_k - 2\}$ together with $[d_{k+1}, S_{k+1}] \setminus \{d_{k+1} + 2, S_{k+1} - 2\}$.
  - Since $d_{k+1} \le S_k - 2$, the intervals $[0, S_k]$ and $[d_{k+1}, S_{k+1}]$ overlap.
  - $S_k - 2 = d_{k+1} + (S_k - 2 - d_{k+1})$ is representable because $0 \le S_k - 2 - d_{k+1} \le S_k - 7 < S_k - 2$ (as $d_{k+1} \ge 5$) and $S_k - 2 - d_{k+1} \ne 2$ (as $d_{k+1} \ne S_k - 4$).
  - $d_{k+1} + 2 \in [7, S_k]$ is representable because $d_{k+1} + 2 \ne 2$ and $d_{k+1} + 2 \ne S_k - 2$ (as $d_{k+1} \ne S_k - 4$).
  Thus $\{d_1, \dots, d_{k+1}\}$ represents $[0, S_{k+1}] \setminus \{2, S_{k+1} - 2\}$. $\blacksquare$
