# Lectures on Condensed Mathematics

By Glen Li and GPT 6.2 Sol

Send a topological space $X$ to its sets $\operatorname{Cont}(S,X)$ of continuous maps from compact Hausdorff test spaces $S$. This lets us study $X$ in terms of continuous families and their restrictions. Finite jointly surjective families provide a gluing rule. For families valued in abelian groups, the category of condensed abelian groups gives us exact sequences, projective resolutions, and derived tensor products. Moving on to analysis and geometry requires a choice of the measures that define complete modules. The solid and liquid constructions in these notes address that common problem.

## Questions for the four volumes

| Volume | Questions addressed |
| --- | --- |
| [Volume I: Foundations of Condensed Mathematics](volume-1/README.md) | How do continuous families glue? Why do extremally disconnected spaces detect epimorphisms and give projective objects? How can we use them to compute Ext and Tor? |
| [Volume II: Solid, Analytic, and Liquid Structures](volume-2/README.md) | How do finite Dirac combinations extend to measures? Which modules are complete for them? How do we define the associated tensor products, analytic base change, and localization? |
| [Volume III: Complex Geometry and Coherent Duality](volume-3/README.md) | How do we compute coherent cohomology, construct the Serre pairing, and compare algebraic and analytic results? How do these computations enter Riemann–Roch? |
| [Volume IV: Formalization, Computations, and Examples](volume-4/README.md) | How do we compute matching conditions, derived operations on cyclic groups, and non-Dirac measures? Which calculations carry over to spectra or to the pro-étale setting? |

## Prerequisites and reading order

To begin Volume I, you should know compact Hausdorff spaces, functors, and finite limits. From Chapter 8 onward, you will need exact sequences and complexes of abelian groups. Volume II explains derived and stable category notation as it arises. For Volume III, you should know the basics of complex manifolds, holomorphic vector bundles, and sheaf cohomology. The GAGA and Riemann–Roch chapters also use schemes, coherent sheaves, and characteristic classes. For Chapters 7 and 8 of Volume IV, review étale morphisms and spectra, respectively.

| Unit | Reading order | In-class computation |
| --- | --- | --- |
| Test spaces and condensed sets | Volume I, Prelude through Chapter 5 | Recover the topology of a convergent sequence and check matching families on a finite cover. [Getting started with Volume I](volume-1/README.md#reading-the-main-chapters) |
| Projective generators and derived operations | Volume I, Chapters 6–11 | Lift along extremally disconnected test objects, then use the two-term multiplication resolution to compute Ext and Tor. [Volume IV, Chapter 3](volume-4/03_ext_tor_computation_templates.md) |
| Measures, complete modules, and analyticization | Volume I, Chapters 12–14, then Volume II, Chapters 1–5 | Compare the ordinary and solid tensor products and test whether a continuous family in a Fréchet space lifts. [Reading order for Volume II](volume-2/README.md#reading-paths) |
| Selected geometry and homotopy | For non-Archimedean geometry, read Chapters 6 and 7 of Volume II. Read the complex geometry in Volume III in order. For spectra and pro-étale geometry, choose sections from Volume IV. | [The projective-line calculation in Volume III](volume-3/README.md#a-running-calculation-mathbb-p1-and-mathcal-o-3) · [Computations in Volume IV](volume-4/README.md#computations-and-formalization) |

Open the book manifest in Markdown Book to read through the volumes in order and jump between each numbered chapter exercise and its solution. Each chapter also links to its volume's solutions for use in an ordinary Markdown reader.

## Reading paths by topic

Readers who already know sheaf theory can start with the explicit sheaf condition and move on to projective objects. Next, compare the Ext formula for a discrete source with an example in which evaluation at a point loses an extension class.
[Explicit sheaf condition](volume-1/03_condensed_sets.md#combining-a-covering-family-into-one-surjection) · [Ext comparison](volume-1/08_exactness_and_first_ext.md#85-differences-from-ordinary-abelian-groups)

- **Non-Archimedean geometry.** From the integer-valued measure example in Volume I, move to solid modules and analytic rings in Volume II.
  Continue with discrete Huber pairs, rational descent, and $f_!$. First try computing a rational open in Volume IV to see whether the underlying ring changes or the subring of bounded elements changes. [Volume II, Chapter 6](volume-2/06_discrete_huber_pairs_and_analytic_rings.md) · [Volume IV, Chapter 5](volume-4/05_analytic_ring_examples.md)
- **Functional analysis and complex geometry.** In Volume II, first see how a continuous surjection of Fréchet spaces lifts
  continuous families of parameters. In Volume III, apply the same lifting result both to the differential onto its image and to the surjection from closed forms to cohomology. Starting with the Čech representative of $\mathcal O_{\mathbb P^1}(-3)$, construct smooth forms and compute condensed cohomology, the duality pairing, and the Euler characteristic.
  [Lifting Fréchet families](volume-2/05_liquid_vector_spaces.md#55-local-lifting-and-exactness) · [From Laurent representatives to condensed cohomology](volume-3/04_finiteness_of_coherent_cohomology.md#from-laurent-representatives-to-condensed-cohomology) · [The running calculation in Volume III](volume-3/README.md#a-running-calculation-mathbb-p1-and-mathcal-o-3)
- **Computation and homotopy.** Start with finite covers and cyclic condensed groups in Volume IV. When you reach condensed spectra, try the cover from two points to
  one point and compare the homotopy equalizer with the limit of the entire Čech diagram. The comparison between pro-étale and pyknotic objects provides a route to the condensed fundamental group. [Reading order for Volume IV](volume-4/README.md) · [The two-point cover](volume-4/08_catalogue_and_open_problems.md#81-from-equalizers-to-hyperdescent)

## Proofs and exercises

The chapters give foundational proofs and derive formal consequences of external inputs. Volume I proves Gleason projectivity and constructs irreducible covers. For Nöbeling's theorem, the main analytic structure theorems, and external inputs from classical complex geometry, the hypotheses and sources appear at the point of use. The theorem index links to the relevant chapter or appendix. Each chapter's exercises link to solutions and back.
[Theorem index](THEOREM_INDEX.md) · [External theorems and sources](INPUT_THEOREM_REGISTER.md)

[Glossary](GLOSSARY.md) · [Solutions to exercises in the four volumes and their appendices](SOLUTIONS.md) ·
[The roles of the main chapters and appendices](MAINLINE_ARCHITECTURE.md)
