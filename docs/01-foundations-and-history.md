# 01 — Foundations, History & Conceptual Branches

> **Status:** Conceptual proposals and standard classical/relativistic baseline mechanics. None of the RHYAS-specific labels here establish a new physical law.

---

## 1. Core RHYAS Idea & The Primitive Question

- **Discrete transition representation:** Rather than assuming continuous evolution $X(t)$ is primary, RHYAS writes state evolution as
  $$X_n \to X_{n+1}, \qquad X_{n+1} = \Phi(X_n, \Delta\tau_n)$$
  with forward-difference operator $D^R X_n = (X_{n+1} - X_n)/\Delta\tau_n = dX/d\tau + (\Delta\tau_n/2)d^2X/d\tau^2 + O(\Delta\tau_n^2)$.
- **Conservation condition:** A quantity $C(X)$ is conserved when $C(X_{n+1}) = C(X_n)$ at every step.
- **Unresolved foundational question:** `1 RHYAS = ?` It is **not** proven to equal $\ell_P$, $t_P$, a fixed clock tick, a preferred frame, or an energy quantum. Setting $1\text{ RHYAS} = \ell_P$ chooses a unit convention rather than deriving a scale.
- **Discrete vs. discretized:** Replacing $t$ or $r$ with a lattice index does not create new physics by itself; standard numerical methods already recover continuum calculus as $\Delta\tau \to 0$.

---

## 2. Eilen Quantities (Perspective Dependence)

- **Proposed split:**
  - **RHYAS:** underlying discrete state/transition structure ($R_n \to R_{n+1}$).
  - **Eilen:** observer- or frame-dependent representation of that transition ($E_A \neq E_B$ while the underlying transition is unchanged).
- **Standard example:** Coordinate time $\Delta t_A \neq \Delta t_B$ in special relativity. Eilen serves as conceptual terminology, not a replacement for relativity.

---

## 3. Classical Mechanics Reformulations (Baseline)

1. **1D Elastic Collision** *(Standard result)*: Momentum and energy conservation yield
   $$v_1 = \frac{(m_1 - m_2)u_1 + 2m_2 u_2}{m_1 + m_2}, \qquad v_2 = \frac{2m_1 u_1 + (m_2 - m_1)u_2}{m_1 + m_2}.$$
2. **Newtonian Two-Body / Stellar Dynamics** *(Standard result / numerical method)*:
   $$a_1 = \frac{G m_2 \mathbf{r}}{|\mathbf{r}|^3}, \qquad a_2 = -\frac{G m_1 \mathbf{r}}{|\mathbf{r}|^3}, \qquad m_1 a_1 + m_2 a_2 = 0.$$
   Both Forward Euler (1st order) and Velocity-Verlet (2nd order symplectic) preserve total linear momentum under the paired force law.
- **Verdict:** Both reproduce established mechanics; neither is evidence of new fundamental physics.

---

## 4. Infinite Speed–Light Visibility Paradox & Ever's Speed Limit ($V_E$)

- **Exact division vs. limit** *(PROVED AS A LIMIT)*:
  - For fixed $d > 0$ and $\Delta t > 0$, choosing $0 < \Delta t < d/M$ makes $d/\Delta t > M$ for any finite $M>0$. Therefore $\lim_{\Delta t \to 0^+} d/\Delta t = +\infty$.
  - Exact $d/0$ is **undefined** in real arithmetic.
  - Distinct points $A \neq B$ mean $d > 0$; $d = 0$ means no spatial transition occurred.
- **Observer delay:** Optical observation is light-cone limited by $c$ ($\Delta t_{\text{obs}} \sim d/c$). Physical state transition $\neq$ observer's received visual signal.
- **Ever's Speed Limit ($V_E$)** *(NOT DERIVED)*:
  - Positing $v_n = \Delta x_n/\Delta t_n \le V_E$ gives $\Delta t_n \ge \Delta x_n/V_E$.
  - If $\Delta t > 0$ is already required, exact $d/0$ is excluded without introducing $V_E$.
  - Do **not** assume $V_E = c$ by fiat; unless derived independently from RHYAS, $V_E$ remains unresolved / possibly redundant.

---

## 5. Conceptual Side-Branches (Kept Separate from R1/NST)

| Concept | Status | Audit Note |
| --- | --- | --- |
| **Line of Finity** ("finite answer needs a finite question") | Heuristic | Philosophical discipline; not a formal theorem |
| **Ever's Quatratium** | Undeveloped | No axioms, structures, or theorems defined; **not** assigned to RSF |
| **4D Box / Tesseract** ($V_4 = L^4$) | Standard geometry | Does not prove physical spacetime is a tesseract or derive $3+1$ dimensions |
| **Deriving $3+1$ dimensions** | Open | Unresolved theoretical question |
| **Cosmic Branches** ($C_0 \to C_1$) | Conceptual model | Separates Grandfather / Bootstrap / Polchinski paradoxes via branching ($\text{Ball}_{C_0} \neq \text{Ball}_{C_1}$); not proven physical |
| **Bidirectional Information Exchange** ($I_{\text{exchange}} = I_{A\to B} + I_{B\to A}$) | Definition only | Notes presence $\neq$ conscious observation; no formal operational measure |
