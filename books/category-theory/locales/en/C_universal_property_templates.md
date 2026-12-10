# Appendix C — Proof Templates for Common Universal Properties

To prove a universal property, first identify the structure carried by the candidate and the variables in which the construction must be natural. This appendix uses the Yoneda lemma from Chapter 2, cone categories from Chapter 3, adjunctions from Chapter 4, and Kan extensions from Chapter 6 to express these data in formulas that can be checked step by step.

## C.1 Uniqueness of the Structure-Preserving Isomorphism

**Template C.1.** Suppose a universal property is stated as initiality or terminality in a category of candidates $\mathcal K$, with forgetful functor

$$
U:\mathcal K\to\mathcal C.
$$

To prove that two terminal candidates $A,B\in\mathcal K$ are uniquely isomorphic, proceed as follows.

1. By terminality of $B$ construct in $\mathcal K$ the unique morphism $u:A\to B$.
2. By terminality of $A$ construct in $\mathcal K$ the unique morphism $v:B\to A$.
3. Both $vu$ and $\operatorname{id}_A$ are endomorphisms of $A\to A$ in $\mathcal K$, so terminality gives $vu=\operatorname{id}_A$.
4. The same argument with $B$ as terminal object gives $uv=\operatorname{id}_B$.
5. If $u'$ is another isomorphism in $\mathcal K$, with type $A\to B$, then it belongs to the same Hom set, so $u'=u$.

For initial objects, reverse every arrow. Applying the forgetful functor gives

$$
U(u):U(A)\xrightarrow{\cong}U(B)
$$

which is an isomorphism in $\mathcal C$. Uniqueness holds among isomorphisms that lift to morphisms of $\mathcal K$. Uniqueness of an arbitrary isomorphism between $U(A)$ and $U(B)$ would require a separate proof.

For products, the candidate category has triples $(P,p_A,p_B)$ as objects and morphisms preserving both projections as arrows. Even when the underlying object $P$ has many automorphisms, the product structure has only its identity automorphism. This is the standard meaning of “unique up to unique isomorphism.”

## C.2 Representability and Variance

**Template C.2.** Let $\mathcal C$ be locally $\mathcal U$-small. To prove an object $R$ represents the covariant functor

$$
F:\mathcal C\to\mathbf{Set}_{\mathcal U},
$$

follow these steps.

1. Construct the components
   $$
   \theta_X:\mathcal C(R,X)\to F(X).
   $$
2. For every $X$ show that $\theta_X$ is a bijection by giving an inverse, or by proving existence and uniqueness.
3. For every $f:X\to Y$ and $g:R\to X$ check
   $$
   F(f)(\theta_X(g))=\theta_Y(fg).
   $$
4. Put $u=\theta_R(\operatorname{id}_R)$ and record the condition for uniqueness of the representation. Between another representation $(R',u')$ and $(R,u)$, the unique compatible isomorphism $\phi:R\to R'$ satisfies
   $F(\phi)(u)=u'$.

For a contravariant functor

$$
P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U},
$$

the representing maps instead have type

$$
\theta_X:\mathcal C(X,R)\to P(X).
$$

For $f:X\to Y$ and $g:Y\to R$, the naturality condition becomes

$$
P(f)(\theta_Y(g))=\theta_X(gf).
$$

Track the variance when passing between the two formulas. A covariant universal element is initial in the category of elements, and a contravariant universal element is terminal there.

## C.3 Limits

**Template C.3.** Let $\mathcal J$ be $\mathcal U$-small, take $D:\mathcal J\to\mathcal C$, and suppose $\mathcal C$ is locally $\mathcal U$-small. To prove $(L,\pi_j)$ is a limit of $D$, proceed as follows.

1. Check the type of each $\pi_j:L\to D(j)$.
2. For each $\alpha:j\to k$ verify the cone equation
   $$
   D(\alpha)\pi_j=\pi_k.
   $$
3. Given an arbitrary cone $(X,\lambda_j)$, construct a candidate $u:X\to L$.
4. Verify for every $j$ that $\pi_j u=\lambda_j$.
5. If $u':X\to L$ also satisfies these equations, identify the universal property or jointly detecting family of morphisms that implies $u'=u$.

Write $\operatorname{Cone}(X,D)$ for the set of all cones with fixed vertex $X$, which is $\mathcal U$-small. Precompose each cone leg with $f:X'\to X$ to make $X\mapsto\operatorname{Cone}(X,D)$ a contravariant functor. The universal property gives

$$
\mathcal C(-,L)\xrightarrow{\cong}
\operatorname{Cone}(-,D)
$$

as an isomorphism of $\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}$. Its component sends $u$ to $(\pi_j u)_j$. The unique isomorphism between two limits must satisfy

$$
\pi'_j u=\pi_j\qquad(\forall j).
$$

For colimits, reverse the arrows and replace the contravariant Hom functor $\mathcal C(-,L)$ by the covariant Hom functor $\mathcal C(Q,-)$.

## C.4 Adjunctions

**Template C.4.** To prove $F:\mathcal C\to\mathcal D$ is left adjoint to $G:\mathcal D\to\mathcal C$, give the bijections

$$
\Phi_{X,Y}:\mathcal D(FX,Y)\xrightarrow{\cong}\mathcal C(X,GY).
$$

with the following checks.

1. Give formulas for $\Phi$ and $\Phi^{-1}$ and prove they are inverse.
2. For $u:X'\to X$ check contravariant naturality in the first variable:
   $$
   \Phi_{X',Y}(fF(u))=\Phi_{X,Y}(f)u.
   $$
3. For $v:Y\to Y'$ check covariant naturality in the second variable:
   $$
   \Phi_{X,Y'}(vf)=G(v)\Phi_{X,Y}(f).
   $$

For a proof by unit and counit, specify natural transformations

$$
\eta:\operatorname{id}_{\mathcal C}\Rightarrow GF,\qquad
\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}
$$

and check both naturality and the two triangle identities

$$
\varepsilon_{FX}F(\eta_X)=\operatorname{id}_{FX},
\qquad
G(\varepsilon_Y)\eta_{GY}=\operatorname{id}_{GY}.
$$

For a fixed right adjoint $G$ and two left adjoints $F,F'$, the unique compatible isomorphism $\theta:F\Rightarrow F'$ is characterized by

$$
G(\theta_X)\eta_X=\eta'_X
$$

Equivalently, it satisfies $\varepsilon'_Y\theta_{GY}=\varepsilon_Y$. A uniqueness statement for adjoints must specify the compatibility condition.

## C.5 Kan Extensions

**Template C.5.** For $K:\mathcal C\to\mathcal D$ and $F:\mathcal C\to\mathcal E$, a candidate left Kan extension $(L,\eta)$ has type

$$
L:\mathcal D\to\mathcal E,\qquad
\eta:F\Rightarrow LK.
$$

Its universal property specifies that the map

$$
\operatorname{Nat}(L,H)\longrightarrow\operatorname{Nat}(F,HK),
\qquad
\theta\longmapsto(\theta K)\eta
$$

is bijective for every $H$ and natural in $H$. Between two left Kan extensions the unique compatible isomorphism $\alpha:L\Rightarrow L'$ satisfies

$$
(\alpha K)\eta=\eta'.
$$

A pointwise proof also requires the following steps.

1. Specify the size of $K/d$ and give the projection $\pi_d:K/d\to\mathcal C$.
2. State that the colimit of the particular diagram $F\pi_d$ exists.
3. Use the colimit structure maps to construct the action of $L$ on morphisms, and use the structure maps to jointly detect identities and composition.
4. Check naturality of $F\Rightarrow LK$.
5. Construct the inverse to the Kan bijection and check both composites, naturality in $d$, and naturality in $H$.

For a right Kan extension the structure morphism is $\varepsilon:RK\Rightarrow F$, and the universal property uses the map

$$
\operatorname{Nat}(H,R)\longrightarrow\operatorname{Nat}(HK,F),
\qquad
\theta\longmapsto\varepsilon(\theta K),
$$

The pointwise formula takes the limit over $d/K$ of $F\rho_d$.

## C.6 Uniqueness in Ordinary and Higher Categories

In an ordinary category, any two initial objects, or any two terminal objects, have a unique structure-preserving isomorphism. In an $\infty$-category, the corresponding statement is that if a universal object exists, the $\infty$-groupoid of universal objects and their equivalences is contractible. Existence requires a separate proof. Once established, contractibility records the equivalences and higher coherence. The contractible space of choices is the higher-categorical form of uniqueness.

## C.7 Using External Theorems

**Template C.6.** When using an external theorem, specify the following items.

1. The theorem name or a precise description.
2. All hypotheses and the type of conclusion used in this book.
3. The theorem's role in the current proof, such as existence, comparison, coherence, or computation.
4. The source location in [SOURCES.md](SOURCES.md), [CHAPTER_SOURCE_NOTES.md](CHAPTER_SOURCE_NOTES.md), or Appendix D.
5. The boundary of the proofs supplied here and which subsequent results use the theorem as input.

An outline of the argument can explain how the cited theorem applies. The cited theorem itself supplies the proof of the imported result.

For the exercises, check compatibility with projections for products, and explicitly give the natural bijections for free groups and exponentials. The corresponding template gives the order of the checks.

## Exercises

[View solutions for this appendix](SOLUTIONS.md#appendix-c)

<div data-mb-exercise="ct-c-1">

**Exercise C.1.** Use Template C.1 to prove uniqueness of binary products and state the compatibility equation for preservation of projections.

</div>

<div data-mb-exercise="ct-c-2">

**Exercise C.2.** Use Template C.2 to show that a free group represents the functor $G\mapsto\mathbf{Set}_{\mathcal U}(S,UG)$.

</div>

<div data-mb-exercise="ct-c-3">

**Exercise C.3.** Use Template C.4 to prove that $-\times A\dashv(-)^A$ is adjoint to $\mathbf{Set}_{\mathcal U}$, and check naturality of the bijections in both variables.

</div>
