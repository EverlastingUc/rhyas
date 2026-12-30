# 04 — Entropy, Information & Constants Audit

---

## 1. SByZ Entropy & Bekenstein-Hawking Benchmark

- **Boltzmann definition:** $S = k_B \ln \Omega$ (so $S=0 \iff \Omega = 1$).
- **SByZ quotient definition:** $\Omega_{\text{SByZ}} = |T_{\text{SByZ}} / \sim|$, $S_{\text{SByZ}} = k_B \ln \Omega_{\text{SByZ}}$.
- **Bekenstein-Hawking benchmark** *(Standard result)*:
  $$S_{\text{BH}} = \frac{k_B c^3 A}{4 G \hbar} = \frac{k_B A}{4 \ell_P^2} \implies \Omega_{\text{target}} = \exp\!\left(\frac{A}{4\ell_P^2}\right).$$
- **Logical flaw corrected:** Earlier notes suggested $I_{\text{NST}} = 0$ implies zero entropy. Counterexample: if $I_{\text{NST}} = 0$ and $\Omega = 2$, then $S = k_B \ln 2 > 0$. Without an extra equation linking $I_{\text{NST}}$ to $\Omega$, the implication fails.
- **Mock theta functions:** Naming a mock theta function provides neither a state-to-coefficient map nor a degeneracy proof.
- **Verdict:** **NOT ESTABLISHED.**

---

## 2. Information Conservation, Unitarity & No-Signaling

- **Unitary density-matrix update** *(Standard identity)*: For $\rho' = U\rho U^\dagger$ with $U^\dagger U = I$, cyclicity yields $\mathrm{Tr}(\rho') = \mathrm{Tr}(\rho)$ and $\mathrm{Spec}(\rho') = \mathrm{Spec}(\rho)$.
- **No-signaling theorem** *(Standard identity)*: Local trace-preserving Kraus operators $M_i$ ($\sum M_i^\dagger M_i = I_A$) leave $\rho_B' = \mathrm{Tr}_A \rho_{AB}' = \rho_B$ unchanged. Entanglement alone does **not** permit controllable FTL signaling.
- **RHYAS status:** The notes do not prove that the proposed black-hole-to-white-hole process is unitary or define the physical Hilbert space.

---

## 3. Ever's Constant ($E_E$) & Dimensional Audit — **Correction**

- **Archived assignment** *(FAILS DIMENSIONALLY)*:
  $$E_E = \frac{G\hbar}{c^5}.$$
  Checking SI dimensions: $[G] = L^3 M^{-1} T^{-2}$, $[\hbar] = M L^2 T^{-1}$, $[c] = L T^{-1}$:
  $$\left[\frac{G\hbar}{c^5}\right] = T^2 = t_P^2 \quad (\text{time squared, NOT energy!}).$$
- **Standard Planck scales:**
  $$\ell_P = \sqrt{\frac{\hbar G}{c^3}}, \qquad t_P = \sqrt{\frac{\hbar G}{c^5}}, \qquad E_P = \sqrt{\frac{\hbar c^5}{G}}, \qquad E_P t_P = \hbar.$$
- **Candidate Everlasting action:**
  $$S_{\text{Ever}} = S_{\text{GR}} + E_E \sum_n \Delta\tau_n\, \mathcal{F}(\chi_n) D_n, \qquad D_n = \frac{\ell_P^2}{c^2 \Delta\tau_n^2}.$$
  Dimensionally valid **only if** $\mathcal{F}$ is dimensionless and $E_E$ has energy units (e.g., $E_P$, not $G\hbar/c^5$). Even then, renaming $E_P$ does not derive a new constant of nature.

---

## 4. Quantum-Localization & Self-Action Core Scales

- **Localization estimate** *(Order-of-magnitude only)*: $\Delta p \gtrsim \hbar/(2a)$, $E \gtrsim c\Delta p$, $r_g = 2GE/c^4 \gtrsim G\hbar/(ac^3)$. Requiring $r_g \sim a$ yields $a \sim \ell_P$ — motivates the Planck scale, not a hard minimum length.
- **Self-action estimate** *(Speculative)*: $S_R \sim G\hbar^2/(a^2 c^3) = \alpha_R \hbar \implies a = \ell_P/\sqrt{\alpha_R}$, where $\alpha_R$ is not derived.

---

## 5. Rejected / Unsupported Claims

- **"Tesla scalar waves" as FTL information channel:** **NOT ESTABLISHED PHYSICS.** Lacks accepted empirical evidence and standard mathematical formulation; cannot support $V_E > c$.
- **Entanglement as FTL messaging:** **FALSE** under standard quantum mechanics (no-signaling).
- **Exact $d/0 = \infty$:** **FALSE** in real arithmetic (undefined; only $\lim_{\Delta t \to 0^+} d/\Delta t = +\infty$ holds).

## 6. Conditional R1 Wald entropy

[R1-CENTER-03](10-r1-center-03-extra-hard-verdict.md) derives S_Wald = k_B Area/(4 ell_P²) [1-4 F_K(K_h) X_h] for a stationary spherical bifurcate Killing horizon in the candidate R1 theory. This is a geometric formula conditional on a suitable solution, not a microscopic SByZ entropy or a unitary JAR transition. No such global regular R1 horizon or physical quantum state space has been established.
