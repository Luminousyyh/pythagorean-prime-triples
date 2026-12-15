![One shift, two prime counts. A 3–4–5 triangle gives 18k² + 32k² = 50k².](assets/shifts.svg)

# Exceptional Sets and Additive Energy for Simultaneous Prime Triples Along Pythagorean Square Shifts

**Yuhao Yao** · 15 December 2026 · 23 pages · MSC 11P32, 11N36, 11M26, 11B30

**[Read the paper](paper.pdf)**　·　[Check the constants](verify.py)　·　[Read the discussion note in Chinese](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/10144#discussioncomment-20415917)

> [!IMPORTANT]
> **Author review draft.** The exponent $25/128$ is a proposed bound awaiting independent mathematical review. The argument allows exceptional even integers. The question for every sufficiently large even integer remains open.

## One value of $k$, two witnesses

Given a large even integer $N$, take $30\mid k$ with $1\le k\le(\log N)^{5/2}$. For integers $N/3\le a\le 2N/3$, consider the following two counts.

| Count | First prime | Second prime | Third prime |
|:--|:--:|:--:|:--:|
| $L_k(N)$ | $a-32k^2$ | $N-a-18k^2$ | $a$ |
| $R_k(N)$ | $a-32k^2$ | $N-a-18k^2$ | $N-a$ |

Can we find a positive proportion of shifts for which **both** counts are at least $cN/(\log N)^3$? Each count may use a different $a$. A positive average for each side separately could still come from disjoint sets of shifts.

## What the draft proposes

Call $N$ exceptional if fewer than a fraction $c$ of its admissible shifts meet both thresholds. Write $\mathcal B_c(X)$ for these exceptions in $[X,11X/10]$.

**Theorem 1.1 · Additive energy.** For every fixed integer $s\ge1$, every $\varepsilon>0$ and all sufficiently large $X$, the proposed bound for any probability measure $\mu$ supported on $\mathcal B_c(X)$ is

$$
\int_{\mathbb R/\mathbb Z} |\widehat\mu(\alpha)|^{2s}\,d\alpha
\ \ge\ X^{-25/128-\varepsilon}.
$$

The left side is the probability that two independent sums of $s$ samples from $\mu$ agree.

**Corollary 1.2 · Counting exceptions.** For $s=1$ and the uniform measure on a nonempty set, the integral equals the reciprocal of its size. Summing over geometric intervals gives the proposed upper bound $O_\varepsilon(X^{25/128+\varepsilon})$ for the number of exceptions up to $X$. A point mass has energy one at every order, so the estimate cannot exclude a single exception.

## Reading guide

| Sections | Question | Main tools |
|:--:|:--|:--|
| 2–4 | How can the two counts share a shift? | Spectral recurrence, an eighteenth trace and character twists |
| 5–7 | How much main term survives the sieve? | A five-factor correction, Mellin coefficients and zero density |
| 8–9 | Can many failures be detected in one direction? | Weighted double counting and comparison on frequency bands |
| 10–11 | What happens when a band is too wide? | Lattice counting, smoothing and a weighted Schur estimate |

## Reproduce the finite checks

Download [verify.py](verify.py) and run it with Python 3.8 or newer. It uses only the standard library.

~~~sh
python3 verify.py
~~~

The script computes integer enclosures for the simplex integrals in §5, checks selected exponent inequalities, and tests the stopping-divisor identity in 20,000 finite cases. The certified lower bound for the **model coefficient** is $0.003666819750237528$. These checks do not establish the analytic estimates or the theorem.

## Review and attribution

Corrections are welcome in [Discussion #10144](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/10144). Please identify the section, the estimate in question and the range of parameters where it may fail. Particularly useful checks concern the repeated roots in §4, the conductor restrictions in §§6–7 and the iteration in §11.

The manuscript credits the Goldbach Proofs discussion and describes the connections with work by [Green](https://arxiv.org/abs/2206.08001) and [Droll](https://hexagonmath.org/pdf/2611.01394v1). OpenAI Codex assisted substantially with the derivations, exposition and checking code.
