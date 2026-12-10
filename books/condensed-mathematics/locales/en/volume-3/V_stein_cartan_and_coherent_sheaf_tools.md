# Appendix V: Stein Spaces, Cartan's Theorems, and Coherent Sheaves

## V.0 Aim

Volume III repeatedly uses Stein open sets, Cartan's Theorems A and B, and local finiteness of coherent sheaves. We organize the relevant tools.

1. The definition of a Stein space and basic stability properties.
2. Precise statements of Cartan's Theorems A and B.
3. Finite generation near a compact subset from Theorem A.
4. Čech computation for acyclic covers from Theorem B.
5. The long exact cohomology sequence for short exact sequences of coherent sheaves.

Cartan's Theorems A and B are classical analytic inputs. Their proofs use Oka–Weil approximation, the Cousin problems, and $\bar\partial$ methods.

## V.1 Stein Spaces

**Definition V.1.** A complex analytic space $U$ is Stein if it has the following properties.

1. It is holomorphically convex. For each compact $K\subset U$, its holomorphic hull
   $$
   \widehat K=\{x\in U\mid |f(x)|\le \sup_K|f|,\ \forall f\in\mathcal O(U)\}
   $$
   is compact.
2. Global holomorphic functions on $U$ separate points.
3. Near each point finitely many global holomorphic functions give a local embedding in some $\mathbb C^N$.

**Proposition V.2 (stability of Stein spaces).** The following spaces are Stein.

1. Polydisks and finite products of Stein spaces.
2. Closed analytic subspaces of Stein spaces.
3. Open subsets of a Stein space of the form $\{x: |f_j(x)|<r_j\ \text{for every }j\}$, with finitely many global holomorphic functions $f_j$ and $r_j>0$.
4. The standard affine opens $U_i=\{X_i\ne0\}\simeq\mathbb C^n$ of projective space and their finite intersections.

**Proof.** The coordinate functions on a polydisk bound the holomorphic hull of a compact set inside a smaller closed polydisk. For a compact set in a product, its hull lies in the product of the hulls of its projections. In a closed analytic subspace, the hull of a compact set lies in the intersection of the ambient hull with that subspace. Each of these hulls is closed in the indicated compact set. Point separation and local embeddings come from the factors or from the ambient space. In the third case, realize the open subset as the graph of the functions $f_j$. The equations $w_j=f_j(x)$ make the graph a closed analytic subspace of the product of the original space with the disks of radii $r_j$. The fourth case reduces in affine coordinates to imposing nonvanishing on some coordinates. Use $\mathbb C^\times\simeq\{(u,v)\in\mathbb C^2:uv=1\}$ and the first two cases.

## V.2 Cartan's Theorems A and B

**Input theorem V.3 (Cartan's Theorem A).** Let $U$ be Stein and $\mathcal F$ a coherent analytic sheaf on $U$. For every $x\in U$, the natural map

$$
\Gamma(U,\mathcal F)\otimes_{\mathbb C}\mathcal O_{U,x}
\to
\mathcal F_x
$$

is surjective. Equivalently, germs of global sections generate $\mathcal F_x$.

**Input theorem V.4 (Cartan's Theorem B).** Let $U$ be Stein and $\mathcal F$ a coherent analytic sheaf on $U$. Then

$$
H^q(U,\mathcal F)=0
\qquad(q>0).
$$

[Cartan, 1951–1952 seminar, Lecture 18, §4, the Stein manifold version](https://www.numdam.org/item/SHC_1951-1952__4__A18_0.pdf#page=8) ·
[Freitag, Chapter II, Theorems 2.1–2.2, p. 30, the Stein space version](https://www.mathi.uni-heidelberg.de/~freitag/skripten/grauert-endlich.pdf#page=33)

**Corollary V.5 (finite global generation near compact subsets).** Let $U$ be Stein, $\mathcal F$ coherent analytic, and $K\subset U$ compact. There are global sections

$$
s_1,\ldots,s_r\in\Gamma(U,\mathcal F)
$$

and an open neighborhood $K\subset W\subset U$ such that

$$
\mathcal O_W^{\oplus r}\to \mathcal F|_W,
\qquad
(a_i)\mapsto\sum_i a_is_i|_W
$$

is surjective.

**Proof.** By Theorem A, for each $x\in K$ choose finitely many global sections whose germs generate $\mathcal F_x$. The cokernel of their map is zero at $x$ and is finitely generated near $x$ because it is a quotient of $\mathcal F$. Choose finitely many local generators of the cokernel. Each has zero germ at $x$, so they all vanish on a common smaller neighborhood $W_x$. Compactness gives a finite subcover $W_{x_1},\ldots,W_{x_m}$ of $K$. Combining the chosen global sections gives a finite family generating on $W=\bigcup_jW_{x_j}$.

**Example V.5A.** Equip the discrete Stein space $X=\mathbb Z\subset\mathbb C$, cut out by $\sin(\pi z)=0$, with a coherent sheaf $\mathcal F$ that is free of rank $|n|+1$ at each $n$. Global sections can be specified point by point, so at each point there are enough generators. Given any $r$ global sections, choose $n$ with $|n|+1>r$. Their germs span at most $r$ dimensions at that point. Thus no finite family of global sections generates all stalks on $X$.

**Corollary V.6 (a local finite presentation on a Stein space).** In V.5, if $W'\Subset W$, there is an open neighborhood $W'\subset W_1\subset W$ and an exact sequence

$$
\mathcal O_{W_1}^{\oplus m}
\to
\mathcal O_{W_1}^{\oplus r}
\to
\mathcal F|_{W_1}
\to0.
$$

**Proof.** Corollary V.5 gives $\mathcal O_W^{\oplus r}\to\mathcal F|_W$. Its kernel $\mathcal K$ is coherent because kernels of maps between coherent sheaves are coherent. Apply V.5 to $\overline{W'}\subset W$ and $\mathcal K$ to get finitely many generators on a smaller neighborhood $W_1$, giving the presentation.

## V.3 Acyclic Covers and Čech Computation

**Definition V.7.** An open cover $\mathfrak U=\{U_i\}_{i\in I}$ is acyclic for a sheaf $\mathcal F$ if each finite intersection

$$
U_{i_0\cdots i_p}=U_{i_0}\cap\cdots\cap U_{i_p}
$$

satisfies

$$
H^q(U_{i_0\cdots i_p},\mathcal F)=0
\qquad(q>0).
$$

**Proposition V.8 (Stein covers are acyclic for coherent sheaves).** Suppose $X$ has a finite open cover $\mathfrak U=\{U_i\}$ whose finite intersections $U_{i_0\cdots i_p}$ are Stein, and let $\mathcal F$ be a coherent analytic sheaf. Then $\mathfrak U$ is acyclic for $\mathcal F$.

**Proof.** Apply Cartan's Theorem B on each finite intersection.

**Theorem V.9 (Čech computation).** Under the hypotheses of V.8, the natural map

$$
H^q(\check C^\bullet(\mathfrak U,\mathcal F))
\to
H^q(X,\mathcal F)
$$

is an isomorphism.

**Proof.** The Čech-to-derived spectral sequence gives

$$
E_1^{p,q}
=
\prod_{i_0<\cdots<i_p}H^q(U_{i_0\cdots i_p},\mathcal F)
\Rightarrow
H^{p+q}(X,\mathcal F).
$$

Proposition V.8 makes the rows $q>0$ zero. The only row is the Čech complex in degree $q=0$, and the spectral sequence degenerates at $E_2$.

## V.4 Short Exact Sequences and Cartan's Theorem B

**Proposition V.10.** Let $U$ be Stein and let

$$
0\to\mathcal F'\to\mathcal F\to\mathcal F''\to0
$$

be a short exact sequence of coherent analytic sheaves. Then the sequence of global sections

$$
0\to\Gamma(U,\mathcal F')
\to\Gamma(U,\mathcal F)
\to\Gamma(U,\mathcal F'')
\to0
$$

is exact.

**Proof.** Global sections are left exact. The long exact sequence continues from the cokernel to

$$
H^1(U,\mathcal F').
$$

Cartan's Theorem B gives $H^1(U,\mathcal F')=0$, so $\Gamma(U,\mathcal F)\to\Gamma(U,\mathcal F'')$ is surjective.

**Corollary V.11 (lifting sections on Stein spaces).** Under V.10, every global section of $\mathcal F''$ lifts to a global section of $\mathcal F$.

This is a principal use of Cartan's Theorem B in algebraic constructions.

**Proof.** Proposition V.10 says that $\Gamma(U,\mathcal F)\to\Gamma(U,\mathcal F'')$ is surjective, so each global section of $\mathcal F''$ has a preimage in $\mathcal F$.

## V.5 Passage to Condensed or Analytic Geometry

Holomorphic functions on an open set of a complex manifold have the compact-open Fréchet topology of Chapter 1. Germs of holomorphic functions along a compact Stein subset form the filtered colimit of sections over neighborhoods. In a topological or analytic realization of coherent sections, Čech computation also requires the following data.

1. The condensation of the topological vector space.
2. Continuity of the restriction maps.
3. The Čech differential as a continuous linear map.
4. Comparison of totalization in the analytic or liquid category with the classical Čech complex.

Chapter 1 computes families of functions topologically. Chapter 3 realizes the Dolbeault complex of a vector bundle term by term.
[Families of holomorphic functions](01_complex_analytic_spaces_condensed_language.md) ·
[The termwise condensed Dolbeault model](03_dolbeault_complexes_and_liquid_modules.md#36-cohomology-after-condensing-the-dolbeault-complex)

## Exercises

[Solutions for Appendix V](../SOLUTIONS.md#appendix-v).

1. Prove that every finite intersection in the standard cover of $\mathbb P^n$ is Stein.
2. Use V.10 to show that a surjection of coherent sheaves on a Stein space induces a surjection on global sections.
3. Suppose $X=U_1\cup U_2$, all three opens $U_1,U_2,U_1\cap U_2$ are Stein, and $\mathcal F$ is coherent. Write the cokernel formula of V.9 for $H^1(X,\mathcal F)$ and the differential it uses.
4. Explain why Cartan's Theorem A need not give finitely many global generators on an entire noncompact Stein space.
