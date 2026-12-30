# 07 — Reconciled Q&A & Minimum Proof Roadmap

> **Note:** Earlier study notes (`rhyas_questions_and_answers.txt`) occasionally stated hypotheses as settled facts (e.g., *"$\chi \sim 1$ triggers NST"* or *"bijective STT guarantees no erasure"*). Every answer below has been reconciled with the **14 October 2026 Mathematical Audit**.

---

## 1. Selected Reconciled Q&A

**Q: Does RHYAS prove that infinite speed is forbidden?**
No. For $d>0$, $d/\Delta t \to +\infty$ as $\Delta t \to 0^+$, and exact $d/0$ is undefined. Excluding zero-duration physical transitions requires an independent physical postulate or derived law.

**Q: Does $\chi = \ell_P^4 K \sim 1$ dynamically trigger NST?**
Not yet proven. $\chi$ is dimensionless and $r_\chi = 12^{1/6}\ell_P^{2/3}r_s^{1/3}$ is a classical-background scale estimate — **not** a derived transition radius.

**Q: Why did ordinary radial discretization of Einstein-Hilbert fail to resolve the singularity?**
The corrected discrete recurrence $B_n = 1 - D/(n-1)$ ($n \ge 2$) still converges to the singular Schwarzschild branch ($K \propto r^{-6}$). A finite cutoff hides $r=0$ from the grid without changing the field equations.

**Q: Why doesn't an $R^2$ term fix Schwarzschild?**
Schwarzschild vacuum is Ricci-flat ($R_{\alpha\beta}=0, R=0$), so the $R^2$ Euler-Lagrange correction vanishes identically while $K = 12 r_s^2/r^6$ diverges.

**Q: Does the rational RSF $F(K) = \alpha\ell_P^2 K/(1+\beta\ell_P^4 K)$ bound curvature $K$?**
No. It bounds the Lagrangian term $F(K)$ for $K \to +\infty$ ($\beta>0$), but the metric equations govern $K$. Schwarzschild is a counterexample where $F(K)$ stays finite while $K$ diverges.

**Q: Does $I_{\text{NST}} = 0$ imply zero SByZ entropy ($S_{\text{SByZ}} = 0$)?**
No. $S = k_B \ln \Omega = 0 \iff \Omega = 1$. Without an equation relating $I_{\text{NST}}$ to $\Omega$, zero entropy does not follow.

**Q: Does quantum entanglement or "Tesla scalar waves" allow FTL messaging ($V_E > c$)?**
No. Standard quantum mechanics satisfies the no-signaling theorem, and "Tesla scalar waves" have no accepted empirical or standard mathematical basis.

**Q: What are the three core unresolved RHYAS questions?**
1. `1 RHYAS = ?` (exact primitive quantity and normalization)
2. $\chi_{\text{NST}} = ?$ (derived transition threshold, if one exists)
3. $S_{\text{RHYAS}} = ?$ (complete, ghost-free, well-posed gravitational action)

---

## 2. Minimum 8 Proof Obligations for a Positive RHYAS/NST Result

1. State a complete action with consistent units, fields, parameter domain, boundary terms, and one fixed Riemann-sign convention.
2. Derive and independently cross-check the full metric field equations (covariant vs. symmetry-reduced variation), including all derivative terms from $F(K)$.
3. Reduce to the spherical ansatz $(A(r), B(r))$ without discarding equations or forcing $A=B$.
4. Establish local existence of a regular-center branch and satisfy every independent field equation order by order.
5. Solve or rigorously bound the global boundary-value / shooting problem connecting the core to an asymptotically flat Schwarzschild-like exterior.
6. Prove curvature invariants ($R, K$) stay finite throughout, and verify horizon regularity, stability, and absence of poles/ghosts.
7. Define NST, STT, and JAR operationally and derive their transition conditions dynamically.
8. Specify Hilbert/state spaces, evolution map, SByZ equivalence relation, and a calculable microscopic degeneracy $\Omega_{\text{SByZ}}$ for any entropy/information claim.

## 3. Current checkpoint (30 December 2026)

Obligations 2–4 have been addressed **locally within the static spherical candidate R1 model**, with the nondegeneracy assumptions in [R1-CENTER-02](08-r1-center-02-hard-checkpoint.md). Obligations 5–8 and the fundamental RHYAS definition remain open. The R1 result is not a global black-hole solution. See [current checklist](09-research-status.md).

## 4. Extra Hard checkpoint R1-CENTER-03

Read [the global and stability verdict](10-r1-center-03-extra-hard-verdict.md). The exact R1 action fails the requested ordinary ghost/tachyon-free linear stability criterion. Global centre-to-exterior matching is unresolved, despite a finite numerical scan and a conditional order-reduced exterior result. A revised or explicitly limited model is needed before claiming a physically viable NST/JAR mechanism.

## 5. R2 design checkpoint (31 December 2026)

[R2-DESIGN-01](11-r2-design-01.md) defines a scalar–Gauss–Bonnet alternative and resolves the specific extra flat spin-2 pole of R1 on the selected vacuum. A numerical scalarization onset is not a dynamical NST. The next proof obligations are formal-centre convergence, a global regular black-hole solution (or horizon-penetrating collapse), curved-background hyperbolicity and stability, and only then a derived transition and quantum information model. The constant-scalar singular GR branch remains among R2's solutions.

## 6. R2 easy tier

[Operational labels and regression checkpoint](12-r2-easy-01.md) now specify covariant sphere diagnostics, proposed detection/transition criteria and falsifiable evidence gates. A numerical curvature crossing, local negative effective scalar mass or static solver cutoff does not demonstrate NST. Proposed definitions are not proof obligation 7's requested dynamical derivation. The six maintenance tasks are complete; the medium research tier is next.

## 7. R2 medium tier

[R2-MEDIUM-01](13-r2-medium-01.md) proves local analytic existence at a specified ordinary nondegenerate centre root. It does not prove global regularity. Extended static integrations, horizon admissibility and conditional Schwarzschild scalar mode predictions are recorded. The Hard-tier requirements are global connection or collapse, strong-field well-posedness/stability and derived NST/JAR dynamics. Extra Hard quantum and empirical obligations remain open.
