# RHYAS R1-CENTER-03 — Extra Hard: global continuation and viability verdict

Date: 2026-12-30. This checkpoint examines the candidate continuum metric theory

    S = (1/16 pi G) ∫ d^4x sqrt(-g) [R + F(K)]
    F(K) = alpha ell_P² K/(1+beta ell_P⁴ K),   K = R_abcd R^abcd.

We retain the (-,+,+,+) convention and Riemann sign of [R1-CENTER-02](08-r1-center-02-hard-checkpoint.md). Equations use c=hbar=1 unless units are stated; the numerical integrations also set ell_P=1. The intended physical target was a nontrivial, globally regular asymptotically flat black hole with a stable GR exterior. **That target is not established. A decisive analytic obstruction to the stability requirement of the unmodified R1 action was found.** This checkpoint preserves both results and failures. It is not a claim that singularities are inevitable in every gravitational theory.

## 1. Exact R1 field equations and a Schwarzschild obstruction

The already checked covariant Euler tensor is

    E_ab=G_ab+2 F_K R_a{}^{cde} R_bcde
         -4 ∇^c∇^d(F_K R_acdb) -(1/2)g_ab F.

Tracing using g^{ab}R_acdb=-R_cd gives the exact vacuum equation

    0 = -R + 2K F_K - 2F + 4∇^c∇^d(F_K R_cd).

For Ricci-flat metrics the derivative term vanishes, regardless of the variation of F_K. For the R1 rational function,

    2K F_K - 2F = -2 alpha beta ell_P^6 K²/(1+beta ell_P⁴ K)^2.

Nonzero-mass Schwarzschild has K=48 M²/r^6, with M=GM_physical/c² in length units. Therefore for alpha beta≠0 it fails the trace equation wherever K≠0. An **exact Schwarzschild vacuum exterior on an open region** is impossible in full R1 under these assumptions. An approximately Schwarzschild asymptotic exterior is not excluded. If beta=0 then K is linear in the action; in four dimensions its difference from the Gauss–Bonnet density is 4 R_ab R^ab-R², whose variation vanishes on Ricci-flat geometries. Schwarzschild then remains an exact solution, including its classical central singularity. If alpha=0 the theory is GR.

## 2. Exact highest-derivative degeneration criterion

For the static areal-radius metric ds²=-A dt²+dr²/B+r² dΩ² and sectionals X,Y,Z,W as defined in R1-CENTER-02, use x=r², A=1+x a(x), B=1+x b(x), D=x d/dx. In Planck units,

    h = sqrt(A/B)[-2(b+2(1+D)b)+F(K)].

The highest independent Lagrangian jets are D²a and Db. Their map to (X,Z) is affine at fixed lower jets and x, with Jacobian determinant -2B/A. In the ordinary static patch A,B>0, the Hessian in these variables is a congruence transformation of the Hessian in (X,Z). Since K=4(X²+2Y²+2Z²+W²), the latter Hessian is

    H_section = F_K diag(8,16) + F_KK (8X,16Z)^T(8X,16Z).

Its determinant is

    128 alpha² N/(1+beta K)^5,
    N = 1 - 12 beta X² + 8 beta Y² - 24 beta Z² + 4 beta W².

Thus det H_jets = 512 (B/A) alpha² N/(1+beta K)^5. The centre limit N=1-4 beta u²-20 beta v² reproduces the earlier exceptional locus exactly. At N=0 the highest-derivative normal form loses rank, independently of a numerical discretization. For finite-curvature static spherical data this is a genuine degeneracy of the reduced differential equations. It does **not** by itself establish a spacetime curvature singularity or a physical phase transition. Smooth continuation requires compatibility in the null direction and separate treatment of the differential-algebraic equations. Near coordinate patch boundaries the normalized Hessian determinant may also become small because its entries have very unequal scales; a numerical condition cutoff alone is not an exact rank-loss certificate.

## 3. Numerical regular-centre continuation

The new script continuation.py builds exact series coefficients through n=5 (metric order r^12) using R1-CENTER-02, converts to the state Y=(a,Da,D²a,D³a,b,Db,D²b), and integrates in log(x). It differentiates the two Euler residuals (E_a=0, D E_b=0) using independent automatic second-order Taylor jets. It solves the highest-jet 2×2 system and monitors the undifferentiated E_b=0 constraint, A, B, curvature and rank. A termination condition prevents unsafe extrapolation at a nearly singular matrix, a coordinate patch boundary, a pole or a large curvature. These are solver safeguards, not physics cutoffs.

Independent validation at r=0.71 and 1.03 compares E_a,E_b,D E_b with direct arbitrary-metric radial variation in the earlier tensor_check.py; maximum absolute difference 1.34e-15, normal-form equation error below 1.3e-15. Minkowski (u=v=0) is an exact control with A=B=1, K=0 and zero mass for all sampled points to r=12.

The main grid uses alpha=beta=1, r0=0.12, target radius 12; repeated tighter runs use r0=0.08 and rtol=2e-10. Example results (Planck units, rounded):

| u | v | radius reached | K at stop | N at stop |
|---:|---:|---:|---:|---:|
| 0 | 0 | 12 | 0 | 1 |
| -0.1 | -0.1 | 0.948159 | 0.545824 | 0.00003169 |
| -0.1 | 0 | 2.410873 | 0.502336 | 0.00004846 |
| -0.1 | 0.1 | 5.600488 | 1.349952 | 0.212091 |
| 0 | -0.1 | 1.804899 | 0.418457 | 0.00001832 |
| 0 | 0.1 | 2.218777 | 0.430821 | 0.00013929 |
| 0.1 | -0.1 | 9.804667 | 0.362698 | 0.00005372 |
| 0.1 | 0 | 2.845217 | 0.469086 | 0.00001146 |
| 0.1 | 0.1 | 1.102102 | 0.556442 | 0.00003472 |
| -0.02 | -0.02 | 3.501298 | 0.356478 | 0.00007188 |
| 0.02 | 0.02 | 5.089916 | 0.390144 | 0.00010410 |

All 10 nontrivial grid choices triggered the numerical conditioning cutoff; nine approached small N and one had non-small N with very unequal scales. No sampled nontrivial solution reached the full target interval. This is a finite IVP scan, not an exhaustive BVP search. It neither proves that all nontrivial branches fail nor implies that the stopping points are horizons.

Refining the normalized determinant cutoff for u=v=-0.1, alpha=beta=1 yields:

| normalized determinant cutoff | r stop | K | N |
|---:|---:|---:|---:|
| 2e-4 | 0.948159120182 | 0.545728606 | 3.16961e-4 |
| 2e-5 | 0.948159148745 | 0.545823703 | 3.16938e-5 |
| 2e-6 | 0.948159149031 | 0.545833212 | 3.16935e-6 |
| 2e-7 | 0.948159149033 | 0.545834162 | 3.17546e-7 |

At the last stop A≈0.905894, B≈0.886653, so this is not a coordinate horizon. Highest derivatives grow rapidly and the null-channel forcing grows. Finite precision degrades at the smallest cutoff; the absolute normal-form residual increases from about 5e-7 to about 1.7e3 while source/highest-jet terms can exceed 1e12/1e18, respectively. Do not infer a proven limit, regular crossing, or precise singularity type from these rounded double-precision data. Constraint drift was below 8e-10 on the refined branch. Other couplings and difficult initial data were tested in extended_scan.json; the two near-opposite small-centre cases encountered numerical math-domain errors, including on conservative static-patch retries; they are unresolved rather than evidence of nonexistence. Failed attempts and retries are recorded, not discarded. In the beta=0 case N=1 exactly, confirming that a numerical conditioning stop is not always true degeneracy. Further continuation requires new chart and DAE methods and, separately, a genuine two-boundary BVP.

## 4. Horizon conditions and a conditional entropy result

A prospective nonextremal horizon at r=h in static coordinates requires simultaneous simple zeroes:

    rho=r-h,
    A=a1 rho+a2 rho²+... ; B=b1 rho+b2 rho²+...,
    a1 b1>0, A/B finite positive near the horizon.

With ingoing v=t+∫dr/sqrt(AB), the metric becomes -A dv²+2 sqrt(A/B) dv dr+r² dΩ² (choose the regular branch near the outer horizon). The leading pole in X cancels. The necessary finite sectionals at the horizon are

    X_h=(3 b1 a2/a1+b2)/4,
    Y_h=b1/(2h), Z_h=-b1/(2h), W_h=1/h²,
    K_h=4 X_h²+4 b1²/h²+4/h^4.

The surface gravity after asymptotic time normalization is sqrt(a1 b1)/2 at an outer nonextremal horizon. These are kinematic conditions, not a solution of R1 horizon equations; they do not determine whether a global event horizon exists. No horizon was crossed numerically. The local generic centre has a removable spherical-coordinate origin and locally extendible regular geodesics (R1-CENTER-02). Geodesic completeness of a global causal spacetime remains open.

For a stationary bifurcate Killing horizon, the Iyer–Wald entropy formula is applicable to the full classical diffeomorphism-invariant action. Its curvature derivative (before the overall 1/(16 pi G)) is

    P^{abcd} = (g^{ac}g^{bd}-g^{ad}g^{bc})/2 + 2 F_K R^{abcd}.

With unit binormal epsilon_ab epsilon^{ab}=-2 and R_0101=X in the orthonormal frame, contraction gives P^{abcd} epsilon_ab epsilon_cd=-2+8 F_K X. For a spherical horizon, restoring units,

    S_Wald = k_B Area/(4 ell_P²) [1-4 F_K(K_h) X_h].

The bracket is dimensionless. This conditional geometric entropy is a new calculation for R1, not a dynamical entropy law, a microscopic SByZ counting, or an information-conservation proof. No suitable global horizon has been established. Reference: Iyer & Wald, arXiv:gr-qc/9403028; Wald, arXiv:gr-qc/9307038.

## 5. Decisive linear-stability obstruction (any nonzero alpha)

At Minkowski background curvature is first order in a metric perturbation h_ab, and K is quadratic. Therefore the full rational action has exactly the same quadratic perturbation action as R+alpha ell_P² K: the beta-dependent terms begin at fourth order in h. In four dimensions

    K = GB + 4 R_ab R^ab - R²,

where the Gauss–Bonnet term GB has topological bulk variation for fixed boundary conditions. Define a=-alpha ell_P², b=4 alpha ell_P² for R+a R²+b R_ab R^ab. The linearized field equations on flat space are

    (1+b Box) G^L_ab + (2a+b)(eta_ab Box-∂_a∂_b) R^L=0,
    -R^L+(6a+2b) Box R^L=0.

In a transverse traceless spin-2 sector R^L=0 and G^L_ab=-Box h^TT_ab/2, so the operator is Box(1+b Box). With Box=-∂_t²+grad², the scalar and extra spin-2 masses squared are

    m0² = 1/(2 alpha ell_P²),   m2² = -1/(4 alpha ell_P²).

The inverse spin-2 operator has partial fractions

    1/[z(1+b z)] = 1/z - 1/(z+1/b),  z=Box eigenvalue.

The residues have opposite signs. Normalizing the massless graviton to positive kinetic energy implies a negative-residue extra spin-2 mode (ghost) in the ordinary classical variational theory and usual perturbative quantization, regardless of beta or sign of alpha. For alpha>0 the extra spin-2 mode is also tachyonic: omega²=|k|²-1/(4 alpha ell_P²); sufficiently long wavelength modes grow exponentially. For alpha<0 the scalar is tachyonic. Thus **no nonzero real alpha makes this unmodified exact local metric action both ghost-free and free of linear tachyonic instabilities around Minkowski.** Alpha=0 recovers GR and discards the correction, so cannot itself produce the proposed singularity resolution.

This is an obstruction to the intended stable, asymptotically GR, fundamental R1 programme under standard local classical dynamics. It does not exclude every classical solution of its field equations, a separately justified effective-field-theory order reduction, an altered quantization, or another RHYAS theory. A high-curvature extrapolation of a weak-curvature EFT would require an independent justification. The R1 action does not supply one. Reversing alpha or adjusting beta cannot fix the quadratic propagator. See original quadratic-gravity analysis Hindawi, Ovrut & Waldram, arXiv:hep-th/9509142, and the review Salvio, arXiv:1804.09944.

### Static weak-field matching obstruction

For time-independent perturbations smooth on all of R³ with standard differentiable asymptotic flatness h=O(r^-1), ∂^j h=O(r^-1-j), j≤4, the linearized R and G are square-integrable. Fourier transformation of the trace equation restricts the transform of R^L to the zero set of 1+(6a+2b)|k|² (a sphere or the empty set), which has Lebesgue measure zero. Hence R^L=0 in L². The remaining equation restricts each transform of G^L to the zero set of 1-b|k|², also measure zero, so G^L=0. In spherical static linearized vacuum GR, the physical mass term is constant times 1/r, which regularity at r=0 excludes; asymptotic time normalization fixes the remaining constant. Thus no nonzero-mass, globally smooth static spherical *linear perturbation* of flat space with these falloffs exists. A nonperturbative nonlinear branch is not excluded by this argument.

## 6. Conditional large-mass exterior prediction by order reduction

Although exact Schwarzschild is not a solution for alpha beta≠0, the weak-curvature expansion has a calculable leading exterior correction on the GR-connected, order-reduced branch. With M a fixed length-valued asymptotic mass, lambda=alpha beta ell_P^6, f=1-2M/r, expand F=alpha ell_P² K - lambda K² + ... . In the regime ell_P/M≪1 at fixed r/M outside the horizon, the linear-in-K correction has zero Euler tensor on Schwarzschild; its variation on the generated metric correction is of higher order in ell_P/M. We retain order ell_P^6 and discard independent non-GR higher-derivative homogeneous modes as required by this EFT prescription. This is a formal approximation, not an exact solution of the unmodified action.

Symbolic variation of -lambda r² sqrt(A/B) K² about f gives radial sources

    E_A^src = 1152 M³ lambda (32r-67M)/(r^9(r-2M)),
    E_B^src = -1152 M³ lambda (4r-11M)/(r^9(r-2M)).

Writing A=f+deltaA, B=f+deltaB, using Einstein-Hilbert linearized radial residuals and fixing ADM mass and lapse normalization gives

    deltaA = -1024 lambda M³/r^9 + 1408 lambda M^4/r^10,
    deltaB = -4608 lambda M³/r^9 + 8576 lambda M^4/r^10.

The script symbolic_checks.py substitutes these back and verifies both sourced residuals identically; the leading r^-11 scalar-curvature contribution cancels, as it must. This approximation is not uniform at a coordinate horizon merely because its coefficients remain finite there. Under a separate uniform nonextremal-horizon assumption, the common formal simple-root shift is 5 lambda/(4 M^5); no actual R1 horizon solution follows.

For test photons minimally coupled to this approximate metric, a circular null orbit satisfies r A'-2A=0 and the critical impact parameter is b_ph=r_ph/sqrt(A(r_ph)). The leading formal weak-curvature shifts are

    delta r_ph = (2816/6561) lambda/M^5,
    delta b_ph / (3 sqrt(3) M) = (832/19683) lambda/M^6.

They are conditional observables of the order-reduced exterior, not observations or predictions of an established global regular black hole/JAR model. If alpha beta is order unity, the fractional shadow shift is suppressed by (ell_P/M)^6 and is negligible for macroscopic masses. There is no fitted parameter range or observational detection. No observational comparison or empirical validation can substitute for an exact stable model and a specified measurement/uncertainty budget.

## 7. NST, STT, JAR and information: what follows and what does not

- NST: the dimensionless diagnostic chi=ell_P^4 K is available, as is the highest-jet rank factor N. Neither implies a universal critical chi or radius. N can become small without a horizon or K divergence, and a finite numerical K maximum is not a bound across the spacetime. A physical NST requires an admissible continuation and a dynamical, coordinate-independent criterion.
- STT/JAR: the static metric action describes metric dynamics and contains no independent JAR or STT variables, state space, transition rule, surface action, or boundary conditions for a new region. One cannot infer a black-to-white-hole transition from it. A prospective formulation must specify fields and a well-posed invariant transition problem (including junction/constraint conditions and causal structure); this is a proposed research requirement, not a derivation.
- SByZ / quantum information: a hypothetical unitary transition U would preserve density-matrix spectrum and von Neumann entropy of a closed system. There is no U, physical Hilbert space, probability rule, or microscopic state counting supplied by R1. The conditional Wald entropy in §4 does not answer these questions.
- One RHYAS: ell_P is a known dimensional scale. The continuum R1 action has no invariant discrete step, no generally covariant state-update rule, and no derivation of a unique fundamental normalization. Consequently the primitive RHYAS definition is still open.
- A necessary design gate for another local single-K action to avoid the specific extra flat-background pole derived here is no non-topological K-linear term (or an independently justified cancellation by other invariants). Making the correction start at K² removes this particular quadratic pole, but does not prove ghost freedom on curved backgrounds, nonlinear well-posedness, or regularity. No replacement theory is selected in this checkpoint.

## 8. Checklist and honest scientific verdict

| Extra Hard item | Result |
|---|---|
| Nontrivial global regular black-hole solution | Not established; numerical IVP scan attempted; no nontrivial case reached target |
| Matching and horizons | Exact Schwarzschild exterior excluded if alpha beta != 0; approximate exterior derived; global matching and horizon crossing open |
| Global curvature / geodesics | Exact local rank condition + necessary horizon limits; global regularity not established |
| NST and singularity-resolution verdict | No dynamical NST or singularity resolution proved |
| Stability / parameter viability | Analytic negative result: exact R1 fails the ordinary flat-background ghost/tachyon-free requirement for every nonzero alpha |
| STT/JAR | Not derivable from current specified action; requires new dynamics |
| SByZ and information | Conditional Wald entropy derived; microscopic/quantum problem open |
| Fundamental RHYAS | Primitive invariant and normalization still open |
| Observables and validation | Conditional order-reduced weak-field shifts calculated; no empirical validation or independent expert review |

**Recommendation:** Keep R1-CENTER-01/02/03 as a documented research path; do not claim a completed theory. Revise the candidate action or explicitly justify an EFT scope before spending effort on a global solution intended to be a stable fundamental theory. A global nonperturbative mathematical branch of current R1 remains a separate open question. Full all-order classification of exceptional centres from R1-CENTER-02 is also open.

## Reproduction

From repository root:

    python -m pip install -r research/r1-center-03/requirements.txt
    cd research/r1-center-03
    python symbolic_checks.py
    python validate_continuation.py
    python continuation.py --grid full --output continuation.json
    python extended_scan.py

The scripts import the prior r1-center-02 calculation helpers. Symbolic derivations were checked with SymPy 1.14.0, numerical integrations with SciPy 1.17.0 / NumPy 2.3.5, and direct variation with mpmath 1.3.0. Outputs preserved. No independent expert or laboratory validation occurred.
