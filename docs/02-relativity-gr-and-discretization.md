# 02 — Special Relativity, General Relativity & Discretization Tests

> **Key Negative Result:** Ordinary radial discretization of the Einstein-Hilbert action reproduces the singular Schwarzschild branch ($K \propto r^{-6}$). **Discretization alone does not derive NST.**

---

## 1. Special Relativity & Finite Lorentz-Generator Updates

Using metric signature $(-,+,+,+)$:

- **Minkowski interval & proper time** *(Standard result)*:
  $$ds^2 = \eta_{\mu\nu} dx^\mu dx^\nu = -c^2 dt^2 + d\mathbf{x}^2 = -c^2 d\tau^2.$$
  For timelike steps ($\Delta\tau^2 > 0$), $\Delta r^2 < c^2 \Delta t^2 \implies |\mathbf{v}| < c$.
- **Covariant four-position step:** $x_{n+1}^\mu = x_n^\mu + u_n^\mu \Delta\tau_n$ with $u_n^\mu u_{n\mu} = -c^2$.
- **Four-momentum mass shell:** $p^\mu p_\mu = -E^2/c^2 + |\mathbf{p}|^2 = -m^2 c^2$.
- **Finite Lorentz-generator step** *(Candidate update, proved algebraically)*:
  - A naive Euler step $p' = p + K\Delta\tau$ fails to preserve $p^2 = -m^2 c^2$ at finite $\Delta\tau$ since $(p+K\Delta\tau)^2 - p^2 = 2\Delta\tau(p\cdot K) + \Delta\tau^2 K^2$.
  - Using $p_{n+1} = \exp(\Omega_n \Delta\tau_n) p_n$ with antisymmetric $\Omega_{\mu\nu} = -\Omega_{\nu\mu}$ guarantees $\Lambda^T \eta \Lambda = \eta$, preserving the mass shell exactly.

---

## 2. Auxiliary Discrete Particle Action — **Correction**

- **Archived form** *(FAILS DIMENSIONALLY)*:
  $$S_d^{\text{old}} = \sum_n \left[\frac{\Delta x_n \cdot \Delta x_n}{2\Delta\tau_n} - \frac{\Delta\tau_n}{2} m^2 c^2\right].$$
  When $\Delta\tau$ is a time ($[\Delta\tau]=T$), $[\Delta x^2/\Delta\tau] = L^2/T$ whereas $[m^2 c^2 \Delta\tau] = M^2 L^2 / T$ — the two terms cannot be added.
- **Corrected einbein form** *(Dimensionally consistent; conditional standard constraint)*:
  $$S_d = \frac{1}{2}\sum_n \left[\frac{\Delta x_n^2}{e_n} - e_n m^2 c^2\right], \qquad [e_n] = T/M.$$
  Varying $e_n$ gives $\Delta x_n^2 = -e_n^2 m^2 c^2$. Setting $e_n = \Delta\tau_n/m$ recovers the proper-time form:
  $$S_d = \frac{m}{2}\sum_n \left[\frac{\Delta x_n^2}{\Delta\tau_n} - c^2 \Delta\tau_n\right].$$
  This is conceptually analogous to the ADM lapse multiplier $N$, not evidence of a new fundamental law.

---

## 3. Continuum Spherical Einstein-Hilbert Baseline

- **Metric:** $ds^2 = -A(r)c^2 dt^2 + dr^2/B(r) + r^2 d\Omega^2$ (note: SI Einstein-Hilbert prefactor is **$c^3/(16\pi G)$**, not $1/(16\pi G)$ when SI constants are explicit).
- **Ricci scalar (stated convention):**
  $$R = -\frac{BA''}{A} - \frac{A'B'}{2A} + \frac{B(A')^2}{2A^2} - \frac{2B'}{r} - \frac{2BA'}{rA} - \frac{2B}{r^2} + \frac{2}{r^2}.$$
- **Reduced vacuum action** *(boundary term omitted)*:
  $$S_{\text{EH,red}} = N \int dr \sqrt{\frac{A}{B}}(1 - B - rB').$$
  - Varying $A$ yields $Q = 1 - B - rB' = 0 \implies B(r) = 1 - r_s/r$.
  - Varying $B$ yields $rBA' + A(B-1) = 0 \implies A(r) = C_0 B(r)$; asymptotic flatness sets $C_0 = 1$.
  - **Verdict:** *PROVED CONDITIONALLY* — recovers Schwarzschild baseline only.

---

## 4. Discrete Radial Vacuum Recurrence — **Major Audit Correction**

With $r_n = nh$, $h = \Delta r$, and $Q_n = 1 - B_n - (r_n/h)(B_{n+1} - B_n) = 0$:

Let $y_n = 1 - B_n$. Then:
$$n y_{n+1} = (n - 1) y_n \implies (n - 1) y_n = D \quad (n \ge 2).$$

- **Older archive claim** *(FAILS AS WRITTEN)*: $B_n = 1 - D/n$ does **not** satisfy the recurrence!
- **Audited exact solution** *(for $n \ge 2$)*:
  $$B_n = 1 - \frac{D}{n - 1} = 1 - \frac{r_s}{r_n - h} \xrightarrow{h/r \to 0} 1 - \frac{r_s}{r}.$$
- **Origin / $n=1$ restriction:** Imposing the recurrence at $n=1$ forces $y_2 = 0$, killing the nontrivial exterior branch.
- **Unreduced vs. reduced caveat:** Discretizing the full spherical quadrature $S_{\text{EH}}^{(\text{grid})} = C \sum_n h r_n^2 \sqrt{A_n/B_n} R_n$ with centered differences is *not* equivalent to discretizing the reduced action.

---

## 5. Schwarzschild Curvature, Horizon & The Cutoff Fallacy

For $f(r) = 1 - r_s/r$ ($r_s = 2GM/c^2$):
$$K = R_{\mu\nu\rho\sigma} R^{\mu\nu\rho\sigma} = \frac{12 r_s^2}{r^6} = \frac{48 G^2 M^2}{c^4 r^6}.$$
- At the horizon $r = r_s$: $A = 0$, but $K(r_s) = 12/r_s^4 < \infty$ (coordinate/causal horizon, **not** a curvature singularity).
- As $r \to 0$: $K \to +\infty$.
- **Cutoff fallacy:** Evaluating a singular function only at lattice points $r_n \ge h$ (or imposing $r_{\min} = \ell_P$) hides $r=0$ from the sampling grid; it does not modify the field equations or resolve the singularity.
