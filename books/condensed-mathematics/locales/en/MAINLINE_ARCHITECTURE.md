# How the Lectures Fit Together

By Glen Li and GPT 6.2 Sol

## Dependencies in the main text

Volume I starts by computing the self-overlap of a finite discrete cover. It uses this to split the sheaf condition into a finite disjoint union condition and a condition for a single surjection. Global lifting on extremally disconnected spaces detects exactness and provides projective generators. Chapter 8 gives conditions under which Ext from a discrete source can be computed by evaluation at a point, then uses continuous families of real numbers to show where this stops working. At the end of the volume, integer-valued measures connect finite free objects with profinite parameters and motivate the solid tensor product of Volume II. [Volume I, Chapter 8](volume-1/08_exactness_and_first_ext.md)

Volume II begins with solid modules and abstracts the definitions of analytic rings and complete modules. Solid and $p$-liquid structures use the same framework with different coefficients and measures. The ordinary ring map $\underline{\mathbb Z}\to\underline{\mathbb R}$ does not directly give analytic base change from the solid integers to the real liquid ring. The counterexample explains why the two applications must specify measures separately. [Volume II, Proposition 5.12](volume-2/05_liquid_vector_spaces.md)

Volume III starts with classical coherent sheaves, perfect complexes, and the associated analytic objects. Dolbeault theory provides the complex, finiteness controls its cohomology, and Serre duality constructs the pairing. GAGA compares algebraic and analytic objects on proper schemes. Riemann–Roch computes the Euler characteristic from the specified $K$-class and cohomology theory. The chapter on the six operations places the pushforward, duality, and base change used here within the precise scope of the available constructions. [Volume III contents](volume-3/README.md)

Use Volume IV as needed. Chapter 2 takes the self-overlap counterexample from Volume I and computes the Čech differential. Chapter 1 gives a formal specification. In Chapter 8, a two-point cover compares the homotopy equalizer of two coface maps with the limit of the entire Čech diagram. The chapter then applies the Ext and Tor resolution of Chapter 3 to linear mapping spectra and relative tensor products. Chapter 7 and Appendix E give another route from pro-étale geometry to pyknotic representations and the condensed fundamental group.
[Volume IV contents](volume-4/README.md) · [Changing degree conventions for mapping spectra](volume-4/08_catalogue_and_open_problems.md#82-eilenbergmac-lane-objects-and-derived-sections)

## Running examples

| Example | First calculation | Later uses |
| --- | --- | --- |
| The convergent sequence $\mathbb N\cup\{\infty\}$ | Volume I recovers the topology from continuous families, then compares local lifting with a linear section of the even–odd cover. | Chapter 5 of Volume IV uses eventually constant functions to construct a non-Dirac integer-valued measure. Chapter 7 uses the same space to construct a pro-étale parameter object over a field. |
| The cyclic condensed group $\underline{\mathbb Z/n}$ | Chapter 3 of Volume IV computes Ext and Tor using the two-term resolution given by multiplication by $n$. | Chapter 8 uses that resolution to identify the types of global, internal, and $H\underline{\mathbb Z}$-linear maps, then checks whether a representative after localization can be used for base change. |
| $\mathcal O_{\mathbb P^1}(-3)$ | Appendix H of Volume III gives a Čech quotient and Laurent representatives. | Chapter 4 replaces those representatives with smooth forms and computes the closed range and condensed cohomology. Chapter 5 normalizes the integral of the same pair of representatives as a residue. Chapters 6 and 7 compute the analytification and Euler characteristic. |

## Main chapters and appendices

The main text keeps the definitions needed for the next concept, the first reproducible calculation, and the results used later. The appendices contain formal specifications, longer classical proofs, generalizations, and separate references. When a proof is reused, the text links to the full argument and identifies any new hypotheses or outputs. For example, applying the cyclic-group resolution in the category of module spectra in Chapter 8 requires specifying the coefficient ring and interpreting the cofiber.

The first use of an external theorem and the register both identify its full hypotheses. An outline explains the route to an external result. The scope of the proofs supplied here is determined by the actual derivations in the chapters and appendices.
[External theorem register](INPUT_THEOREM_REGISTER.md) · [Cross-volume dependencies](DEPENDENCY_GRAPH.md)

Future additions should first address gaps in the main line. For example, pair an abstract criterion for localization with a concrete functor that fails to descend, or show exactly where the proof of a geometric theorem fails once a hypothesis is removed. A result with a full proof needs a detailed derivation in only one place. New references on the same topic can follow the nearest worked example.
