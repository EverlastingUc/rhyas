# R2-MEDIUM-01 — local existence, extended scan, horizon and spectral predictions

Date: 2026-12-31 (Asia/Kolkata). Scope: the five medium-tier tasks following [R2-EASY-01](12-r2-easy-01.md). R2 remains the candidate Einstein–scalar–Gauss–Bonnet (EsGB) theory of [R2-DESIGN-01](11-r2-design-01.md). This checkpoint establishes **local analytic existence** at ordinary nondegenerate centres, more local horizon restrictions and conditional exterior mode predictions. It does not establish a nontrivial globally regular black hole, a transition into a white hole, or overall physical stability.

## 1. Nondegenerate centre convergence theorem

Retain the exact spherical equations in R2-DESIGN-01, with A,B>0, y=phi', H=A'/A and D=r-2(3B-1) f_phi y. Work in Planck units for the following system. Let

    x=r², B=1+x b(x), y=r z(x), H=r h(x),
    d=1-2(3B-1) f_phi z,
    h=(-b+x B z²/4-V/2)/(B d),
    u=x db/dx, v=x dz/dx, x dphi/dx=x z/2.

The normalization A(0)=1 is used; phi(0)=p0 is prescribed. The total logarithmic derivative of h in x is

    Lh=x partial_x h + h_b u + h_z v + h_phi x z/2.

Dividing the exact normalized radial equations E_A,E_phi by x after substituting gives the analytic linear system for u,v:

    0 = -b-x B z²/4-V/2-2d(b+u)
         +4B b[f_phiphi x z² + f_phi(z+2v)],

    0 = B(z+2v)+(2B+x(b+u)+x B h/2)z - V_phi
         +4B f_phi[b(h+2Lh+x h²/2)+(3B-1)(b+u)h/B].

These equations involve no division by x, apart from the definition of u,v. The angular metric equation follows from the same radial diffeomorphism identity as in R2-DESIGN-01. At x=0 write b=b0, z=2c, phi=p0 and h0=2a, F=f_phi(p0), t=1-8Fc, V0=V(p0), V1=V_phi(p0). The leading centre equations are identical to the preceding checkpoint. The derivative block of these two equations at the centre is

    M0 = [[-2t, 8 b0 F],
          [8F(h0-b0/t), 2+32 F² b0 h0/t]].

Its determinant is -4 Delta/t, with

    Delta=t²+64 a b0 F² t-16 b0² F².

For a real finite centre root satisfying t !=0 and Delta !=0, both d and M0 are invertible in a complex neighbourhood of x=0 and the specified real initial state. The exponential coupling and polynomial potential are entire. Introduce the shifted state Y=(b-b0,z-2c,phi-p0). Solving the derivative block gives a holomorphic vector field in Briot–Bouquet form

    x Y'=G(x,Y),  G(0,0)=0.

To check its characteristic exponents rather than merely assert convergence, the derivative of the zero-derivative forcing at x=0 in the (b,z) variables is precisely (3/2) M0. Indeed the undifferentiated forcing at this point as a function of b,z is

    (-3 t b - V0/2, 3z - V1 + 12 F b h),
    t=1-4Fz, h=(-b-V0/2)/t.

The forcing Jacobian with fixed phi is (3/2) times the corresponding derivative block, as verified symbolically. When the forcing vanishes the derivative of the inverse block does not contribute to G_Y. The third equation has a factor x, so the eigenvalues of G_Y(0,0) are exactly

    -3/2, -3/2, 0.

None is a positive integer. By the multidimensional Briot–Bouquet theorem (F. Rong, Proposition 2.1, cited below) the specified solution is unique and holomorphic near x=0. Its real Taylor coefficients give a convergent real analytic solution for sufficiently small r, with A=exp(integral h dx/2). In regular Cartesian spatial coordinates B=1+x b guarantees that (B^-1-1)/x stays analytic at zero. Therefore the metric and scalar extend analytically to the spherical centre with finite curvature. Uniqueness here is within the analytic class for the prescribed root and time normalization, **not** a global uniqueness or convergence-radius estimate.

This upgrades the previous formal recurrence to a conditional local existence theorem. It does not cover t=0, Delta=0, nonanalytic centres, or other global coordinate patches.

### Exceptional-root characterization

For V0 F !=0 let W=V0² F², U=F V1, and

    P(t)=-3t⁴/4+(3/4-U)t³+W t-W/3.

On the ordinary centre branch, substituting a=V0(1-3t)/(12t²) and b0=-V0/(6t) yields

    Delta=t²+4 W(2t-1)/(3t²),
    P'(t)+3t Delta/4=3P(t)/t.

At a nonzero root P=0, Delta=0 is equivalent to P'=0. Thus repeated ordinary quartic roots are exactly the exceptional roots for this local proof. Their compatibility and continuation are still open; a numerical root near a multiple root is not certified as simple.

### Fourth-order start and checks

The analytic system gives b1,z1 at the first x order by solving (M0+E_Y) (b1,z1)^T = -(E_x+E_phi c) where E_Y is the 2x2 fixed-phi forcing derivative. With a4=h1/4+a²/2, b4=b1 and c4=z1/4, the R2 reference case p0=0.5, eta=1, m²=g=0.1 has

| Coefficient | Value |
|---|---:|
| a4 | -3.36312930094e-5 |
| b4 | -9.31146588412e-5 |
| c4 | 1.03279587727e-4 |

For the separate exact de Sitter example these coefficients vanish to floating precision. The independent direct-r equation check gives maximum derivative residual 2.07e-5 for the quadratic start at r=0.1, versus 5.20e-9 including quartic terms. At r=0.05 the quartic residual is 3.25e-10. This is numerical support for the derived coefficients, not the proof of convergence (which follows above).

[Source](../research/r2-medium-01/centre_analytic.py) | [Seven centre examples](../research/r2-medium-01/centre_examples.json).

## 2. Extended centre-to-static-patch numerical scans

Parameter grid p0 in {0.02,0.1,0.5,1,2}, eta in {0.1,1,10,50}, and (m²,g) in {(0.01,0.01),(0.1,0),(0,0.1)}; 60 combinations, all in Planck units. Real ordinary polynomial roots were enumerated numerically, with 52 combinations exhibiting two roots, two exhibiting four, and six exhibiting none at the stated root-finding tolerance. Six roots in the enumeration have negative t; this is not a ghost or stability classification. The primary root is the one nearest t=1; at most one other root per grid point was integrated if its initial K<100 and denominator/determinant were sufficiently nonzero. These are declared heuristics, not an exhaustive family search.

The independent analytic b,z normal form is integrated with a fourth-order start at r0=0.005, rtol=1e-8, max step 0.05 and cutoffs B=1e-5, abs(d)=1e-5, row-scaled normal-form condition number=1e6 or sampled K=1e4. Conditions and curvature limits are computational stopping rules. The transformed condition number is not numerically the same as the prior r-variable condition number. This explains slightly different stopping locations in otherwise agreeing reference trials. A per-IVP 6-second wall-time budget is recorded in code; no runs in this archived scan exceeded it.

| Stage | Computational outcome |
|---|---:|
| Primary grid records | 60 (54 integrated, six without an ordinary real root) |
| Alternate-root runs | 23 |
| Controls and refined repeats | 6 |
| Initial 89 records | 21 finite-target, 36 conditioning, 26 sampled-curvature cutoffs, six no-root records |
| Extend 19 nonflat r=20 survivors to r=200 | 15 conditioning cutoffs, four finite-target |
| Extend four r=200 survivors to r=1000, plus one repeat | five conditioning cutoffs |

Total: **107 actual numerical IVPs**, plus six root-screen records for absent real roots. Counts include controls and repeats. In the initial 21 finite-target outcomes, two were exact flat controls. The 19 nonflat reaches of r=20 were all extended in the second stage. Four survived to r=200 (p0=.02, m²=0, g=.1, four eta values). Their scalar increased to approximately .02702 rather than meeting a decaying boundary condition. The third stage used max step .2, repeated one at .1 and rtol=2e-9, and all four ultimately stopped near r=394.05–394.07. For eta=1 the stop had A=.977828, B=.00081189, phi=.512203, sampled K=8.78879e-6. The recurrence start check for the older p0=.5, eta=1, m²=g=.1 example gives r_end=6.55787615115 and 6.55787615121 at the two quartic start resolutions (and 6.55787615118 for a quadratic start at the coarser tolerance). The exact de Sitter control stops near its cosmological horizon while retaining K=.375; it is not a black-hole solution.

No nonflat scan produced an asymptotically decaying scalar field and a nontrivial asymptotically flat exterior connected through horizons. No horizon was crossed; the static patch remained A,B positive. An ill-conditioned static coordinate problem, a finite boundary, or an imposed curvature cutoff does not prove a physical singularity. The grid is finite; no nonexistence theorem follows.

[Initial scan](../research/r2-medium-01/scan.json) | [200-radius extensions](../research/r2-medium-01/extended_targets.json) | [1000-radius tests](../research/r2-medium-01/extended_far.json).

## 3. Additional nonextremal horizon validation

Write h>0 for a candidate horizon radius (distinct from the centre helper h(x)), F=f_phi(phi_h), V0=V(phi_h), V1=V_phi(phi_h), and y=phi'_h. With A=a1(r-h)+..., B=b1(r-h)+... and a1,b1>0 for an ordinary static exterior, the prior leading conditions imply

    N=1-h² V0/2,  D_h=h+2 F y,  b1=N/D_h.

For D_h !=0, eliminating b1 from the necessary scalar condition yields the polynomial

    P_h(y)=N²(16F² y-4Fh)+(V1 h³-4F V0 h)D_h²
             -8F N D_h-N h³ y D_h=0.

It is at most quadratic. In the genuine quadratic case its discriminant is exactly

    h²(V0 h²-2)²/4 *
       [64 F⁴ V0² h²-768 F⁴ V0+192 F³ V1 h²
        +32 F² V0 h⁴-96 F² h²+h⁶].

The code independently verifies the polynomial against the unsolved condition, solves the quadratic (or linear degeneration) and re-substitutes slopes. Negative discriminant excludes a real ordinary slope when the quadratic coefficient is nonzero; a nonnegative discriminant does not suffice (reject D_h=0 and b1<=0 for the chosen exterior orientation). If N=0 and D_h!=0 then b1=0, outside the nonextremal assumptions; simultaneous zero numerator/denominator is exceptional and not solved here. F=0 recovers y=h V1/N when N!=0. For V0=V1=0 the discriminant reduces to the familiar h⁴>=96 F² test when F!=0. For phi_h=0 Schwarzschild has b1=1/h and y=0 exactly.

Ten local parameter examples were computed, with both real-slope and rejected cases. In Planck units, h=2, phi_h=.5, eta=1, m²=g=.1 gives negative discriminant -21.33449; h=3 at the same field/parameters gives real slopes -3.20474785 and -0.000718519, with positive b1 for both. This is **only** local admissibility, not an exterior solution, guaranteed cross-horizon continuation, or stability.

[Horizon code](../research/r2-medium-01/horizon.py) | [Examples](../research/r2-medium-01/horizon_examples.json).

## 4. Scalarization and curvature relations

The Schwarzschild scalar zero-mode variational quotient from R2-DESIGN-01 has weight 3 z² and positive mass term 4 mu²/z⁴. For mu2>mu1>=0 (where mu_i=m_i M), every admissible trial at the larger mass has

    q[psi;mu2]-q[psi;mu1] >= (4/3)(mu2²-mu1²),

because z^-4 >= z² for 0<z<=1. The same inequality holds for the first spectral thresholds by minimizing, with the appropriate finite-energy domains (the larger-mass trial domain is contained in the smaller-mass domain). This supplies a monotonicity result rather than just a plotted trend. No universal critical Kretschmann invariant follows.

For fixed parameter product nu=m sqrt(eta) ell_P, let s=M/(sqrt(eta) ell_P). Then q=1/s² and mu=nu s. The onset occurs at the intersection 1/s²=q_crit(nu s), which is unique if it exists by the strict decrease of the left and nondecrease of the right. Numerically bracketed for the following seven examples using two Galerkin meshes and two far-boundary cutoffs:

| nu | Critical s | q at onset | eta² chi_h |
|---:|---:|---:|---:|
| 0 | 1.17394437 | 0.72561285 | 0.3948855 |
| .05 | 1.12292827 | 0.79304160 | 0.4716862 |
| .10 | 1.07153630 | 0.87093597 | 0.5688971 |
| .25 | .94660342 | 1.11599914 | 0.9340906 |
| .50 | .81148735 | 1.51857587 | 1.7295545 |
| 1 | .66151318 | 2.28519362 | 3.9165824 |
| 2 | .51773194 | 3.73069791 | 10.4385802 |

Here chi_h=ell_P⁴ K_h=3q²/(4eta²), computed **on the unscalarized Schwarzschild branch at its exterior instability onset**. It depends on eta and the scalar mass. The horizon pointwise effective-mass sign changes at q=4mu²/3, whereas the sufficient no-growing-mode condition extends to q<=1/3+4mu²/3, and the actual first threshold is higher. These are three distinct notions and none defines NST.

## 5. Conditional observable predictions

For the l=0 scalar perturbation on the phi=0 Schwarzschild branch, solve the real Schrödinger eigenproblem in dimensionless tortoise coordinate x*=r*/M with potential

    U M² = (1-2/rho)[2/rho³+mu²-48q/rho⁶], rho=r/M,
    rho=2[1+W_0(exp(x*/2-1))].

The Lambert W expression is only a change of coordinates outside r=2M. Central finite differences on finite intervals with zero endpoints give lowest omega² M² estimates. We use dx*=.1 with [-250,300], then dx*=.05 with [-350,400]. A negative eigenvalue estimates exponential scalar growth gamma M=sqrt(-omega² M²); a nonnegative finite-box estimate alone cannot prove full-line stability. For all sampled negative modes the coarse and fine eigenvalues have the same sign and meet the recorded tolerance. Examples (fine grid):

| mu | q | omega² M² | gamma M |
|---:|---:|---:|---:|
| 0 | .8 | -0.000157228 | .0125390 |
| 0 | 1 | -0.001653982 | .0406692 |
| 0 | 2 | -0.018846133 | .1372812 |
| .1 | 1 | -0.000598771 | .0244698 |
| .25 | 1.25 | -0.000276640 | .0166325 |
| .25 | 2 | -0.010774852 | .1038020 |

At q=1, mu=0 the e-folding time is approximately 24.59 GM_physical/c³ (about 1.21 ms for a 10-solar-mass Schwarzschild background *if* its parameters satisfy q=1 and mu=0). Such a macroscopic q would require eta ell_P² comparable to M²; eta=1 does not yield that regime. These are conditional classical instability times, not measured signals, predictions of a bounce, or fits to data. The nonlinear endpoint, matter coupling, excitations, waveform and domain of EFT validity remain unresolved.

On the exact phi=0 vacuum branch, the metric is Schwarzschild and the linear vacuum tensor perturbation equations retain the GR form (scalar stress and coupling variations are at least quadratic in the scalar disturbance). The circular null orbit radius is r_ph=3M and critical impact parameter b_ph=3 sqrt(3) M, obtained from r A'=2A with A=1-2M/r. Hence the static shadow size of that branch is unchanged. A fully scalarized branch need not have this geometry; its shadow shift cannot be calculated without a nonlinear metric and the specified observer/emission model.

Conditional stationary spherical bifurcate-horizon Wald entropy for the R2 action is

    S_W = k_B/(4 ell_P²) ∫_H sqrt(sigma) [1+2 f(phi) R^(2)] d²x
        = k_B pi (h²+4 f(phi_h))/ell_P².

Here R^(2)=2/h², and the constant topological offset is fixed by f(0)=0 in the action. This is consistent with the stationary EsGB literature. It reduces to the area law on the GR branch and is not a quantum microstate count or information-preservation proof.

[Spectral code](../research/r2-medium-01/spectrum.py) | [18 mode cases, seven mass crossings and illustrative time](../research/r2-medium-01/spectrum.json).

## 6. Validation and completion ledger

- [x] Extended root and parameter scans including alternate branches, finite-target extensions, exact controls, tolerance refinement; negative and inconclusive results preserved.
- [x] Regular-centre convergence theorem under t Delta !=0; symbolic and independent radial checks; exceptional roots identified as repeated roots (not classified).
- [x] Further nonextremal horizon polynomial, discriminant and numerical local validation.
- [x] Scalarization–curvature relationship including monotonicity and critical mass scan.
- [x] Conditional linear instability growth estimates, GR-branch imaging result and stationary geometric entropy; no nonlinear observation fit.

The new regression suite has 13 local test methods covering centre, horizon, scan and spectral calculations. The older easy suite is retained and rerun. CI configuration is extended but remote execution is separately reported by GitHub; local test passes alone do not establish remote CI status.

From repository root, install requirements and reproduce:

    python -m pip install -r research/r2-medium-01/requirements.txt
    python research/r2-medium-01/centre_analytic.py
    python research/r2-medium-01/horizon.py
    python research/r2-medium-01/scan.py
    python research/r2-medium-01/extend.py
    python research/r2-medium-01/extend_far.py
    python research/r2-medium-01/spectrum.py
    python research/r2-medium-01/test_medium.py

Versions: NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0. Grid and spectral computations are estimates with explicit numerical limits; they are not interval-certified. [Local test output](../research/r2-medium-01/test-results.txt).

**Next (Hard):** Global nontrivial centre-to-exterior boundary problem or horizon-penetrating collapse, curved-background principal symbol and stability, and derived NST/STT/JAR dynamics. Extra Hard remains the fundamental RHYAS primitive, rigorous physical singularity resolution, quantum information dynamics and independent validation. The singular phi=0 GR branch is still exact R2; neither the local existence proof nor these numerical results rule out singularities.

References:
- F. Rong, *The Briot–Bouquet systems and the center families for holomorphic dynamical systems*, Advances in Mathematics 245, 237–249 (2013), Proposition 2.1, https://arxiv.org/abs/1307.3823 .
- C. F. B. Macedo et al., *Self-interactions and Spontaneous Black Hole Scalarization*, Phys. Rev. D 99, 104041 (2019), https://arxiv.org/abs/1903.06784 (context for mass-dependence and self-interactions, not a derivation of RHYAS).
- EsGB stationary Wald entropy formula, Phys. Rev. D 100, 104061 (2019), Eq. II.10, https://doi.org/10.1103/PhysRevD.100.104061 ; also *Black-hole solutions with scalar hair in Einstein-scalar-Gauss-Bonnet theories*, https://inspirehep.net/files/55aaa76bcbb9f93010738fbf2c8cb2db , Eq. 48.
