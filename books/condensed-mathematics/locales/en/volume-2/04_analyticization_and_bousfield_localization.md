# Chapter 4. Analyticization and Bousfield Localization

Chapter 3 gives the existence of analyticization. For an extremally disconnected space $S$, what becomes of the free condensed module $A[\underline S]$ in the analytic category? The answer gives the universal property of the adjunction, the generators of the localization kernel, and the reason analytic tensor products include an analyticization step. Taking the cofiber of each Dirac map expresses the extension problem as a vanishing condition for maps into local objects.

## 4.1 Local and Acyclic Objects

Fix an analytic ring $(A,\mathcal M)$, and use $K_S^{\mathcal M}$ from Proposition 3.7. Theorem 3.5(3) gives the following criterion for locality.

**Definition 4.1.** We call $C\in D(A,\mathcal M)\subset D(A)$ an $\mathcal M$-local object. Equivalently, for each extremally disconnected $S$, we have $R\operatorname{Hom}_A(K_S^{\mathcal M},C)\simeq 0$. The criterion using internal derived Hom defines the same class of objects.

**Definition 4.2.** An object $N\in D(A)$ is $\mathcal M$-acyclic if for every $\mathcal M$-local object $C$,

$$
R\operatorname{Hom}_A(N,C)\simeq0.
$$

The two definitions concern the opposite ends of the Hom arrow. The local object $C$ lies in the second variable and is tested against every Dirac cofiber. The acyclic object $N$ lies in the first variable and is tested against every local object. Below, $LC\simeq C$ and $LN\simeq0$ identify the respective classes.

## 4.2 The Analyticization Functor

**Analyticization 4.3.** Write $L=L_{(A,\mathcal M)}$. Theorem 3.5(4) makes $L$ left adjoint to $D(A,\mathcal M)\hookrightarrow D(A)$. It preserves finite colimits between stable categories, so it is exact.

**Universal Property 4.4.** For any $C\in D(A)$ and any analytic object $N\in D(A,\mathcal M)$, there is a natural isomorphism

$$
R\operatorname{Hom}_A(L_{(A,\mathcal M)}C,N)
\simeq
R\operatorname{Hom}_A(C,N).
$$

**Proof.** Write $\eta_C:C\to LC$ for the unit. For every integer $n$, the shift $N[n]$ remains local. The adjunction gives the bijection obtained by precomposing with $\eta_C$
$\operatorname{Hom}_{D(A)}(LC,N[n])\cong\operatorname{Hom}_{D(A)}(C,N[n])$.
These bijections are the values of the comparison map on all $H^n$. Hence the global derived Hom map is a quasi-isomorphism. ∎

## 4.3 The Bousfield Localization Description

**Proposition 4.5.** If analyticization exists, then for every $C$ the cofiber

$$
\operatorname{cofib}(C\to L_{(A,\mathcal M)}C)
$$

is $\mathcal M$-acyclic.

**Proof.** Let $Q$ be the cofiber of the unit. For each local object $N$, apply $R\operatorname{Hom}_A(-,N)$ to get a sequence with fiber $R\operatorname{Hom}_A(Q,N)$. Universal Property 4.4 identifies the last two terms, so the fiber vanishes. ∎

**Proposition 4.6 (Analyticization of free condensed modules).** For every extremally disconnected $S$ the Dirac map induces a natural isomorphism

$$
L A[\underline S]\simeq\mathcal M[S].
$$

**Proof.** For an acyclic object $P$, set $N=LP$ in Universal Property 4.4 to obtain $R\operatorname{Hom}_A(LP,LP)\simeq0$. Its identity map is zero, so $LP\simeq0$. Conversely, if $LP\simeq0$, the same universal property shows that $P$ is acyclic. Definition 4.1 makes $K_S^{\mathcal M}$ acyclic, so $L$ inverts the Dirac map. Theorem 3.5(1) and (3) give $\mathcal M[S]\in D(A,\mathcal M)$, hence $L\mathcal M[S]\simeq\mathcal M[S]$. ∎

## 4.4 The Analytic Tensor Product

If $A$ is commutative, $D(A)$ has a derived tensor product $\otimes_A^L$.

**Analytic Tensor Product 4.7.** By Theorem 3.5(5), when $A$ is commutative the derived tensor product of $D(A,\mathcal M)$ is

$$
C\otimes_{(A,\mathcal M)}^L D
=
L_{(A,\mathcal M)}(C\otimes_A^L D)
$$

On the right, $C,D$ are first regarded as objects of $D(A)$. The structure theorem supplies the tensor-ideal property of the kernel. Comparison with the tensor product on the heart separately uses the concentration condition in Warning 3.6.

The unit of the ambient tensor product is the free module $A[\underline *]=A$, whereas the analytic tensor unit is its analyticization
$L A\simeq\mathcal M[*]$.

For example, take extremally disconnected $S,T$. The tensor product of free $A$-modules represents bilinear maps on the two families of generators, so the ordinary tensor product of $A[\underline S]$ and $A[\underline T]$ is $A[\underline{S\times T}]$. Both free modules are projective and flat, so the ordinary tensor already computes the derived tensor. Proposition 4.6 and the monoidality of analyticization give

$$
\mathcal M[S]\otimes_{(A,\mathcal M)}^L\mathcal M[T]
\simeq L_{(A,\mathcal M)} A[\underline{S\times T}].
$$

The right-hand side is the analyticization of a free condensed module. Proposition 4.6 places it in degree zero when $S\times T$ is extremally disconnected. In general it is computed by a resolution by extremally disconnected objects. Concentration in degree zero is precisely the condition to check in Warning 3.6. [Flatness and derived tensor in Volume I](../volume-1/11_derived_tensor_and_tor.md)

## 4.5 Comparison with Solidification

Example 3.9 identifies the local category with $D_\square(\mathbb Z)$ when $(A,\mathcal M)=(\mathbb Z,\mathbb Z^\square)$. The analyticization functor is therefore $L^\square$, and Formula 4.7 recovers Definition 2.1.

**Example 4.8 (Analytic base change over the same ring).** Let $A=\underline{\mathbb Z}$. First choose $\mathcal M[S]=A[\underline S]$, taking the linear extension of Dirac to be the identity. Axiom 3.3 holds automatically, and every $A$-module is analytic. Next choose $\mathcal N[S]=\mathbb Z^\square[S]$. The identity on the base ring gives the analytic ring morphism $(A,\mathcal M)\to(A,\mathcal N)$ because each $\mathcal N[S]$ is analytic when restricted to the source.

Ordinary extension of scalars along $A\to A$ is the identity. By Proposition 7.7, analytic base change follows it with analyticization at the target, so it is $L^\square$. For the convergent sequence space $S=\mathbb N\cup\{\infty\}$ of Chapter 1, the functor takes the free condensed group $\mathbb Z[\underline S]$ to $\mathbb Z^\square[S]$. Example 1.11 already distinguishes the two on the point. [Scholze's lectures, Proposition 7.7](https://arxiv.org/abs/2605.03658v1)

## 4.6 Killing the Difference Between Dirac Objects and Measures

Appendix X constructs the stable localization by inverting the Dirac maps and all their integer shifts. Its local objects are precisely those of Definition 4.1, and its kernel is the localizing subcategory generated by these cofibers. The next chapter changes the base ring to $\underline{\mathbb R}$ and uses concrete measure calculations to show how the test maps change.

## Exercises

[See this chapter's solutions](SOLUTIONS.md#chapter-4)

<div data-mb-exercise="v2-4-1">

**Exercise 4.1.** Prove Proposition 4.5.

</div>

<div data-mb-exercise="v2-4-2">

**Exercise 4.2.** Write down $K_S^{\mathcal M}$ in the solid example.

</div>

<div data-mb-exercise="v2-4-3">

**Exercise 4.3.** Use Example 2.10 to show that an ordinary derived tensor product can leave the analytic subcategory. Then identify where the tensor-ideal condition is used in Formula 4.7.

</div>

<div data-mb-exercise="v2-4-4">

**Exercise 4.4.** Compare Bousfield localization with reflective subcategories of abelian categories.

</div>
