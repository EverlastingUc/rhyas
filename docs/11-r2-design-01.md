# RHYAS R2-DESIGN-01 — scalar–Gauss–Bonnet candidate and validation

Date: 2026-12-31 (Asia/Kolkata). Status: **candidate defined, flat-background spectrum and static equations checked, local formal core and scalarization threshold established; globally regular black hole not established.** R2 is a new research branch of the RHYAS program, not a claim of a new fundamental physical law. R1 remains archived with its negative stability result.

## 1. Design decision and assumptions

R1's non-topological term linear in the Kretschmann scalar introduces an unavoidable massive spin-2 ghost when R1 is read as an exact ordinary local metric theory. Merely replacing it by a function starting at K² avoids that particular flat-background pole but leaves higher-order nonlinear metric equations and possible curved-background pathologies. R2 instead introduces a real, dimensionless classical scalar field phi and uses the known four-dimensional Einstein–scalar–Gauss–Bonnet (EsGB) class:

    S = (1/16 pi G_N) ∫ d^4x sqrt(-g) [R - (1/2)(∇phi)^2 - V(phi) + f(phi) G_B]
    G_B = R_abcd R^abcd - 4 R_ab R^ab + R²
    f(phi) = eta ell_P² [1 - exp(-phi²/2)]
    V(phi) = (1/2) m² phi² + (g/4) phi⁴
    eta > 0, m² >= 0, g >= 0.

Use signature (-,+,+,+), c=hbar=1, and the prior R1 curvature convention. Here eta is dimensionless, f has units L², V,m²,g have units L^-2, and G_B has units L^-4. The symbols G_N and G_B distinguish Newton's constant and Gauss–Bonnet curvature. The numerical examples set ell_P=1. This coupling is chosen to saturate in phi, not in spacetime curvature. A saturating f or finite scalar potential does not imply any upper bound on K. No parameters have been observationally fitted.

This is an adaptation of established EsGB scalarization research, not an assertion of originality for EsGB, exponential couplings, or scalarization. The RHYAS-specific proposal is to investigate whether its curvature-sensitive scalar can provide a dynamically consistent precursor for the hypothesized NST. Keeping all fields regular (not just the metric) is a required design gate. Published particlelike EsGB examples with a divergent central scalar do not automatically satisfy this gate.

## 2. What R2 repairs and what it does not

In four dimensions the integral of G_B with constant coefficient varies only by a boundary term. The metric variation of f(phi) G_B instead contains contractions of the divergence-free double-dual curvature with the Hessian of f; derivatives above second order cancel. The scalar equation is

    Box phi = V_phi - f_phi G_B.

Around flat metric and phi=0, f=eta ell_P² phi²/2+O(phi⁴) and G_B=O(h²). Thus the coupling first appears at order four in simultaneous small h and phi, and the quadratic action consists of the Einstein massless spin-2 action and a positive-sign canonical scalar with mass squared m². There are two tensor polarizations and one scalar polarization at this vacuum, with ordinary dispersion omega²=k² for the tensor and omega²=k²+m² for the scalar. For m² >=0 this vacuum has no scalar tachyon and no R1-type additional massive spin-2 pole. The scalar kinetic normalization is positive since G_N>0. This is a *linear flat-background* result only. Second order does not by itself establish hyperbolicity, positive kinetic matrices, causal characteristic cones, or nonlinear stability on arbitrary curved solutions. These are separate gates; EsGB can lose hyperbolicity in strong-field regimes (see Ripley–Pretorius and East–Ripley below).

At phi=0, V=V_phi=f=f_phi=0 identically. Every vacuum GR metric with this constant scalar, including Schwarzschild and Kerr, is an exact R2 solution. This resolves the R1 exact-Schwarzschild obstruction but also means the singular GR black-hole branch survives. R2 neither eliminates that mathematical solution nor establishes that realistic collapse must or must not approach it.

## 3. Curvature-triggered scalar mode and independent numerical onset calculation

For a given curved background with phi=0, the linear scalar mode has local effective mass squared

    m_eff² = m² - eta ell_P² G_B.

For Schwarzschild with M=G_N M_physical/c² in length units and N=1-2M/r, G_B=48 M²/r⁶. For phi=u(r) Y_lm exp(-i omega t)/r and dr*/dr=1/N, the radial spectral operator is

    -d²u/dr*² + U_l u = omega² u
    U_l = N [l(l+1)/r² + 2M/r³ + m² - 48 eta ell_P² M²/r⁶].

A pointwise negative m_eff² is only a possible instability indicator; it is not a sufficient global instability condition. A sufficient condition excluding exponentially growing scalar modes outside Schwarzschild is U_l >=0 everywhere. With q=eta ell_P²/M² and mu=mM, this follows for q <= 1/3 + 4 mu²/3 (for l=0, hence all l). This bound is sufficient, not the actual threshold.

At the marginal static l=0 mode let z=2M/r, 0<z<=1, psi(z)=phi(r). The zero-frequency equation is

    -[(1-z) psi_z]_z + 4 mu²/z⁴ psi = 3 q z² psi,

with asymptotic decay at z=0 and finite regular horizon value at z=1. The horizon condition is psi_z(1)=(3q-4mu²) psi(1); for the linear massless shooting normalization psi(1)=1. The variational quotient is

    q[psi] = [∫_0^1 ((1-z) psi_z² + 4mu² psi²/z⁴) dz] / [∫_0^1 3z² psi² dz].

The minimum gives the first scalar zero-mode threshold. For mu=0 the test psi=z gives q <= 5/6. A piecewise-linear Galerkin spectral calculation with horizon natural boundary and a completely independent ODE shooting calculation yield:

| mu | q (first threshold estimate) |
|---:|---:|
| 0 | 0.7256128493 (shooting), 0.7256128886 (2048 elements) |
| 0.05 | 0.784559 |
| 0.10 | 0.859276 |
| 0.25 | 1.144565 |
| 0.50 | 1.779620 |
| 1.00 | 3.577318 |

The massless shooting endpoint residual is 2.03e-16. The 2048-element result differs from shooting by 3.93e-8. Massive calculations use a far-boundary cutoff z0=0.005, checked at z0=0.0025 and multiple mesh sizes; their finite-mesh values are numerical estimates, not rigorous error intervals. The operator and the variational crossing are the l=0 lowest-mode calculation; angular momentum adds a positive potential. In the convention f=eta_lit phi²/8, matching the quadratic coefficient gives eta_lit/M²=4q ≈ 2.90245. It is consistent with established scalarization physics, not a new empirical result.

For m=0 the onset mass is M_crit=ell_P sqrt(eta/q_crit). With eta=1 it is about 1.174 ell_P in geometric units, or 1.174 Planck masses (classical extrapolation into a regime without demonstrated EFT control). At the marginal Schwarzschild horizon chi_h=ell_P^4 K_h=3q_crit²/(4eta²)≈0.394886/eta². Neither this number nor m_eff²=0 is a universal NST threshold, since the mode is an exterior spectral condition depending on the parameters and background. At fixed positive G_B the local effective scalar potential V-f G_B has near-phi=0 quartic coefficient g/4+eta ell_P² G_B/8, positive if either term is positive; this suggests a saturation mechanism in the scalar sector only, not a proof of nonlinear metric stability or a BH-to-WH bounce.

## 4. Exact static spherical reduction

Let ds²=-A(r)dt²+dr²/B(r)+r²dΩ², A,B>0 in an ordinary static patch, and phi=phi(r). Up to angular/time constants and radial boundary terms the action reduces to

    L = sqrt(A/B) [2(1-B-r B') - r²(B phi'²/2 + V)]
        -4 f_phi phi' sqrt(B/A)(B-1) A'.

Indeed r² sqrt(A/B) G_B = 4 [sqrt(B/A)(B-1) A']'. Variations with respect to A,B,phi are sufficient for ordinary static spherical solutions away from coordinate degeneracy (the angular equation follows from the diffeomorphism identity for a solution of the radial and scalar equations). Define y=phi', H=A'/A, D=r-2(3B-1) f_phi y. The following are the normalized Euler equations, verified exactly by symbolic variation of L:

    E_A = 1-B-r²(B y²/4+V/2)-D B'
          +4B(B-1)(f_phiphi y²+f_phi y') = 0
    E_B = B-1+r²(V/2-B y²/4)+B H D = 0
    E_phi = r² B y' + [2r B+r²(B'+B H)/2] y-r² V_phi
          +4B f_phi [(B-1)(H'+H²/2)+(3B-1)B'H/(2B)] = 0.

On an ordinary branch where B D !=0 the constraint determines H=[1-B+r²(B y²/4-V/2)]/(B D). Differentiate it by the chain rule and substitute into E_phi. Together E_A,E_phi are a 2x2 linear system for B', y'; integrate phi'=y and (ln A)'=H. This is a static IVP normal form, not a dynamical principal symbol. A singular constraint denominator or ill-conditioned matrix does not, by itself, establish a physical singularity or the loss of time-evolution hyperbolicity. The symbolic script also verifies the curvature formula on Schwarzschild and de Sitter and compares the normal-form derivatives with independently substituted reduced Euler equations (maximum residual 1.39e-17 at one off-centre test).

## 5. Smooth-centre conditions and formal all-order continuation

Normalize A(0)=1 by a time rescaling. A regular analytic spherical centre requires even series

    A=1+a r²+..., B=1+b r²+..., phi=p0+c r²+....

Let F=f_phi(p0), V0=V(p0), V1=V_phi(p0). The leading field equations at order r² are exactly

    -V0/2+24 b c F-3b=0
    V0/2-16 a c F+2a+b=0
    -V1+24 a b F+6c=0.

The central Kretschmann curvature is K(0)=12(a²+b²), finite for finite coefficients. With t=1-8 F c, ordinary roots t!=0 obey

    b=-V0/(6t), a=V0(1-3t)/(12t²), c=(V1-24 a b F)/6
    -3 t^4/4 + (3/4 - F V1)t³ + V0² F² t - V0² F²/3=0.

If F=0 the direct equations give a=b=-V0/6 and c=V1/6. For the selected nonnegative potential, t=0 would require V0=0, then V1=0, b=0, c=0, contradicting t=0 for finite F. This rules out the t=0 finite-coefficient branch for this potential. The numerical prototype uses a real ordinary root closest to t=1; this is a stated branch-selection heuristic, not a classification of all roots.

Higher even coefficients a_n,b_n,c_n at r^(2n), n>=2, enter the r^(2n) Euler coefficients linearly with matrix

    [ 0                 -(2n+1)t           8n(2n+1)bF ]
    [ 2nt                1                 -16naF      ]
    [ 8n(2n+1)bF         8(2n+1)aF          2n(2n+1)   ]

and an inhomogeneous vector built exclusively from lower jets. The determinant is

    4 n² (2n+1)² [t² +64 ab F² t -16 b² F²].

This follows by collecting the leading perturbations of the exact Euler equations; the code directly checks n=2 and n=3 using symbolic series substitution. Consequently nonexceptional centre roots uniquely determine the higher *formal* Taylor jets (once p0 and the time normalization are set). A formal recurrence is not a convergence theorem; convergence and exceptional-root classification remain open.

For the strictly zero-potential model V identically 0, a finite smooth analytic centre forces a=b=c=0 from the leading equations (the t=0 case is inconsistent). Then t=1 and the recurrence determinant never vanishes, and all higher jets vanish by induction because the constant field flat solution solves the equations exactly. Thus a nontrivial analytic static centre is excluded in that special V=0 model on its ordinary branch. A nonzero potential is essential for the nontrivial analytic core examined here. This is not a no-go for all EsGB configurations, nonanalytic fields, dynamical geometries, or other interactions.

Example with ell_P=1, p0=0.5, eta=1, m²=g=0.1:

    a=-0.00238673566343115
    b=-0.00243312986454143
    c= 0.01040641692788665
    t= 0.963265477176545
    K(0)=0.000139399536777810
    recurrence determinant factor =0.9279316418260061.

This is a nontrivial formal regular-centre solution, not yet a regular black hole.

## 6. Exact constant-scalar de Sitter core candidate

A constant phi=p0 permits a constant-curvature vacuum if V1=(2/3)F V0². The metric has A=B=1-V0 r²/6, R=2V0, G_B=K=2V0²/3; the metric dependence of f is topological because phi is constant. With V0>0 this is a de Sitter static patch admitting the familiar maximally extended de Sitter solution; its horizon is cosmological, not evidence of a black-hole exterior.

As an explicit dimensionless Planck-unit choice take p0=1, m²=g=1. Then V0=0.75, V1=2, eta=3V1/[2 exp(-1/2)V0²]=8.7931801104. The exact branch has A=B=1-r²/8, K=3/8 and constant scalar. The reduced equations have been checked symbolically for the entire constant-curvature patch. This establishes that a benign finite-curvature core geometry is compatible with one R2 parameter choice, but does not match it to Schwarzschild, show its stability, or prove a dynamically attained core. In particular the de Sitter example is neither asymptotically flat nor a regular black hole.

## 7. Necessary regular nonextremal horizon conditions

At an ordinary static exterior horizon r=h>0 assume A=a1 x(1+a_H x+...), B=b1 x+b2 x²+..., phi=phi_h+y_h x+c_H x²+..., x=r-h, a1,b1>0 and finite coefficients. Write F=f_phi(phi_h), V0=V(phi_h), V1=V_phi(phi_h). The leading constraint is

    b1 (h+2 F y_h) = 1-h² V0/2.

For h+2F y_h !=0, eliminating a_H and b2 using the order-x metric equations leaves the following necessary scalar condition:

    16 F² b1² y_h -4 F V0 h -4 F b1² h -8 F b1
    + V1 h³ - b1 h³ y_h = 0.

In the special zero-potential case V0=V1=0 this reduces to

    2 F h² y_h² + h³ y_h +12 F =0,
    y_h = (-h² ± sqrt(h⁴-96F²))/(4Fh)  (F!=0).

Thus h⁴>=96F² is necessary for a real finite slope in this nondegenerate zero-potential case, not sufficient for a regular global black-hole solution. For F=0 the unsolved conditions are used rather than the divided expression. The branch of the square root with the smooth F->0 limit yields y_h≈-12F/h³. Symbolic series substitution verifies these constraints and their zero-potential reduction. Extremal horizons, exceptional denominators, junctions to an inner static patch and dynamical horizon crossing are not covered. In particular the conditions do not provide an NST or JAR.

## 8. Nonlinear static scan and limitations

The initial value test starts a small radius r0 away from zero using the order-r² series, tracks A,B,phi,phi' and reconstructs K from orthonormal curvature. It stops at r=20, B=1e-5, a small normalized D, or when the row-scaled 2x2 static normal-form condition number reaches 1e6. Here r, eta, m²,g and K are given in Planck units. Seven runs:

| p0 | eta | m² | g | stop r | result |
|---:|---:|---:|---:|---:|---|
| 0 | 1 | .1 | .1 | 20 | exact flat control |
| .5 | 1 | .1 | .1 | 6.5580835628 | condition cutoff |
| .5 | 1 | .1 | .1 | 6.5580835629 | finer start/tolerance repeat, condition cutoff |
| .5 | 0 | .1 | .1 | 6.6523591703 | minimally coupled control, condition cutoff |
| .1 | 1 | .1 | .1 | 13.0069300133 | condition cutoff |
| .5 | 1 | 0 | .1 | 12.2026402592 | condition cutoff |
| .5 | 1 | 0 | 0 | 20 | constant scalar, exact flat control |

The repeated nontrivial sample starts at 0.005 then 0.0025 with tighter integration tolerance. Its final sample is approximately B=2.9448e-4, A=0.642859, phi=1.802477, K=0.399004; A does not approach zero within the sampled interval. The small B and conditioning stop can be consistent with a breakdown of the ordinary areal-radius static parametrization, not proof of a regular horizon or curvature singularity. No run crossed a horizon, matched a nonzero ADM-mass exterior, or reached a nontrivial globally regular geometry. This is a small IVP scan, not an exhaustive boundary-value search and not a proof of nonexistence.

## 9. NST / JAR implications and next gates

R2 supplies a physically motivated (classical) curvature-responsive field absent in R1 and a quantitative *exterior scalar instability onset* in a known geometry. Neither onset nor a finite-curvature centre establishes a dynamical NST. The exact singular Schwarzschild solution still exists in R2. A complete RHYAS mechanism would require:
1. Construct a nontrivial global solution or well-posed collapse evolution, including horizon-penetrating coordinates and both metric and scalar regularity; establish mass/asymptotic conditions. Explore the centre-root families and exceptional locus.
2. Compute the coupled tensor/scalar principal symbol, kinetic and gradient stability, and causal cones on actual strong-field backgrounds. Check perturbation spectra and nonlinear time evolution; the flat result is not enough.
3. Define an invariant transition criterion (possibly scalar and curvature dependent), causal structure and trapping-horizon evolution. A JAR/white-hole continuation requires a separate derivation, not an imposed label.
4. If the model is viewed as an EFT, identify the cutoff and domain of controlled approximation; Planck-scale classical results are otherwise only formal.
5. Introduce microscopic quantum degrees of freedom / state maps if needed for SByZ and information preservation; no derivation of a discrete RHYAS unit or unitary BH-WH map follows from this classical action.
6. Independent mathematical review and empirical tests with parameter bounds.

R2-DESIGN-01 verdict: **PASS for the stated flat linear spectrum gate, exact GR branch, reduced Euler checks and numerical scalar-onset benchmark; formal regular local jet construction and exact de Sitter example accomplished. Global regular black holes, curved-background stability, NST, JAR, and quantum claims remain unproven.** No claims that singularities cannot exist or that RHYAS is validated by religion, mythology, or observational data.

## Reproduction and references

From repository root:

    python -m pip install -r research/r2-design-01/requirements.txt
    cd research/r2-design-01
    python verify.py
    python threshold.py
    python static.py

Checked with Python, SymPy 1.14.0, NumPy 2.3.5 and SciPy 1.17.0. Machine-readable scans and symbolic output preserved. No independent scientist or empirical observation validated these results.

Background literature (known theory, not a claimed RHYAS discovery):

- H. O. Silva et al., *Spontaneous scalarization of black holes and compact stars from a Gauss-Bonnet coupling*, Phys. Rev. Lett. 120, 131104 (2018), https://arxiv.org/abs/1711.02080 .
- H. O. Silva et al., *Stability of scalarized black hole solutions in scalar-Gauss-Bonnet gravity*, Phys. Rev. D 99, 064011 (2019), https://arxiv.org/abs/1812.05590 .
- J. L. Ripley and F. Pretorius, *Scalarized Black Hole dynamics in Einstein dilaton Gauss-Bonnet Gravity*, Phys. Rev. D 101, 044015 (2020), https://arxiv.org/abs/1911.11027 .
- W. E. East and J. L. Ripley, *Dynamics of spontaneous black hole scalarization and mergers in Einstein-scalar-Gauss-Bonnet gravity*, Phys. Rev. Lett. 127, 101102 (2021), https://arxiv.org/abs/2105.08571 .
- B. Kleihaus, J. Kunz and P. Kanti, *Particle-like ultracompact objects in Einstein-scalar-Gauss-Bonnet theories*, Phys. Lett. B 804, 135401 (2020), https://arxiv.org/abs/1910.02121 .

## Follow-up: R2-MEDIUM-01 (31 December 2026)

The earlier open question of formal-centre convergence is resolved for the ordinary nondegenerate roots in [R2-MEDIUM-01](13-r2-medium-01.md), where a holomorphic local solution is established via an analytic Fuchsian system and nonresonance. Exceptional roots, general global matching, and curved-background stability are still open. See that report for the extended numerical scans and conditional spectral predictions.
