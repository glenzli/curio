# Notation for Volume II

We use the conventions from [Volume I](../volume-1/NOTATION.md).

## Fixed Notation

- $\mathbf{CondAb}$ denotes the category of condensed abelian groups.
- $\mathbf{Solid}$ denotes the category of solid abelian groups.
- $D(\mathbf{CondAb})$ is the unbounded derived stable $\infty$-category of condensed abelian groups at the fixed $\kappa$-level. Statements about triangulated categories refer to its homotopy category.
- $D_{\square}(\mathbb Z)$ denotes the derived category of solid complexes.
- $D_{\square}(B)$ is the stable category of modules over the commutative algebra object $B\in D_\square(\mathbb Z)$.
- $\mathbb Z^\square[S]$ is the free solid abelian group on the profinite set $S$.
- $M^\square$ denotes solidification.
- $L^\square$ is the derived solidification functor.
- $\otimes^{L,\square}$ denotes the derived solid tensor product.
- $(A,\mathcal M)$ is an analytic ring.
- $(A,\mathcal M)\text{-}\mathbf{Mod}$ is the category of analytic modules.
- $K_S^{\mathcal M}$ denotes $\operatorname{Cone}(A[\underline S]\to\mathcal M[S])$.
- $L_{(A,\mathcal M)}$ denotes the analyticization functor.
- $\mathcal M_p[S]$ and $\mathcal M_{<p}[S]$ are measure objects of type $p$ in liquid theory.
- $\mathbf{Liquid}_p$ is the full subcategory of condensed abelian groups satisfying the unique extension condition for $\mathcal M_{<p}[S]$, with $0<p\le1$ fixed.
- $\mathcal L_p(E)$ records that the condensed module $\underline E(S)=\operatorname{Cont}(S,E)$ associated to the classical topological vector space has been shown to lie in $\mathbf{Liquid}_p$. It introduces no additional realization object.
- $(A,A^+)$ is a discrete Huber pair.
- $A^\square=(A,A)^\square$ is the analytic ring associated to the finitely generated $\mathbb Z$-algebra $A$, with subring of bounded elements $A$.
- $(A,A_{\mathbb Z}^+)^\square$ denotes the analytic ring relative to $\mathbb Z$. Here $A_{\mathbb Z}^+$ is the integral closure of the image of $\mathbb Z$ in $A$.
- $\operatorname{Spa}(A,A^+)$ is the valuation space of a Huber pair.
- $f_!$ denotes compactly supported pushforward.
- $f^!$ is right adjoint to $f_!$.
- $\omega_f=f^!\mathbf1_Y$ is the relative dualizing object of Chapter 7, and $\mathbf1_Y$ is the tensor unit in the target category.

## Conventions

- An input theorem is a formal theorem used in this volume whose full proof is external to the place where it is invoked.
- Volume I always means [Lectures on Condensed Mathematics, Volume I](../volume-1/README.md).
- A formula that requires a size convention inherits the universe convention from Volume I, Appendix A.
- An unadorned test object $S$ belongs to $\mathbf{ProFin}_\kappa$ or $\mathbf{ED}_\kappa$. In the fixed-level exposition, “all sets $I$” means $|I|<\kappa$.
- $R\operatorname{Hom}$ denotes derived Hom with values in ordinary derived abelian groups. $R\underline{\operatorname{Hom}}$ denotes internal derived Hom in condensed abelian groups.
- In Appendix K, $\operatorname{Map}_{\mathcal C}$ is the mapping space and $\operatorname{map}_{\mathcal C}$ is the mapping spectrum. The mapping-space criterion over all shifts is equivalent to the mapping-spectrum criterion.
- Interpret $\operatorname{Cone}$ as the cofiber in the stable enhancement. The cone in the triangulated category is not a functorially chosen object.
- A continuous surjection is condensed-effective if it satisfies the local lifting condition for profinite parameter families in Definition 5.8. Continuous linear surjections of Fréchet spaces satisfy that condition by Corollary 5.11. Condensed strictness for complexes requires lifting both for images and for quotients, as in Proposition P.9.
