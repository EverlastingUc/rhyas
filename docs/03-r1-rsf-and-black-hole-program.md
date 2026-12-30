# 03 — R1 Action, RSF Saturation & Black-Hole NST Program

> **Decisive Takeaway:** $F(K)$ saturation is **not** $K$ saturation. The covariant R1 field equation is conditionally derived, but **no global regular black-hole solution or dynamical NST has been demonstrated.**

---

## 1. Curvature Control Parameter $\chi$

- **Primary definition:** $\chi = \ell_P^4 K$ (dimensionless since $[K]=L^{-4}$).
- **Alternate archive form:** $\chi_{\text{alt}} = \ell_P^2 \sqrt{K} = \sqrt{\chi}$ (valid only for $K \ge 0$).
- **Classical-background trigger radius:** Setting $\chi = 1$ on unmodified Schwarzschild gives
  $$r_\chi = (12 r_s^2 \ell_P^4)^{1/6} = 12^{1/6} \ell_P^{2/3} r_s^{1/3}.$$
- **Verdict:** *MATH PROVED; TRIGGER NOT ESTABLISHED.* $\chi=1$ is an analyst-imposed threshold, not a dynamically derived NST law.

---

## 2. Why Pure $R^2$ Gravity Fails on Schwarzschild

For $S = \frac{c^3}{16\pi G}\int d^4x\sqrt{-g}\,[R + \alpha \ell_P^2 R^2] + S_m$, the correction tensor is:
$$H_{\alpha\beta}^{(R^2)} = 2 R R_{\alpha\beta} - \frac{1}{2} g_{\alpha\beta} R^2 + 2(g_{\alpha\beta}\Box - \nabla_\alpha\nabla_\beta)R.$$
Because Schwarzschild vacuum has $R_{\alpha\beta} = 0$ and $R = 0$ everywhere outside $r=0$, $H_{\alpha\beta}^{(R^2)} \equiv 0$ while $K = 12 r_s^2/r^6$ still diverges.

---

## 3. RHYAS Saturation Function (RSF)

$$F(K) = \frac{\alpha \ell_P^2 K}{1 + \beta \ell_P^4 K}, \qquad \alpha, \beta > 0.$$
- **Dimensions:** $[\ell_P^2 K] = L^{-2}$ (matches $R$); $[\beta \ell_P^4 K] = 1$.
- **Low-$K$ expansion ($|\beta\ell_P^4 K| < 1$):** $F(K) \approx \alpha \ell_P^2 K - \alpha\beta \ell_P^6 K^2 + \dots$
- **High-$K$ limit ($K \to +\infty, \beta>0$):** $F(K) \to \alpha/(\beta \ell_P^2)$, $F_K \to 0$.
- **Derivatives:**
  $$F_K = \frac{\alpha \ell_P^2}{(1 + \beta \ell_P^4 K)^2}, \qquad F_{KK} = -\frac{2\alpha\beta \ell_P^6}{(1 + \beta \ell_P^4 K)^3}.$$
- **Pole warning:** For general real $K$, the denominator vanishes at $K = -1/(\beta\ell_P^4)$.
- **Critical distinction:** Evaluating $F(K)$ on Schwarzschild produces a finite number, which proves only that the Lagrangian term saturates — **not** that Schwarzschild remains a solution or that $K$ stays finite.

---

## 4. Covariant R1 Field Equation *(Conditional Derivation)*

Action:
$$S_{R1} = \frac{c^3}{16\pi G}\int d^4x\sqrt{-g}\,[R + F(K)] + S_m.$$
Defining $P^{abcd} = \partial L / \partial R_{abcd} = \frac{1}{2}(g^{ac}g^{bd} - g^{ad}g^{bc}) + 2 F_K R^{abcd}$ and applying the generalized metric variation identity (Padmanabhan 2011, PRD 84, 124041, `arXiv:1109.3846`):
$$E_{ab} = G_{ab} + 2 F_K R_a{}^{cde} R_{bcde} - 4 \nabla^c \nabla^d (F_K R_{acdb}) - \frac{1}{2} g_{ab} F = \frac{8\pi G}{c^4} T_{ab}.$$
*(Removes earlier uncertainty about the covariant form under the fixed metric/Riemann convention; does **not** yet solve the spherical equations.)*

---

## 5. Maximally Symmetric Constant-Curvature Branch

For 4D maximally symmetric vacuum ($R_{ab} = (R/4)g_{ab}$, $K = R^2/6$, $\nabla R_{abcd} = 0$):
$$R + 2F - 2K F_K = 0 \implies s + \frac{2\alpha\beta\chi^2}{(1+\beta\chi)^2} = 0,$$
where $s = \ell_P^2 R$, $\chi = \ell_P^4 K$, $s^2 = 6\chi$.

- **Positive-$R$ branch ($\alpha,\beta > 0$):** Both terms are strictly positive $\implies$ **no nonzero positive-curvature root**.
- **Negative-$R$ branch ($s = -\sqrt{6\chi}$):** Leads to $\alpha^2 \beta^2 \chi^3/(1+\beta\chi)^4 = 3/2$. Since $\max_{y>0} y^3/(1+y)^4 = 27/256$ at $y=3$, a nonzero negative-$R$ solution exists **only if**:
  $$\alpha \ge \frac{8\sqrt{2\beta}}{3}.$$
- **Branch polynomial ($R=12k, x=\ell_P^2 k \neq 0$):**
  $$1 + 48\beta x^2 + 96\alpha\beta x^3 + 576\beta^2 x^4 = 0.$$
  *(Valid strictly for exact constant-curvature vacuum; Minkowski $x=0$ is a separate solution.)*

---

## 6. Regular-Center Expansion — **Major Audit Correction**

For smooth static spherical metric expansions $A(r) = 1 + a_2 r^2 + a_4 r^4 + \dots$ and $B(r) = 1 + b_2 r^2 + b_4 r^4 + \dots$:
$$R(r) = -6(a_2 + b_2) + (8a_2^2 - 8a_2 b_2 - 20a_4 - 10b_4)r^2 + O(r^4),$$
$$K(r) = 12(a_2^2 + b_2^2) + (-32a_2^3 + \mathbf{32}\,a_2^2 b_2 + 80a_2 a_4 + 40b_2 b_4)r^2 + O(r^4),$$
$$G^t_t = 3b_2 + 5b_4 r^2 + O(r^4), \qquad G^r_r = 2a_2 + b_2 + (4a_4 + 2a_2 b_2 - 2a_2^2 + b_4)r^2 + O(r^4).$$
- **Correction:** Older drafts wrote `16 a_2^2 b_2` at order $r^2$ in $K(r)$. Exact constant-curvature check ($A=B=1-kr^2 \implies K = 24k^2$ with zero $r^2$ term) confirms the true coefficient is **`32 a_2^2 b_2`**.

---

## 7. Regular Mass Profile & BH → NST → STT → JAR → WH

- **Mass-profile ansatz:** $m(r) = M r^3 / (r^3 + a^3)$ gives $\rho(r) = \frac{3Ma^3}{4\pi(r^3+a^3)^2}$ with $\rho(0) = \frac{3M}{4\pi a^3} < \infty$. This proves finite central density is kinematically constructible; it does **not** prove R1 or vacuum GR dynamically produces it.
- **Proposed sequence** $\text{BH} \to \text{NST} \to \text{STT} \to \text{JAR} \to \text{WH}$: **NOT ESTABLISHED.** State variables, transition criteria, matching surfaces, and equations of motion are not supplied.

## 8. December 2026 local R1 result

[R1-CENTER-02](08-r1-center-02-hard-checkpoint.md) derives the full generic regular-centre recurrence and proves local analyticity under its nondegeneracy conditions. It also checks covariant/reduced equations and angular conservation and analyzes the exceptional surface. The global black-hole/NST statement remains unestablished.

## 9. R1-CENTER-03 viability result

The [Extra Hard checkpoint](10-r1-center-03-extra-hard-verdict.md) derives a nonzero Ricci-flat trace, the exact static highest-jet rank factor, conditional order-reduced exterior corrections, a numerical continuation audit, and the flat-background ghost/tachyon obstruction. This supersedes any suggestion that local regularity alone makes R1 physically viable. No global R1 black hole or dynamical NST has been established.

## 10. Successor candidate R2

[Read R2-DESIGN-01](11-r2-design-01.md). R2 uses a canonical scalar coupled to the four-dimensional Gauss–Bonnet invariant rather than the R1 rational function of Kretschmann curvature. This is a separate candidate, not a retroactive correction to R1 or proof of NST/JAR.

## 11. Operational diagnostic specification

[R2-EASY-01](12-r2-easy-01.md) defines candidate detection flags and invariant local trapped/anti-trapped sphere diagnostics. They are proposed operational conventions only. No universal chi threshold or BH-to-WH continuation is derived.
