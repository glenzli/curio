# Appendix AM: Hörmander's Basic Estimate and the Closed-Range Argument

## AM.0 Aim

Appendix AH takes Hörmander's $L^2$ estimate as an input. Here a Bochner–Kodaira identity gives the basic estimate, from which a closed-range argument yields solutions of $\bar\partial$.

The Kähler identities, elliptic regularity, and boundary regularization remain analytic inputs. We prove the functional-analytic passage from the basic estimate to a solution operator.

## AM.1 The Weighted Hilbert Complex

Let $X$ be a complete Kähler manifold and let $\varphi\in C^\infty(X,\mathbb R)$. Define the weighted inner product

$$
\langle \alpha,\beta\rangle_\varphi
=\int_X \langle\alpha,\beta\rangle e^{-\varphi}dV.
$$

and let

$$
L^2_{0,q}(X,\varphi)
$$

be the Hilbert space of $(0,q)$-forms. Let

$$
T_q=\bar\partial:L^2_{0,q}(X,\varphi)\to L^2_{0,q+1}(X,\varphi)
$$

be the maximal closed extension and let $T_q^\ast$ be the Hilbert space adjoint.

**Definition AM.1.** The weighted $\bar\partial$-Laplacian is

$$
\Box_{\varphi,q}=T_{q-1}T_{q-1}^\ast+T_q^\ast T_q.
$$

## AM.2 The Basic Bochner–Kodaira Estimate

**Input theorem AM.2 (Bochner–Kodaira–Nakano identity).** The isomorphism $K_X\otimes K_X^\vee\cong\mathcal O_X$ identifies a smooth compactly supported $(0,q)$-form $u$ isometrically with a $K_X^\vee$-valued $(n,q)$-form $v$. Give $K_X^\vee$ the induced metric multiplied by $e^{-\varphi}$. Write $D'$ for the $(1,0)$-part of its Chern connection and $\Theta(K_X^\vee)$ for the curvature before weighting. Then

$$
\|T_qu\|_\varphi^2+\|T_{q-1}^\ast u\|_\varphi^2
=
\|(D')^*v\|_\varphi^2+
\langle [i\Theta(K_X^\vee)+i\partial\bar\partial\varphi,\Lambda]v,v\rangle_\varphi.
$$

If

$$
i\Theta(K_X^\vee)+i\partial\bar\partial\varphi\ge c\omega,\qquad c>0,
$$

then for $q>0$ diagonalizing curvature gives the commutator eigenvalue on a basis element of type $(n,q)$ as the sum of the $q$ corresponding curvature eigenvalues. Hence

$$
\langle [i\Theta(K_X^\vee)+i\partial\bar\partial\varphi,\Lambda]v,v\rangle_\varphi
\ge cq\|u\|_\varphi^2.
$$

For the flat metric on a Euclidean polydisk or $\mathbb C^n$, $\Theta(K_X^\vee)=0$.
[Demailly, the Bochner–Kodaira–Nakano curvature term](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/hodge-ams.pdf#page=80)

**Corollary AM.3 (basic estimate).** Under the positivity assumption of AM.2, for $q>0$ and smooth compactly supported $u$,

$$
\|u\|_\varphi^2
\le
\frac1{cq}\left(\|T_qu\|_\varphi^2+\|T_{q-1}^\ast u\|_\varphi^2\right).
$$

If $X$ is complete, the estimate extends to

$$
u\in\operatorname{Dom}(T_q)\cap\operatorname{Dom}(T_{q-1}^\ast).
$$

**Proof.** The first bound follows directly from AM.2. Completeness permits approximation in the graph norm by Friedrichs mollifiers and an exhaustion by cutoffs. The estimate passes to the limit. The approximation theorem is an analytic input for complete Kähler manifolds.

## AM.3 Closed Range and Solving the Equation

The following propositions are functional analysis of Hilbert complexes.

**Proposition AM.4 (closed-range criterion).** Let $T:H_0\to H_1$ be a closed densely defined operator. If a constant $C>0$ satisfies

$$
\|v\|_{H_1}\le C\|T^\ast v\|_{H_0}
$$

for all

$$
v\in\operatorname{Dom}(T^\ast)\cap(\ker T^\ast)^\perp
$$

then $\operatorname{im}T$ is closed and

$$
\operatorname{im}T=(\ker T^\ast)^\perp.
$$

In a complex $H_0\xrightarrow{T}H_1\xrightarrow{S}H_2$, if $\ker S\subset\overline{\operatorname{im}T}$, then $\operatorname{im}T=\ker S$.

**Proof.** The Hahn–Banach argument in AM.5 places every element of $(\ker T^\ast)^\perp$ in $\operatorname{im}T$. The opposite inclusion follows from adjointness, so the image is closed. If $ST=0$, the image lies in $\ker S$, and the given reverse inclusion yields the last equality.

**Proposition AM.5 (Hahn–Banach solution operator).** Let $T:H_0\to H_1$ be closed and densely defined. If for every $v\in\operatorname{Dom}(T^\ast)\cap(\ker T^\ast)^\perp$,

$$
\|v\|\le C\|T^\ast v\|,
$$

then for each $f\in(\ker T^\ast)^\perp$ there is $u\in H_0$ with

$$
Tu=f,\qquad \|u\|\le C\|f\|.
$$

**Proof.** Use inner products linear in the first variable. On $\operatorname{im}T^\ast$ define a conjugate-linear functional

$$
\lambda(T^\ast v)=\langle f,v\rangle.
$$

It is well-defined because $T^\ast v=0$ implies $v\in\ker T^\ast$ and $f\perp\ker T^\ast$. For arbitrary $v\in\operatorname{Dom}(T^\ast)$, project onto $(\ker T^\ast)^\perp$ to obtain $v_0$. The subtracted component belongs to $\ker T^\ast$, so $v_0$ is still in the domain. The projection preserves $T^\ast v$ and $\langle f,v\rangle$, and the estimate gives

$$
|\lambda(T^\ast v)|\le \|f\|\|v_0\|\le C\|f\|\|T^\ast v\|.
$$

Apply Hahn–Banach to the conjugate of $\lambda$, then use Riesz representation to find $u\in H_0$ with $\|u\|\le C\|f\|$ and

$$
\langle u,T^\ast v\rangle=\langle f,v\rangle
$$

for every $v\in\operatorname{Dom}(T^\ast)$. By the definition of the adjoint, $u\in\operatorname{Dom}(T^{\ast\ast})$ and $T^{\ast\ast}u=f$. The operator $T$ is densely defined and closed, so $T^{\ast\ast}=T$.

## AM.4 Solving $\bar\partial$ Using the Basic Estimate

**Theorem AM.6 (the basic estimate gives $\bar\partial$ solutions).** If AM.3 holds for degree-$q$ forms and

$$
f\in L^2_{0,q}(X,\varphi),\qquad \bar\partial f=0,\qquad q>0,
$$

then there exists

$$
u\in L^2_{0,q-1}(X,\varphi)
$$

satisfying

$$
\bar\partial u=f,\qquad
\|u\|_\varphi^2\le\frac1{cq}\|f\|_\varphi^2.
$$

**Proof.** In the complex

$$
L^2_{0,q-1}\xrightarrow{T_{q-1}}L^2_{0,q}\xrightarrow{T_q}L^2_{0,q+1}
$$

change the target of $T_{q-1}$ to the closed Hilbert subspace $Z^q=\ker T_q$. Its adjoint is the restriction of the original adjoint $T_{q-1}^*$ to $Z^q$. The basic estimate on

$$
v\in\operatorname{Dom}(T_q)\cap\operatorname{Dom}(T_{q-1}^\ast)\cap\ker T_q
$$

becomes

$$
\|v\|\le(cq)^{-1/2}\|T_{q-1}^\ast v\|.
$$

so the restricted adjoint has zero kernel. Every $f\in Z^q$ satisfies the orthogonality condition in AM.5. This gives $T_{q-1}u=f$ with the stated norm bound.

## AM.5 From the Complete Case to Stein Domains

**Input theorem AM.7 (complete Kähler metrics and exhaustion).** A Stein manifold $X$ admits a complete Kähler metric and a strictly plurisubharmonic exhaustion. Boundary regularization gives estimates of the same kind on relatively compact strongly pseudoconvex subdomains, which can increase to exhaust $X$.

**Corollary AM.8 (the analytic step in Hörmander vanishing on Stein manifolds).** Under AM.7, choose a weight satisfying the curvature bound of AM.2 and let $q>0$. Every weighted $L^2$ $\bar\partial$-closed $(0,q)$-form has a preimage in the weighted $L^2$ space. If the right-hand side is smooth, its minimum-norm preimage is smooth.

**Proof.** Apply AM.6 with a complete metric. Subtract the orthogonal projection of any preimage onto $\ker T_{q-1}$ to get the minimum-norm preimage $u$. Since $\operatorname{im}T_{q-2}\subseteq\ker T_{q-1}$, we have $T_{q-2}^*u=0$, with this term taken as zero if $q=1$. Consequently $\Box_{\varphi,q-1}u=T_{q-1}^*f$ in the sense of distributions. If the right-hand side is smooth, elliptic regularity makes $u$ smooth.

## Exercises

1. For a densely defined Hilbert space operator $T$, prove $\overline{\operatorname{im}T}=(\ker T^\ast)^\perp$.
2. Check that $\lambda$ in AM.5 is well-defined.
3. Explain the role of completeness in the graph-norm approximation used in AM.3.
4. For $X=\mathbb C$, take the flat Kähler form $\omega=i\,dz\wedge d\bar z$ and the weight $\varphi=|z|^2$. Give the positive term of the basic estimate for $q=1$.
