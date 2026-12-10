# Appendix AO: Formal Functions, Formal GAGA, and Algebraization

## AO.0 Aim

Appendix AI gives the graded module proof of projective GAGA. Another standard route uses the theorem on formal functions, Grothendieck existence, and comparison of analytic and algebraic formal neighborhoods.

The algebraization part of GAGA uses three inputs, formal functions, algebraization of formal coherent sheaves, and analytic–formal comparison.

## AO.1 Formal Completion

Let $A$ be Noetherian, $I\subset A$ an ideal, and $X\to\operatorname{Spec}A$ a proper morphism. Write

$$
A_n=A/I^{n+1},\qquad X_n=X\times_A A_n.
$$

For a coherent sheaf $\mathcal F$ on $X$, write

$$
\mathcal F_n=\mathcal F\otimes_A A_n.
$$

The formal completion is

$$
\widehat X=\varprojlim X_n,\qquad
\widehat{\mathcal F}=\{\mathcal F_n\}_{n\ge0}.
$$

**Definition AO.1.** Objects of $\operatorname{Coh}(\widehat X)$ are compatible systems

$$
\{\mathcal G_n\in\operatorname{Coh}(X_n)\}_{n\ge0}
$$

with isomorphisms

$$
\mathcal G_{n+1}\otimes_{A_{n+1}}A_n\cong\mathcal G_n.
$$

## AO.2 Theorem on Formal Functions

**Input theorem AO.2 (formal functions).** If $f:X\to\operatorname{Spec}A$ is proper and $\mathcal F$ coherent, then for each $q$ there is a natural isomorphism

$$
\widehat{R^qf_\ast\mathcal F}
\cong
\varprojlim_n H^q(X_n,\mathcal F_n),
$$

where the left side is the $I$-adic completion.

**Corollary AO.3 (completed cohomology comparison).** For the finite $A$-module $M=R^qf_\ast\mathcal F$, the compatible system of all

$$
H^q(X_n,\mathcal F_n)
$$

determines the completion of $M$. If $I\subseteq\operatorname{Jac}(A)$, then $M\hookrightarrow\widehat M$. If $A$ is already $I$-adically complete, then $M\cong\widehat M$.

**Proof.** AO.2 identifies $\widehat M$ with the inverse limit of formal sheaf cohomology. With the first additional hypothesis, the Krull intersection theorem gives $\bigcap_n I^{n+1}M=0$. The completion formula for finite modules over a Noetherian ring, $\widehat M\cong M\otimes_A\widehat A$, gives the second case. Separatedness of $A$ alone is insufficient for injectivity. For example, for $A=\mathbb C[t]$, $I=(t)$, and $M=A/(t-1)$ the ring $A$ is separated, while $IM=M$, so $\widehat M=0$.
[Krull intersection theorem](https://stacks.math.columbia.edu/tag/00IP) ·
[Completion of finite modules](https://stacks.math.columbia.edu/tag/00MA)

## AO.3 Grothendieck Existence

**Input theorem AO.4 (Grothendieck existence theorem).** If $f:X\to\operatorname{Spec}A$ is proper and $A$ is Noetherian and $I$-adically complete, then completion

$$
\operatorname{Coh}(X)\to\operatorname{Coh}(\widehat X)
$$

is an equivalence of categories.

**Proposition AO.5 (formal proof of full faithfulness).** Under AO.4, for coherent sheaves $\mathcal F,\mathcal G$ the natural map

$$
\operatorname{Hom}_X(\mathcal F,\mathcal G)
\to
\varprojlim_n\operatorname{Hom}_{X_n}(\mathcal F_n,\mathcal G_n)
$$

is an isomorphism.

**Proof.** A map of compatible systems is a compatible family of maps $\mathcal F_n\to\mathcal G_n$, so the right-hand side is Hom in the formal category by definition. Apply full faithfulness in AO.4.

Ordinary Hom is computed by $H^0(X,\mathcal Hom_X(\mathcal F,\mathcal G))$. A direct use of AO.2 would additionally require checking whether sheaf Hom commutes with restriction to $X_n$. For example, take $X=\operatorname{Spec}\mathbb C[[t]]$, with $\mathcal F$ corresponding to $A/(t)$ and $\mathcal G$ to $A=\mathbb C[[t]]$. Hom on $X$ vanishes, but at level $n$ it is $(t^n)\subset A_n$. The comparison need not be an isomorphism termwise.

**Proposition AO.6 (formal content of essential surjectivity).** For a compatible system $\{\mathcal G_n\}\in\operatorname{Coh}(\widehat X)$, AO.4 gives a unique $\mathcal G\in\operatorname{Coh}(X)$ with

$$
\mathcal G\otimes_A A_n\cong\mathcal G_n
$$

for all $n$.

**Proof.** This is essential surjectivity in AO.4, with uniqueness from full faithfulness.

## AO.4 Analytic Formal Neighborhoods and GAGA

Let $X$ be a proper scheme over $\mathbb C$ and $X^{an}$ its analytification. For a closed subspace $Z\subset X$, denote the formal neighborhoods by $\widehat X_Z$ and $\widehat{X^{an}}_{Z^{an}}$.

**Input theorem AO.7 (analytic–algebraic comparison of formal neighborhoods).** For a proper $\mathbb C$-scheme $X$ and a coherent algebraic sheaf $\mathcal F$, the natural map is

$$
\widehat{\mathcal F}_Z
\to
\widehat{(\mathcal F^{an})}_{Z^{an}}
$$

Compatibility of analytification with restriction and tensor product makes this a level-by-level comparison. Each thickening is a proper closed subscheme of $X$. Taking proper GAGA for that level as an input gives isomorphisms for the comparison of algebraic and analytic coherent Hom and cohomology. If $Z=X$, the termwise comparisons already concern the whole space.

**Input theorem AO.8 (formal algebraization of analytic coherent sheaves).** For projective $X/\mathbb C$, take the formal system along the entire closed subspace $Z=X$. For each analytic coherent sheaf $\mathcal G$ there is an algebraic coherent sheaf $\mathcal F$ whose analytification corresponds to $\mathcal G$ on this system. By AO.7, after specifying such an identification, the algebraization is determined up to unique compatible isomorphism.

One can prove AO.8 using Serre twisting and analytic finite generation, or using Chow-type algebraization and Grothendieck existence.

**Theorem AO.9 (a formal algebraization route to GAGA).** For projective $X/\mathbb C$, assuming AO.2, AO.4, AO.7, and AO.8 for comparison on all of $X$, the analytification functor

$$
\operatorname{Coh}(X)\to\operatorname{Coh}(X^{an})
$$

is an equivalence.

**Proof.** Take $Z=X$ in AO.7 and AO.8. The defining ideal is zero, so each comparison of sections and morphisms is a comparison on the entire space. AO.7 gives the Hom comparison between algebraized objects, and AO.8 gives an algebraization for every analytic coherent sheaf. Together they give an equivalence.

If the comparison is performed only near a proper closed subspace $Z$, one must still show that the analytic sheaves and morphisms can be recovered from that formal data. For example, in the formal neighborhood of one point, a sheaf supported at a different point has zero restriction. AO.4 algebraizes coherent sheaves over a complete base and applies directly only to the algebraic side of the formal system.

## AO.5 Where Properness Enters

The formal route to GAGA uses properness in four places.

1. The modules $R^qf_\ast\mathcal F$ are finitely generated.
2. The theorem on formal functions applies.
3. Grothendieck existence applies.
4. Analytic global sections gain no additional functions at infinity.

The $\mathbb A^1$ counterexample of Appendix Q shows why the last item matters.

## Exercises

1. For $A=\mathbb C[[t]]$ and $I=(t)$, write $A_n$ and the compatibility conditions for the formal system.
2. Let $A$ be Noetherian and $M$ finitely generated. Prove that $M\otimes_A\widehat A\to\varprojlim_n M/I^{n+1}M$ is an isomorphism. One may use exactness of finite-module completion from the Artin–Rees lemma.
3. Explain why Hom in AO.5 can be written as $H^0\mathcal Hom$.
4. Compare the graded module route in Appendix AI with the formal GAGA route here.
