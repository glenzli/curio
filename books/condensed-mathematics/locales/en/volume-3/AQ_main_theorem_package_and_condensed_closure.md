# Appendix AQ: How the Main Theorems of Complex Geometry Fit Together

## AQ.0 Aim

Volume III has treated Dolbeault cohomology, finiteness, Serre duality, GAGA, and Riemann–Roch separately. This appendix shows how the conclusions fit together in condensed or analytic geometry once the stated input theorems are accepted.

We establish the formal implications among the inputs already used in the volume.

## AQ.1 Inputs

Fix a compact complex manifold $X$. Let $\operatorname{Coh}(X)$ be the category of coherent analytic sheaves and $D^b_{\operatorname{coh}}(X)$ the bounded coherent derived category.

We use the following inputs.

1. The Dolbeault resolution, the liquid structure of the Fréchet terms, and the Hodge–Fredholm input on closed ranges. See Volume II, Chapter 5 for parameter lifting along Fréchet surjections.
2. Grauert or Hodge–Fredholm finiteness.
3. Serre duality or Grothendieck–Serre duality.
4. GAGA when $X=Y^{an}$ comes from a proper algebraic variety.
5. GRR or HRR when $X$ is smooth and proper algebraic or in the scope of HRR.
6. Clausen–Scholze's condensed or analytic model of complex geometry.

The external parts are listed in the [register of input theorems](../INPUT_THEOREM_REGISTER.md).

## AQ.2 Consequences of Finiteness

**Theorem AQ.1 (finiteness of coherent cohomology).** Assuming Grauert finiteness, for every

$$
\mathcal F\in\operatorname{Coh}(X)
$$

we have

$$
\dim_\mathbb C H^q(X,\mathcal F)<\infty
$$

for all $q$. Hence

$$
R\Gamma(X,\mathcal F)
$$

is equivalent in $D(\mathbb C)$ to a bounded complex of finite-dimensional vector spaces. With Hodge–Fredholm finiteness instead, the same conclusion holds for $\mathcal F$ admitting a global finite locally free resolution.

**Proof.** For the Grauert argument take $f:X\to *$. Grauert's theorem gives

$$
R^qf_\ast\mathcal F
$$

as a coherent analytic sheaf on a point, equivalently a finite-dimensional complex vector space. It equals $H^q(X,\mathcal F)$.

For the Hodge–Fredholm argument, Appendix X propagates vector bundle finiteness to $\mathcal F$ using the global finite resolution. Boundedness of cohomology follows from External Input Theorem 4.5 in the first case and the finite spectral sequence in Appendix X in the second. Proposition 4.6 then gives a bounded finite-dimensional model. For a bounded coherent complex, the same argument applies successively in the finite truncation triangles of its cohomology sheaves.

**Corollary AQ.2 (compactness and perfection in the analytic or liquid model).** Fix $0<p\le1$. In the $p$-liquid category of Inputs D.5–D.6 of Volume II, the condensation $\underline W$ of a finite-dimensional complex vector space $W$ is finite free over $\underline{\mathbb C}$. Thus classical $R\Gamma(X,\mathcal F)$ of AQ.1 corresponds to a compact and perfect object in the liquid realization over a point. If there is a comparison equivalence between analytic global sections and that realization, the conclusion applies to the analytic global sections as well.

**Proof.** A finite basis gives $\underline W\cong\underline{\mathbb C}^{\oplus n}$. Input D.5 of Volume II makes the unit one of the compact projective generators of the liquid category. Bounded finite complexes are built by finitely many shifts, cones, and finite direct sums, which preserve compactness and perfection.

## AQ.3 Consequences of Serre Duality

Put $n=\dim_\mathbb C X$ and let $\omega_X$ be the canonical bundle. In the singular case use the dualizing complex $\omega_X^\bullet$.

**Theorem AQ.3 (the Ext form of Serre duality).** Assuming Grothendieck–Serre duality, for $\mathcal F\in D^b_{\operatorname{coh}}(X)$ there is a natural perfect pairing

$$
H^i(X,\mathcal F)
\times
\operatorname{Ext}^{-i}_X(\mathcal F,\omega_X^\bullet)
\to
\mathbb C.
$$

When $X$ is smooth and $\mathcal F$ comes from a vector bundle $E$, this becomes

$$
H^i(X,E)^\vee
\cong
H^{n-i}(X,E^\vee\otimes\omega_X).
$$

**Proof.** Grothendieck–Serre duality gives a derived isomorphism

$$
R\Gamma(X,\mathcal F)^\vee
\simeq
R\Gamma(X,R\mathcal Hom(\mathcal F,\omega_X^\bullet)).
$$

The linear dual on complex vector spaces is exact and contravariant, so the equivalence in cohomological degree $-i$ gives $H^i(X,\mathcal F)^\vee\cong\operatorname{Ext}^{-i}_X(\mathcal F,\omega_X^\bullet)$. Finiteness by AQ.1 makes the pairing perfect. For a vector bundle on smooth $X$,

$$
R\mathcal Hom(E,\omega_X[n])
\simeq
E^\vee\otimes\omega_X[n],
$$

which gives the second formula.

**Corollary AQ.4 (the trace as counit).** Let $f:X\to *$. Suppose the six-functor model has $f_* \simeq f_!$ and $f^!\mathbb C\simeq\omega_X^\bullet$, compatibly with the trace comparison in AQ.3. Then the pairing of AQ.3 is induced by the counit or trace of

$$
f_! \dashv f^!
$$

**Proof.** Proposition 5.7 gives

$$
f_* R\mathcal Hom_X(\mathcal F,\omega_X^\bullet)
\simeq
R\mathcal Hom_*(f_!\mathcal F,\mathbb C).
$$

The proper comparison identifies the right side with $R\Gamma(X,\mathcal F)^\vee$. The pairing under the adjunction comes from evaluation of internal Hom and the counit $f_!f^!\mathbb C\to\mathbb C$ after pushforward. The assumed comparison therefore gives the pairing of AQ.3.

## AQ.4 Consequences of GAGA

Let $Y$ be a proper $\mathbb C$-scheme and $X=Y^{an}$.

**Theorem AQ.5 (GAGA comparisons).** Assuming Serre GAGA or formal GAGA, analytification gives an equivalence

$$
\operatorname{Coh}(Y)
\simeq
\operatorname{Coh}(X),
$$

and comparison of cohomology for $\mathcal F\in\operatorname{Coh}(Y)$,

$$
H^q(Y,\mathcal F)
\cong
H^q(X,\mathcal F^{an}).
$$

Termwise analytification gives $D^b(\operatorname{Coh}(Y))\simeq D^b(\operatorname{Coh}(X))$. If $D^b_{\operatorname{coh}}$ denotes the subcategory with bounded coherent cohomology, then

$$
D^b_{\operatorname{coh}}(Y)
\simeq
D^b_{\operatorname{coh}}(X).
$$

**Proof.** Classical GAGA gives the equivalence of coherent sheaf categories and the cohomology comparison. Proposition 6.3 extends the exact equivalence to the bounded derived categories of the coherent sheaf categories. Proposition 6.4 uses finite filtrations to extend the natural comparison to $R\Gamma$ of the complexes. The last formula is Corollary 6.7, which uses comparison of sheaf Ext, cohomology comparison, and finite truncation.

**Corollary AQ.6 (algebraic–analytic compatibility of finiteness and duality).** In AQ.5 the classical Euler characteristics agree. If the canonical object and the trace correspond, then the Serre pairings correspond. If the Chern character, Todd class, and pushforward to a point correspond in the chosen cohomology comparison, the HRR identities for corresponding objects imply each other.

**Proof.** Natural comparison of $R\Gamma$ makes the Euler characteristics agree degree by degree. The bounded derived equivalence identifies Ext between coherent objects, and the comparison of canonical objects and traces then identifies the duality pairings. The right sides of HRR agree under the specified comparisons of characteristic classes and pushforward. The left sides already agree.

## AQ.5 Consequences of HRR and GRR

Let $X$ be a smooth proper complex variety or a compact complex manifold.

**Theorem AQ.7 (HRR and GRR formulas).** Assuming HRR, for $E\in K^0(X)$,

$$
\chi(X,E)=
\int_X\operatorname{ch}(E)\operatorname{td}(T_X).
$$

If $f:X\to Y$ is in either setting of External Input Theorem 7.5, set $a=[E]$ for the class of the corresponding perfect complex. Then

$$
\operatorname{ch}([Rf_*]a)\operatorname{td}(T_Y)
=
f_\ast(\operatorname{ch}(a)\operatorname{td}(T_X)).
$$

**Proof.** The first formula is the specialization of the second to $Y=*$. These lectures prove the following facts.

1. The Euler characteristic is additive in distinguished triangles.
2. The Chern character respects addition and multiplication in $K^0$.
3. The Todd class is multiplicative in exact sequences.
4. Proper pushforwards respect composition.
5. The case of line bundles on projective space is directly computable.

GRR is the deep input in the general formula. With it, these formal facts make the formula compatible with operations on $K$-groups.

**Corollary AQ.8 (compatibility with finiteness and GAGA).** In the smooth proper situation of §AQ.5, analytic cohomology can compute the left side of HRR. With comparison compatible with the cycle class, Chern classes, and taking degree, the right side can be computed algebraically or with the topological characteristic classes after analytification.

**Proof.** The sum

$$
\chi(X,E)=\sum_i(-1)^i\dim H^i(X,E)
$$

is finite by AQ.1. GAGA compares algebraic and analytic cohomology. Comparison of characteristic classes is an input from GAGA and Betti–de Rham comparison. It makes the right sides agree.

## AQ.6 Combining the Conclusions in Condensed Analytic Geometry

**Theorem AQ.9 (the main consequences for condensed complex geometry).** With the inputs of AQ.1–AQ.8 and the Clausen–Scholze model, the following aspects of compact complex geometry can be expressed together in condensed or analytic language and retain their classical conclusions.

1. Finiteness of $R\Gamma(X,\mathcal F)$.
2. Trace pairings in Serre or Grothendieck duality.
3. The GAGA equivalences and cohomology comparison.
4. Euler characteristic and characteristic class formulas in HRR and GRR.
5. Comparison between the liquid Dolbeault model and classical Dolbeault cohomology.

**Proof.** The Clausen–Scholze model realizes analytic objects, coherent sheaves, and the relevant function spaces in the condensed or analytic framework. Appendix P of Volume II checks separately whether the Fréchet terms are liquid and whether condensation preserves the relevant quotient. Appendices N and R of Volume III give the sheaf-cohomological Dolbeault calculation. AQ.1–AQ.8 establish the formal consequences for finiteness, duality, GAGA, and Riemann–Roch, and specify the additional comparisons needed to identify classical $R\Gamma$, trace, and characteristic classes with their analytic counterparts.

## AQ.7 What the Inputs Establish

Volume III presents the main theorems with their external inputs stated separately. Given those inputs, the volume proves the logical implications connecting the main conclusions.

## Exercises

1. Use AQ.1 to show that $R\Gamma(X,\mathcal F)$ is a perfect object of $D(\mathbb C)$.
2. Deduce the Serre duality formula for a line bundle on a compact Riemann surface from AQ.3.
3. Prove that an exact equivalence of abelian categories induces an equivalence of their bounded derived categories.
4. Explain why HRR needs finiteness to interpret its left side as an Euler characteristic.
