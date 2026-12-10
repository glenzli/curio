# Appendix L. Closed Monoidal Localization and Internal Hom

## L.0 Purpose

Appendix K shows that a Bousfield localization with tensor-ideal kernel inherits a symmetric monoidal structure. Here we treat the closed structure

$$
\mathcal Hom(X,Y).
$$

to clarify the types of internal Hom, the projection formula, and $f^!$ in solid and analytic derived categories.

Assume $\mathcal C$ is a presentable stable closed symmetric monoidal category whose tensor product preserves small colimits separately, with internal Hom

$$
\mathcal Hom_{\mathcal C}(-,-)
$$

satisfying

$$
\operatorname{Map}_{\mathcal C}(A\otimes B,C)
\simeq
\operatorname{Map}_{\mathcal C}(A,\mathcal Hom_{\mathcal C}(B,C)).
$$

Suppose $L:\mathcal C\to\mathcal C_{\operatorname{loc}}$ is a reflective monoidal localization, and write $i$ for the inclusion. Appendix K tests this condition by the tensor-ideal property of the kernel.

## L.1 Internal Hom of Local Objects

**Proposition L.1.** If $X\in\mathcal C$ and $Y$ are local, then

$$
\mathcal Hom_{\mathcal C}(X,Y)
$$

is also local.

**Proof.** Let $s:A\to B$ be a local equivalence. By the criterion after Proposition O.10, it suffices to show that

$$
\operatorname{Map}(B,\mathcal Hom(X,Y))
\to
\operatorname{Map}(A,\mathcal Hom(X,Y))
$$

is an equivalence. The closed monoidal adjunction identifies this with

$$
\operatorname{Map}(B\otimes X,Y)
\to
\operatorname{Map}(A\otimes X,Y).
$$

By the monoidal localization criterion of Appendix K, $s\otimes X$ is a local equivalence. Since $Y$ is local, the displayed map is an equivalence. ∎

**Corollary L.2.** The local category $\mathcal C_{\operatorname{loc}}$ is closed symmetric monoidal, with internal Hom

$$
\mathcal Hom_{\operatorname{loc}}(X,Y)
=
\mathcal Hom_{\mathcal C}(iX,iY).
$$

**Proof.** Proposition L.1 places the right-hand side in the local subcategory. For a local object $Z,X,Y$,

$$
\operatorname{Map}_{\operatorname{loc}}(Z\otimes_{\operatorname{loc}}X,Y)
\simeq
\operatorname{Map}_{\mathcal C}(L(iZ\otimes iX),iY)
\simeq
\operatorname{Map}_{\mathcal C}(iZ\otimes iX,iY)
$$

since $iY$ is local. Closed adjunction identifies this with

$$
\operatorname{Map}_{\mathcal C}(iZ,\mathcal Hom_{\mathcal C}(iX,iY))
\simeq
\operatorname{Map}_{\operatorname{loc}}(Z,\mathcal Hom_{\mathcal C}(iX,iY)).
$$

This is the universal property of internal Hom. ∎

## L.2 The Natural Map Comparing Localization and Internal Hom

For any $M,N\in\mathcal C$ there is a natural map

$$
L\mathcal Hom_{\mathcal C}(M,N)
\to
\mathcal Hom_{\operatorname{loc}}(LM,LN).
$$

**Construction L.3.** The unit $M\to iLM$ induces

$$
\mathcal Hom_{\mathcal C}(iLM,iLN)
\to
\mathcal Hom_{\mathcal C}(M,iLN).
$$

This map is an equivalence. Mapping in from any $P$ identifies it with precomposition by the local equivalence $P\otimes M\to P\otimes iLM$ into the local object $iLN$. This equivalence and the unit $N\to iLN$ yield the comparison

$$
L\mathcal Hom_{\mathcal C}(M,N)
\longrightarrow L\mathcal Hom_{\mathcal C}(M,iLN)
\simeq\mathcal Hom_{\operatorname{loc}}(LM,LN).
$$

It is an equivalence when $N$ is already local. For general $N$ one can use the duality condition below.

**Proposition L.4 (Dualizable case).** If $M$ is dualizable, the natural map

$$
L\mathcal Hom_{\mathcal C}(M,N)
\to
\mathcal Hom_{\operatorname{loc}}(LM,LN)
$$

is an equivalence.

**Proof.** Dualizability gives

$$
\mathcal Hom_{\mathcal C}(M,N)\simeq M^\vee\otimes N.
$$

The localization is monoidal, so

$$
L(M^\vee\otimes N)
\simeq
L(M^\vee)\otimes_{\operatorname{loc}}LN.
$$

The object $LM$ is dualizable in the local category with dual $L(M^\vee)$. Hence the right-hand side is

$$
\mathcal Hom_{\operatorname{loc}}(LM,LN).
$$

This proves the comparison. ∎

## L.3 Closed Structure and the Projection Formula

Let

$$
F:\mathcal C\rightleftarrows\mathcal D:G
$$

be an adjunction between closed symmetric monoidal stable categories, with $F$ a symmetric monoidal left adjoint. The projection formula asserts that the natural map

$$
F(X\otimes GY)\to F(X)\otimes Y
$$

is an equivalence.

**Proposition L.5.** If $Y=FW$ belongs to the essential image of $F$, the internal Hom comparison

$$
G\mathcal Hom_{\mathcal D}(FW,Z)
\simeq
\mathcal Hom_{\mathcal C}(W,GZ)
$$

holds naturally.

**Proof.** For any $X\in\mathcal C$,

$$
\operatorname{Map}_{\mathcal C}(X,G\mathcal Hom_{\mathcal D}(FW,Z))
\simeq
\operatorname{Map}_{\mathcal D}(FX,\mathcal Hom_{\mathcal D}(FW,Z))
$$

by adjunction. The closed structure gives

$$
\operatorname{Map}_{\mathcal D}(FX\otimes FW,Z).
$$

Since $F$ is a symmetric monoidal left adjoint,

$$
FX\otimes FW\simeq F(X\otimes W).
$$

the expression above is therefore isomorphic to

$$
\operatorname{Map}_{\mathcal C}(X\otimes W,GZ)
\simeq
\operatorname{Map}_{\mathcal C}(X,\mathcal Hom_{\mathcal C}(W,GZ)).
$$

Yoneda proves the formula. ∎

**Limit L.6.** If $Y$ is outside the essential image of $F$, or if no suitable duality or perfectness hypothesis is available, the right adjoint need not express $\mathcal Hom_{\mathcal D}(Y,Z)$ as internal Hom in $\mathcal C$. Geometric formulas involving $f^!$ must specify the necessary compactness, perfectness, properness, or finite Tor-amplitude hypotheses.

## L.4 Internal Hom in Solid and Analytic Categories

For a formula involving internal Hom in a solid or analytic derived category, specify the following.

1. Whether the closed monoidal category is the ordinary condensed derived category, the solid derived category, or the category of analytic modules.
2. Whether the localization is monoidal.
3. Whether the object moved into internal Hom is dualizable, compact, or perfect.
4. Whether the comparison is a definition, a formal equivalence, or a substantive theorem.

Without those specifications, the expression

$$
R\mathcal Hom(M,N)
$$

may refer to different objects in different categories.

## Exercises

1. If the kernel of $L$ is generated by the cofibers of a family of maps $\Sigma$, show that it suffices to check all integer shifts of those maps in Proposition L.1.
2. Compute $\mathcal Hom_{\mathbb Q}(M\otimes\mathbb Q,N\otimes\mathbb Q)$ for rationalization.
3. Give a non-dualizable object $M$ for which $\mathcal Hom(M,-)$ fails to preserve small colimits.
4. Explain why perfect complexes in many geometric categories meet the hypothesis of Proposition L.4.
