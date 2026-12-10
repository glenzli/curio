# Notation

## Set theory and categories

- Fix an uncountable strong limit cardinal $\kappa$ and Grothendieck universes
  $\mathcal U\in\mathcal V$, as in Appendix A. Test spaces have underlying sets of cardinality less than $\kappa$, sheaves take $\mathcal U$-small values, and the categories are considered in $\mathcal V$.
- $\mathbf{Set}$ is the category of sets.
- $\mathbf{Ab}$ is the category of abelian groups.
- $\mathbf{Top}$ is the category of topological spaces.
- $\mathbf{CHaus}_\kappa$ is the chosen skeleton of $\kappa$-small compact Hausdorff spaces.
  The notation $\mathbf{CHaus}$ without a subscript refers to the same fixed level.
- $\mathbf{ProFin}_\kappa$ is the skeleton of $\kappa$-small profinite sets. The same convention applies to the notation without a subscript.
- $\mathbf{ED}_\kappa$ is the skeleton of $\kappa$-small extremally disconnected compact Hausdorff spaces. The same convention applies to the notation without a subscript.
- For a category $\mathcal C$, write
  $$
  \widehat{\mathcal C}=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set})
  $$
  for its category of set-valued presheaves.
- The Yoneda embedding is
  $$
  y:\mathcal C\to \widehat{\mathcal C},\qquad
  U\mapsto h_U=\operatorname{Hom}_{\mathcal C}(-,U).
  $$

## Sites and sheaves

- If $J$ is a Grothendieck topology on $\mathcal C$, write
  $$
  \operatorname{Sh}(\mathcal C,J)
  $$
  for the category of sheaves.
- On the condensed site, the index set $I$ of a basic cover $\{U_i\to U\}_{i\in I}$ is finite, and we allow
  $I=\varnothing$. The empty family covers only the empty object and forces $F(\varnothing)=*$, or the zero group for abelian-group-valued sheaves.
- The sheaf condition for a covering family is often written as an equalizer.
  $$
  F(U)\longrightarrow \prod_i F(U_i)
  \rightrightarrows
  \prod_{i,j}F(U_i\times_U U_j).
  $$

## Condensed objects

- $\mathbf{CondSet}=\mathbf{CondSet}_\kappa$ is the category of condensed sets at the fixed level of the book.
- $\mathbf{CondAb}=\mathbf{CondAb}_\kappa$ is the category of condensed abelian groups at the fixed level of the book.
- $\mathbf{Solid}$ is the category of solid abelian groups.
- For a topological space $T$, its associated condensed set is
  $$
  \underline T(S)=\operatorname{Cont}(S,T),
  \qquad S\in \mathbf{CHaus}.
  $$
- For a set $A$ with the discrete topology, $\underline A$ is its associated condensed set.

## Homological algebra

- The values of $\operatorname{Hom}_{\mathbf{CondAb}}(A,B)$ and
  $\operatorname{Ext}^n_{\mathbf{CondAb}}(A,B)$ are ordinary abelian groups. The derived internal Hom $R\underline{\operatorname{Hom}}$ takes values in the derived category of condensed abelian groups.
- The object $\operatorname{Tor}^R_i(M,N)$ is a condensed $R$-module. With homological grading,
  it is $H_i(P_\bullet\otimes_RN)$. Placing $P_i$ in cohomological degree $-i$ gives $H^{-i}(M\otimes_R^LN)$.

## Solid and analytic notation

- For a profinite set $S$,
  $$
  \mathbb Z^\square[S]=\varprojlim_i\mathbb Z[\underline{S_i}],
  \qquad S=\varprojlim_iS_i,\ S_i\text{ finite}.
  $$
- $\mathbb Z^\square$ denotes the solidification of $\underline{\mathbb Z}$.
- $M^\square$ denotes the solidification of a condensed abelian group $M$.
- For a finitely generated discrete $\mathbb Z$-algebra $A$, $A^\square=(A,A)^\square$
  denotes the analytic ring with $A$ itself as its integral subring. Its relative analytic ring is $(A,A_{\mathbb Z}^+)^\square$, where $A_{\mathbb Z}^+$ is the integral closure of the image of $\mathbb Z$ in $A$.
- $\otimes^\square$ denotes the solid tensor product.
- $\otimes^{L,\square}$ denotes the derived solid tensor product.

## Terminology in proofs

- A cover means a finite jointly surjective cover unless the site specifies otherwise.
- A surjection in $\mathbf{CHaus}$ is a continuous map surjective on its underlying sets.
- A surjection in a category of condensed groups or modules means an epimorphism, equivalently a morphism with zero cokernel or with the local lifting property on covers.
- A quotient map is a quotient map of topological spaces.
