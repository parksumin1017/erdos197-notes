# Notes on Erdős Problem #197 (partial results, not a solution)

> **Status: PARTIAL, UNREFEREED.** [Erdős Problem #197](https://www.erdosproblems.com/197) is still open.
> Nothing here has been checked by a human mathematician or formalized in Lean. Please treat every
> "proved" item as a claim awaiting verification.

Erdős #197 asks whether ℕ can be partitioned into two sets, each of which has an enumeration with no
monotone 3-term arithmetic progression ("permutable").

This work builds directly on two existing projects, and all of the heavy machinery is theirs:

* W. Kasel, arXiv:2609.02939 and [Wkasel/erdos197](https://github.com/Wkasel/erdos197). This work uses his
  C3 core theorem, his ladder lemmas, and his Case 1 / Case 2 framework, including the hypothesis names
  GAP-N3-GROW, GAP-N6a and GAP-AFFORD′.
* A. Lopez et al., [Alex-lop/erdos-197-interval-gadget](https://github.com/Alex-lop/erdos-197-interval-gadget)
  (Theorem I, Lean-verified) and the draft *erdos-195-197*. This work uses Theorem I, and its target list of
  surviving colourings comes from their Addendum 3.

## Contents

| file | what it contains | status |
|---|---|---|
| [`chart_lemma.md`](chart_lemma.md) | Chart lemma (Lemmas 1, 1′) and Theorem 2: infinitely many C-clean dyadic blocks ⇒ not permutable. **Correction (2026-11-28):** this is essentially immediate from Kasel's own Corollary HSPLIT (notes/82, Sept. 2026): take 2^k > C, so some class mod 2^k is dust-free in each clean block, pigeonhole, apply HSPLIT. His assembly (notes/50, 86) still lists Case 1 as gated by GAP-N3-GROW, so the one-line pigeonhole seems not to be recorded there — but the idea (affine 2-adic charts) is his (Lemma Q). | proof, self-reviewed; small observation on top of Kasel's HSPLIT |
| [`case2_frontier.md`](case2_frontier.md) §1 | Theorem 4: a gadget whose points all lie ≥ M from the anchors has ≥ c·log M points; no bounded-size gadget family exists. | proof, self-reviewed |
| [`case2_frontier.md`](case2_frontier.md) §2 | The ∀-pair criterion: the first two elements of an enumeration act as anchors for everything else. Smallest gadget {2,3,4,6}. | elementary, probably folklore |
| [`case2_frontier.md`](case2_frontier.md) §3–5 | SAT evidence that general fixed-anchor gadgets kill both classes of the eight-arc log-periodic colourings, including class 0 of Lopez et al.'s colouring θ. Includes controls on provably permutable sets. | computational evidence, not proof |
| [`case2_frontier.md`](case2_frontier.md) §7 | Doubling towers: an empirical threshold law, ℓ/A ≈ 2^{1−d}. | empirical |
| [`case2_frontier.md`](case2_frontier.md) §8 | Five UNSAT instances certified by DRUP proofs. The proofs are checked by the included RUP checker. | certified (finite instances) |
| [`ladder_prover.md`](ladder_prover.md) | Ladder-abstraction prover: automatic parametric proofs (for all large u), using Kasel's zigzag/flood lemmas as macros. Results: Proposition W ([M,2M+5] infeasible for M ≢ 2 mod 8 except 8, 16, 24), Theorem T3 (depth-3 doubling towers infeasible for ℓ ≥ A/4 + 3), the large-s top-of-thin-arc regime of θ class 0. | proofs via prover, self-reviewed |
| [`fan_oddkill.md`](fan_oddkill.md) | Multi-parameter prover (cones in (M, q, g), free rays) applied to Kasel's double-fan theory: ODD-KILL proved uniformly in N on several cones beyond his proved COR region (e.g. q/N ∈ [0.27, 0.43], odd g ≤ 0.10·N), with negative controls on cones containing alive even-gap pairs. Partial coverage; holes listed. | proofs via prover, self-reviewed |
| [`docs/report_ko.md`](docs/report_ko.md) | Summary report in Korean. | — |
| [`scripts/`](scripts) | SAT encoders and the lazy-transitivity solver (`lazy.py`), an independent encoder (`indep_check.py`), the proof checker (`rup_check.py`, `certify.py`), and the experiment scripts. Requires `python-sat`; `scipy` and `mpmath` are needed for some scripts. | — |

## What is not done

* Case 2 (unbounded, diffuse dust in both classes) remains open. Kasel's conditional NO proof still depends on
  GAP-N6a and GAP-AFFORD′.
* Killing θ class 0 rigorously would need a parametric "interval-chain gadget" theorem (see
  `case2_frontier.md` §4). That theorem is not proved.
* None of the results above is formalized in Lean.

## Use of AI

The mathematics, code and text were produced by Claude (Anthropic), working at the direction of the repository
owner. The proofs were checked only by the same AI, through adversarial self-review and machine checks of
finite instances.
