# Appendix AP: Localization and Compatibility of Pushforward in GRR

## AP.0 Aim

Appendix AK uses deformation to the normal cone to organize the proof of GRR. This appendix adds localization in $K$-theory and in Chow groups or cohomology, compatibility of the Chern character with boundary maps, and functoriality of proper pushforward.

We prove the formal compatibility statements. Deformation specialization, excess intersection, and the deeper construction of the Chern character remain inputs.

## AP.1 Localization Sequences

Let $i:Z\hookrightarrow X$ be a closed immersion and $j:U=X\setminus Z\hookrightarrow X$ its open complement.

**Input theorem AP.1 ($K$-theory localization).** For a Noetherian scheme, the localization sequence of perfect complexes has the segment

$$
K_1(U)\xrightarrow{\partial_K}K_0^Z(X)
\longrightarrow K_0(X)
\xrightarrow{j^\ast}K_0(U).
$$

Here $K_0^Z(X)$ is formed from perfect complexes that restrict to zero on $U$. The arrow to $K_0(X)$ forgets supports. For the Grothendieck group of coherent sheaves, pushforward from the closed subset and restriction to the open complement give the right exact sequence

$$
G_0(Z)\xrightarrow{i_\ast}G_0(X)\xrightarrow{j^\ast}G_0(U)\to0
$$

[Thomason–Trobaugh, Theorem 7.4](https://www.preschema.com/teaching/2020-ss/kdescent/refs/Thomason-Trobaugh%20-%20Higher%20algebraic%20K-theory%20of%20schemes.pdf#page=119) ·
[Weibel, Example V.6.11](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf#page=423)

**Input theorem AP.2 (localization in cohomology and Chow groups).** Ordinary Chow groups have the right exact sequence

$$
A_\ast(Z)\xrightarrow{i_\ast}A_\ast(X)
\xrightarrow{j^\ast}A_\ast(U)\to0
$$

Higher boundary maps require a higher Chow theory. For complex manifolds one can use the long exact sequence of cohomology with supports.

## AP.2 The Chern Character and Boundary Maps

**Input theorem AP.3 (localized Chern character).** On smooth $X$, the Riemann–Roch transformation is

$$
\tau_X:K_0(X)\to A_\ast(X)_\mathbb Q,
\qquad
\tau_X(E)=\operatorname{ch}(E)\operatorname{td}(T_X)\cap[X]
$$

For a bounded vector bundle complex exact on $U$, the localized Chern character gives a class with support acting into $A_*(Z)_\mathbb Q$. Forgetting supports gives the operation corresponding to the ordinary Chern character. The comparison in a deformation family uses results with supports of this kind.
[Fulton, §18](https://doi.org/10.1007/978-1-4612-1700-8)

**Proposition AP.4 (gluing over a closed subset and its open complement).** Let $\Delta:G_0(X)\to B$ be the difference of two formulas taking values in the same abelian group. If $\Delta\circ i_*=0$, then $\Delta$ factors uniquely through $j^*:G_0(X)\to G_0(U)$. If the induced homomorphism vanishes, the two formulas agree on $G_0(X)$.

**Proof.** By AP.1, $G_0(U)$ is the cokernel of $i_*$. The factorization and its uniqueness are the universal property of the cokernel. For a pushforward formula both sides take values in the target space's group. Localization on the source provides the factorization, and comparing the induced maps still requires a result for that target.

## AP.3 Functoriality of Proper Pushforward

**Proposition AP.5 (composition of $K$-theory pushforwards).** Suppose

$$
X\xrightarrow{f}Y\xrightarrow{g}Z
$$

are proper and $Rf_\ast$, $Rg_\ast$ preserve the specified categories of perfect complexes or bounded coherent complexes. Then

$$
R(g\circ f)_\ast=Rg_\ast Rf_\ast
$$

induces

$$
(g\circ f)_\ast=g_\ast f_\ast
$$

on $K_0$ or $G_0$.

**Proof.** Functoriality of the derived category gives composition of derived pushforward. Pushforward on the Grothendieck group is defined by

$$
[E]\mapsto\sum_i(-1)^i[R^if_\ast E]
$$

or by the class of $Rf_\ast$ of a perfect complex. Both definitions are compatible with additivity in triangles, so the derived functor isomorphism descends to equality on the $K$-group.

**Proposition AP.6 (composition of cohomological pushforwards).** For proper maps, the formula

$$
(g\circ f)_\ast=g_\ast f_\ast
$$

holds in Chow groups or in compactly supported cohomology when the corresponding Gysin pushforwards are defined.

**Proof.** On Chow groups, proper pushforward uses degrees of the function field extensions of closed subvarieties. These degrees multiply under composition. For cohomology the pushforward is defined using Poincaré duality or trace, and the composition law for the trace or counit gives the equality.

## AP.4 Proving GRR by Factorization

**Proposition AP.7 (factorization).** With the convention of AK.4 that a global relative projective embedding is given, a projective morphism of smooth complex algebraic varieties factors as

$$
X\xrightarrow{i}\mathbb P^N_Y\xrightarrow{p}Y,
$$

where $i$ is a regular closed immersion and $p$ is the projective space bundle projection.

**Proof.** Apply the factorization of Proposition AK.8. Its two factors have the types required in AP.8.
[Relative projective embedding](AK_deformation_to_normal_cone_and_grr_modules.md#ak4-factoring-projective-morphisms)

**Input theorem AP.8 (GRR for the basic factors).** Use GRR in the following two cases.

1. Projective bundle projections.
2. Regular closed immersions. For deformation to the normal cone and the comparison with supports, see AK.5–AK.7.

**Theorem AP.9 (composition step for GRR).** Under AP.5–AP.8, GRR holds for projective morphisms between smooth complex algebraic varieties.

**Proof.** By AP.7, express the map as a composite of two basic factors. Apply AP.8 to each factor. For $f:X\to Y$ and $g:Y\to Z$ which both satisfy GRR, use the transformation $\tau$ of AP.3 to obtain

$$
\begin{aligned}
\tau_Z((g\circ f)_*\alpha)
&=\tau_Z(g_* f_*\alpha)\\
&=g_*\tau_Y(f_*\alpha)\\
&=g_*f_*\tau_X(\alpha)\\
&=(g\circ f)_*\tau_X(\alpha).
\end{aligned}
$$

The first and last steps use AP.5 and AP.6, respectively. The middle steps apply GRR to $g$ and $f$. This proves GRR for the original map.

## AP.5 Applying GRR in Condensed or Analytic Geometry

When applying GRR in the condensed or analytic context of Volume III, specify the following.

1. The category giving the $K$-class, such as perfect complexes, the $G_0$ of coherent sheaves, or analytic perfect objects.
2. The pushforward, such as $Rf_\ast$, $f_!$, or a compactly supported trace.
3. The object used for the Todd class, such as the actual tangent bundle, a virtual tangent bundle, or a dualizing complex.
4. The cohomology theory receiving the Chern character.

The Riemann–Roch formula states a theorem once these data are fixed.

## Exercises

1. Write the right exact sequence for $G_0$ for $Z\subset X$ and its open complement $U=X\setminus Z$.
2. Prove that Grothendieck group pushforward in AP.5 respects additivity in triangles.
3. For a closed immersion $i:Z\hookrightarrow X$, describe how $i_\ast$ acts on closed subvarieties in the Chow group.
4. Use AP.9 to explain why the relative projective factorization of Appendix AK reduces GRR to the basic factors.
