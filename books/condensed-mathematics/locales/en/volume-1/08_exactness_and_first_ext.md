# Chapter 8 — Detecting Exactness and the First Ext Group

To test exactness of $A\xrightarrow f B\xrightarrow g C$ at $B$, compare the values of $\ker g$ and $\operatorname{im}f$ on each extremally disconnected test space. The corresponding free objects also give projective resolutions. Applying $\operatorname{Hom}(-,B)$ to such a resolution explains why the map between the two real topologies from the preface produces an extension class invisible on a point.

## 8.1 Detecting exactness on extremally disconnected spaces

Suppose

$$
A\xrightarrow{f}B\xrightarrow{g}C
$$

is a complex in $\mathbf{CondAb}$, so $g\circ f=0$.

**Theorem 8.1.** This complex is exact in $\mathbf{CondAb}$ if and only if, for every extremally disconnected compact Hausdorff space $E$, the complex of abelian groups

$$
A(E)\xrightarrow{f_E}B(E)\xrightarrow{g_E}C(E)
$$

is exact.

**Proof.** If the original complex is exact, the exact evaluation functor $(-)(E)$ of Theorem 6.11 gives an exact complex for every $E$.

Conversely, suppose evaluation gives an exact complex for every extremally disconnected $E$. Put

$$
K=\ker(g),\qquad I=\operatorname{im}(f)
$$

where $I=\ker(B\to\operatorname{coker}(f))$ is the image in the sheaf category. Since $g\circ f=0$, there is a monomorphism

$$
I\hookrightarrow K.
$$

To prove exactness, it is enough to show that the quotient sheaf

$$
Q=K/I
$$

is zero. For every extremally disconnected $E$, evaluation preserves the epimorphism $A\twoheadrightarrow I$ and the monomorphism $I\hookrightarrow B$, so $I(E)=\operatorname{im}(f_E)$. It also preserves kernels, so $K(E)=\ker(g_E)$. The evaluated complex is exact, hence

$$
I(E)=K(E),
$$

Evaluation preserves exactness of $0\to I\to K\to Q\to0$, giving $Q(E)=0$. Now take any $S\in\mathbf{CHaus}$ and $q\in Q(S)$. Theorem 6.9 supplies an extremally disconnected cover $p:E\to S$. Restriction gives

$$
p^*q\in Q(E)=0.
$$

Because $Q$ is a sheaf and $p:E\to S$ is a cover, a section vanishing on the cover is zero. Thus $q=0$ and hence $Q=0$. Therefore $I=K$, proving exactness. $\square$

**Remark 8.2.** In the test for exactness it is enough to let $E$ run through the chosen extremally disconnected skeleton, since exactness is invariant under evaluation along an isomorphism.

## 8.2 Hom and evaluation

Chapter 7 proved

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)\cong A(S).
$$

When $S=E$ is extremally disconnected, the source on the left is projective. Thus for any short exact sequence

$$
0\to A'\to A\to A''\to 0
$$

applying

$$
\operatorname{Hom}(\mathbb Z[\underline E],-)
$$

gives an exact sequence. This is another formulation of Theorem 6.11.

## 8.3 Defining Ext

Since $\mathbf{CondAb}$ has enough projectives, we can compute Ext by a projective resolution in the first variable.

**Definition 8.3.** For $A,B\in\mathbf{CondAb}$, take a projective resolution of $A$.

$$
\cdots\to P_2\to P_1\to P_0\to A\to 0.
$$

Use it to form the complex

$$
0\to
\operatorname{Hom}(P_0,B)
\to
\operatorname{Hom}(P_1,B)
\to
\operatorname{Hom}(P_2,B)
\to\cdots
$$

with $\operatorname{Hom}(P_n,B)$ in cohomological degree $n\geq0$ and differential sending $\phi:P_n\to B$ to $\phi\circ d_{n+1}$. Two successive differentials give zero since $d_{n+1}d_{n+2}=0$. Define

$$
\operatorname{Ext}^n_{\mathbf{CondAb}}(A,B)
=
H^n(\operatorname{Hom}(P_\bullet,B)).
$$

Since $P_0\to A$ is the cokernel of $d_1$, degree-zero cohomology is $\operatorname{Hom}(A,B)$. The [comparison theorem of Appendix I](I_horseshoe_and_derived_functor_formalism.md#i1-comparison-of-projective-resolutions) lifts maps in the first variable to projective resolutions, uniquely up to chain homotopy. In particular, lift $\operatorname{id}_A$ in both directions between two resolutions. Both composites are chain homotopic to the identity, so the induced maps on cohomology by precomposition are inverse. A general map $A'\to A$ similarly gives $\operatorname{Ext}^n(A,B)\to\operatorname{Ext}^n(A',B)$ by precomposition, and $B\to B'$ gives $\operatorname{Ext}^n(A,B)\to\operatorname{Ext}^n(A,B')$ by postcomposition.

**Example 8.4.** If $E$ is extremally disconnected, then

$$
\operatorname{Ext}^n_{\mathbf{CondAb}}(\mathbb Z[\underline E],B)=0
\qquad n>0.
$$

**Proof.** Because $\mathbb Z[\underline E]$ is projective, it has a projective resolution of length zero. Hence there is no higher cohomology. $\square$

## 8.4 First calculations with free objects

Let

$$
P=\bigoplus_\alpha \mathbb Z[\underline {E_\alpha}],
$$

where every $E_\alpha$ is extremally disconnected. Then $P$ is projective and

$$
\operatorname{Hom}(P,B)
\cong
\prod_\alpha B(E_\alpha).
$$

Computing Hom from these objects reduces entirely to evaluation.

**Proposition 8.5.** If

$$
0\to K\to P\to A\to 0
$$

is short exact and $P$ is projective, the long exact sequence for any $B$ begins as follows.

$$
0\longrightarrow
\operatorname{Hom}(A,B)
\longrightarrow
\operatorname{Hom}(P,B)
\longrightarrow
\operatorname{Hom}(K,B)
\longrightarrow
\operatorname{Ext}^1(A,B)
\longrightarrow 0.
$$

**Proof.** Apply the [long exact Ext sequence in the first variable](I_horseshoe_and_derived_functor_formalism.md#i3-long-exact-sequences) of Theorem I.7 to the short exact sequence. Since $P$ is projective, $\operatorname{Ext}^1(P,B)=0$. Thus $\operatorname{Ext}^1(A,B)$ is concretely the quotient of $\operatorname{Hom}(K,B)$ by the morphisms that extend to $P$. $\square$

This gives a standard computation of $\operatorname{Ext}^1$. Find a projective presentation $P\to A$, then study its kernel $K$.

## 8.5 Differences from ordinary abelian groups

Evaluation on a point forgets sections on larger test spaces. If the first argument of Ext comes from a discrete group, finite clopen partitions still recover every morphism.

**Proposition 8.6 (Ext from a discrete source).** Give the ordinary abelian group $M$ the discrete topology. For every $B\in\mathbf{CondAb}$ and $n\geq0$, there is a natural isomorphism

$$
\operatorname{Ext}^n_{\mathbf{CondAb}}(\underline M,B)
\cong
\operatorname{Ext}^n_{\mathbf{Ab}}(M,B(*)).
$$

**Proof.** Evaluation of a morphism $\underline M\to B$ on a point gives a homomorphism $u:M\to B(*)$. Given $u$ and any continuous $a:S\to M$, take its finite clopen fiber decomposition $S=\coprod_m a^{-1}(m)$. Pull back $u(m)$ to each nonempty fiber and use $B(S)\cong\prod_m B(a^{-1}(m))$ to assemble the image of $a$. This construction respects pullback of parameters. Additivity can be checked piecewise on a common clopen refinement of the partitions for two sections. Any original morphism must have these values on each piece, so $\operatorname{Hom}_{\mathbf{CondAb}}(\underline M,B)\cong\operatorname{Hom}_{\mathbf{Ab}}(M,B(*))$.

The condensation functor $M\mapsto\underline M$ on discrete groups is exact. Kernels are computed objectwise. If $M\to N$ is surjective, any continuous $a:S\to N$ has finite image. Choose a preimage for every value and use it as a constant lift on its clopen fiber to get a continuous lift. By the Hom formula and exactness of evaluation on a point, $\underline P$ is projective condensed whenever $P$ is an ordinary projective group. An ordinary projective resolution therefore condenses to a projective resolution. Apply the Hom formula term by term and take cohomology. $\square$

**Example 8.7 (Ext from a nondiscrete source).** Put $J=\underline{\mathbb R_{\mathrm{disc}}}$ and $T=\underline{\mathbb R}$. Take the short exact sequence from Example 4.9A.

$$
0\longrightarrow J\xrightarrow{\underline j}T\longrightarrow Q\longrightarrow0.
$$

If the sequence split, $\underline j$ would have a left inverse $r:T\to J$. Since $\underline j(*)$ is the identity, $r(*)$ would also be the identity. For the convergent-sequence parameter $S$ from the preface and the section $a(n)=1/n$, $a(\infty)=0$, naturality along every point $*\to S$ forces $r_S(a)$ to equal the underlying function $a$. This gives a contradiction since $a$ is not continuous into the discrete real line. By Theorem I.6 of Appendix I, the connecting homomorphism takes $\operatorname{id}_Q$ to a nonzero element of $\operatorname{Ext}_{\mathbf{CondAb}}^1(Q,J)$ because $\operatorname{id}_Q$ has no lift $Q\to T$. On the other hand, evaluation on a point is exact and $\underline j(*)$ bijective, so $Q(*)=0$ and $\operatorname{Ext}_{\mathbf{Ab}}^1(Q(*),J(*))=0$.

Appendix G gives the basic Ext and Tor calculations for Volume I. The deeper Ext computations in Scholze's lectures use solid structure and derived Hom analysis and are treated in Volume II.

## 8.6 From detection to derived functors

Exactness on extremally disconnected test objects is equivalent to exactness in $\mathbf{CondAb}$. The representing formula $\operatorname{Hom}(\mathbb Z[\underline E],B)=B(E)$ explains why this test is governed by projective generators. Resolving by these generators gives well-defined derived functors $\operatorname{Ext}^n(A,B)$ independent of the resolution. Appendix G supplies the first calculations. To study multiplication and Tor, we first need a tensor product in the sheaf category, which is the topic of the next chapter.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#chapter-8)

<div data-mb-exercise="v1-8-1">

**Exercise 8.1.** Supply the sheaf argument in Theorem 8.1 that a section vanishing on a cover is zero.

</div>

<div data-mb-exercise="v1-8-2">

**Exercise 8.2.** Let $E$ be extremally disconnected. Prove

$$
\operatorname{Ext}^n_{\mathbf{CondAb}}(\mathbb Z[\underline E],B)=0
$$

for $n>0$.

</div>

<div data-mb-exercise="v1-8-3">

**Exercise 8.3.** Let $P=\bigoplus_\alpha \mathbb Z[\underline {E_\alpha}]$. Prove

$$
\operatorname{Hom}(P,B)\cong \prod_\alpha B(E_\alpha).
$$

</div>

<div data-mb-exercise="v1-8-4">

**Exercise 8.4.** Let $M,N$ be discrete abelian groups. Compare the two Ext groups using Proposition 8.6, and explain in Example 8.7 why evaluation on a point loses a nonzero extension class.

</div>
