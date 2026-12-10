# A corrected mean for the largest Fibonacci divisibility index

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A075850](https://oeis.org/A075850) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　フィボナッチ数 $F_k$ が $n-1$ を割り切る最大の添字 $k$ を調べた。平均の極限を 4.52653331 と 4.52653332 の間に絞り、予想上限の 4.5 を反証。

## Result

In [OEIS A075850](https://oeis.org/A075850), Benoit Cloitre (15 October 2002) considers $f_1(n)=1$, $f_2(n)=n$ and $f_{k+2}(n)=f_{k+1}(n)+f_k(n)$. The term $a(n)$ is the largest index $k$ with $f_k(1)\mid f_k(n)$. The entry predicts a limiting mean strictly between $4$ and $9/2$. The current offset is two. At $n=1$ every index works, so the average starts at $n=2$.

**Theorem.** Let $\varphi=(1+\sqrt5)/2$ and $\delta=\log\varphi/\log(2\varphi)$. Then

$$
\frac1N\sum_{n=2}^{N+1}a(n)=C+O(N^{-\delta}\log N),
\qquad 4.52653331<C<4.52653332.
$$

Thus the limiting mean exists and exceeds the proposed upper endpoint.

## Reduction and truncation

Let $F_0=0,F_1=1$ be the initial Fibonacci values. For $k\ge2$ induction gives $f_k(n)=F_k+(n-1)F_{k-1}$. Consecutive Fibonacci numbers are coprime by the Euclidean algorithm, so $a(m+1)$ is the largest $k\ge2$ with $F_k\mid m$. This maximum is finite for $m>0$.

Let $A_K(m)$ restrict the maximum to $2\le k\le K$, and let $C_K$ denote its mean over a period. The quantity $A_K(m)-2$ counts the thresholds $i=3,\ldots,K$ such that some $F_j$ with $i\le j\le K$ divides $m$. By inclusion-exclusion,

$$
C_K=2+\sum_{\varnothing\ne J\subseteq\{3,\ldots,K\}}
\frac{(-1)^{|J|+1}(\min J-2)}{\operatorname{lcm}_{j\in J}F_j}.
$$

The coefficient counts the thresholds for which $J$ participates. Averaging over $1\le m\le N$ instead of a period replaces each reciprocal of a least common multiple $q$ by $\lfloor N/q\rfloor/N$, so the discrepancy is $O(K2^K/N)$.

For every $N$, the mean discarded by truncation is bounded above by

$$
\sum_{j>K}\frac{j-2}{F_j}\le\frac{4K+6}{F_{K+1}}.
$$

Indeed, a discarded maximum $j$ contributes at most $j-2$ and requires $F_j\mid m$. For the final bound group $j=K+1+2r$ with $K+2+2r$ and use $F_{j+2}\ge2F_j$. The numerator sum is $\sum_{r\ge0}(2K-1+4r)2^{-r}=4K+6$.

The same bound applies to $C_{K'}-C_K$ for $K'>K$ by taking a common period. Thus $C_K$ increases to a finite $C$. Combining the errors and choosing $K=\lfloor\log N/\log(2\varphi)\rfloor$ proves the theorem's error term since $F_j$ is bounded below by a positive constant times $\varphi^j$ for $j\ge2$.

## An exact certificate and a tighter interval

Already the inclusion-exclusion sum for $K=16$ gives

$$
C_{16}=\frac{6217977674861}{1379606377695}>\frac92.
$$

For higher precision, let $P(D)$ be the density of positive integers divisible by none of a finite set $D$ of moduli. For $d\in D$ put $T=D\setminus\{d\}$. Then

$$
P(D)=P(T)-\frac1d P\big(\{e/\gcd(e,d):e\in T\}\big).
$$

The subtracted set consists of multiples $dm$ avoiding $T$. We may discard every modulus divisible by another one in the same set. The initial values are $P(\varnothing)=1$ and $P(D)=0$ for $1\in D$. Storing previous results gives an efficient exact evaluation of

$$
C_K=2+\sum_{i=3}^K(1-P(\{F_i,\ldots,F_K\})).
$$

`python3 -I -B verify.py` computes $C_{16}$ both ways. It uses the recursion at $K=55$ and verifies by rational comparison that $C_{55}>4.52653331$ and $C_{55}+226/F_{56}<4.52653332$. The program also checks the original recurrence for $2\le n\le2001$ against the divisibility test through index 21, already above every possible maximum in that range.

## Status

The source was checked on 10 December 2026, including its March 2025 change of offset. Searches by identifier, the mean of the largest Fibonacci divisor index and the computed decimal prefix, including Left to Solve issues and pull requests, found no earlier evaluation of this mean. This is a bounded literature check.
