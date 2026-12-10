# Appendix T. The Common Framework for Solid, Analytic, and Liquid Structures

## T.0 Purpose

The three structures of Volume II share a localization framework. Its functors have specified base rings and measure theories, as shown in the diagram.

$$
\begin{array}{ccccc}
&&\text{analytic rings }(A,\mathcal M)&&\\
&\swarrow&&\searrow&\\
(\mathbb Z,\mathbb Z^\square)&&&&(\underline{\mathbb R},\mathcal M_{<p})\\
\text{solid}&&&&p\text{-liquid}.
\end{array}
$$

Both ends are constructed in a derived category of condensed modules, with different base rings and measure theories. Extension of scalars from solid to liquid requires a morphism of analytic rings compatible with the measure data.

The appendix combines Q, R, and S and identifies the proofs in the volume and the external inputs from Scholze and Clausen–Scholze.

## T.1 Four Categories and Their Roles

**Definition T.1 (Four categorical settings).** The theory uses four settings.

1. The categories $\mathbf{CondAb}$ and $D(\mathbf{CondAb})$.
2. The category $D_\square(\mathbb Z)$ with its solid rings and solid modules.
3. Analytic module categories of the form $D(A,\mathcal M)$.
4. With $0<p\le1$ fixed, the category defined in Theorem 5.3 and S.1,
   $D(\mathbf{Liquid}_p)$.

Termwise condensation of a complex Fréchet complex carries a $\underline{\mathbb C}$-action because each differential is complex-linear. After forgetting to a real liquid complex, multiplication by $i$ remains an internal endomorphism satisfying $J^2=-\operatorname{id}$. The complex tensor products and internal Hom of Chapter 8 use the full $\underline{\mathbb C}$-module structure in the complex coefficient category of CS26.

**Principle T.2 (Relations between the settings).** The categories are related as follows.

1. The solid category is the localization of $D(\mathbf{CondAb})$ at the Dirac-to-measure cofibers.
2. An analytic category is the localization of $D(A)$ at the analytic measure cofibers.
3. The solid theory is the case of the analytic ring $(\mathbb Z,\mathbb Z^\square)$.
4. The $p$-liquid theory is the category of analytic modules of the analytic ring $(\underline{\mathbb R},\mathcal M_{<p})$. Following S.1, its derived category is denoted by $D(\mathbf{Liquid}_p)$.
5. For a real topological vector space $E$ of Definition 5.7, the notation $\mathcal L_p(E)=\underline E$ means its condensation in $\mathbf{Liquid}_p$.

## T.2 The Input Theorems

The main development of Volume II uses the following inputs.

| Label | Input | Theory | Result developed in the book |
| --- | --- | --- | --- |
| T-I | Reflective localization for solid objects | Solid | Local objects, universal property, and formal orthogonality |
| T-II | Tensor-ideal property of the solid kernel | Solid | Monoidal descent, solid tensor products, rings, and modules |
| T-III | Tensor formula for profinite measures | Solid | Generator tests and scope of the calculations |
| T-IV | Reflective analytic localization | Analytic | Universal property of analyticization |
| T-V | Tensor-ideal property of the analytic kernel over a commutative base | Analytic | Analytic and relative tensor products |
| T-VI | Rational localization for discrete Huber pairs | Analytic | Descent for objects and morphisms |
| T-VII | $p$-liquid analytic ring | Liquid | The liquid categories |
| T-VIII | Classical complete spaces give liquid objects | Liquid | Condensation, type checks for Fréchet and Banach spaces, and the local lifting criterion |
| T-IX | Fréchet–Fredholm and Hodge inputs | Liquid and applications | Perfectness for finite-dimensional cohomology |

The inputs are recorded in the [register of input theorems](../INPUT_THEOREM_REGISTER.md) and in Appendix D of this volume.

## T.3 The Combined Structure Theorem

**Theorem T.3 (Structure established in Volume II).** Under T-I through T-IX, the following hold.

1. The category $D_\square(\mathbb Z)$ is stable closed symmetric monoidal.
2. Solid rings and their module categories have relative tensor products, internal Hom, and generator tests.
3. An analytic ring $(A,\mathcal M)$ gives a reflective local subcategory $D(A,\mathcal M)$.
4. Analyticization has the stated universal property and is compatible with tensor products over a commutative base.
5. Rational localization of discrete Huber pairs satisfies Čech descent for finite rational covers.
6. The $p$-liquid vector spaces form $\mathbf{Liquid}_p$, with derived category $D(\mathbf{Liquid}_p)$. A complex structure, when needed, is recorded by an internal endomorphism satisfying $J^2=-\operatorname{id}$.
7. In each degree of closed range of a Fréchet complex, topological cohomology is compatible with liquid cohomology after termwise condensation.
8. For the Dolbeault objects used in Volume III, the type checks, finite-dimensionality, and perfectness are those of Volume II.

**Proof.** Appendix Q, Theorem Q.15, gives items 1 and 2. Appendix R, Theorem R.17, gives items 3–5. Appendix S, Theorem S.14, gives items 6–8. They share the same form of analytic localization. Solid and liquid arise from different base rings and measure theories. Exactness for Fréchet complexes comes from Proposition 5.10, Corollary 5.11, and Proposition P.9. ∎

## T.4 Use in Volume III

In applying Volume II to Volume III, specify the following data.

1. For solid tensor products, whether the calculation takes place in $D_\square$ or in a solid module category.
2. For analytic modules, the analytic ring $(A,\mathcal M)$ and its localization.
3. For rational covers, the rational Čech descent result.
4. For Fréchet, Banach, and Dolbeault objects, Chapter 5 gives the liquid property of the termwise condensation. To compare cohomology, check closed range using Proposition P.9. With a complex structure, record the internal endomorphism in $D(\mathbf{Liquid}_p)$ satisfying $J^2=-\operatorname{id}$.
5. For finite-dimensional or perfect cohomology, identify the Fredholm–Hodge, Grauert, or other input used.

**Proposition T.4 (The categorical framework for applications).** The Dolbeault, Serre duality, GAGA, and HRR/GRR results of Volume III apply the solid, analytic, and liquid structures through T.3.

**Proof.** The objects of Volume III come from complex geometry. Their analytic or liquid types come from this volume, and classical finiteness and duality come from complex-geometric inputs. The framework of T.3 supplies the tensor products, internal Hom, localizations, and type and cohomology comparisons needed for the formulas. ∎

## T.5 Scope of the Proofs

Under the stated external inputs, Volume II supplies the following.

1. A category for each of the main objects.
2. A register of the substantive input theorems.
3. Proofs of the formal consequences for tensor products, Hom, modules, descent, classical spaces, and cohomology under strictness.
4. Type checks for the objects used in Volume III.
5. Examples distinguishing ordinary tensor products, ordinary completions, and Banach or Fréchet spaces from their solid or liquid counterparts.

The following proofs are external.

1. Existence of the solid reflection.
2. The tensor-ideal property of the solid kernel.
3. The implication from the analytic ring axiom to localization.
4. Rational descent.
5. Liquid measure theory and the criterion for classical complete spaces.

## T.6 Further Development of the Proofs

The development can be expanded in the following order.

1. Expand Q.4–Q.6 into a chapter on solid theory.
2. Expand R.4–R.13 into a chapter on analytic rings.
3. Expand S.1–S.3 into chapters on liquid measure theory, classical spaces, and strictness.
4. Give precise references and proof overviews for each input theorem.
5. Give complete solutions to the exercises in Q, R, S, and T.

## Exercises

1. Explain how item 4 of T.3 depends on R.9.
2. Explain how the closed-range assumption of item 7 of T.3 gives the two required local lifts.
3. Find a Dolbeault formula in Volume III and mark the parts of T.3 it uses.
4. Explain why the solid, analytic, and liquid theories are needed for the main development as well as the applications.
