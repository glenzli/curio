# Appendix A: Formalizing condensed computations

Chapter 1 constructs matching families and their restriction and gluing maps for set-valued sheaves. This appendix lists the objects, hypotheses, and outputs to check when moving the construction to a category theory library. [Volume IV sources](SOURCES.md)

## A.1 Sites, matching families, and equalizers

1. Fix the universe and Grothendieck topology of $\mathcal C$. When starting from a covering family, specify how the sieve it generates
   covers. The pretopology must also account for the empty family.
2. For a covering family, construct the two arrows from the product of local sections to the product of sections on the overlaps. For a self-overlap,
   retain both projections. The set-valued proof compares values pointwise. In a target category with finite limits, check the restriction map using the universal property of the cone.
3. In the compact Hausdorff example, first identify the coproduct map of a finite jointly surjective family as a quotient map. Given a matching family,
   descend along that quotient map to obtain continuous gluing. [Chapter 2](02_site_and_sheaf_computations.md)

## A.2 Comparison of sites

Volume I, Appendix B starts from compatible sections on the subsite and takes a limit over the opposite of $\mathcal D/U$. For formalization, specify the size of the slice indexing category and how covers are refined. For two choices of refinement, compare the sections on a common refinement. Separatedness then gives the same gluing. For the extremally disconnected subsite, double intersections can first be covered by extremally disconnected objects, so matching is still stated on the subsite. [Covering-dense comparison](../volume-1/B_site_comparison_theorem.md)

Mathlib already includes the comparison for coherent topologies. Check the limit hypotheses on the target category, the universe of the site, and the convention for covers when using these declarations. [Chapter 1's library references](01_formalized_condensed_mathematics.md)

## A.3 Homological computations

Start with a two-term projective resolution $0\to P_1\to P_0\to M\to 0$. With Hom, check the chain homotopy comparison and identify the extension class it yields. For tensor products, also check flatness of the projective terms or give a K-flat replacement directly. Projectivity in condensed abelian groups can be derived from evaluation on extremally disconnected spaces preserving epimorphisms. Chapter 3 gives the computation. [Two-term resolutions for Ext and Tor](03_ext_tor_computation_templates.md)

To verify a concrete example first, start with the multiplication-by-$n$ resolution of $\underline{\mathbb Z/n}$. Computing solid or analytic tensor products also requires the relevant tensor and localization formulas in the target category. Volume II specifies these inputs. [Proof obligations](F_formal_proof_obligations_for_condensed_basics.md)
