# Dependencies in Lectures on Condensed Mathematics

By Glen Li and GPT 6.2 Sol

This guide records proof dependencies across the four volumes and identifies the external theorems used by each result. The proofs themselves appear in the chapters and appendices.

## Overview

```mermaid
flowchart TD
  A0["Universes, the κ cutoff, and small skeletons"] --> A["Sites and the sheaf condition"]
  A["Sites and the sheaf condition"] --> B["Condensed sets"]
  A --> C["Sheaves of abelian groups"]
  C --> D["Condensed abelian groups"]
  D --> E["Projective generators, Ext, and Tor"]
  E --> F["Derived tensor products"]
  D --> G["Solid objects"]
  F --> G
  G --> H["Solid tensor products and modules"]
  D --> I["Analytic rings"]
  F --> I
  H -.-> I
  I --> J["Liquid vector spaces"]
  I --> K["Huber pairs and rational localization"]
  K --> L["f_! and coherent duality"]
  J --> M["Analytic and liquid methods in complex geometry"]
  L --> M
  M --> N["Dolbeault, finiteness, and Serre duality"]
  N --> O["GAGA, HRR, and the six operations"]
  E --> P["Computations and formalization"]
  H --> P
  I --> P
  O --> P
```

## Dependencies within Volume I

```mermaid
flowchart TD
  V1_A["Appendix A: Universes and the κ cutoff"] --> V1_1
  V1_A --> V1_2
  V1_1["01 Sites, covers, and sheaves"] --> V1_3["03 Condensed sets"]
  V1_2["02 Compact Hausdorff and profinite spaces"] --> V1_3
  V1_1 --> V1_C["Appendices C/H: Sheafification and exactness"]
  V1_C --> V1_4["04 Condensed abelian groups"]
  V1_2 --> V1_5["05 Comparison of test sites"]
  V1_B["Appendix B: Comparison of sites"] --> V1_5
  V1_D["Appendix D: Stone duality and Gleason"] --> V1_6["06 Extremally disconnected spaces"]
  V1_N["Appendix N: Proof of Stone duality"] --> V1_D
  V1_J["Appendix J: Regular opens and Gleason covers"] --> V1_D
  V1_O["Appendix O: Proofs of Gleason projectivity"] --> V1_6
  V1_N --> V1_O
  V1_J --> V1_O
  V1_6 --> V1_7["07 Free and projective objects"]
  V1_6 --> V1_K["Appendix K: Detection on extremally disconnected covers"]
  V1_K --> V1_8
  V1_7 --> V1_8["08 Exactness and Ext"]
  V1_E["Appendices E/H: Sheaves of modules and derived tools"] --> V1_9["09–11 Tensor products, modules, and Tor"]
  V1_8 --> V1_11["11 Tor"]
  V1_G["Appendices G/M: Ext and Tor calculations"] --> V1_11
  V1_F["Appendix F: Nöbeling"] --> V1_12["12 Solid objects"]
  V1_P["Appendix P: Proofs of Nöbeling's theorem"] --> V1_12
  V1_12 --> V1_13["13 Solid tensor products"]
  V1_13 --> V1_14["14 Analytic rings"]
  V1_14 --> V1_15["15 Globalization and duality"]
  V1_L["Appendix L: Counterexamples at the boundaries"] -. checks hypotheses .-> V1_1
  V1_L -. checks hypotheses .-> V1_5
  V1_L -. checks hypotheses .-> V1_11
```

## Main dependencies in Volume II

| Result | Proved in these notes | External input |
| --- | --- | --- |
| $D_\square(\mathbb Z)$ is a reflective local subcategory | Local objects, local equivalences, and the universal property | Existence of Bousfield localization |
| Existence of the solid tensor product | The tensor-ideal condition implies monoidal descent | The solid kernel is a tensor ideal |
| Universal property of analyticization | The left adjoint and Hom equivalence | Analytic ring conditions |
| Rational localization of Huber pairs | Type checks and the form of Čech descent | Scholze's theorem on Huber pairs |
| $f_!$ and the projection formula | Form of the adjunction and tensor formula in a stable category | Scholze's coherent duality construction |
| Internal Hom formula for $f^!$ | Closed monoidal adjunction and derivation from the projection formula | The projection formula |
| Long exact sequences of Ext and Tor and dimension shifting | Horseshoe lemma and the long exact sequence of a short exact sequence of complexes | Enough projectives |
| Rational Čech descent | Čech nerves, totalization, local equivalence, and local detection of zero objects | Scholze's rational descent |
| Detection on generators | Detecting natural transformations, full faithfulness, and equivalences on compact generators | The specified solid or analytic generators |
| Analytic ring checklist | Cofiber criterion, finite test objects, and failure cases | Reflectivity, the tensor ideal, and rational descent |
| Scope of liquid methods | Condensation of topological vector spaces, Fréchet inverse limits, and local lifting for exactness | Liquid membership of classical complete spaces |
| Monoidal Bousfield localization | Monoidal descent from the tensor-ideal property, with formulas for commutative algebras and relative tensor products | Presentable localization and the solid and analytic kernels being tensor ideals |
| Closed monoidal localization | Internal Hom of local objects, comparison for dualizable objects, and scope of the right adjoint Hom formula | Closed monoidal structure |
| Generators of the solid localization kernel | Solid objects as $K_S$-local objects, generation by cofibers, and the universal property of solidification | Existence of the solid reflection and tensor-ideal property of the kernel |
| Analytic rational descent | Analytic tensor products, rational localization, and gluing of objects and morphisms | Rational Čech descent |
| Presentable stable localization | Idempotence, orthogonality of local and acyclic objects, localizing kernel, and detection of local equivalences | Existence of accessible reflective localization |
| Strict comparison for liquid Fréchet spaces | Closed images make boundaries and cohomology quotients Fréchet. The open mapping theorem and completeness give profinite parameter lifting and comparison of condensed cohomology. | Liquid membership of classical spaces. For particular elliptic complexes, closed range and finiteness use Hodge and Fredholm theory. |
| Main solid theorems | Combining the results on solid local objects, tensor products, rings and modules, and checks on generators | Solid reflective localization, the tensor-ideal kernel, and tensor products of profinite measure objects |
| Main analytic theorems | The universal property and tensor product of analyticization, Huber pair localization, and consequences of descent | Analytic reflective localization and rational Čech descent |
| Main liquid theorems | Cohomology of condensed strict complexes, Fredholm perfectness, and the types of Dolbeault objects | The $p$-liquid analytic ring, liquid membership of classical spaces, and Fredholm and Hodge theory |
| Putting the results of Volume II together | Solid and liquid as different analytic rings and their use in Volume III | The main solid, analytic, and liquid theorems |
| Existence of the solidification reflection | Localization at a set of generators, local object criterion, localizing kernel, and Dirac-to-measure orthogonality | Presentability of $D(\mathbf{CondAb})$ and Scholze's identification of solidification |
| Tensor-ideal property of the solid kernel | Criterion on generators, universal tensor property of free condensed objects, and reduction to measure tensor products | Profinite measure tensor formula and $\ker L^\square=\mathcal N_\square$ |
| Analytic localization | Analytic cofibers and locality, universal property, formal consequences of tensor descent, and the solid case | Localization and the tensor-ideal kernel from the analytic ring axioms |
| Rational Čech descent | Čech nerves, descent for mapping spaces, reflective localizations compatible on intersections, joint zero detection, and finite-limit gluing | Compatibility of Huber rational localizations and detection of zero jointly on a cover |
| Classical spaces in the liquid category | Condensation of topological vector spaces, separate tests for membership and strictness, cohomology comparison, and Fredholm perfectness | Liquid membership of classical spaces and Dolbeault, Fredholm, and Hodge theory |
| Relations among the main results of Scholze and Clausen–Scholze | Connecting condensed, solid, analytic, and liquid objects with $f_!$ and complex geometry | The Scholze and Clausen–Scholze inputs in this table |

## Main dependencies in Volume III

| Result | Proved in these notes | External input |
| --- | --- | --- |
| Computing sheaf cohomology by Dolbeault | A fine resolution is acyclic | Dolbeault lemma |
| Čech computation on a Stein cover | Čech-to-derived spectral sequence and the acyclic cover theorem | Cartan B and Stein covers |
| Finiteness of coherent cohomology | A finite complex gives finite-dimensional cohomology | Grauert finiteness or Hodge–Fredholm theory |
| Serre duality formula | Pairing signs, low-dimensional examples, and linear algebra consequences | Perfectness and the trace theorem |
| GAGA | Comparison of meanings and proof dependencies | Serre's GAGA theorem and the Clausen–Scholze setting |
| HRR | Example on $\mathbb P^1$ and the Euler characteristic check | HRR theorem |
| Derived Serre duality | Chain-level pairing, perfectness as a quasi-isomorphism, and the trace and counit | Perfectness of Serre duality |
| Formal consequences of GAGA and Riemann–Roch | Derived equivalence from exact equivalence, additivity in $K_0$, and a characteristic number on $\mathbb P^1$ | GAGA and Riemann–Roch theorems |
| Fredholm form of coherent finiteness | Hodge decomposition identifies cohomology with harmonic forms. Finite-dimensional Fredholm kernel gives finiteness of cohomology. | Elliptic regularity and Hodge decomposition |
| Propagation of finiteness | Finite filtrations, spectral sequences, and finite acyclic resolutions preserve the required finite dimensionality | Finiteness from Grauert or Fredholm and Hodge theory |
| Formal properties of the Dolbeault resolution | Čech vanishing for fine sheaves and computation of $R\Gamma$ by an acyclic resolution | Dolbeault lemma and partitions of unity |
| Ext–Serre duality for coherent sheaves under resolution hypotheses | Finite locally free resolution, derived Hom, and duality for finite complexes | Serre perfectness for vector bundles and existence of the resolution |
| Formal algebra for Riemann–Roch | Additivity and multiplicativity of the Chern character, multiplicativity of the Todd class, and the homomorphism on $K^0$ | Chern classes, splitting principle, and HRR |
| Derived GAGA comparison | From exact equivalence to $D^b$ and from cohomology comparison to $R\Gamma$ | Serre's GAGA theorem and properness |
| Local Dolbeault exactness | Cauchy–Green and the polydisc homotopy, with exactness of sheaves with coefficients | The one-variable fundamental solution and estimates |
| Cohomology on $\mathbb P^n$ | Čech decomposition into Laurent monomials, vanishing in intermediate degrees, and Euler characteristic | Cartan B and the standard affine cover |
| Serre duality on $\mathbb P^n$ | Canonical bundle, Čech residue, and perfect pairing of monomials | Euler sequence and Appendix S |
| HRR on $\mathbb P^n$ | Calculating the Chern character, Todd class, and residue coefficients, and comparing Euler characteristics | Euler sequence and the cohomology ring |
| Stein and Cartan tools | Finite generation near a compact set, acyclic Stein covers, and exactness of global sections | Cartan A and B |
| Finite resolutions of coherent sheaves | Lifting a free resolution at a stalk to a local sheaf resolution, and coherence of local Ext | Finite global dimension of regular local rings |
| Propagation of finiteness | Hypercohomology spectral sequence of a finite locally free resolution | Finiteness for vector bundles and existence of a global resolution |
| Projective GAGA | Dévissage for cohomology comparison, full faithfulness, and the argument for essential surjectivity | Serre twisting and finite presentation on the analytic side |
| Elliptic Hodge theory | Hilbert complexes, harmonic representatives, and finite-dimensional cohomology | Elliptic Fredholm and Hodge theory |
| Hodge proof of Serre duality for vector bundles | Descent of the Dolbeault pairing, nondegeneracy via Hodge star, and finite-dimensional perfectness | Compatibility of Hodge star and Laplacian |
| Cartan A and B proof components | Consequences of Oka coherence, Cartan B from Cousin vanishing, and Cartan A from jet lifting | Weierstrass, Oka, and Cousin |
| Grauert finiteness | Finite-dimensional cohomology by proper direct image to a point, and coherence of derived direct images | Grauert's direct image theorem |
| General Serre duality | The dualizing complex and the Ext–Serre pairing from global duality | Existence of a dualizing complex |
| General GRR | HRR as a consequence of GRR, additivity, and compatibility with composition | Chern character, Todd class, and GRR |
| Weierstrass division and Oka coherence | Division by a distinguished polynomial, finite generation of relations, and local sheaf coherence | Weierstrass division |
| Runge, Cousin, and Cartan | Cousin splitting on two opens, vanishing of higher cocycles after refinement, and Cartan B | Runge approximation and the Cousin theorem |
| Hörmander vanishing on Stein spaces | L2 solutions to $\bar\partial$, elliptic regularity, vanishing for free sheaves, and propagation along finite resolutions | Hörmander's estimate |
| Projective GAGA graded module | Serre correspondence、twist cohomology comparison、Hom kernel、essential surjectivity | analytic finite generation |
| Constructing Grothendieck duality | Smooth $f^!$, Koszul duality for regular immersions, trace, and global duality | Independence of factorization and the trace theorem |
| GRR proof components | Projective bundles, zero sections, deformation to the normal cone, and graph factorization | Specialization and excess intersection |
| Estimates for Weierstrass division | Cauchy truncation estimate, Neumann series, uniqueness, continuous dependence, and finite generation of relations | Choice of a radius for contraction and Weierstrass preparation |
| Closed range in the Hörmander argument | Hahn–Banach from the basic estimate to a solution operator, and closed range for the Hilbert complex | Bochner–Kodaira–Nakano and elliptic regularity |
| Grauert's Banach complex | Coherence of cohomology for a finite free complex, semicontinuity, and the base change criterion | Privileged coverings and finite generation |
| Formal GAGA | From formal functions to Hom comparison, and full faithfulness and essential surjectivity in Grothendieck existence | The theorem on formal functions and algebraization of analytic formal objects |
| Localization in GRR | Gluing local errors, composition of proper pushforwards, and composition of elementary factors | $K$-theory localization and localized Chern characters |
| Main complex geometry theorems | Combining finiteness, Serre duality, GAGA, HRR and GRR, and the condensed analytic setting | The major complex geometry inputs in this table |
| Relations among the Clausen–Scholze results in complex geometry | The setting, Dolbeault and liquid methods, finiteness, duality, GAGA, HRR and GRR, and the six operations | Clausen–Scholze's construction and the major classical inputs |

## Main dependencies in Volume IV

Volume IV uses the first three volumes to develop reusable computations. Its dependencies are as follows.

1. Sheaf equalizer calculations use Volume I, Chapter 1 and Appendices C and H.
2. The Ext and Tor templates use Volume I, Chapters 7–11 and Appendices G and H.
3. The solid tensor examples use Volume I, Chapters 12–13 and Volume II, Appendix E.
4. The analytic and liquid examples use Chapters 3–5 of Volume II.
5. The pro-étale comparison uses Bhatt–Scholze's theory of weakly étale objects and covers, and Wolf's hypercomplete comparison.
6. Pyknotic and condensed homotopy use the basic definitions of Barwick–Haine and the condensed fundamental group calculation of Haine et al.
7. The obligations for formalizing the foundations use Volume I's sheafification, projectivity of extremally disconnected spaces, and proofs for Ext and Tor.
8. Condensed spectra use hypercomplete comparison on the extremally disconnected basis, linear module spectra, and Bousfield localization from Volume II.
   The complex analytic and light solid six operations use the geometric inputs from CS26 and RC26, respectively.

## Using these dependencies

When adding a chapter, check its dependencies in the following order.

1. For a result using only sheaves, abelian categories, or homological algebra, prefer to prove it in the notes.
2. For a result using the main solid, analytic, or liquid constructions, identify the Scholze input theorem.
3. For deep complex geometry, identify the classical or Clausen–Scholze input theorem.
4. Treat an introduction to a further direction as such when citing it in later proofs.
5. For a hypothesis that seems merely technical, first check Volume I, Appendix L for examples of failure without it.
6. Record external inputs in the [external theorem register](INPUT_THEOREM_REGISTER.md). A term used for the first time to name a structure should have a [glossary entry](GLOSSARY.md).
