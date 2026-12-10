# Appendix K — Detection by Extremally Disconnected Covers and Effective Epimorphisms

## K.0 Purpose

This appendix proves a principle used throughout Volume I.

> Extremally disconnected compact Hausdorff spaces give projective objects and detect monomorphisms, epimorphisms, isomorphisms, and exactness of condensed sheaves.

We abbreviate extremally disconnected as ED in this appendix. The proof uses three facts.

1. Every compact Hausdorff space admits an ED surjective cover.
2. ED spaces are projective with respect to surjections between compact Hausdorff spaces.
3. Sheaves satisfy separatedness and local gluing.

Chapter 6 and Appendix O prove the first and second facts, respectively. We apply them below to sections of sheaves.

## K.1 Extremally disconnected covers

**Convention K.1.** We use the compact Hausdorff site of Volume I with finite jointly surjective covering families. If

$$
\{Y_i\to X\}_{i=1}^n
$$

is a cover, the finite disjoint union

$$
Y=\coprod_{i=1}^nY_i
$$

is still compact Hausdorff and the induced map $Y\to X$ is surjective. Thus a finite covering family can be combined into one surjective cover.

**Theorem K.2 (existence of ED covers).** For every compact Hausdorff space $X$, there is an extremally disconnected compact Hausdorff space $E$ and a continuous surjection

$$
p:E\to X.
$$

**Proof.** Use an extremally disconnected cover supplied by Theorem 6.9. Appendix J constructs an irreducible cover.

**Theorem K.3 (ED projectivity).** Let $E$ be an extremally disconnected compact Hausdorff space, let $q:Y\to Z$ be a surjection of compact Hausdorff spaces, and let $f:E\to Z$ be continuous. There is a continuous map $\widetilde f:E\to Y$ such that

$$
q\circ\widetilde f=f.
$$

**Proof.** Apply [Theorem O.6 of Appendix O](O_gleason_projectivity_modules.md#o4-lifting-for-compact-hausdorff-spaces) to $q$ and $f$. In particular, every surjection $q:Y\to E$ has a section $\sigma:E\to Y$.

## K.2 Detecting equality of sections

**Lemma K.4 (ED covers detect equality).** Let $F$ be a set-valued sheaf, $X$ compact Hausdorff, and $s,t\in F(X)$. If there is an ED cover $p:E\to X$ such that

$$
p^\ast s=p^\ast t\in F(E),
$$

then $s=t$.

**Proof.** The map $p:E\to X$ is a cover. Separatedness says that two sections with equal restrictions on a cover are equal. $\square$

**Corollary K.5 (ED spaces detect zero sheaves).** Let $A$ be an abelian-group-valued sheaf. If for all ED spaces $E$,

$$
A(E)=0,
$$

then $A=0$.

**Proof.** For arbitrary $X$ and $a\in A(X)$, take an ED cover $p:E\to X$. The hypothesis gives $p^\ast a=0$. Apply Lemma K.4 to the underlying sets to conclude $a=0$. $\square$

## K.3 Sheaf epimorphisms are surjective on ED spaces

Sheaf epimorphisms in general require only local lifting. ED projectivity turns this into surjectivity of evaluation.

**Proposition K.6 (surjectivity of evaluation).** Let $f:F\to G$ be an epimorphism of sheaves of sets. If $E$ is ED, then

$$
f(E):F(E)\to G(E)
$$

is surjective as a map of sets.

**Proof.** Take $y\in G(E)$. Since $f$ is a sheaf epimorphism, there is a cover $\{Y_i\to E\}_{i=1}^n$ such that every $y|_{Y_i}$ lifts to some $x_i\in F(Y_i)$.

Put $Y=\coprod_iY_i$. The map $q:Y\to E$ is a compact Hausdorff surjection. The disjoint-union product condition of Proposition 3.2A assembles the sections $x_i$ into $x_Y\in F(Y)$ with

$$
f(x_Y)=q^\ast y.
$$

By ED projectivity $q$ has a section $\sigma:E\to Y$. Let

$$
x=\sigma^\ast x_Y\in F(E).
$$

Then

$$
f(x)=\sigma^\ast f(x_Y)
=\sigma^\ast q^\ast y
=(q\circ\sigma)^\ast y
=y.
$$

so $f(E)$ is surjective. $\square$

**Proposition K.7 (ED surjectivity implies a sheaf epimorphism).** Let $f:F\to G$ be a morphism of sheaves of sets. If for every ED space $E$, the map

$$
f(E):F(E)\to G(E)
$$

is surjective, then $f$ is a sheaf epimorphism.

**Proof.** For any $X$ and $y\in G(X)$, take an ED cover $p:E\to X$. By hypothesis there is an $x_E\in F(E)$ such that

$$
f(x_E)=p^\ast y.
$$

Thus $y$ lifts locally along the cover $E\to X$, proving that $f$ is epic. $\square$

**Theorem K.8 (ED spaces detect sheaf epimorphisms).** A morphism $f:F\to G$ of sheaves of sets is epic if and only if $f(E)$ is surjective for every ED space $E$.

**Proof.** Combine Propositions K.6 and K.7. $\square$

## K.4 Detecting monomorphisms and isomorphisms

**Proposition K.9 (ED spaces detect monomorphisms).** A morphism $f:F\to G$ of sheaves of sets is monic if and only if $f(E)$ is injective for every ED space $E$.

**Proof.**

If $f$ is monic, evaluation at any object preserves the monomorphism, so $f(E)$ is injective.

Conversely, suppose all $f(E)$ are injective. For any $X$ and $s,t\in F(X)$ with $f(s)=f(t)$, take an ED cover $p:E\to X$. Then

$$
f(E)(p^\ast s)=p^\ast f(s)=p^\ast f(t)=f(E)(p^\ast t).
$$

Injectivity of $f(E)$ gives $p^\ast s=p^\ast t$. Lemma K.4 gives $s=t$, proving that $f$ is monic. $\square$

**Theorem K.10 (ED spaces detect isomorphisms).** A morphism $f:F\to G$ of sheaves of sets is an isomorphism if and only if $f(E)$ is bijective for every ED space $E$.

**Proof.** An isomorphism of sheaves is equivalent to the combination of mono and epi. Apply Theorem K.8 and Proposition K.9. $\square$

## K.5 Detecting exactness of abelian sheaves

The next result makes the detection criterion of Chapter 8 precise.

**Definition K.11.** A complex of abelian-group-valued sheaves

$$
A\xrightarrow{\alpha}B\xrightarrow{\beta}C
$$

is exact at $B$ if

$$
\operatorname{im}(\alpha)=\ker(\beta)
$$

as subsheaves of abelian groups.

**Theorem K.12 (ED spaces detect exactness).** Suppose

$$
A\xrightarrow{\alpha}B\xrightarrow{\beta}C
$$

is a complex of abelian-group-valued sheaves, so $\beta\alpha=0$. It is exact at $B$ if and only if, for every ED space $E$, the complex

$$
A(E)\xrightarrow{\alpha(E)}B(E)\xrightarrow{\beta(E)}C(E)
$$

is exact at $B(E)$.

**Proof.**

If the sheaf complex is exact at $B$, the subsheaf $\ker\beta\to B$ equals $\operatorname{im}\alpha\to B$. Proposition K.6 makes $A\to\operatorname{im}\alpha$ surjective at $E$, and objectwise finite limits give $\ker\beta(E)=\ker(\beta(E))$. Therefore

$$
\operatorname{im}\alpha(E)=\ker\beta(E).
$$

Conversely, assume exactness on every ED space. Take $b\in B(X)$ with $\beta(b)=0$ and an ED cover $p:E\to X$. Then

$$
\beta(E)(p^\ast b)=p^\ast\beta(b)=0.
$$

Exactness at $E$ gives $a_E\in A(E)$ such that

$$
\alpha(E)(a_E)=p^\ast b.
$$

This is the local lifting criterion for $\alpha:A\to\ker\beta$ to be a sheaf epimorphism. Hence $\operatorname{im}\alpha=\ker\beta$. $\square$

**Corollary K.13 (short exact sequences).** A sequence of abelian-group-valued sheaves

$$
0\to A\to B\to C\to0
$$

is short exact if and only if, for every ED space $E$,

$$
0\to A(E)\to B(E)\to C(E)\to0
$$

is a short exact sequence of abelian groups.

**Proof.** Proposition K.9 detects monicity on the left, Theorem K.12 exactness in the middle, and Theorem K.8 epicity on the right. $\square$

## K.6 Relation to projective generators

Write $\mathbb Z[\underline E]$ for the free condensed abelian group generated by an ED space $E$. Chapter 7 established

$$
\operatorname{Hom}(\mathbb Z[\underline E],A)\cong A(E).
$$

Thus Theorem K.12 says that

$$
A\to B\to C
$$

is exact if and only if for every ED space $E$,

$$
\operatorname{Hom}(\mathbb Z[\underline E],A)
\to
\operatorname{Hom}(\mathbb Z[\underline E],B)
\to
\operatorname{Hom}(\mathbb Z[\underline E],C)
$$

is exact.

The free objects on ED spaces are projective and form a generating family that detects exactness. This underlies the later Ext and Tor calculations.

## K.7 Exercises

**Exercise K.1.** For a cover $p:E\to X$, show that $F(X)\to F(E)$ is injective for every sheaf of sets $F$.

**Exercise K.2.** In Proposition K.6, explain why the finite disjoint union $Y=\coprod_iY_i$ is compact Hausdorff.

**Exercise K.3.** Prove that if $A(E)=0$ for every ED space $E$, then every morphism $A\to B$ is zero.

**Exercise K.4.** Recover from Theorem K.12 the exactness of $(-)(E):\mathbf{CondAb}\to\mathbf{Ab}$ for an ED space $E$.
