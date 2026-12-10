# Appendix O. Presentable Stable Localization and Exactness

## O.0 Purpose

Starting with a reflective localization, we compute the unit of the adjunction and show how stability controls local equivalences and internal Hom. For localization at a set of maps, including all integer shifts ensures that the local subcategory is stable, by Proposition K.3.

## O.1 Reflective Localization

Let $\mathcal C$ be a presentable stable $\infty$-category and $\mathcal C_{\mathrm{loc}}\subset\mathcal C$ a full subcategory. Assume the inclusion

$$
i:\mathcal C_{\mathrm{loc}}\hookrightarrow\mathcal C
$$

has a left adjoint

$$
L:\mathcal C\to\mathcal C_{\mathrm{loc}}.
$$

Continue to write the composite of $L$ and $i$ as

$$
L:\mathcal C\to\mathcal C.
$$

and write the unit as

$$
\eta_X:X\to LX.
$$

**Definition O.1.** An object $X\in\mathcal C$ is $L$-local if $\eta_X$ is an equivalence. An object $N\in\mathcal C$ is $L$-acyclic if $LN\simeq0$.

## O.2 Idempotence and the Mapping-Space Criterion

**Proposition O.2 (Idempotence).** For every $X\in\mathcal C$, the natural maps

$$
L\eta_X: LX\to L^2X
$$

and

$$
\eta_{LX}:LX\to L^2X
$$

are equivalences.

**Proof.** The value lies in the local subcategory, where the counit $\epsilon_{LX}:L^2X\to LX$ is an equivalence. The triangle identities identify both $L\eta_X$ and $\eta_{LX}$ with the inverse of $\epsilon_{LX}$, with $\eta_{LX}$ identified via the fully faithful inclusion. Both maps are equivalences and they are homotopic. ∎

**Proposition O.3 (Mapping into local objects).** For $Y\in\mathcal C_{\mathrm{loc}}$, the unit $\eta_X:X\to LX$ induces an equivalence

$$
\operatorname{Map}_{\mathcal C}(LX,Y)
\xrightarrow{\sim}
\operatorname{Map}_{\mathcal C}(X,Y).
$$

**Proof.** This is the defining property of the adjunction

$$
\operatorname{Map}_{\mathcal C_{\mathrm{loc}}}(LX,Y)
\simeq
\operatorname{Map}_{\mathcal C}(X,iY)
$$

Since $i$ is fully faithful, the left side is the mapping space in $\mathcal C$. ∎

**Proposition O.4 (Orthogonality of acyclic and local objects).** If $N$ is acyclic and $Y$ is local, then

$$
\operatorname{Map}_{\mathcal C}(N,Y)\simeq *.
$$

**Proof.** By O.3,

$$
\operatorname{Map}(N,Y)\simeq\operatorname{Map}(LN,Y)\simeq\operatorname{Map}(0,Y)\simeq *.
$$

as required. ∎

## O.3 Exactness and the Kernel

**Definition O.5.** If the target $\mathcal C_{\mathrm{loc}}$ is stable, call $L$ a stable exact localization. The reflector $L:\mathcal C\to\mathcal C_{\mathrm{loc}}$ is a left adjoint, so it preserves finite colimits and therefore finite limits. Its right adjoint $i$ is also exact, so the composite $iL$ is exact.

**Proposition O.6 (The kernel is localizing).** If $L$ is a stable exact localization, then

$$
\ker L=\{N\mid LN\simeq0\}
$$

is localizing. It is closed under shifts, cofibers, and small colimits.

**Proof.** Exactness of $L$ gives closure under shifts and cofibers.

$$
L(N[1])\simeq (LN)[1],
$$

To the fiber or cofiber sequence

$$
N'\to N\to N''
$$

apply $L$ to obtain another fiber or cofiber sequence. If $L$ takes two terms to zero, the third also goes to zero. Colimits are computed in the target and preserved by the reflector because it is a left adjoint. ∎

**Proposition O.7 (The cofiber of the unit is in the kernel).** If $L$ is exact, then

$$
C_X=\operatorname{cofib}(X\xrightarrow{\eta_X}LX)
$$

lies in $\ker L$.

**Proof.** To the cofiber sequence

$$
X\to LX\to C_X
$$

apply $L$. By O.2 this gives

$$
LX\xrightarrow{\sim}L^2X\to LC_X.
$$

so $LC_X\simeq0$. ∎

## O.4 Local Equivalences

**Definition O.8.** A map $f:X\to Y$ is an $L$-equivalence if $Lf$ is an equivalence.

**Proposition O.9.** If $L$ is exact, then $f:X\to Y$ is an $L$-equivalence exactly when $\operatorname{cofib}(f)\in\ker L$.

**Proof.** To the cofiber sequence

$$
X\to Y\to C
$$

apply the exact functor $L$. In a stable category $Lf$ is an equivalence precisely when its cofiber $LC$ is zero. ∎

**Proposition O.10 (Local objects detect local equivalences).** The map $f:X\to Y$ is an $L$-equivalence exactly when for every local $Z$ the map

$$
\operatorname{Map}(Y,Z)\to\operatorname{Map}(X,Z)
$$

is an equivalence.

**Proof.** By O.3 the displayed map identifies with precomposition by $Lf$ in the local subcategory. This is an equivalence for every local object precisely when $Lf$ is an equivalence, by Yoneda. ∎

Conversely, suppose $Z$ gives the mapping-space equivalence for every local equivalence. Taking $f=\eta_Z:Z\to LZ$ lifts $\mathrm{id}_Z$ to $LZ\to Z$. Thus $Z$ is a retract of $LZ$. Naturality of the unit makes local objects closed under retracts, so $Z$ is local.

## O.5 Hypotheses for Monoidal Descent

Let $\mathcal C$ be a presentable stable closed symmetric monoidal category whose tensor product preserves small colimits separately.

**Definition O.11.** The subcategory $\ker L$ is a tensor ideal if

$$
N\in\ker L,\ X\in\mathcal C
\quad\Longrightarrow\quad
N\otimes X\in\ker L.
$$

**Theorem O.12 (Descent of the tensor product).** If $L$ is a stable exact localization and $\ker L$ is a tensor ideal, the local subcategory has a closed symmetric monoidal structure satisfying

$$
X\otimes_LY=L(X\otimes Y)
$$

and making $L$ symmetric monoidal. For local objects $X,Y$, the internal Hom is $\underline{\operatorname{Hom}}(X,Y)$ from the original category.

**Proof.** As in Theorem K.7, the tensor-ideal property ensures that tensoring a local equivalence by any object gives a local equivalence. That gives the monoidal structure. Proposition L.1 and Corollary L.2 give locality of internal Hom and the tensor–Hom adjunction. ∎

**Limit O.13.** Proposition K.5 computes a set-generated localization kernel. The solid and analytic examples still require the comparison with measure modules and the corresponding tensor-ideal property. See Appendices V, W, and X.

## Exercises

1. Express the two equivalences of O.2 using the triangle identities for the counit.
2. Apply O.6 to a cofiber sequence and state the condition for all three terms to lie in $\ker L$.
3. Explain the use of Yoneda in the reverse implication of O.10.
4. Explain why O.12 requires $\ker L$ to be a tensor ideal.
