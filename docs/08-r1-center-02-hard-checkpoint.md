# RHYAS R1-CENTER-02 — Hard-phase mathematical audit

Date: 2026-12-30. Scope: static, spherically symmetric vacuum candidate R1, not a completed fundamental RHYAS theory. All variables below are in Planck units unless specified. To restore dimensions use x=(r/ell_P)^2, u=ell_P^2 a_2, v=ell_P^2 b_2, etc. We use metric signature (-,+,+,+), R^i_{jkl}=∂_k Γ^i_{lj}-∂_l Γ^i_{kj}+Γ^i_{km}Γ^m_{lj}-Γ^i_{lm}Γ^m_{kj}, and R_jl=R^i_{jil}. The constant overall factor in the vacuum action is irrelevant.

## 1. Independent formulation and invariant

The action is S=∫sqrt(-g)[R+F(K)] d^4x, where K=R_abcd R^abcd and F(K)=alpha K/(1+beta K). The static areal-radius metric is ds²=-A dt²+dr²/B+r² dΩ². Independently vary A and B, using compactly supported variations in r>0. With

    X = BA''/(2A) - B(A')²/(4A²) + A'B'/(4A)
    Y = BA'/(2rA),  Z = -B'/(2r),  W = (1-B)/r²
    K = 4(X²+2Y²+2Z²+W²)
    R = -2X-4Y+4Z+2W

the reduced radial Lagrangian (after the EH boundary term) is

    L = 2 sqrt(A/B)(1-B-rB') + r² sqrt(A/B) F(K).

Instead of expanding the radial Euler expressions directly, set x=r², A=1+x a(x), B=1+x b(x), D=x d/dx (in this section D denotes a differential operator). Set U=(1+D)a, V=(1+D)b, T=(1+3D+2D²)a. Then

    X = (B/A)T - x B U²/A² + x U V/A
    Y = B U/A, Z=-V, W=-b
    h = sqrt(A/B)[-2(b+2V)+F(K)].

The transformed action is proportional to ∫x^(1/2) h dx. Integration by parts yields the adjoint D†=-D-3/2. Treat (a,Da,D²a,b,Db) as independent arguments of h for partial differentiation. The Euler equations are exactly

    E_a = h_a + D† h_Da + (D†)² h_D²a = 0
    E_b = h_b + D† h_Db = 0.

These coincide with the archived radial Euler residuals E_A,E_B expressed in x. In particular they are not equations obtained by imposing A=B. At x=0 and (a,b)=(u,v), all positive-order D-jets vanish and E_a(0)=E_b(0)=0 for any finite u,v with 1+12 beta(u²+v²) ≠ 0. For example the curvature-gradient contributions in E_a at x=0 are proportional to 24u-3/2·40u+9/4·16u=0; E_b gives -6+24v F_K-3/2(-4+16v F_K)=0.

## 2. All-order recurrence: closed form

Expand a=u+sum_{n>=1} c_n x^n and b=v+sum_{n>=1} d_n x^n. Define

    Q = 1+12 beta(u²+v²);
    S = 4 beta u² + 20 beta v² - 1.

For each n>=1 the highest new pair enters linearly, with coefficient matrix M_n. To calculate it independently, at x=0 use h_0=-6b-4Db+F(K_0jet), where K_0jet=4[(a+3Da+2D²a)²+2(a+Da)²+2(b+Db)²+b²]. Let H be the Hessian of h_0 with respect to (a,Da,D²a,b,Db) at (u,0,0,v,0). If P(z) maps (c,d) to (c,zc,z²c,d,zd), then

    M_n = P(-n-3/2)^T H P(n)
        = alpha/Q³ [
          -8 n(n+1)(2n+1)(2n+3)(4 beta u²-12 beta v²-1),
          -128 beta n u v(2n+1)(2n+3);
          256 beta n u v(n+1)(2n+3),
          -8 n(2n+3)(12 beta u²-20 beta v²+1)
          ].

    det M_n = 64 alpha² n²(n+1)(2n+1)(2n+3)² S / Q^5.

All lower-order contributions form the known source C_n. Thus M_n(c_n,d_n)^T=-C_n. This is an exact all-order result, not a pattern extrapolation. The n=1 and n=2 matrices agree with the November R1-CENTER-01 document. For n=3 (r^6 Euler residual, metric terms r^8):

    M_3 = alpha/Q³ [
       -6048(4 beta u²-12 beta v²-1), -24192 beta u v;
        27648 beta u v, -216(12 beta u²-20 beta v²+1)
    ];
    det M_3 = 1306368 alpha² S/Q^5.

For n>0, alpha≠0 and Q≠0, S=0 is the sole recurrence degeneracy. If S≠0, fixed u,v give a unique formal series at every order; u and v themselves are free local parameters.

## 3. Corrected numerical example and new orders

Exact rational arithmetic in the transformed action gives the following coefficients for alpha=beta=1, u=v=-1/10. The n=1 pair matches R1-CENTER-01. The n=2 values do not: substituting the archived rounded values (-0.00098537674,-0.00526619191) gives an r^4 residual E_a≈0.0299999976102 (E_b≈-1.20e-10). This is not rounding error. The corrected values below cancel both residuals exactly at their corresponding orders.

| n | Metric power | c_n | d_n |
|---:|---:|---:|---:|
| 1 | r^4 | -7147/1900000 | -90869/4750000 |
| 2 | r^6 | -1834002371101/1800487500000000 | -3181386161927/600162500000000 |
| 3 | r^8 | -201444011187998198279/584978388750000000000000 | -346237555943083896869/146244597187500000000000 |
| 4 | r^10 | -1125418282727162786982641117/7391201941856250000000000000000 | -180952867476533860028628311447/135505368934031250000000000000000 |

For reference the corrected r^6 metric coefficients are -0.0010186143314524537 and -0.005300874616336409. K(0)=0.24 in Planck units. Each order n=1..4 is substituted back into the independently generated Euler equations and both residuals asserted to be zero exactly. This supplies local initial data only.

## 4. Exceptional surface: general parameter test

Assume real alpha>0,beta>0. On S=0, v=0 gives an inconsistent first equation (E_a coefficient 9 alpha u²/4). For v≠0, write t=u/v. The first-order compatibility condition from the left null direction is

    alpha v A7(t)=B6(t), beta v²=1/[4(t²+5)]
    A7=(t²+5) H(t), H=3t^5+t^4+13t³-9t²+14t+2
    B6=4(3t+1)(t²+2)².

A7 and B6 have no common root. Thus A7=0 or B6=0 is excluded for nonzero alpha,v. Rescale x to y=v x for algebraic purposes (even if v<0); the normalized parameters are alpha'=alpha v=B6/A7, beta'=beta v². Write A=1+t y+p y²+..., B=1+y+q y²+... . The first order equation is

    p = (t q)/4 - (t-1)(3t^6+t^5-8t^4-t³-101t²-30t-2)/
                      [20(3t+1)(t²+5)].

At the next order the normalized left-null residual is a quadratic A_q q²+B_q q+C_q. The program exceptional.py computes all three coefficients exactly as rational functions of t; its discriminant simplifies to

    Delta(t) = -P14(t)/(25 H(t)²)
    P14 = 5589t^14 -162t^13 +28620t^12 +32463t^11
          -42447t^10 +286755t^9 -239917t^8 +390537t^7
          +81142t^6 -925389t^5 -50511t^4 +268896t³
          +76588t² -45468t +3704.

The leading quadratic coefficient is 3(3t+1)(t²+5)(9t²+34)/(4H), nonzero on this domain. A necessary and sufficient condition for a real solution of the first two recurrence orders is therefore Delta>=0 along with first-order compatibility and the stated domain. No assertion about all higher orders follows at a degenerate centre.

For alpha=beta=1, exact Sturm/root isolation of A7²-4(t²+5) B6² gives the four real ratios -7.55178854874673, -0.502543383382150, -0.273152283369135, 7.70878537454282. Rational isolating intervals of width at most 10^-30 contain no zero or pole of Delta and its sign is negative in each interval. This independently confirms the earlier exclusion for that parameter pair, despite the earlier incorrect generic numerical example.

**The exclusion does not generalize to every positive alpha,beta.** Example: alpha=1,beta=1/24,u=v=1. Here S=0 and second-order compatibility is 3q(43q-4)/4=0. The q=0 branch is in fact the exact maximally symmetric metric A=B=1+r². Its R=-12,K=24 and F=12, F_K=1/4; R+2F-2KF_K=0, and the derivative term in the covariant field equation vanishes. It is an anti-de Sitter vacuum, not an asymptotically flat black hole. This disproves a universal exceptional-surface exclusion without claiming an NST solution.

## 5. Covariant equations and angular consistency

For fixed conventions use the covariant vacuum Euler tensor (cf. Padmanabhan 2011, <https://arxiv.org/abs/1109.3846>):

    E_ab = G_ab + 2 F_K R_a{}^{cde} R_bcde
           -4 ∇^c ∇^d(F_K R_acdb) - (1/2) g_ab F.

For compactly supported variations of A,B at any r>0 in a static patch where A,B>0, the covariant variation reduces exactly as follows. V=r² sqrt(A/B); δg^{tt}=δA/A² and δg^{rr}=δB. Hence the radial functional residuals satisfy

    E_A = -V E^t_t/A,   E_B = V E^r_r/B.

These follow directly from varying the full action before restricting the variations and independently from substituting the metric into the action then varying; the discarded boundary terms vanish for these variations. Spherical and static reflection symmetries enforce diagonality and E^theta_theta=E^phi_phi. Diffeomorphism invariance yields the off-shell identity

    (E^r_r)' + A'/(2A)(E^r_r-E^t_t) + (2/r)(E^r_r-E^theta_theta)=0.

Equivalently E^theta_theta=E^r_r+(r/2)[(E^r_r)'+A'/(2A)(E^r_r-E^t_t)]. The angular equation therefore follows identically from both radial equations on the open static patch; it extends by continuity to the regular centre. This is a check on all three independent-looking components, not an omitted equation. Horizon continuation is a separate problem.

Independent direct coordinate-component evaluation (tensor_check.py) constructs the Riemann components, evaluates both covariant derivatives including all connection terms, computes the mixed E components, and compares to a separately differentiated radial Lagrangian and the conservation identity at two off-shell metrics points. At 45-digit precision the errors were below 6e-44, including angular symmetry and divergence. This numerical check complements the variational identity; it does not constitute independent expert peer review.

## 6. Local convergence theorem for generic centres

The formal series can be promoted to a local analytic solution rather than just a list of coefficients. Assume alpha≠0, Q≠0, S≠0 (in the positive-parameter domain Q>0). In the transformed variables h is analytic near (x,a,Da,D²a,b,Db)=(0,u,0,0,v,0), choosing the analytic square root with value 1.

Use the seven unknowns Y=(a,Da,D²a,D³a,b,Db,D²b). Consider the two equations E_a=0 and D E_b=0. The highest unknowns D^4 a and D³b appear linearly with coefficient block

    [h_{D²a,D²a}, h_{D²a,Db};
     -h_{Db,D²a}, -h_{Db,Db}].

Here the block at x=0 has determinant +512 alpha² S/Q^5 (the Hessian principal minor itself has determinant -512 alpha² S/Q^5). This follows by differentiating the h expressions; terms involving derivatives of the coefficients multiply lower jets only. By invertibility and analyticity, solve these two equations for the highest jets analytically near the initial point. Together with the differentiation relations this defines a first-order system D Y=f(x,Y). At Y0=(u,0,0,0,v,0,0), f(0,Y0)=0, since E_a(0)=E_b(0)=0 and all D-jets vanish.

A positive-integer eigenvalue n of the Jacobian ∂_Y f(0,Y0) would produce a nonzero linearized mode of exponent n. The differentiation relations force its components to be (c,nc,n²c,n³c,d,nd,n²d); the two field equations then require M_n(c,d)=0 and n times its second row. Since n>=1 and det M_n≠0, no such mode exists. Translate by Y0 and apply the analytic Briot–Bouquet system theorem (F. Rong, *The Briot–Bouquet systems and the center families for holomorphic dynamical systems*, Adv. Math. 245 (2013), Prop. 2.1, <https://arxiv.org/abs/1307.3823>): there is a unique holomorphic solution near x=0 with the prescribed initial values. The coefficients are real by conjugation and uniqueness.

Finally D E_b=0 implies E_b is constant for x≠0. Analyticity and E_b(0)=0 force that constant to vanish. Thus the constructed solution satisfies the undifferentiated equations. It agrees with the unique formal series of Section 2 and converges in some nonzero neighbourhood of x=0. Returning to r, A and B are analytic even functions, A(0)=B(0)=1, and curvature scalars are bounded locally. In Cartesian spatial coordinates the apparent spherical-origin coordinate defect is removable because B=1+O(r²). This is a conditional local existence and uniqueness result for the candidate model, for each fixed nondegenerate pair (u,v). The proof does not give the convergence radius, a global continuation, horizon crossing, asymptotically flat matching, stability, or an NST trigger. It expressly excludes the degenerate surface, except for the separate exact branch above.

## 7. Scope and next checkpoint

The six Hard items are addressed: independent centre verification, general exceptional compatibility with explicit counterexample and parameter-specific exclusion, next and all recurrence orders, covariant comparison, angular consistency, and generic local analytic convergence. Full classification/convergence on the exceptional surface at every higher order remains open. The global boundary-value problem belongs to Extra Hard. There is still no proof of a globally regular black hole, no dynamically selected NST, and no derived STT/JAR transition or entropy model. The foundational question 1 RHYAS = ? also remains open; R1 is a continuum candidate action.

## Reproduction

From the repository root, install SymPy and mpmath (see research/r1-center-02/requirements.txt), then run:

    python research/r1-center-02/derive.py
    python research/r1-center-02/series_check.py
    python research/r1-center-02/exceptional.py
    python research/r1-center-02/tensor_check.py

The scripts were executed successfully with SymPy 1.14.0. Reproduction is mathematical verification of the stated candidate model; peer review is still required for publication-level claims.
