# Appendix I: Čech Hypercohomology and Spectral Sequences

## I.0 Aim

Several arguments in Volume III take the following form.

1. Choose a finite Stein cover.
2. Use Cartan's Theorem B or Dolbeault acyclicity on its finite intersections.
3. Compute $R\Gamma$ with the Čech complex.
4. Use the result in the formulas for Serre duality, GAGA, or Riemann–Roch.

Appendix C writes out the Čech differential. Here we justify why it computes derived global sections when higher cohomology on intersections vanishes. Cartan's Theorem B gives acyclicity on the intersections for coherent sheaves, and Appendices R and N give the Dolbeault resolution for holomorphic vector bundles.

## I.1 The Čech Double Complex

Let $X$ be a topological space, $\mathfrak U=\{U_i\}_{i\in I}$ an open cover, and $\mathcal F$ a sheaf of abelian groups. To simplify notation assume $I$ can be well-ordered and use increasing indices $i_0<\cdots<i_p$. Write

$$
U_{i_0\cdots i_p}=U_{i_0}\cap\cdots\cap U_{i_p}.
$$

Take an injective resolution of $\mathcal F$,

$$
0\to \mathcal F\to \mathcal I^0\to\mathcal I^1\to\cdots.
$$

and define the double complex

$$
C^{p,q}(\mathfrak U,\mathcal I^\bullet)
=
\prod_{i_0<\cdots<i_p}
\mathcal I^q(U_{i_0\cdots i_p}).
$$

The horizontal differential is the Čech differential $\delta:C^{p,q}\to C^{p+1,q}$,

$$
(\delta c)_{i_0\cdots i_{p+1}}
=
\sum_{a=0}^{p+1}(-1)^a
c_{i_0\cdots\widehat{i_a}\cdots i_{p+1}}
|_{U_{i_0\cdots i_{p+1}}}.
$$

and the vertical differential is the resolution differential $d:C^{p,q}\to C^{p,q+1}$. Take the total complex with sign convention

$$
D(c)=\delta c+(-1)^pdc
$$

for $c\in C^{p,q}$.

**Lemma I.1.** We have $D^2=0$.

**Proof.** We know $\delta^2=0$ and $d^2=0$. For $c\in C^{p,q}$,

$$
D^2c
=
\delta^2c+(-1)^{p+1}d\delta c+(-1)^p\delta dc+(-1)^{2p}d^2c.
$$

Since sheaf restriction commutes with the resolution differential, $d\delta=\delta d$. The middle terms have opposite signs and cancel.

## I.2 The Čech-to-Derived Spectral Sequence

Write the total complex as

$$
\operatorname{Tot}^\bullet C^{\bullet,\bullet}(\mathfrak U,\mathcal I^\bullet).
$$

Filter by Čech degree, which is the horizontal degree.

$$
F^p\operatorname{Tot}^n
=
\bigoplus_{a\ge p}C^{a,n-a}.
$$

On $F^p/F^{p+1}$, the map $\delta$ vanishes because it increases horizontal degree. The remaining differential is $(-1)^p d$, so the filtration first takes vertical cohomology. A finite cover gives finitely many Čech columns and a bounded filtration in each total degree.

**Theorem I.2 (Čech-to-derived spectral sequence).** If $\mathfrak U$ is a finite open cover, there is a first-quadrant spectral sequence

$$
E_1^{p,q}
=
\prod_{i_0<\cdots<i_p}
H^q(U_{i_0\cdots i_p},\mathcal F)
\Rightarrow
H^{p+q}(X,\mathcal F).
$$

whose differential $d_1$ is induced by the Čech differential.

**Proof.** The vertical cohomology of $C^{p,q}$ is

$$
H_v^q(C^{p,\bullet})
=
\prod_{i_0<\cdots<i_p}
H^q(U_{i_0\cdots i_p},\mathcal F),
$$

because $\mathcal I^\bullet|_{U_{i_0\cdots i_p}}$ is an injective or acyclic resolution of $\mathcal F|_{U_{i_0\cdots i_p}}$ and finite products of abelian groups are exact. The filtered total complex gives the standard spectral sequence, with vertical cohomology on page $E_1$ and $d_1$ induced by the horizontal differential $\delta$.

It remains to identify the abutment with $H^\bullet(X,\mathcal F)$. For fixed $q$, the sheaf $\mathcal I^q$ is injective and hence flasque. The augmented Čech complex of a flasque sheaf for any open cover,

$$
0\to \mathcal I^q(X)
\to C^0(\mathfrak U,\mathcal I^q)
\to C^1(\mathfrak U,\mathcal I^q)
\to\cdots
$$

is exact.
[Čech acyclicity of flasque sheaves](https://stacks.math.columbia.edu/tag/09SZ)

The horizontal augmentation of the double complex

$$
\Gamma(X,\mathcal I^\bullet)
\to
\operatorname{Tot}^\bullet C^{\bullet,\bullet}(\mathfrak U,\mathcal I^\bullet)
$$

is therefore a quasi-isomorphism. The cohomology of the total complex is consequently

$$
H^\bullet(\Gamma(X,\mathcal I^\bullet))
=
H^\bullet(X,\mathcal F).
$$

**Remark I.3.** One can also define sheaf cohomology using flasque resolutions. On a paracompact space, a fine resolution may be available instead, as in the Dolbeault calculation in Volume III.

## I.3 The Acyclic Cover Theorem

**Definition I.4.** A cover $\mathfrak U$ is acyclic for $\mathcal F$ if for all $p\ge0$ and all nonempty finite intersections $U_{i_0\cdots i_p}$,

$$
H^q(U_{i_0\cdots i_p},\mathcal F)=0,\qquad q>0.
$$

**Theorem I.5.** For a finite acyclic cover $\mathfrak U$, the natural map

$$
H^n(C^\bullet(\mathfrak U,\mathcal F))
\to
H^n(X,\mathcal F)
$$

is an isomorphism.

**Proof.** By Theorem I.2,

$$
E_1^{p,q}=0,\qquad q>0.
$$

The only remaining row is the ordinary Čech complex in degree $q=0$,

$$
C^p(\mathfrak U,\mathcal F)
=
\prod_{i_0<\cdots<i_p}
\mathcal F(U_{i_0\cdots i_p}),
$$

with $d_1$ equal to the Čech differential. Thus

$$
E_2^{p,0}=H^p(C^\bullet(\mathfrak U,\mathcal F)),
\qquad
E_2^{p,q}=0\ (q>0).
$$

No nonzero higher differential can enter or leave the row $q=0$, so $E_2=E_\infty$. The associated graded has one nonzero piece in total degree $n$, giving the isomorphism with $H^n(X,\mathcal F)$.

## I.4 The Hypercohomology Version

Let $\mathcal K^\bullet$ be a bounded-below complex of sheaves. Take a Cartan–Eilenberg injective resolution or a K-injective resolution

$$
\mathcal K^\bullet\to \mathcal I^\bullet.
$$

and define

$$
\mathbb H^n(X,\mathcal K^\bullet)
=
H^n(\Gamma(X,\mathcal I^\bullet)).
$$

**Definition I.6.** A cover $\mathfrak U$ is hyper-acyclic for $\mathcal K^\bullet$ if, on each finite intersection $V=U_{i_0\cdots i_p}$ and for all $m$, the cohomology sheaf $\mathcal H^m(\mathcal K^\bullet)|_V$ of $\mathcal K^\bullet|_V$ satisfies

$$
H^q(V,\mathcal H^m(\mathcal K^\bullet))=0,\qquad q>0.
$$

**Theorem I.7 (Čech hypercohomology calculation).** Suppose $\mathfrak U$ is finite and, for each finite intersection $V=U_{i_0\cdots i_p}$ and every $r$, the term $\mathcal K^r$ satisfies $H^q(V,\mathcal K^r|_V)=0$ for $q>0$. Then the Čech total complex of termwise sections

$$
\operatorname{Tot}^n C^\bullet(\mathfrak U,\mathcal K^\bullet)
=
\bigoplus_{p+r=n}
\prod_{i_0<\cdots<i_p}
\mathcal K^r(U_{i_0\cdots i_p})
$$

computes hypercohomology.

$$
H^n\operatorname{Tot} C^\bullet(\mathfrak U,\mathcal K^\bullet)
\cong
\mathbb H^n(X,\mathcal K^\bullet).
$$

**Proof.** On each $V$, the bounded-below complex $\mathcal K^\bullet$ consists of $\Gamma(V,-)$-acyclic terms, so $\Gamma(V,\mathcal K^\bullet)$ computes $R\Gamma(V,\mathcal K^\bullet)$. Apply the acyclic complex comparison in Appendix N using the filtration by degrees of $\mathcal K^r$. Choose a quasi-isomorphism $\mathcal K^\bullet\to\mathcal I^\bullet$ to a bounded-below complex of injective sheaves. Restriction to an open preserves injectives because its left adjoint, extension by zero, is exact. Consequently the comparison of complexes of sections on each intersection is a quasi-isomorphism. Filter both Čech total complexes by the finitely many horizontal degrees and apply these quasi-isomorphisms to the columns. This gives the comparison on the left of

$$
\operatorname{Tot} C^\bullet(\mathfrak U,\mathcal K^\bullet)
\xrightarrow{\sim}
\operatorname{Tot} C^\bullet(\mathfrak U,\mathcal I^\bullet)
\xleftarrow{\sim}
\Gamma(X,\mathcal I^\bullet).
$$

The right-hand map is the horizontal augmentation and is a quasi-isomorphism by Čech acyclicity of injective sheaves. Thus the left-hand term computes hypercohomology.

Definition I.6 involves only the cohomology sheaves. To distinguish the two conditions, on $\mathbb P^1$ put the three terms of the following complex in degrees $0,1,2$.

$$
\mathcal O(-2)\xrightarrow{(-X_1,X_0)}
\mathcal O(-1)^{\oplus2}\xrightarrow{(X_0,X_1)}\mathcal O .
$$

At least one coordinate is nonzero on each standard chart, so the complex is exact as a complex of sheaves. All its cohomology sheaves are zero and hence satisfy Definition I.6. But for the one-open cover by $\mathbb P^1$, the complex of termwise sections is $0\to0\to\mathbb C$, with nonzero degree-two cohomology. Theorem I.7 requires acyclicity of each term on each intersection.

## I.5 Algebraic Consequences for the Dolbeault Complex

Let $X$ be a complex manifold and $E$ a holomorphic vector bundle. The Dolbeault complex

$$
\mathcal A_X^{0,\bullet}(E)
$$

is a fine resolution of $\mathcal O(E)$. See Appendix R for local exactness and Appendix N for fineness.

**Proposition I.8.** For a paracompact Hausdorff complex manifold $X$ and a holomorphic vector bundle $E$,

$$
H^n(X,\mathcal O(E))
\cong
H^n\Gamma(X,\mathcal A_X^{0,\bullet}(E)).
$$

**Proof.** Fine sheaves on paracompact Hausdorff spaces are acyclic for global sections, so the complex of global sections of this resolution computes sheaf cohomology.

**Proposition I.9.** For a finite Stein cover $\mathfrak U$ with all finite intersections Stein, a coherent sheaf $\mathcal F$ satisfies

$$
R\Gamma(X,\mathcal F)
\simeq
C^\bullet(\mathfrak U,\mathcal F)
$$

in $D(\mathbf C)$.

**Proof.** Cartan's Theorem B gives

$$
H^q(U_{i_0\cdots i_p},\mathcal F)=0,\qquad q>0
$$

on every finite intersection. Thus $\mathfrak U$ is acyclic. By Theorem I.5, the Čech cohomology equals sheaf cohomology. More precisely, the total complex in Theorem I.2 is quasi-isomorphic to $\Gamma(X,\mathcal I^\bullet)$, giving $R\Gamma(X,\mathcal F)\simeq C^\bullet(\mathfrak U,\mathcal F)$ in the derived category.

## I.6 The Finiteness Consequence and Its Hypotheses

**Proposition I.10.** Let $\mathfrak U$ be a finite acyclic cover and suppose each $\mathcal F(U_{i_0\cdots i_p})$ is a finite-dimensional $\mathbf C$-vector space. Then $H^n(X,\mathcal F)$ is finite-dimensional.

**Proof.** Each term of the Čech complex is a finite product of finite-dimensional vector spaces. Its cohomology is a quotient of a kernel by an image, so is also finite-dimensional. Apply Theorem I.5.

**Scope I.11.** For a general Stein open set, $\mathcal F(U)$ is usually an infinite-dimensional Fréchet space. Applying Proposition I.10 to coherent cohomology thus needs more than a finite Stein cover. Grauert finiteness, elliptic Fredholm theory, or other substantial external results provide the classical finiteness theorems used in this volume.

## I.7 Summary

The homological algebra proved here consists of the following steps.

1. The sign of the Čech double complex and $D^2=0$.
2. The Čech-to-derived spectral sequence.
3. Computation of sheaf cohomology by acyclic covers.
4. Computation of hypercohomology by the Čech total complex under termwise acyclicity on intersections.
5. Čech computation from a Stein cover and Cartan's Theorem B.

Acyclicity of general coherent sheaves on Stein intersections uses Cartan's Theorem B.

## Exercises

[Solutions for Appendix I](../SOLUTIONS.md#appendix-i-1).

**Exercise I.1.** Check the sign of the total differential in Lemma I.1. Write the corresponding convention using $D=d+(-1)^q\delta$.

**Exercise I.2.** Prove exactness of the augmented Čech complex of a flasque sheaf for an arbitrary open cover.

**Exercise I.3.** For $\mathbb P^1=U_0\cup U_\infty$, express the line bundle calculation of Appendix H as a case of Theorem I.5.

**Exercise I.4.** Explain why Scope I.11 precludes directly proving finite-dimensional coherent cohomology of a compact complex manifold using a finite Stein cover alone.
