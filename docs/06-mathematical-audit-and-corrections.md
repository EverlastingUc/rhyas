# 06 — Mathematical Audit, Corrections & Research Contract

## 1. Old Archive vs. Audited Correction Ledger

| Item | Older Archive Claim | Audited Correction (14 Oct 2026) |
| --- | --- | --- |
| Discrete radial EH recurrence | $B_n = 1 - D/n$ | Fails substitution; exact solution is **$B_n = 1 - D/(n-1)$ for $n \ge 2$** ($B_n = 1 - r_s/(r_n-h)$). Including $n=1$ forces $y_2 = 0$. |
| Regular-center $K(r)$ $r^2$ term | `16 a_2^2 b_2` | Incorrect; exact expansion gives **`32 a_2^2 b_2`** (verified by $f=1-kr^2 \implies K=24k^2$ with zero $r^2$ term). |
| Discrete particle action | $\Delta x_n^2/(2\Delta\tau_n) - (\Delta\tau_n/2)m^2c^2$ | Dimensionally inconsistent when $\Delta\tau$ is time; corrected via einbein $e_n$ ($[e_n]=T/M$). |
| SI Einstein-Hilbert prefactor | $1/(16\pi G)$ with explicit $G, c$ | Must be **$c^3/(16\pi G)$** when explicit SI units are retained. |
| Ever's Constant $E_E$ | $G\hbar/c^5$ as an energy scale | Equals $t_P^2$ ($T^2$), **not** energy. Planck energy is $E_P = \sqrt{\hbar c^5/G}$. |
| R1 covariant equation | Marked "provisional / uncertain signs" | Written explicitly via Padmanabhan (2011) `arXiv:1109.3846` under fixed convention; spherical core remains unsolved. |
| Constant-core polynomial | Positive-$R$ root sought | No nonzero positive-$R$ root for $\alpha,\beta > 0$; negative-$R$ branch requires $\alpha \ge 8\sqrt{2\beta}/3$. |
| $I_{\text{NST}}=0 \implies S_{\text{SByZ}}=0$ | Treated as near-automatic | False without a link between $I_{\text{NST}}$ and $\Omega$ (counterexample: $I_{\text{NST}}=0, \Omega=2 \implies S=k_B\ln 2 > 0$). |

---

## 2. Ten Failure Modes to Avoid

1. Inserting a manual cutoff ($r \ge \ell_P$) and calling it dynamical NST.
2. Equating $F(K)$ saturation with $K$ saturation.
3. Tuning $\alpha, \beta$ arbitrarily until a desired root appears.
4. Flipping a sign solely because no positive root exists.
5. Forcing $A(r) = B(r)$ in the modified inner core before variation.
6. Checking only one tensor equation and ignoring the remaining independent components.
7. Calling a local regular power series a complete global black-hole solution.
8. Treating one numerical plot without convergence testing as a theorem.
9. Claiming experimental relevance without a derived observable.
10. Renaming standard Planck scales or algebraic identities as new laws of nature.

---

## 3. Research Contract (Active Rules)

- `PROVEN ≠ PLAUSIBLE ≠ INTERESTING ≠ DESIRED.`
- Preserve negative results and failed routes permanently (e.g., discrete EH $\neq$ NST; $R^2$ has no effect on Schwarzschild).
- Every equation must record assumptions, sign conventions, units, domain, and boundary treatment.
- Proceed quickly, **but never faster than the mathematics**.

## 4. December 30 correction to R1-CENTER-01

The November regular-centre data at alpha=beta=1, u=v=-0.1 had incorrect sixth-order metric coefficients. The independent x=r² variation gives a6=-1834002371101/1800487500000000 and b6=-3181386161927/600162500000000 in Planck units. The former values leave a nonzero fourth-order Euler residual of about 0.03. See [R1-CENTER-02](08-r1-center-02-hard-checkpoint.md) for proof, all-order determinant, exceptional analysis, convergence argument and reproducing scripts.
