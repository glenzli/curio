# Chapter 56 — Splitting Idempotents, the Karoubi Envelope, and Absolute Colimits

A one-object category can have an arrow satisfying $e^2=e$ with no object that splits it. The Karoubi envelope retains the original morphisms and adjoins the retract needed to split the idempotent. We compute the Hom sets of the new object for the smallest two-element monoid and use the same example to relate splitting to absolute colimits. Writing the identity of the new object and both maps of the retraction lets us check how they arise from the original monoid.

## 56.1 Idempotents and splittings

**Definition 56.1.** A morphism $e:X\to X$ in a category $\mathcal C$ is idempotent if

$$
e^2=e.
$$

**Definition 56.2.** An idempotent $e:X\to X$ splits if there is an object $Y$ with morphisms

$$
r:X\to Y,\qquad s:Y\to X
$$

such that $rs=\operatorname{id}_Y$ and $sr=e$.

Take the monoid $\{1,e\}$ with unit $1$ and absorbing element $e$, so $1e=e1=e^2=e$. This gives a category $\mathcal C$ with just the object $X$. If $e$ splits there, then $rs=1$. Every product of two factors that contains $e$ is $e$, so $r=s=1$, which fails $sr=e$.

**Proposition 56.3.** Two splittings of the same idempotent have a unique isomorphism compatible with the splitting maps.

**Proof.** Let $e=sr=s'r'$ be the two splittings, with $rs=\operatorname{id}_Y$ and $r's'=\operatorname{id}_{Y'}$. Define

$$
u= r's:Y\to Y',\qquad v=rs':Y'\to Y.
$$

Then

$$
vu=rs'r's= r e s = r s r s = \operatorname{id}_Y,
$$

Similarly $uv=\operatorname{id}_{Y'}$. Also $ur=r'e=r'$ and $s'u=es=s$. An isomorphism satisfying $ur=r'$ must have $u=urs=r's$, so the compatible isomorphism is unique. $\square$

## 56.2 The Karoubi envelope

**Definition 56.4.** The Karoubi envelope $\operatorname{Kar}(\mathcal C)$ of a category $\mathcal C$ has as objects pairs $(X,e)$ with $e:X\to X$ idempotent. A morphism

$$
f:(X,e)\to(Y,d)
$$

is a morphism $f:X\to Y$ in $\mathcal C$ satisfying

$$
f= d f e.
$$

The identity of $(X,e)$ is $e$, which can differ from $\operatorname{id}_X$. Indeed $e=eee$, and any morphism satisfying $f=dfe$ also satisfies $df=f=fe$.

**Proposition 56.5.** Every idempotent in $\operatorname{Kar}(\mathcal C)$ splits.

**Proof.** Let $p:(X,e)\to(X,e)$ be idempotent in $\operatorname{Kar}(\mathcal C)$. In $\mathcal C$, $p^2=p$ and $p=epe$, hence $ep=p=pe$. The object $(X,p)$ belongs to $\operatorname{Kar}(\mathcal C)$, and $p^2=p=ep=pe$ makes the following arrows satisfy the condition of Definition 56.4.

$$
r:(X,e)\to(X,p),\quad r=p,\qquad
s:(X,p)\to(X,e),\quad s=p
$$

The composite $rs=p$ is the identity of $(X,p)$ and $sr=p$ is the original idempotent. Thus $p$ splits. $\square$

**Calculating with the two-element monoid.** For $\mathcal C$ from after Definition 56.2, the envelope has objects $(X,1)$ and $(X,e)$. The original object's endomorphisms are still $\{1,e\}$. When the source or target is $(X,e)$, the condition $f=dfe$ has an absorbing factor, so the Hom set contains only $e$. Thus the new object is initial and terminal, hence a zero object. With $r=e:(X,1)\to(X,e)$ and $s=e:(X,e)\to(X,1)$, $rs=e$ is the new object's identity, while $sr=e$ is the original object's nonidentity idempotent.

**Proposition 56.6.** The embedding $i:\mathcal C\to\operatorname{Kar}(\mathcal C)$ sends $X$ to $(X,\operatorname{id}_X)$ and is fully faithful.

**Proof.** A morphism from $(X,\operatorname{id})$ to $(Y,\operatorname{id})$ is $f:X\to Y$ with

$$
f=\operatorname{id}_Y f\operatorname{id}_X,
$$

This imposes no condition. The Hom sets agree exactly and $i$ is fully faithful. $\square$

## 56.3 Idempotent-complete categories

**Definition 56.7.** A category $\mathcal C$ is idempotent complete if every idempotent splits.

**Proposition 56.8.** If $\mathcal C$ is idempotent complete, then $i:\mathcal C\to\operatorname{Kar}(\mathcal C)$ is an equivalence.

**Proof.** Proposition 56.6 gives full faithfulness. For each $(X,e)$, the idempotent $e$ splits in $\mathcal C$ as $X\xrightarrow rY\xrightarrow sX$. In $\operatorname{Kar}(\mathcal C)$ the objects $(X,e)$ and $(Y,\operatorname{id}_Y)$ are isomorphic by $r,s$. Thus $i$ is essentially surjective and is an equivalence. $\square$

## 56.4 Absolute colimits

**Definition 56.9.** A colimit of a diagram $D:J\to\mathcal C$ in $\mathcal C$ is absolute if every functor $F:\mathcal C\to\mathcal D$ preserves it, with $F$ taking the given colimit cocone to a colimit cocone.

**Proposition 56.10.** A split coequalizer is an absolute colimit.

**Proof.** The data of a split coequalizer are

$$
A\mathrel{\substack{\xrightarrow{f}\\[-2pt]\xrightarrow[g]{}}}B
\xrightarrow{q}Q,
\qquad
s:Q\to B,\quad t:B\to A,
$$

satisfying

$$
qf=qg,\qquad qs=\operatorname{id}_Q,\qquad
ft=\operatorname{id}_B,\qquad gt=sq.
$$

If $h:B\to Z$ satisfies $hf=hg$, then $h= hft=hgt=hsq$, so it factors through $q$ as $hs$. If $kq=h$, then $k=kqs=hs$, giving uniqueness. Every functor preserves the equations, and the same argument shows it preserves the coequalizer. $\square$

For an idempotent $e:X\to X$, take $f=\operatorname{id}_X$ and $g=e$. If $e=sr$ and $rs=\operatorname{id}_Y$, then $q=r$ and $t=\operatorname{id}_X$ satisfy the four equations above. The splitting object is therefore the absolute coequalizer of $\operatorname{id}_X,e$. Conversely, let $r:X\to Y$ coequalize these arrows universally. The map $e$ itself coequalizes them, giving a unique $s:Y\to X$ with $sr=e$. Since $rsr=re=r$ and a coequalizer is an epimorphism, $rs=\operatorname{id}_Y$, so this is a splitting.

## 56.5 Cauchy completeness

**Definition 56.11.** An ordinary category $\mathcal C$ is Cauchy complete if every idempotent splits. Absolute weights give another characterization in Theorem 56.12.

**External Theorem 56.12.** Let the enrichment base $\mathcal V$ be complete, cocomplete, locally small, and symmetric closed monoidal, and let $\mathcal A$ be a small $\mathcal V$-category. The Cauchy completion is the free completion of $\mathcal A$ under absolute weighted colimits. A weight is absolute if any existing colimit with that weight is preserved by every $\mathcal V$-functor. With $\mathcal V=\mathbf{Set}$ this gives the Karoubi envelope. For the enriched description by Cauchy presheaves and distributors, see [Chapter 24](24_profunctors_cauchy_completion_and_correspondences.md). [Kelly–Schmitt, *Notes on enriched categories with colimits of some class*, Theorem 6.22 and §7](https://arxiv.org/abs/math/0509102)

**Proposition 56.13.** Work in a universe in which $\mathcal C$ is small. If $\mathcal D$ is idempotent complete, precomposition with $i:\mathcal C\to\operatorname{Kar}(\mathcal C)$ gives an equivalence of categories

$$
\operatorname{Fun}(\operatorname{Kar}(\mathcal C),\mathcal D)
\xrightarrow{\ \simeq\ }
\operatorname{Fun}(\mathcal C,\mathcal D).
$$

Thus the Karoubi envelope is the idempotent completion.

**Proof.** Given $F:\mathcal C\to\mathcal D$, choose for each $(X,e)$ a splitting $FX\xrightarrow{r_e}Y_e\xrightarrow{s_e}FX$ with $s_er_e=F(e)$ and $r_es_e=\operatorname{id}_{Y_e}$. Use the identity splitting for identity idempotents. Extend by $(X,e)\mapsto Y_e$ and send $f:(X,e)\to(X',e')$ to $r_{e'}F(f)s_e$. The relation $f=e'fe$ makes this preserve composition. The identity of $(X,e)$ is $e$, and $r_eF(e)s_e=\operatorname{id}_{Y_e}$ shows the extension preserves identities.

For a natural transformation $\alpha$ between $F,G$, the component of its extension at $(X,e)$ is $r_e^G\alpha_Xs_e^F$, using the chosen splittings. Naturality of $\alpha$ and the splitting equations give naturality of the extension. Any transformation between two existing extensions must also arise by this formula from its components on $\mathcal C$, since $(X,e)$ is a retract of $i(X)$. Hence restriction is fully faithful and essentially surjective. Together with Proposition 56.5 this proves the asserted idempotent completion. $\square$

**Proposition 56.14.** The Karoubi envelope construction is idempotent:

$$
\operatorname{Kar}(\operatorname{Kar}(\mathcal C))\simeq\operatorname{Kar}(\mathcal C).
$$

**Proof.** By Proposition 56.5, $\operatorname{Kar}(\mathcal C)$ is already idempotent complete. By Proposition 56.8, embedding an idempotent-complete category into its Karoubi envelope is an equivalence. Apply this to $\operatorname{Kar}(\mathcal C)$. $\square$

## 56.6 Split idempotents and absolute colimits

In the two-element monoid, the original idempotent $e$ is both the identity of the new zero object and the composite of the splitting arrows on the old object. The coequalizer calculation supplies the universal property of this splitting, and any functor preserves the coequalizer.

## Exercises

[See the solutions for this chapter](SOLUTIONS.md#chapter-56)

<div data-mb-exercise="ct-56-1">

**Exercise 56.1.** Define an idempotent morphism.

</div>

<div data-mb-exercise="ct-56-2">

**Exercise 56.2.** Define a splitting of an idempotent.

</div>

<div data-mb-exercise="ct-56-3">

**Exercise 56.3.** Prove uniqueness of the splitting object up to a unique compatible isomorphism.

</div>

<div data-mb-exercise="ct-56-4">

**Exercise 56.4.** Define the Karoubi envelope.

</div>

<div data-mb-exercise="ct-56-5">

**Exercise 56.5.** Prove that idempotents split in $\operatorname{Kar}(\mathcal C)$.

</div>

<div data-mb-exercise="ct-56-6">

**Exercise 56.6.** Prove that $\mathcal C\to\operatorname{Kar}(\mathcal C)$ is fully faithful.

</div>

<div data-mb-exercise="ct-56-7">

**Exercise 56.7.** Define an idempotent-complete category.

</div>

<div data-mb-exercise="ct-56-8">

**Exercise 56.8.** Prove that if $\mathcal C$ is idempotent complete, then $\mathcal C\simeq\operatorname{Kar}(\mathcal C)$.

</div>

<div data-mb-exercise="ct-56-9">

**Exercise 56.9.** Define an absolute colimit.

</div>

<div data-mb-exercise="ct-56-10">

**Exercise 56.10.** Explain why a split coequalizer is an absolute colimit. For the two-element monoid category of this chapter, compare the existence of a coequalizer of $\operatorname{id}_X,e$ in the original category and in its Karoubi envelope, and give the splitting data in the envelope.

</div>

<div data-mb-exercise="ct-56-11">

**Exercise 56.11.** Define Cauchy completeness.

</div>

<div data-mb-exercise="ct-56-12">

**Exercise 56.12.** State the universal property of the Karoubi envelope.

</div>

<div data-mb-exercise="ct-56-13">

**Exercise 56.13.** Prove $\operatorname{Kar}(\operatorname{Kar}(\mathcal C))\simeq\operatorname{Kar}(\mathcal C)$.

</div>
