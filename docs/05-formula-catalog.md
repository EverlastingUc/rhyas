# 05 — Reconciled Formula Catalog (100 entries)

Consolidated from the **14 October 2026** `RHYAS_Formula_Catalog.docx` and `RHYAS_Complete_Research_Presentation_Final.pptx` (slides 26–45). Status labels preserve what is standard, conditional, corrected, or still open.

## Discrete Mechanics & Relativity (01–12)

| # | Name | Formula | Status |
| --- | --- | --- | --- |
| 01 | State transition map | $X_{n+1} = \Phi(X_n, \Delta\tau_n)$ | Definition |
| 02 | RHYAS forward-difference operator | $D^R X_n = \frac{X_{n+1}-X_n}{\Delta\tau_n} = \frac{dX}{d\tau} + \frac{\Delta\tau_n}{2}\frac{d^2X}{d\tau^2} + O(\Delta\tau_n^2)$ | Definition; continuum limit |
| 03 | Discrete conserved quantity | $C(X_{n+1}) = C(X_n)\ \forall n$ | Condition |
| 04 | 1D elastic collision | $v_1 = \frac{(m_1-m_2)u_1 + 2m_2 u_2}{m_1+m_2},\ v_2 = \frac{2m_1 u_1 + (m_2-m_1)u_2}{m_1+m_2}$ | Standard result |
| 05 | Newtonian two-body acceleration | $a_1 = Gm_2\mathbf{r}/|\mathbf{r}|^3,\ a_2 = -Gm_1\mathbf{r}/|\mathbf{r}|^3,\ m_1 a_1 + m_2 a_2 = 0$ | Standard result |
| 06 | Forward Euler update | $x_{n+1}=x_n+v_n\Delta t,\ v_{n+1}=v_n+a_n\Delta t$ | Numerical method |
| 07 | Velocity-Verlet update | $x_{n+1}=x_n+v_n\Delta t+\tfrac12 a_n\Delta t^2,\ v_{n+1}=v_n+\tfrac12(a_n+a_{n+1})\Delta t$ | Numerical method |
| 08 | Lorentz factor & 1D boost | $\gamma = (1-v^2/c^2)^{-1/2},\ E'=\gamma(E-vp_x),\ p_x'=\gamma(p_x-vE/c^2)$ | Standard result |
| 09 | Minkowski interval & proper time | $ds^2 = \eta_{\mu\nu}dx^\mu dx^\nu = -c^2 dt^2 + d\mathbf{x}^2 = -c^2 d\tau^2$ | Standard result |
| 10 | Four-momentum mass shell | $p^\mu=(E/c,\mathbf{p}),\ p^\mu p_\mu=-m^2c^2,\ E^2=|\mathbf{p}|^2c^2+m^2c^4$ | Standard result |
| 11 | Finite Lorentz-generator step | $p_{n+1}=\exp(\Omega_n\Delta\tau_n)p_n,\ \Omega_{\mu\nu}=-\Omega_{\nu\mu}$ | Candidate update |
| 12 | Zero-time speed limit | $\lim_{\Delta t\to 0^+} d/\Delta t = +\infty;\ d/0\text{ undefined}$ | Correction |

## General Relativity & Spherical Geometry (13–25)

| # | Name | Formula | Status |
| --- | --- | --- | --- |
| 13 | Einstein-Hilbert action (SI) | $S_{\text{EH}} = \frac{c^3}{16\pi G}\int d^4x\sqrt{-g}\,R + S_m$ | Standard convention (SI) |
| 14 | Einstein field equation | $G_{\mu\nu} = (8\pi G/c^4)T_{\mu\nu}$ | Standard result |
| 15 | Geodesic equation | $d^2x^\mu/d\tau^2 + \Gamma^\mu_{\alpha\beta}(dx^\alpha/d\tau)(dx^\beta/d\tau) = 0$ | Standard result |
| 16 | Free-particle worldline action | $S_p = -mc\int ds = -mc^2\int d\tau$ | Standard result |
| 17 | Discrete einbein segment action | $S_d = \frac12\sum_n(\Delta x_n^2/e_n - e_n m^2c^2),\ [e_n]=T/M$ | Dimensionally corrected |
| 18 | Regge curvature action | $S_R = \frac{c^3}{8\pi G}\sum_h A_h \delta_h + S_m$ | Discrete GR form |
| 19 | Static spherical Ricci scalar | $R = -\frac{BA''}{A}-\frac{A'B'}{2A}+\frac{B(A')^2}{2A^2}-\frac{2B'}{r}-\frac{2BA'}{rA}-\frac{2B}{r^2}+\frac{2}{r^2}$ | Curvature identity |
| 20 | Centered radial stencil | $Dg_n = \frac{g_{n+1}-g_{n-1}}{2h},\ D^2 g_n = \frac{g_{n+1}-2g_n+g_{n-1}}{h^2}$ | 2nd-order numerical |
| 21 | Reduced spherical EH action | $S_{\text{EH,red}} = N\int dr\sqrt{A/B}(1-B-rB')$ | Vacuum reduction |
| 22 | Discrete spherical Ricci diagnostic | $R_n = -B_nD^2A_n/A_n - (DA_n)(DB_n)/(2A_n) + \dots + 2/r_n^2$ | Finite-diff diagnostic |
| 23 | Discrete radial vacuum recurrence | $B_n = 1 - D/(n-1)\ (n\ge 2),\ B_n = 1 - r_s/(r_n-h)$ | **Corrected** (not $1-D/n$) |
| 24 | Schwarzschild radius & $K$ | $f=1-r_s/r,\ r_s=2GM/c^2,\ K=12r_s^2/r^6 = 48G^2M^2/(c^4r^6)$ | Standard result |
| 25 | Finite-difference $K$ diagnostic | $K_n^{(\text{diag})} = (D^2f_n)^2 + 4(Df_n/r_n)^2 + 4[(1-f_n)/r_n^2]^2$ | Diagnostic only |

## Curvature Scales & Regularization Candidates (26–37)

| # | Name | Formula | Status |
| --- | --- | --- | --- |
| 26 | Planck length, time, energy | $\ell_P=\sqrt{\hbar G/c^3},\ t_P=\sqrt{\hbar G/c^5},\ E_P=\sqrt{\hbar c^5/G},\ E_Pt_P=\hbar$ | Standard definitions |
| 27 | Dimensionless Kretschmann $\chi$ | $\chi = \ell_P^4 K;\ \chi_{\text{alt}} = \ell_P^2\sqrt{K} = \sqrt{\chi}\ (K\ge 0)$ | Definition; domain note |
| 28 | Schwarzschild trigger radius | $r_\chi = (12r_s^2\ell_P^4)^{1/6} = 12^{1/6}\ell_P^{2/3}r_s^{1/3}$ | Scale estimate |
| 29 | Regular-center metric expansion | $A=1+a_2r^2+\dots,\ B=1+b_2r^2+\dots,\ R(0)=-6(a_2+b_2),\ K(0)=12(a_2^2+b_2^2)$ | Regularity test |
| 30 | Regular mass-profile density | $m(r)=Mr^3/(r^3+a^3) \implies \rho(r)=3Ma^3/[4\pi(r^3+a^3)^2]$ | Spherical mass ansatz |
| 31 | Quadratic Ricci-curvature action | $S = \frac{c^3}{16\pi G}\int d^4x\sqrt{-g}[R+\alpha\ell_P^2 R^2]+S_m$ | Candidate (vanishes on Schw.) |
| 32 | Rational saturation function (RSF) | $F(K) = \alpha\ell_P^2 K/(1+\beta\ell_P^4 K),\ F_K = \alpha\ell_P^2/(1+\beta\ell_P^4 K)^2$ | Candidate; pole at $-1/(\beta\ell_P^4)$ |
| 33 | R1 Kretschmann-corrected action | $E_{ab}=G_{ab}+2F_KR_a{}^{cde}R_{bcde}-4\nabla^c\nabla^d(F_KR_{acdb})-\tfrac12 g_{ab}F=(8\pi G/c^4)T_{ab}$ | Conditional derivation |
| 34 | Maximally symmetric identities | $K=R^2/6,\ s=\ell_P^2R,\ \chi=\ell_P^4K \implies s^2=6\chi$ | Standard geometry |
| 35 | Constant-curvature stationarity | $R+2F-2KF_K=0,\ s+2\alpha\beta\chi^2/(1+\beta\chi)^2=0$ | Conditional trace |
| 36 | Negative-curvature threshold | $\alpha^2\beta^2\chi^3/(1+\beta\chi)^4 = 3/2 \implies \alpha \ge 8\sqrt{2\beta}/3$ | Conditional criterion |
| 37 | Constant-curvature polynomial | $1+48\beta x^2+96\alpha\beta x^3+576\beta^2 x^4=0,\ x=\ell_P^2 k\neq 0$ | Exact for restricted branch |

## Entropy, Information & Everlasting Proposal (38–42)

| # | Name | Formula | Status |
| --- | --- | --- | --- |
| 38 | Boltzmann entropy | $S = k_B \ln \Omega,\ \Omega = \exp(S/k_B)$ | Statistical definition |
| 39 | Bekenstein-Hawking entropy | $S_{\text{BH}} = k_B c^3 A/(4G\hbar) = k_B A/(4\ell_P^2)$ | Standard result |
| 40 | Unitary discrete update | $\lvert\psi_{n+1}\rangle = U_n\lvert\psi_n\rangle,\ U_n^\dagger U_n = I$ | Mathematical condition |
| 41 | Planck energy-time & correction | $E_P t_P = \hbar;\ G\hbar/c^5 = t_P^2\ (\text{not an energy})$ | **Correction** |
| 42 | Everlasting discrete-action | $S_{\text{Ever}} = S_{\text{GR}} + E_E \sum_n \Delta\tau_n \mathcal{F}(\chi_n)D_n,\ D_n=\ell_P^2/(c^2\Delta\tau_n^2)$ | Candidate; units conditional |

## Additional Formulas Made Explicit in Audit (43–59)

| # | Name | Formula | Status |
| --- | --- | --- | --- |
| 43 | Covariant four-position step | $x_{n+1}^\mu = x_n^\mu + u_n^\mu\Delta\tau_n,\ u_n^\mu u_{n\mu} = -c^2$ | Covariant construction |
| 44 | Discrete proper-time sum | $\tau_N - \tau_0 = \sum_{n=0}^{N-1}\Delta\tau_n,\ \Delta\tau_n=\sqrt{-\Delta x_n^\mu\Delta x_{n\mu}/c^2}$ | Definition |
| 45 | Timelike speed boundary | $\Delta r^2 < c^2\Delta t^2 \implies \|\mathbf{v}\| < c$ | Standard SR |
| 46 | Ever speed limit inequality | $v_n = \Delta x_n/\Delta t_n \le V_E \implies \Delta t_n \ge \Delta x_n/V_E$ | Postulate (unproved) |
| 47 | Regge edge & hinge deficit | $\ell_{ij}^2 = g_{\mu\nu}\Delta x_{ij}^\mu\Delta x_{ij}^\nu,\ \delta_h = 2\pi - \sum_{\sigma\supset h}\theta_h^\sigma$ | Discrete geometry |
| 48 | Unreduced discrete EH diagnostic | $S_{\text{EH}}^{(\text{grid})} = C\sum_n h r_n^2\sqrt{A_n/B_n}\,R_n$ | Discretization prescription |
| 49 | Higher-derivative Euler-Lagrange | $\sum_{k=0}^N (-d/dr)^k[\partial L/\partial q^{(k)}] = 0$ | Variational identity |
| 50 | Static-spherical $K$ identity | $K = 4(X^2 + 2Y^2 + 2Z^2 + W^2)$ | Curvature identity |
| 51 | 4D volume scaling | $V_4 \sim L^4$ | Dimensional identity |
| 52 | Regular-center $K, R, G$ expansions | $K = 12(a_2^2+b_2^2) + (-32a_2^3+\mathbf{32}a_2^2b_2+80a_2a_4+40b_2b_4)r^2 + O(r^4)$ | **Corrected** (32, not 16) |
| 53 | Quantum-localization collapse | $E \gtrsim \hbar c/(2a),\ r_g \gtrsim G\hbar/(ac^3) \implies a^2 \sim \ell_P^2$ | Order-of-magnitude |
| 54 | Self-action core-scale | $S_R \sim G\hbar^2/(a^2c^3) = \alpha_R\hbar \implies a = \ell_P/\sqrt{\alpha_R}$ | Speculative scaling |
| 55 | Dimensionless saturation form | $f(\chi) = \alpha\chi/(1+\beta\chi),\ F(K) = f(\ell_P^4 K)/\ell_P^2$ | Candidate parameterization |
| 56 | SByZ entropy & quotient | $\Omega_{\text{SByZ}} = \|T_{\text{SByZ}}/\sim\|,\ S_{\text{SByZ}} = k_B\ln\Omega_{\text{SByZ}}$ | Definition only |
| 57 | NST, STT, JAR, WH sequence | $\text{BH}\to\text{NST}\to\text{STT}\to\text{JAR}\to\text{WH}$ | Conjectural diagram |
| 58 | Density-matrix unitarity | $\rho_{n+1} = U_n\rho_n U_n^\dagger \implies \mathrm{Tr}\,\rho_{n+1}=\mathrm{Tr}\,\rho_n$ | Conditional identity |
| 59 | Information-exchange label | $I_{\text{exchange}} = I_{A\to B} + I_{B\to A}$ | Definition only |

## R1 post-audit and R2 candidate additions (60–91)

The original 01–59 numbering remains unchanged. These additions are sourced from [R1-CENTER-03](10-r1-center-03-extra-hard-verdict.md) and [R2-DESIGN-01](11-r2-design-01.md), with operational diagnostic definitions from [R2-EASY-01](12-r2-easy-01.md). R1 F(K) and R2 f(phi) are different functions. Units c=hbar=1; for the explicitly noted R1 radial Hessian use ell_P=1. M is geometric mass (length), m is the scalar mass, g the quartic potential parameter, G_N Newton's constant, and G_B the Gauss–Bonnet invariant. The scalar V0,V1,F in centre/horizon rows refer to V(phi), V_phi(phi), f_phi(phi) evaluated at the corresponding field value.

| # | Name | Formula | Status |
| --- | --- | --- | --- |
| 60 | R1 exact Ricci-flat trace | $2KF_K-2F=-2\alpha\beta\ell_P^6 K^2/(1+\beta\ell_P^4K)^2$ | Derived; exact nonzero-mass Schwarzschild excluded for nonzero alpha beta |
| 61 | R1 equivalent quadratic terms | $\alpha\ell_P^2K=\alpha\ell_P^2\mathcal G_B+4\alpha\ell_P^2 R_{ab}R^{ab}-\alpha\ell_P^2R^2$ | 4D identity |
| 62 | R1 massive pole masses | $m_0^2=1/(2\alpha\ell_P^2),\ m_2^2=-1/(4\alpha\ell_P^2)$ | Linear flat vacuum, nonzero alpha; ghost and tachyon obstruction |
| 63 | R1 static Hessian rank factor | $N=1-12\beta X^2+8\beta Y^2-24\beta Z^2+4\beta W^2$ | Exact in Planck units, sectional convention of R1-CENTER-03 |
| 64 | R2 action | $S=(16\pi G_N)^{-1}\int d^4x\sqrt{-g}[R-\tfrac12(\nabla\phi)^2-V(\phi)+f(\phi)\mathcal G_B]$ | Candidate, known EsGB class |
| 65 | Gauss–Bonnet curvature | $\mathcal G_B=K-4R_{ab}R^{ab}+R^2$ | Geometric identity |
| 66 | R2 coupling | $f(\phi)=\eta\ell_P^2(1-e^{-\phi^2/2}),\ f_\phi=\eta\ell_P^2\phi e^{-\phi^2/2}$ | Defined |
| 67 | R2 coupling second derivative | $f_{\phi\phi}=\eta\ell_P^2(1-\phi^2)e^{-\phi^2/2}$ | Derived |
| 68 | R2 potential | $V=\tfrac12m^2\phi^2+\tfrac14g\phi^4,\ V_\phi=m^2\phi+g\phi^3$ | Defined, m²,g nonnegative |
| 69 | Scalar field equation | $\Box\phi=V_\phi-f_\phi\mathcal G_B$ | Euler equation |
| 70 | Flat dispersion | $\omega_T^2=k^2,\ \omega_\phi^2=k^2+m^2$ | Linear at flat phi=0 only |
| 71 | Schwarzschild invariants | $\mathcal G_B=K=48M^2/r^6$ | Exact on GR vacuum branch |
| 72 | Curvature-triggered effective mass | $m_{\rm eff}^2=m^2-\eta\ell_P^2\mathcal G_B$ | Linearization at phi=0, not sufficient condition for instability |
| 73 | Spectrum dimensionless parameters | $q=\eta\ell_P^2/M^2,\ \mu=mM,\ z=2M/r$ | Definitions |
| 74 | Exterior scalar potential | $U_l=(1-2M/r)[l(l+1)/r^2+2M/r^3+m^2-48\eta\ell_P^2 M^2/r^6]$ | Linear scalar spectral equation on Schwarzschild |
| 75 | Zero-mode equation | $-[(1-z)\psi_z]_z+4\mu^2\psi/z^4=3qz^2\psi$ | Static l=0, regular horizon and decaying infinity |
| 76 | Sufficient scalar no-growth bound | $q\leq 1/3+4\mu^2/3$ | Sufficient, not exact onset |
| 77 | First massless spectral onset | $q_{\rm crit}\simeq0.7256128493$ | Numerical, independent shooting and Galerkin |
| 78 | Conditional massless onset scale | $M_{\rm crit}=\ell_P\sqrt{\eta/q_{\rm crit}},\ \chi_h=3q_{\rm crit}^2/(4\eta^2)$ | Schwarzschild onset only; not a universal NST threshold |
| 79 | Static constraint denominator | $D=r-2(3B-1) f_\phi\phi',\ H=A'/A$ | Definitions in ordinary static patch |
| 80 | Static metric constraint | $H=[1-B+r^2(B\phi'^2/4-V/2)]/(BD)$ | Solved where BD is nonzero |
| 81 | R2 central curvature | $A=1+ar^2+\dots, B=1+br^2+\dots, \phi=p_0+cr^2+\dots;\ K(0)=12(a^2+b^2)$ | Necessary for even regular-centre expansion |
| 82 | Centre leading equations | $-V_0/2+24bcF-3b=0;\ V_0/2-16acF+2a+b=0;\ -V_1+24abF+6c=0$ | Derived |
| 83 | Centre ordinary branch equation | $t=1-8Fc;\ -3t^4/4+(3/4-FV_1)t^3+V_0^2 F^2t-V_0^2 F^2/3=0$ | Necessary for t nonzero |
| 84 | Higher-centre recurrence determinant | $4n^2(2n+1)^2(t^2+64abF^2t-16b^2F^2)$ | Formal nondegenerate recurrence, convergence open |
| 85 | Constant-scalar de Sitter condition | $V_1=2FV_0^2/3,\ A=B=1-V_0r^2/6,\ K=2V_0^2/3$ | Exact conditional constant-curvature example, V0 positive |
| 86 | Necessary horizon constraint | $b_1(h+2F y_h)=1-h^2V_0/2$ | Nonextremal static horizon, h radius |
| 87 | Zero-potential horizon slope | $2Fh^2y_h^2+h^3y_h+12F=0;\ h^4\geq96F^2$ | Necessary for ordinary real finite slope when F nonzero and V0=V1=0 |
| 88 | Null expansions | $\theta_+=(2/r)l^a\nabla_a r,\ \theta_-=(2/r)n^a\nabla_a r$ | Geometric definition, l·n=-1 |
| 89 | Misner–Sharp mass | $M_{\rm MS}=\tfrac r2(1-\nabla_a r\nabla^a r)=\tfrac r2(1+\tfrac{r^2}{2}\theta_+\theta_-)$ | Geometric definition in spherical symmetry, length units |
| 90 | Curvature and scalar diagnostics | $\chi_K=\ell_P^4\lvert K\rvert,\ \chi_G=\ell_P^4\mathcal G_B,\ Q_\phi=\ell_P^2(\nabla\phi)^2$ | Diagnostics, no universal critical threshold |
| 91 | Null Raychaudhuri | $d\theta/d\lambda=-\theta^2/2-\sigma_{ab}\sigma^{ab}-R_{ab}k^ak^b$ | Affine twist-free null congruence; under smooth defocusing, negative integrated null convergence is necessary |

Rows 77–78 are linear exterior results; 81–87 are local/formal or conditional equations. No row proves a global regular black hole, NST, JAR, or quantum-information preservation.

## R2 medium research additions (92–100)

From [R2-MEDIUM-01](13-r2-medium-01.md); the prior rows retain their historical scopes.

| # | Name | Formula | Status |
| --- | --- | --- | --- |
| 92 | Regular centre variables | $x=r^2,\ B=1+xb,\ \phi'=rz,\ H=rh,\ d=D/r$ | Exact change of variables |
| 93 | Centre derivative block | $\det M_0=-4\Delta/t,\ \Delta=t^2+64abF^2t-16b^2F^2$ | Exact, ordinary centre |
| 94 | Analytic centre eigenvalues | $\mathrm{Spec}(G_Y)=(-3/2,-3/2,0)$ | Briot–Bouquet nonresonance if t and Delta are nonzero; local analytic existence |
| 95 | Exceptional-root relation | $P'(t)+3t\Delta/4=3P(t)/t$ | Ordinary reduced centre polynomial, multiple roots equivalent to Delta=0 |
| 96 | General nonextremal horizon slope | $N^2(16F^2y-4Fh)+(V_1h^3-4FV_0h)D_h^2-8FND_h-Nh^3yD_h=0;\ N=1-h^2V_0/2,\ D_h=h+2Fy$ | Necessary, nondegenerate horizon |
| 97 | Mass threshold monotonicity | $q_{\rm crit}(\mu_2)-q_{\rm crit}(\mu_1)\geq \tfrac43(\mu_2^2-\mu_1^2)$ | Linear Schwarzschild first scalar threshold, larger mass domain included |
| 98 | Fixed-coupling critical mass | $s=M/(\sqrt\eta\ell_P),\ \nu=m\sqrt\eta\ell_P,\ s^{-2}=q_{\rm crit}(\nu s)$ | Conditional scalar spectral onset, not NST |
| 99 | Scalar instability time | $\gamma M=\sqrt{-\omega^2 M^2},\ \tau=GM_{\rm phys}/[c^3(\gamma M)]$ | Conditional growing linear mode only |
| 100 | R2 Wald entropy | $S_W=k_B\pi(h^2+4f(\phi_h))/\ell_P^2$ | Stationary spherical bifurcate horizon; geometric entropy, not microstate map |
