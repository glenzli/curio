# Chapter 44 — Syntactic Categories, Classifying Toposes, and Triposes

The axiom $\top\vdash_x P(x)\vee Q(x)$ requires the two subobjects $P,Q$ in any model to cover the whole sort. In the syntactic category, this condition specifies a family of covering arrows. With such covers, the sheaf category of the syntactic category classifies models. We follow the example into the classifying topos by tracing what the cover requires of a model, then recovering a particular model from the universal one.

## 44.1 Finite-limit theories and syntactic categories

**Definition 44.1.** A finite-limit theory consists of sorts, typed function and relation symbols, and cartesian sequents. Its contexts are finite lists

$$
x_1:A_1,\dots,x_n:A_n.
$$

Cartesian formulas are built from atomic formulas and equations by finite conjunction and existential quantification with provably unique witnesses under the preceding axioms. Uniqueness means any two witnesses in the same context must agree. Existence can be asserted by a separate axiom. [Caramello, *Topos-theoretic preliminaries*, Definition 4.5(e)](https://preprints.ihes.fr/storage/ToposTheoreticPreliminariesOliviaCaramelloRev.pdf).

**Definition 44.2.** The objects of the finite-limit syntactic category $\mathcal C_T^{\operatorname{syn}}$ of a theory $T$ are formulas in context

$$
\{\vec x:\vec A\mid \varphi(\vec x)\},
$$

An arrow from $\{\vec x\mid\varphi\}$ to $\{\vec y\mid\psi\}$ is represented by a cartesian formula $\theta(\vec x,\vec y)$. The theory $T$ must prove that $\theta$ entails $\varphi\wedge\psi$ and that for each $\vec x$ satisfying $\varphi$ there exists a $\vec y$ satisfying $\theta$, and that this $\vec y$ is unique. Quotient arrows by provable equivalence. To compose with the arrow represented by $\eta(\vec y,\vec z)$, eliminate the middle variable using $\exists\vec y\,(\theta\wedge\eta)$. Functionality ensures that the witness is unique.

**External Theorem 44.3.** For each finite-limit theory $T$, its syntactic category $\mathcal C_T^{\operatorname{syn}}$ has finite limits, and the models of $T$ in a finitely complete category $\mathcal E$ are naturally equivalent to the finite-limit-preserving functors

$$
\operatorname{Lex}(\mathcal C_T^{\operatorname{syn}},\mathcal E).
$$

[Caramello, *Topos-theoretic preliminaries*, Theorems 6.3(i) and 6.10](https://preprints.ihes.fr/storage/ToposTheoreticPreliminariesOliviaCaramelloRev.pdf).

**Proposition 44.4.** If $T$ is the empty finite-product theory with one sort and no extra operations or equations, its finite-product syntactic category is equivalent to the opposite of a skeleton of finite sets.

**Proof.** Write $A$ for the only sort. Contexts just record finitely many $A$-variables. A context $n$ can be viewed as $\{1,\dots,n\}$. A term substitution from $n$ to $m$ gives $m$ projections chosen from the $n$ variables, equivalently a function $m\to n$. Hence the Hom sets of the syntactic category are

$$
\mathcal C_T^{\operatorname{syn}}(n,m)\cong\mathbf{FinSet}(m,n),
$$

which are those of the opposite of the category of finite sets. $\square$

## 44.2 Regular and coherent syntax

**Definition 44.5.** Regular formulas are built from atomic formulas by finite conjunctions and existential quantification. Here an existential statement can have multiple witnesses. The regular syntactic category still has functional relations as arrows, and subobjects in the same context are ordered by provable entailment.

**Definition 44.6.** Coherent logic adds finite disjunctions to regular logic, including the empty disjunction $\bot$. A coherent category is a regular category whose subobject posets have finite joins that pullback preserves.

**Proposition 44.7.** In a coherent category, finite disjunctions are interpreted by finite joins of subobjects.

**Proof.** For formulas $\varphi,\psi$ on the same object $X$, their interpretations are subobjects $U,V\hookrightarrow X$. The poset $\operatorname{Sub}(X)$ has finite joins, so define

$$
\llbracket\varphi\vee\psi\rrbracket=U\vee V.
$$

Preservation of finite joins by pullback makes the interpretation compatible with substitution. The universal property of the join is precisely the order condition for disjunction elimination. $\square$

## 44.3 Classifying toposes

**Definition 44.8.** Use the geometric theories of Definition 41.23. Fix a universe in which the signature, the indexing sets of disjunctions, and the family of axioms are small. A Grothendieck topos $\mathcal E_T$ classifies the geometric theory $T$ if for every Grothendieck topos $\mathcal F$ there is an equivalence

$$
\operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq \operatorname{Mod}_T(\mathcal F),
$$

with natural transformations of inverse image functors on the left and model homomorphisms internal to $\mathcal F$ on the right. These equivalences are pseudonatural in $\mathcal F$, with reindexing along geometric morphisms given by inverse image of models.

**Proposition 44.9.** A classifying topos, if it exists, is unique up to equivalence.

**Proof.** If $\mathcal E_T$ and $\mathcal E'_T$ both classify $T$, then for all $\mathcal F$ there are natural equivalences

$$
\operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq
\operatorname{Mod}_T(\mathcal F)\simeq
\operatorname{Geom}(\mathcal F,\mathcal E'_T).
$$

Write $\Phi$ for the composite equivalence and take a pseudonatural quasi-inverse $\Psi$. At $\mathcal F=\mathcal E_T$ apply $\Phi$ to the identity to obtain $f:\mathcal E_T\to\mathcal E'_T$. At $\mathcal F=\mathcal E'_T$ apply $\Psi$ to the identity to obtain $g:\mathcal E'_T\to\mathcal E_T$. Compatibility with reindexing along $g$ gives $\Phi_{\mathcal E'_T}(g)\cong f g$, and the quasi-inverse equivalence $\Phi\Psi$ identifies the left side with $\operatorname{id}_{\mathcal E'_T}$. Precomposing $\Psi$ in the same way by $f$ gives $\Psi_{\mathcal E_T}(f)\cong g f\cong\operatorname{id}_{\mathcal E_T}$. These invertible natural transformations exhibit an equivalence of toposes. $\square$

**External Theorem 44.10.** Every small geometric theory $T$ has a classifying Grothendieck topos, given by sheaves on its geometric syntactic site. The syntactic category uses geometric formulas and provably functional relations. A small family into $\{\vec x\mid\varphi\}$ with arrows represented by $\theta_i(\vec y_i,\vec x)$ generates a covering sieve if $T$ proves

$$
\varphi\ \vdash_{\vec x}\ \bigvee_i\exists\vec y_i\,\theta_i(\vec y_i,\vec x).
$$

For a coherent theory one can instead take the coherent syntactic category with the topology generated by finite families satisfying the same condition. Take a small representative of the relevant syntactic category. Up to provable equivalence, geometric formulas are disjunctions of regular formulas. [Caramello, *Topos-theoretic preliminaries*, Definitions 6.1 and 6.7 and Theorem 7.8(iv)–(v)](https://preprints.ihes.fr/storage/ToposTheoreticPreliminariesOliviaCaramelloRev.pdf).

For the opening theory, the monomorphisms $\{x\mid P(x)\}\hookrightarrow\{x\mid\top\}$ and $\{x\mid Q(x)\}\hookrightarrow\{x\mid\top\}$ form a cover. The graph of the first arrow is $P(y)\wedge(y=x)$ and its image formula $\exists y\,(P(y)\wedge y=x)$ is equivalent to $P(x)$. The same calculation for $Q$ makes the cover condition precisely the axiom.

## 44.4 Models, the universal model, and conservativity

**Definition 44.11.** The model in the classifying topos $\mathcal E_T$ corresponding to the identity geometric morphism

$$
\operatorname{id}_{\mathcal E_T}:\mathcal E_T\to\mathcal E_T
$$

is the universal model of $T$, denoted $U_T$.

**Proposition 44.12.** Every $T$-model $M$ in $\mathcal F$ is isomorphic to the pullback of the universal model along some geometric morphism $f:\mathcal F\to\mathcal E_T$. Given an identification $f^*U_T\cong M$, the map $f$ is unique up to a unique isomorphism preserving the identification.

**Proof.** The classifying property gives a natural equivalence

$$
\operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq\operatorname{Mod}_T(\mathcal F).
$$

Essential surjectivity gives a geometric morphism representing $M$. Naturality says the equivalence sends $f$ to $f^*U_T$, and full faithfulness gives the unique isomorphism respecting the chosen model isomorphism. $\square$

## 44.5 Triposes and predicate fibrations

**Definition 44.13.** Here we use triposes on finitely complete bases. A tripos is a contravariant functor

$$
P:\mathcal C^{op}\to\mathbf{Heyt}
$$

where $\mathcal C$ has finite limits and $\mathbf{Heyt}$ is the category of Heyting algebras and their homomorphisms. Reindexing $f^*$ has adjoints $\exists_f\dashv f^*\dashv\forall_f$, and both quantifiers satisfy Beck–Chevalley for pullback. We also require weak power objects. For every $X$ there is an object $P_X$ with predicate $\varepsilon_X\in P(X\times P_X)$ such that every $\varphi\in P(X\times A)$ is the pullback of $\varepsilon_X$ along some $\operatorname{id}_X\times \chi$ with $\chi:A\to P_X$. For $X=1$ this gives the generic predicate below.

**Definition 44.14.** A generic predicate is a predicate $\mathsf{tr}\in P(\Omega)$ on an object $\Omega\in\mathcal C$ such that for every object $A$, each predicate $\varphi\in P(A)$ equals $\chi_\varphi^*\mathsf{tr}$ for some $\chi_\varphi:A\to\Omega$. The classifying map need only exist. If $\mathsf{tr}$ is the top of $P(\Omega)$, reindexing it produces only the top elements of the corresponding fibers.

**Proposition 44.15.** The subobject fibration of an elementary topos gives a basic example of a tripos.

**Proof.** Let $\mathcal E$ be an elementary topos. Take

$$
P(X)=\operatorname{Sub}_{\mathcal E}(X).
$$

For $X$ take $P_X=\Omega^X$ and pull the truth monomorphism $1\hookrightarrow\Omega$ back along evaluation $X\times\Omega^X\to\Omega$ to obtain $\varepsilon_X$. If $\varphi$ is classified by $X\times A\to\Omega$, transpose the map to get the required $A\to\Omega^X$.

By Theorem 41.9, an elementary topos is regular and locally cartesian closed. Proposition 41.5 gives the existential quantifier and its Beck–Chevalley property. The right adjoint $\Pi_f$ preserves terminal objects and monomorphisms, so restricts to $\forall_f$ on subobjects. In the pullback square of Proposition 41.5, $f^*\Sigma_v\cong\Sigma_u f'^*$ since both functors send $T\to Y'$ to $X\times_Y T\to X$. Taking right adjoints gives $v^*\Pi_f\cong\Pi_{f'}u^*$, so the universal quantifier also satisfies Beck–Chevalley.

Pullback preserves finite meets and the finite joins obtained from coproducts and images. For a subobject $m:U\hookrightarrow X$, $U\Rightarrow V=\forall_m(m^*V)$, so Beck–Chevalley for the universal quantifier also gives stability of implication under pullback. $\square$

## 44.6 Tripos-to-topos

**External Theorem 44.16 (Tripos-to-topos).** For a tripos $P:\mathcal C^{op}\to\mathbf{Heyt}$ as in Definition 44.13, its partial equivalence relations and equivalence classes of functional relations form an elementary topos $\mathcal E_P$. [Frey, *A Universal Characterisation of the Tripos-to-Topos Construction*, Theorem 3.2](https://www2.mathematik.tu-darmstadt.de/~streicher/THESES/frey.pdf).

**Proposition 44.17.** If a tripos comes from the subobject fibration of a topos, the tripos-to-topos construction recovers that topos up to equivalence.

**Proof.** An internal partial equivalence relation $R$ is an equivalence relation on its support subobject $R(x,x)$, so exactness of the topos gives its effective quotient. Take the image of a functional relation along the projections from the two supports to their quotients. The resulting relation on the quotient objects is total and single-valued, hence the graph of a unique morphism. Pulling that graph back along the quotient maps recovers the original saturated relation, showing full faithfulness of the quotient functor. Each object is its own quotient by the diagonal relation, giving essential surjectivity. $\square$

**Proposition 44.18.** Geometric sequents holding in the universal model $U_T$ hold in every $T$-model valued in a Grothendieck topos.

**Proof.** By Proposition 44.12, every model $M$ is isomorphic to $f^*U_T$ for some geometric morphism $f:\mathcal F\to\mathcal E_T$. Proposition 41.24 says that $f^*$ preserves validity of geometric sequents, so the sequent holds in $M$. $\square$

## 44.7 Theories, models, and the universal model

Proposition 44.17 takes effective quotients of internal relations, while Theorem 44.10 takes sheaves for syntactic covers. The next chapter uses relational composition to characterize the regularity and exactness needed for the former construction.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-44)

<div data-mb-exercise="ct-44-1">

**Exercise 44.1.** Define the syntactic category of a finite-limit theory.

</div>

<div data-mb-exercise="ct-44-2">

**Exercise 44.2.** Explain why the syntactic category of the empty finite-product theory is related to the opposite of finite sets.

</div>

<div data-mb-exercise="ct-44-3">

**Exercise 44.3.** Define regular logic.

</div>

<div data-mb-exercise="ct-44-4">

**Exercise 44.4.** Define a coherent category.

</div>

<div data-mb-exercise="ct-44-5">

**Exercise 44.5.** In $\mathbf{Set}$, take $X=\{a,b,c,d\}$, $P=\{a,b\}$, and $Q=\{b,c\}$. Compute $P\vee Q$ and decide whether the inclusions of $P,Q$ cover $X$. Pull back along $i:\{b,d\}\hookrightarrow X$ and compare $i^*(P\vee Q)$ with $i^*P\vee i^*Q$.

</div>

<div data-mb-exercise="ct-44-6">

**Exercise 44.6.** Define a classifying topos.

</div>

<div data-mb-exercise="ct-44-7">

**Exercise 44.7.** Prove uniqueness of the classifying topos.

</div>

<div data-mb-exercise="ct-44-8">

**Exercise 44.8.** Define the universal model.

</div>

<div data-mb-exercise="ct-44-9">

**Exercise 44.9.** Explain how a model arises by pullback of the universal model.

</div>

<div data-mb-exercise="ct-44-10">

**Exercise 44.10.** Define a tripos.

</div>

<div data-mb-exercise="ct-44-11">

**Exercise 44.11.** Define a generic predicate.

</div>

<div data-mb-exercise="ct-44-12">

**Exercise 44.12.** Explain why the subobject fibration of a topos is a tripos.

</div>

<div data-mb-exercise="ct-44-13">

**Exercise 44.13.** State the tripos-to-topos construction.

</div>

<div data-mb-exercise="ct-44-14">

**Exercise 44.14.** Explain how the tripos-to-topos construction recovers the topos associated to a tripos obtained from a topos.

</div>

<div data-mb-exercise="ct-44-15">

**Exercise 44.15.** Prove that a geometric sequent holding in the universal model holds in every topos-valued model.

</div>
