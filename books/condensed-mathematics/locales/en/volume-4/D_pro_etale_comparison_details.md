# Appendix D: Details of the comparison with pro-étale geometry

## D.1 The two sites

The basic test site for condensed mathematics can be taken to be compact Hausdorff spaces.

$$
\mathbf{CHaus}.
$$

The objects are compact Hausdorff spaces, with covers usually given by finite jointly surjective families.

In pro-étale geometry, for a scheme $X$ take

$$
X_{\operatorname{proet}}.
$$

In Bhatt–Scholze's original convention, an object is a weakly étale scheme $U\to X$, so the map and its diagonal are both flat. The covers are fpqc. The description using pro-étale inverse limits gives the same Grothendieck topology by an external comparison theorem.

The sites have different objects and covers. The parallels below concern proof techniques, local objects, and cohomological control.

## D.2 Comparison of the sites

| Topic | Condensed mathematics | Pro-étale geometry |
| --- | --- | --- |
| Basic site | Compact Hausdorff, profinite, or extremally disconnected test spaces | Weakly étale objects over $X$ with fpqc covers |
| Typical object | $S\in\mathbf{CHaus}$ | Weakly étale $U\to X$ |
| Key local objects | Extremally disconnected compact Hausdorff spaces | w-contractible or similar objects |
| Main uses | Topological algebra, functional analysis, and solid, analytic, and liquid structures | Local and geometric control of étale cohomology |
| Shared techniques | Sheaves, covers, common refinements, and projective test objects | Sheaves, covers, common refinements, and projective test objects |

## D.3 The common abstract argument

Let $\mathcal C$ be a site and let $\mathcal P\subset\mathcal C$ be a family of objects. Suppose the following conditions hold.

1. Every $U\in\mathcal C$ is covered by objects of $\mathcal P$.
2. The family $\mathcal P$ is sufficiently stable under fiber products and common refinements.
3. Objects of $\mathcal P$ are projective for the relevant lifting problems against covers.

Then many sheaf calculations reduce to calculations on $\mathcal P$.

**Proposition D.3.1.** Under these hypotheses, suppose $F$ is a sheaf with $F(P)=0$ for every $P\in\mathcal P$. If covers by objects of $\mathcal P$ detect sections, then $F=0$.

**Proof.** For any $U$, choose a $\mathcal P$-cover $\{P_a\to U\}$. The sheaf condition gives an injection

$$
F(U)\to\prod_aF(P_a).
$$

The right side is $0$, so $F(U)=0$. This holds for every $U$, giving $F=0$.

The argument shows how a sufficiently large family of good test objects can detect a sheaf.

## D.4 Controlling higher cohomology

If the objects of $\mathcal P$ detect sections and have suitable vanishing properties for sheaf cohomology, they can also be used to compute higher cohomology. Projectivity of extremally disconnected objects controls many derived computations in condensed mathematics. The w-contractible objects play a similar role in pro-étale theory.

The scope of this comparison can be stated as follows.

1. Both theories use projective local objects to simplify sheaf cohomology.
2. Extremally disconnected spaces and w-contractible objects belong to different sites and have different definitions.
3. A sheaf on $\mathbf{CHaus}$ can only be transferred to $X_{\operatorname{proet}}$ after a comparison has been specified.

## D.5 Relation to the complex geometry of Volume III

Volume III uses condensed mathematics to organize topological vector spaces, analytic modules, Dolbeault complexes, and coherent cohomology. The pro-étale site arises more often in arithmetic geometry and étale cohomology.

Both settings illustrate how changing sites can make geometric calculations easier. When there are too few projective objects or the covers do not give enough cohomological control, a larger or different site may provide local objects better suited to computation.

There is also a comparison theorem. For a coherent scheme $X$, Wolf proves that its hypercomplete pro-étale $\infty$-topos is equivalent to the category of continuous representations of $\operatorname{Gal}(X)$ in pyknotic spaces. This uses the Galois category as the intermediary. Coherence and hypercompleteness are hypotheses of the theorem. Section 7.6 gives the precise statement used here.

## D.6 Common errors

Error 1: Treating a profinite set as a pro-étale cover of a scheme.

Correction: A profinite set can be a condensed test object. A covering object in the pro-étale site must carry a weakly étale structure map to $X$ and satisfy the fpqc covering condition.

Error 2: Directly comparing the value $F(S)$ of a condensed sheaf with the value $G(U)$ of an étale sheaf.

Correction: Specify a functor or geometric construction relating $S$ and $U$. Without one the parallel is only formal.

Error 3: Interpreting “extremally disconnected” as the same property on every site.

Correction: Projective local objects have site-specific definitions. Compare their properties using those definitions.
