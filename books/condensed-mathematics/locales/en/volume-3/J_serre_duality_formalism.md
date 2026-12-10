# Appendix J: The Formal Argument for Serre Duality

## J.0 Aim

Chapter 5 takes Serre duality as input because perfection uses Hodge theory, elliptic regularity, or the coherent duality theorem of Clausen–Scholze. We prove the following formal steps.

1. A chain-level pairing compatible with the differentials induces a pairing in cohomology.
2. A perfect pairing in cohomology gives a derived duality isomorphism.
3. The counit of $f_!\dashv f^!$ gives the trace.
4. For $X\to *$, Serre duality can be expressed by derived Hom.

These steps use linear algebra and category theory.

## J.1 Chain-Level and Cohomological Pairings

Let $C^\bullet,D^\bullet$ be bounded cochain complexes of complex vector spaces and let $n$ be an integer. A degree-$n$ chain-level pairing is a family of bilinear maps

$$
\langle-,-\rangle^i:
C^i\times D^{n-i}\to\mathbb C
$$

with compatibility condition, for $x\in C^i$ and $y\in D^{n-i-1}$,

$$
\langle d_Cx,y\rangle^{i+1}
=
(-1)^{i+1}\langle x,d_Dy\rangle^i.
$$

**Proposition J.1.** The pairing induces a well-defined pairing in cohomology,

$$
H^i(C^\bullet)\times H^{n-i}(D^\bullet)\to\mathbb C.
$$

**Proof.** For cocycles $x,y$ we have $d_Cx=0$ and $d_Dy=0$. Replacing $x$ by $x+d_Ca$ changes the pairing by

$$
\langle d_Ca,y\rangle
=
(-1)^i\langle a,d_Dy\rangle
=0.
$$

Replacing $y$ by $y+d_Db$ changes it by

$$
\langle x,d_Db\rangle
=
(-1)^{i+1}\langle d_Cx,b\rangle
=0.
$$

Thus it depends only on the cohomology classes.

## J.2 Perfect Pairings and Derived Duality

For any complex $C^\bullet$ of complex vector spaces, define the algebraic linear dual complex

$$
(C^\vee)^k=\operatorname{Hom}_\mathbb C(C^{-k},\mathbb C)
$$

with differential

$$
d_{C^\vee}(\varphi)=(-1)^{k+1}\varphi\circ d_C
$$

The linear dual is an exact contravariant functor, so $H^k(C^\vee)\cong H^{-k}(C)^\vee$.

**Proposition J.2.** A degree-$n$ chain-level pairing is equivalent to a map of complexes

$$
C^\bullet\to (D^\bullet)^\vee[-n].
$$

**Proof.** Given the pairing define

$$
\Phi(x)(y)=\langle x,y\rangle
$$

where $x\in C^i$ and $y\in D^{n-i}$. The element $\Phi(x)$ has degree $i-n$ in $D^\vee$. The cochain shift convention $d_{K[-n]}=(-1)^n d_K$ gives the differential on $\Phi(x)$ the sign $(-1)^n(-1)^{i-n+1}=(-1)^{i+1}$. The compatibility equation for the pairing is precisely commutation of $\Phi$ with the differentials. Conversely, a map of complexes $\Phi$ gives $C^i\to\operatorname{Hom}(D^{n-i},\mathbb C)$ in each degree and thus a bilinear pairing. The constructions are inverse.

**Proposition J.3.** Suppose the cohomology of $C^\bullet,D^\bullet$ is finite-dimensional in each degree. The map in Proposition J.2 is a quasi-isomorphism if and only if the cohomology pairing in Proposition J.1 is perfect in every degree.

**Proof.** Exactness of the linear dual gives

$$
H^i((D^\bullet)^\vee[-n])
\cong
H^{n-i}(D^\bullet)^\vee.
$$

so $H^i(\Phi)$ is exactly the map

$$
H^i(C^\bullet)\to H^{n-i}(D^\bullet)^\vee
$$

induced by the cohomological pairing. This is an isomorphism if and only if the pairing is perfect. This holds for each $i$ if and only if $\Phi$ is a quasi-isomorphism.

## J.3 The Dolbeault–Serre Pairing

Let $X$ be a compact complex manifold with $\dim_\mathbb C X=n$ and $E$ a holomorphic vector bundle. Put

$$
C^\bullet=\Gamma(X,\mathcal A^{0,\bullet}(E)),
$$

$$
D^\bullet=\Gamma(X,\mathcal A^{0,\bullet}(E^\vee\otimes\omega_X)).
$$

and define

$$
\langle\alpha,\beta\rangle
=
\int_X \operatorname{ev}(\alpha\wedge\beta).
$$

**Proposition J.4.** This pairing satisfies the chain-level compatibility in §J.1.

**Proof.** For $\alpha\in C^i$ and $\beta\in D^{n-i-1}$ use the wedge convention of Proposition D.3. The Leibniz rule gives

$$
\bar\partial\operatorname{ev}(\alpha\wedge\beta)
=
\operatorname{ev}(\bar\partial\alpha\wedge\beta)
+(-1)^i\operatorname{ev}(\alpha\wedge\bar\partial\beta).
$$

The form being differentiated is of type $(n,n-1)$, so its $\partial$ vanishes by type. The left side is therefore an exact top-degree de Rham form and integrates to zero. Rearranging gives the sign formula.

**Input theorem J.5 (perfection of Serre duality).** This pairing is perfect on cohomology.

**External input.** Perfection uses elliptic regularity, Hodge theory, or the coherent duality input of Clausen–Scholze. The formal step here goes from perfection to a derived duality isomorphism.

**Corollary J.6.** Given J.5, there is a derived isomorphism

$$
R\Gamma(X,E)
\simeq
R\operatorname{Hom}_\mathbb C
(R\Gamma(X,E^\vee\otimes\omega_X),\mathbb C)[-n].
$$

**Proof.** The Dolbeault resolutions give $R\Gamma(X,E)\simeq C^\bullet$ and $R\Gamma(X,E^\vee\otimes\omega_X)\simeq D^\bullet$. Proposition J.2 turns the integration pairing into a map of complexes

$$
C^\bullet\to(D^\bullet)^\vee[-n].
$$

Cohomology is finite-dimensional by Chapter 4, so J.5 and Proposition J.3 make this a quasi-isomorphism.

## J.4 The Trace and $f^!$

Suppose

$$
f:X\to *
$$

with two adjunctions in a stable closed monoidal setting,

$$
f^*\dashv f_*,
\qquad
f_!\dashv f^!.
$$

**Definition J.7.** The trace is the counit

$$
\operatorname{Tr}_f:
f_!f^!\mathbf 1\to \mathbf 1.
$$

If $f$ is proper and $f_!=Rf_*$, this gives

$$
R\Gamma(X,f^!\mathbf 1)\to \mathbb C.
$$

**Proposition J.8 (Hom form of Grothendieck duality).** Assume the projection formula

$$
f_!(f^*A\otimes F)\simeq A\otimes f_!F
$$

Then for $F\in\mathcal D$ and $B\in\mathcal C$ there is a natural equivalence

$$
f_*\mathcal Hom_\mathcal D(F,f^!B)
\simeq
\mathcal Hom_\mathcal C(f_!F,B).
$$

**Proof.** For every $A\in\mathcal C$, use $f^*\dashv f_*$, closedness, $f_!\dashv f^!$, projection, and $\otimes\dashv\mathcal Hom$ in sequence.

$$
\begin{aligned}
\operatorname{Map}_{\mathcal C}
(A,f_*\mathcal Hom_\mathcal D(F,f^!B))
&\simeq
\operatorname{Map}_{\mathcal D}
(f^*A,\mathcal Hom_\mathcal D(F,f^!B))\\
&\simeq
\operatorname{Map}_{\mathcal D}
(f^*A\otimes F,f^!B)\\
&\simeq
\operatorname{Map}_{\mathcal C}
(f_!(f^*A\otimes F),B)\\
&\simeq
\operatorname{Map}_{\mathcal C}
(A\otimes f_!F,B)\\
&\simeq
\operatorname{Map}_{\mathcal C}
(A,\mathcal Hom_\mathcal C(f_!F,B)).
\end{aligned}
$$

The result follows by Yoneda.

**Corollary J.9 (trace pairing).** With $B=\mathbf 1$, Proposition J.8 gives

$$
f_*\mathcal Hom(F,f^!\mathbf 1)
\simeq
\mathcal Hom(f_!F,\mathbf 1).
$$

or equivalently a natural pairing

$$
f_!F\otimes f_*\mathcal Hom(F,f^!\mathbf 1)\to\mathbf 1.
$$

**Proof.** The first is Proposition J.8 specialized to $B=\mathbf1$. The second is evaluation of an object against its internal Hom in a closed monoidal category.

**Corollary J.10 (Serre duality in the six-functor formalism).** If $F$ is coherent and satisfies the finiteness and perfection hypotheses, the pairing in Corollary J.9 induces

$$
R\operatorname{Hom}(f_!F,\mathbf 1)
\simeq
f_*\mathcal Hom(F,f^!\mathbf 1).
$$

**Proof.** Proposition J.8 already gives the internal Hom equivalence. Finiteness puts both sides in the subcategory representable by finite-dimensional complexes, and perfection makes the induced cohomology pairing perfect.

## J.5 How the Argument Enters Chapter 5

1. Proposition J.4 proves compatibility with $\bar\partial$.
2. Proposition J.3 and Corollary J.6 pass from perfection to the derived duality isomorphism.
3. Definition J.7 identifies the trace with the counit of $f_!\dashv f^!$.
4. Proposition J.8 and Corollaries J.9 and J.10 give the formal six-functor argument for Serre duality.

## Exercises

[Solutions for Appendix J](../SOLUTIONS.md#appendix-j-1).

**Exercise J.1.** Check the sign of the dual complex differential in Proposition J.2.

**Exercise J.2.** Let $n=0$ and suppose $C^\bullet,D^\bullet$ are nonzero only in degree zero. Explain how Proposition J.3 reduces to a perfect pairing of finite-dimensional vector spaces.

**Exercise J.3.** For a compact Riemann surface and a holomorphic line bundle $L$, write the two duality isomorphisms of Corollary J.6 for $H^0$ and $H^1$.

**Exercise J.4.** Write the step using the projection formula in the proof of Proposition J.8.
