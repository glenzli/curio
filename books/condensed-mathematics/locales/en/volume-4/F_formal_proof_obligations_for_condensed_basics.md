# Appendix F: Proof obligations for formalizing the foundations

## F.0 Aim

The first chapters of Volume IV give a plan for formalization. Here we break down the foundational theorems of Volume I into objects, fields, lemmas, dependencies, and outputs suitable for a proof assistant. These mathematical specifications can be translated into Lean one at a time.

## F.1 Sites and covers

To formalize a small site, provide the following data.

1. A small category $\mathcal C$.
2. For every $U\in\mathcal C$, a collection of covering sieves or covering families.
3. Identity covers.
4. Stability of covers under pullback.
5. Transitivity of covers.
6. A proof of smallness.

**Proof Obligation F.1 (Finite covering families).** If using finite covering families, prove that

$$
\{U_i\to U\}_{i\in I}
$$

and its generated sieve give the same sheaf condition.

**Proof.** The generated sieve consists of all maps factoring through some $U_i\to U$. Suppose the presheaf glues matching families for the cover. Restrict a matching family on the generated sieve to the finite family and glue there. Naturality makes the resulting section agree with the matching family on the whole sieve. Conversely, restrict the sieve sheaf condition to the generating family.

## F.2 The equalizer specification of the sheaf condition

For a set-valued presheaf $F$ and a finite cover $\{U_i\to U\}$, formalize the sheaf condition by the equalizer diagram

$$
F(U)\to\prod_iF(U_i)\rightrightarrows\prod_{i,j}F(U_i\times_UU_j).
$$

**Proof Obligation F.2 (Separating uniqueness from existence).**

1. Separatedness: The restriction arrow is injective.
2. Existence: Every matching family belongs to its image.
3. Uniqueness: Separatedness makes the gluing unique.

**Proof.** Injectivity says that two sections agreeing on the cover agree everywhere. Existence says that matching families glue. The equalizer condition encodes both.

## F.3 Representables are sheaves

The representable presheaf on the compact Hausdorff site

$$
h_T(S)=\operatorname{Hom}_{\mathbf{CHaus}}(S,T)
$$

is to be formalized as a sheaf.

**Proof Obligation F.3 (Gluing along quotient maps).** If

$$
q:\coprod_iS_i\to S
$$

arises from a finite jointly surjective cover, then $q$ is a quotient map.

**Proof.** The space $\coprod_iS_i$ is compact and $S$ is Hausdorff. A continuous surjection from a compact space onto a Hausdorff space is closed and hence is a quotient map.

**Corollary F.4.** The presheaf $h_T$ satisfies the sheaf condition.

**Proof.** Compatible continuous maps on the cover give one set map $\coprod_iS_i\to T$ constant on the fibers of $q$. Since $q$ is a quotient map, there is a unique continuous descent $S\to T$.

## F.4 The abelian category of condensed abelian groups

For the formalization of $\mathbf{CondAb}$, the essential step is exactness of sheafification. This accounts for how kernels and cokernels are computed.

**Proof Obligation F.5 (Presheaves of abelian groups).** The category of presheaves of abelian groups is Grothendieck abelian, with limits and colimits computed pointwise.

**Proof.** This is the functor category $\operatorname{Fun}(\mathcal C^{op},\mathbf{Ab})$. The abelian structure is pointwise, the representable free abelian groups give generators, and filtered colimits are pointwise exact.

**Proof Obligation F.6 (Exactness of sheafification).** Sheafification

$$
a:\operatorname{PSh}(\mathcal C,\mathbf{Ab})\to\operatorname{Sh}(\mathcal C,\mathbf{Ab})
$$

preserves finite limits and finite colimits.

**Proof.** Its left adjoint property gives finite colimits. The plus construction and the computation of abelian matching families over each cover give finite limits. Appendix H supplies the mathematical proof. For formalization, formulate “locally zero” and “refinement of covers” as separate lemmas.

## F.5 Extremally disconnected test objects and projectivity

**Proof Obligation F.7 (Universal property of free objects).** For extremally disconnected $E$, prove

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline E],A)\cong A(E).
$$

**Proof.** First, representability gives $\operatorname{Hom}(\underline E,U(A))=U(A)(E)$. The free abelian group left adjoint then gives the abelian group version.

**Proof Obligation F.8 (Projectivity).** If $A\to B$ is an epimorphism of sheaves, then

$$
A(E)\to B(E)
$$

is surjective.

**Proof.** For $b\in B(E)$, the sheaf epimorphism gives a finite jointly surjective cover $\{E_i\to E\}$ and lifts on all $E_i$. The finite disjoint union product condition combines the local lifts to one element of $A(\coprod_i E_i)$. Gleason projectivity supplies a section of $\coprod_i E_i\to E$. Pulling back that element along the section gives a global lift of $b$.

## F.6 Interfaces for formalizing Ext and Tor

Formalizing Ext and Tor requires the following.

1. Enough projective objects.
2. Existence of projective resolutions.
3. The chain homotopy comparison theorem.
4. Hom complexes and tensor complexes.
5. Independence of the quasi-isomorphism from choices.

**Proof Obligation F.9 (Comparison theorem).** Given projective resolutions $P_\bullet\to A$ and $Q_\bullet\to A$, there is a chain map lifting the identity. Any two such lifts are chain homotopic.

**Proof.** Induct on degree. In step $n$, use projectivity of $P_n$ to lift into the preimage of the corresponding cycle in $Q$. For a chain homotopy, similarly use projectivity to solve the boundary equation in each degree.

## Exercises

[Solutions to Appendix F](SOLUTIONS.md#appendix-f)

1. Rewrite the equalizer condition of F.2 as separate assertions of separatedness and gluing.
2. Prove that a continuous surjection from a compact space onto a Hausdorff space is a quotient map.
3. State the lemma on local vanishing used in the proof of exactness of sheafification in a form suitable for formalization.
4. Explain why defining Ext requires the comparison theorem for projective resolutions.
