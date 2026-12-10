# Chapter 6 — Kan Extensions

When extending along $K:\mathcal C\to\mathcal D$ a functor $F:\mathcal C\to\mathcal E$, start by asking which values of $F$ can contribute, through arrows $Kc\to d$, to the value at a new object $d$. These arrows and their compatibility relations form a comma category. When the corresponding colimit exists, it computes the left Kan extension. Reverse the arrows for right Kan extension. We start with the global universal property and finish by using Chapter 5's density decomposition to compute an extension.

Suppose $\mathcal C$ is $\mathcal U$-small and $\mathcal D,\mathcal E$ are small at the level of $\mathcal V$ and locally $\mathcal U$-small. Thus $K/d$ and $d/K$ are $\mathcal U$-small. The Kan universal property compares sets of natural transformations with sources $\mathcal D$ and $\mathcal C$. The bijection is taken in $\mathbf{Set}_{\mathcal V}$, and the set on the side with source $\mathcal C$ is already $\mathcal U$-small. If the smallness requirement on $\mathcal C$ is relaxed, check the sizes of the comma categories and the existence of the required limits or colimits separately.

## 6.1 Comma Categories

**Definition 6.1.** Let $K:\mathcal C\to\mathcal D$ be a functor and let $d\in\mathcal D$. We define the comma category $K/d$ as follows.

- An object is a pair $(c,\alpha:Kc\to d)$.
- A morphism from $(c,\alpha)$ to $(c',\alpha')$ is a morphism $u:c\to c'$ such that
  $$
  \alpha'\circ K(u)=\alpha.
  $$

Forgetting the structure arrow gives the projection functor

$$
\pi_d:K/d\to\mathcal C,\qquad(c,\alpha)\mapsto c.
$$

Dually, an object of $d/K$ is $(c,\beta:d\to Kc)$, and a morphism from $(c,\beta)$ to $(c',\beta')$ is a morphism $u:c\to c'$ satisfying

$$
K(u)\circ\beta=\beta'.
$$

We write the corresponding projection as

$$
\rho_d:d/K\to\mathcal C.
$$

## 6.2 The Universal Property of Kan Extensions

**Definition 6.2.** Let $K:\mathcal C\to\mathcal D$ and $F:\mathcal C\to\mathcal E$. A left Kan extension of $F$ along $K$ consists of a functor

$$
\operatorname{Lan}_K F:\mathcal D\to\mathcal E
$$

and a natural transformation

$$
\eta:F\Rightarrow(\operatorname{Lan}_K F)\circ K
$$

such that for every $H:\mathcal D\to\mathcal E$ the map

$$
\Lambda_H:
\operatorname{Nat}(\operatorname{Lan}_K F,H)
\longrightarrow
\operatorname{Nat}(F,H K),
\qquad
\theta\longmapsto(\theta K)\circ\eta
$$

is bijective and natural in $H$. In particular, $\eta$ is the image of $\operatorname{id}_{\operatorname{Lan}_K F}$ under this bijection.

**Definition 6.3.** A right Kan extension $\operatorname{Ran}_K F$ consists of a functor $\mathcal D\to\mathcal E$ and a natural transformation

$$
\varepsilon:(\operatorname{Ran}_K F)K\Rightarrow F
$$

such that for every $H:\mathcal D\to\mathcal E$ the map

$$
\mathrm{P}_H:
\operatorname{Nat}(H,\operatorname{Ran}_K F)
\longrightarrow
\operatorname{Nat}(HK,F),
\qquad
\theta\longmapsto\varepsilon\circ(\theta K)
$$

is bijective and natural in $H$.

**Proposition 6.4 (Uniqueness and functoriality).**

1. For fixed $F$, any two left Kan extensions are related by a unique natural isomorphism compatible with the structure maps $\eta$. Any two right Kan extensions are related by a unique natural isomorphism compatible with $\varepsilon$.
2. Once a left Kan extension is chosen for every $F:\mathcal C\to\mathcal E$, the universal property uniquely determines the action on natural transformations, making $\operatorname{Lan}_K$ a left adjoint to precomposition

$$
K^*:\operatorname{Fun}(\mathcal D,\mathcal E)\to\operatorname{Fun}(\mathcal C,\mathcal E)
$$

   Dually, a choice of right Kan extensions gives a right adjoint to $K^*$, denoted by $\operatorname{Ran}_K$.

**Proof.** The structure map $\eta:F\Rightarrow K^*L$ of a left extension is precisely a universal arrow from $F$ to $K^*$. If $(L',\eta')$ is another choice, take $\eta'$ to obtain a unique $\alpha:L\Rightarrow L'$ satisfying $(\alpha K)\eta=\eta'$. Swapping the two choices gives $\beta:L'\Rightarrow L$ satisfying $(\beta K)\eta'=\eta$. Each composite satisfies the same universal factorization equation as the corresponding identity transformation. Thus the transformations are inverse by uniqueness.

After choosing a left extension for every $F$, Proposition 4.6 gives the adjunction $\operatorname{Lan}_K\dashv K^*$ from this family of universal arrows. In particular, for $\sigma:F\Rightarrow F'$ the transformation $\operatorname{Lan}_K(\sigma)$ is the unique one satisfying the following equation.

$$
\bigl(\operatorname{Lan}_K(\sigma)K\bigr)\eta_F=\eta_{F'}\sigma.
$$

On taking the opposites of both functor categories, the structure map $\varepsilon:K^*R\Rightarrow F$ of a right extension is also a universal arrow. This gives uniqueness for fixed $F$ and the adjunction $K^*\dashv\operatorname{Ran}_K$ after choosing the right extensions. For the same $\sigma$, reversing the arrows back gives the equation

$$
\varepsilon_{F'}\bigl(\operatorname{Ran}_K(\sigma)K\bigr)=\sigma\varepsilon_F.
$$

These formulas transpose the composite of $\sigma$ with the structure maps to a transformation between the extension functors. $\square$

## 6.3 Pointwise Formulas

**Theorem 6.5 (Pointwise formula for left Kan extensions).** If for every $d\in\mathcal D$ the $\mathcal U$-small diagram

$$
F\pi_d:K/d\to\mathcal E
$$

has a colimit, the left Kan extension exists and is given pointwise by

$$
(\operatorname{Lan}_K F)(d)\cong
\operatorname{colim}_{K/d}(F\pi_d)
$$

A common sufficient hypothesis is that $\mathcal E$ has all colimits of shape $K/d$. The theorem uses the colimits of the particular diagrams above.

**Proof.** Define $L:\mathcal D\to\mathcal E$ as follows. For $d\in\mathcal D$, let

$$
L(d)=\operatorname{colim}_{(c,\alpha:Kc\to d)\in K/d}F(c).
$$

and write the colimit structure maps as

$$
\iota^d_{(c,\alpha)}:F(c)\to L(d).
$$

For $v:d\to d'$, postcomposition gives a functor

$$
v_*:K/d\to K/d',\qquad (c,\alpha)\mapsto(c,v\alpha).
$$

The family $\iota^{d'}_{(c,v\alpha)}:F(c)\to L(d')$ is a cocone on the diagram $F\pi_d$. The colimit property induces a unique morphism $L(v):L(d)\to L(d')$ satisfying

$$
L(v)\iota^d_{(c,\alpha)}
=\iota^{d'}_{(c,v\alpha)}.
$$

If $v=\operatorname{id}_d$, then $L(v)$ and $\operatorname{id}_{L(d)}$ have the same composite with each $\iota^d_{(c,\alpha)}$ and hence agree. If $d\xrightarrow{v}d'\xrightarrow{w}d''$, then $L(w)L(v)$ and $L(wv)$ both give $\iota^{d''}_{(c,wv\alpha)}$ on each structure map, so they agree as well. Thus $L$ is a functor.

For each $c\in\mathcal C$, the colimit structure map for the object $(c,\operatorname{id}_{Kc})\in K/Kc$ gives

$$
\eta_c:F(c)\to L(Kc).
$$

These morphisms are natural in $c$. For $u:c\to c'$, there is a morphism in $K/Kc'$

$$
(c,Ku)\to(c',\operatorname{id}_{Kc'}),
$$

and the cocone condition gives precisely $L(Ku)\eta_c=\eta_{c'}F(u)$. Thus $\eta:F\Rightarrow LK$.

Now fix $H:\mathcal D\to\mathcal E$. Given $\theta:L\Rightarrow H$, the composite

$$
F\xrightarrow{\eta}LK\xrightarrow{\theta K}HK
$$

gives a natural transformation $F\Rightarrow HK$. Conversely, suppose $\beta:F\Rightarrow HK$. For every $d$ and every $(c,\alpha:Kc\to d)$, define

$$
F(c)\xrightarrow{\beta_c}H(Kc)\xrightarrow{H(\alpha)}H(d).
$$

These maps are compatible with morphisms of $K/d$. If $u:(c,\alpha)\to(c',\alpha')$, meaning $\alpha'K(u)=\alpha$, then

$$
H(\alpha')H(Ku)\beta_c
=H(\alpha'K u)\beta_c
=H(\alpha)\beta_c
=H(\alpha')\beta_{c'}F(u),
$$

where the last step uses naturality of $\beta$. The colimit property gives a unique

$$
\bar\beta_d:L(d)\to H(d).
$$

These $\bar\beta_d$ are natural in $d$. For $v:d\to d'$, the two composites $L(d)\to H(d')$ both give the following after precomposition with any structure map $F(c)\to L(d)$:

$$
H(v\alpha)\beta_c,
$$

Hence they are equal, giving $\bar\beta:L\Rightarrow H$.

It remains to check that the two constructions are inverse. If we construct from $\beta:F\Rightarrow HK$ the transformation $\bar\beta$, then at $c\in\mathcal C$,

$$
\bigl((\bar\beta K)\eta\bigr)_c
=\bar\beta_{Kc}\iota^{Kc}_{(c,\operatorname{id}_{Kc})}
=H(\operatorname{id}_{Kc})\beta_c
=\beta_c.
$$

Conversely, start with $\theta:L\Rightarrow H$, obtain $\beta=(\theta K)\eta$, and reconstruct $\bar\beta$. For every $(c,\alpha:Kc\to d)$, we have

$$
\begin{aligned}
\bar\beta_d\iota^d_{(c,\alpha)}
&=H(\alpha)\beta_c\\
&=H(\alpha)\theta_{Kc}\eta_c\\
&=\theta_dL(\alpha)\eta_c\\
&=\theta_d\iota^d_{(c,\alpha)}.
\end{aligned}
$$

The third line uses naturality of $\theta$ at $\alpha$, and the fourth uses the definition of $L(\alpha)$. The colimit structure maps jointly detect morphisms out of $L(d)$, so $\bar\beta_d=\theta_d$. Thus the two constructions are inverse. If $\gamma:H\Rightarrow H'$, the formulas for the components show that the morphism constructed from $\gamma K\circ\beta$ is $\gamma\circ\bar\beta$, proving naturality of the bijection in $H$. Thus $(L,\eta)$ satisfies Definition 6.2. $\square$

**Theorem 6.6 (Pointwise formula for right Kan extensions).** If for every $d\in\mathcal D$ the $\mathcal U$-small diagram

$$
F\rho_d:d/K\to\mathcal E
$$

has a limit, the right Kan extension exists and is given pointwise by

$$
(\operatorname{Ran}_K F)(d)\cong
\lim_{d/K}(F\rho_d)
$$

A common sufficient hypothesis is that $\mathcal E$ has all limits of shape $d/K$.

**Proof.** In the opposite categories, giving $\beta:d\to Kc$ is equivalent to giving $K^{\operatorname{op}}c\to d$. Reversing the arrows identifies $K^{\operatorname{op}}/d$ with $(d/K)^{\operatorname{op}}$, with the forgetful projection corresponding to $\rho_d$. Thus applying Theorem 6.5 to $K^{\operatorname{op}},F^{\operatorname{op}}$ and reversing the resulting pointwise colimits gives limits over $d/K$, yielding $R=\operatorname{Ran}_K F$. The structure arrow of the left extension reverses to the counit $RK\Rightarrow F$, and the universal bijection becomes $\operatorname{Nat}(H,R)\cong\operatorname{Nat}(HK,F)$.

For computations, write the projections of $R(d)$ as $p_{d,c,\beta}:R(d)\to F(c)$, where $\beta:d\to Kc$. For $v:d\to d'$, precomposition by $v$ gives $d'/K\to d/K$. Thus $R(v):R(d)\to R(d')$ is uniquely determined by the following equation.

$$
p_{d',c,\beta'}\circ R(v)=p_{d,c,\beta'v}
\qquad(\beta':d'\to Kc).
$$

The component of the counit at $c$ is $p_{Kc,c,\operatorname{id}_{Kc}}$. Given $\alpha:HK\Rightarrow F$, the corresponding $\bar\alpha:H\Rightarrow R$ is uniquely determined by the projection formula

$$
p_{d,c,\beta}\circ\bar\alpha_d=\alpha_c\circ H(\beta)
$$

The right-hand sides form a cone, since if $K(u)\beta=\beta'$, then $F(u)\alpha_c H(\beta)=\alpha_{c'}H(\beta')$. The projection formula for $R(v)$ also makes these $\bar\alpha_d$ natural. Taking $\beta=\operatorname{id}_{Kc}$ recovers from $\bar\alpha$ the transformation $\alpha_c$. Conversely, for every $\theta:H\Rightarrow R$, combining the counit with $\theta K$ gives a transformation $\alpha$ that satisfies $\alpha_c H(\beta)=p_{Kc,c,\operatorname{id}_{Kc}}R(\beta)\theta_d=p_{d,c,\beta}\theta_d$, so the construction recovers $\theta_d$. $\square$

## 6.4 Special Cases

**Example 6.7.** Let $K:\mathcal C\to *$ be the unique functor to the terminal category. Giving $H:*\to\mathcal E$ is equivalent to giving an object $X\in\mathcal E$, and $HK$ is constant at $X$. The bijection in Definition 6.2 becomes the universal property for cocones. Hence the left Kan extension exists exactly when $\operatorname{colim}_{\mathcal C}F$ exists, and its value at $*$ is this colimit. The right Kan extension similarly gives $\lim_{\mathcal C}F$.

**Proposition 6.8.** If $K:\mathcal C\to\mathcal D$ is fully faithful and $\operatorname{Lan}_K F$ is given by the pointwise formula of Theorem 6.5, then the unit

$$
F\to(\operatorname{Lan}_K F)K
$$

is a natural isomorphism.

**Proof.** For $c\in\mathcal C$, the comma category $K/Kc$ has terminal object $(c,\operatorname{id}_{Kc})$. Indeed, if $(c',\alpha:Kc'\to Kc)$ is an object, full faithfulness of $K$ gives a unique $u:c'\to c$ with $K(u)=\alpha$. This is precisely the unique morphism to $(c,\operatorname{id}_{Kc})$. Hence the colimit

$$
(\operatorname{Lan}_K F)(Kc)
\cong\operatorname{colim}_{K/Kc}F\pi_{Kc}
$$

is given by the value at the terminal object and is therefore isomorphic to $F(c)$. Under this identification, the unit component $F(c)\to(\operatorname{Lan}_K F)(Kc)$ is the colimit structure map for the terminal object, so it is an isomorphism. $\square$

**Proposition 6.9.** If $K:\mathcal C\to\mathcal D$ is fully faithful and $\operatorname{Ran}_K F$ is given by the pointwise formula of Theorem 6.6, then the counit

$$
(\operatorname{Ran}_K F)K\to F
$$

is a natural isomorphism.

**Proof.** For $c\in\mathcal C$, the comma category $Kc/K$ has an initial object $(c,\operatorname{id}_{Kc})$. Indeed, if $(c',\beta:Kc\to Kc')$ is an object, full faithfulness of $K$ gives a unique $u:c\to c'$ with $K(u)=\beta$. This is precisely the unique morphism from $(c,\operatorname{id}_{Kc})$ to $(c',\beta)$. Hence the limit

$$
(\operatorname{Ran}_K F)(Kc)
\cong\lim_{Kc/K}F\rho_{Kc}
$$

is given by the value at the initial object and is therefore isomorphic to $F(c)$. Under this identification, the counit component is the limit projection for the initial object, so it is an isomorphism. $\square$

## 6.5 Stability of the Pointwise Formulas

**Proposition 6.10.** Suppose $\operatorname{Lan}_K F$ is given by the pointwise formula of Theorem 6.5. If a functor $H:\mathcal E\to\mathcal E'$ preserves all colimits of shape $K/d$, there is a natural isomorphism

$$
H(\operatorname{Lan}_K F)\cong \operatorname{Lan}_K(HF).
$$

**Proof.** For each $d\in\mathcal D$,

$$
H((\operatorname{Lan}_K F)(d))
\cong
H\left(\operatorname{colim}_{K/d}F\pi_d\right)
\cong
\operatorname{colim}_{K/d}HF\pi_d.
$$

The right side is precisely the pointwise formula for $\operatorname{Lan}_K(HF)$. Naturality in $d$ follows from the functor structure in Theorem 6.5, defined by uniqueness of the colimit maps. Since $H$ preserves these colimits, the same structure maps still have the universal property after applying $H$. $\square$

**Proposition 6.11 (Computing pointwise extensions along a final functor).** Suppose that for every $d\in\mathcal D$ we are given a final functor

$$
V_d:\mathcal I_d\to K/d.
$$

If the diagrams on the smaller indexing categories have colimits, the pointwise left Kan extension exists, and

$$
(\operatorname{Lan}_K F)(d)
\cong
\operatorname{colim}_{i\in\mathcal I_d}F(\pi V_d(i)),
$$

where $\pi:K/d\to\mathcal C$ is the forgetful functor. For right Kan extensions the dual version uses initial functors.

**Proof.** By Theorem 3.16, the colimit of the restricted diagram also gives the colimit of the diagram on $K/d$. Substituting in the pointwise formula in Theorem 6.5 gives

$$
(\operatorname{Lan}_K F)(d)
\cong \operatorname{colim}_{K/d}F\pi
\cong
\operatorname{colim}_{\mathcal I_d}F\pi V_d.
$$

The version for right Kan extensions replaces colimits and final functors by limits and initial functors. $\square$

## 6.6 Examples and Existence

**Proposition 6.12.** If $K:\mathcal C\to\mathcal D$ has a right adjoint $R:\mathcal D\to\mathcal C$, then the pointwise left Kan extension exists with natural isomorphism

$$
(\operatorname{Lan}_K F)(d)\cong F(Rd).
$$

Dually, if $K$ has a left adjoint $L:\mathcal D\to\mathcal C$, the pointwise right Kan extension exists and

$$
(\operatorname{Ran}_K F)(d)\cong F(Ld).
$$

**Proof.** Let $K\dashv R$ with counit $\varepsilon:KR\Rightarrow\operatorname{id}_{\mathcal D}$. For every $d$, the object

$$
(Rd,\varepsilon_d:KRd\to d)
$$

is terminal in $K/d$. If $(c,\alpha:Kc\to d)$ is an object of $K/d$, the adjunction gives a unique $\bar\alpha:c\to Rd$ satisfying $\varepsilon_dK(\bar\alpha)=\alpha$. This is precisely the unique morphism to $(Rd,\varepsilon_d)$. The required colimit therefore exists, and Theorem 6.5 and Example 3.18 give

$$
(\operatorname{Lan}_K F)(d)\cong\operatorname{colim}_{K/d}F\pi_d\cong F(Rd).
$$

For a morphism $v:d\to d'$, the functor between comma categories given by postcomposition with $v$ sends $(Rd,\varepsilon_d)$ to $(Rd,v\varepsilon_d)$. The unique morphism from this object to $(Rd',\varepsilon_{d'})$ is given by $R(v)$, by naturality of the counit. Thus the pointwise left Kan extension on $v$ corresponds precisely to $F(R(v))$. The case of right Kan extension is dual. If $L\dashv K$, then $(Ld,\eta_d:d\to KLd)$ is initial in $d/K$, and the limit is given by the value at the initial object. $\square$

**Example 6.13 (Extension from a discrete subcategory).** Let $i:\{0,1\}\hookrightarrow [1]$ include the discrete category on two objects into the arrow category $0\to1$, and let $F(0)=A,F(1)=B$. This inclusion fails to be full. In any category $\mathcal E$ with binary coproducts, the pointwise formula gives

$$
(\operatorname{Lan}_iF)(0)\cong A,\qquad
(\operatorname{Lan}_iF)(1)\cong A\sqcup B.
$$

Indeed, $i/0$ has only the object $0\to0$, while $i/1$ has two objects $0\to1$ and $1\to1$ and no nonidentity morphisms. Thus the left Kan extension freely extends the assignment of values to the endpoints to an arrow

$$
A\to A\sqcup B.
$$

**Example 6.14 (An existence boundary).** Let $K:\varnothing\to *$ be the unique functor, and let $F:\varnothing\to\mathcal E$ be the empty diagram. By Example 6.7, if $\operatorname{Lan}_K F$ exists, its value at $*$ must be

$$
\operatorname{colim}_{\varnothing}F,
$$

the initial object of $\mathcal E$. Thus when $\mathcal E$ has no initial object, the left Kan extension does not exist. The pointwise formula requires the target category to have the relevant colimit.

## 6.7 From Presheaf Density to Kan Extension

**Example 6.15 (Recovering a presheaf by extension along Yoneda).** Let $\mathcal C$ be small and let $y:\mathcal C\to\widehat{\mathcal C}$ be the Yoneda embedding. Take $K=F=y$ with target $\widehat{\mathcal C}$. At a presheaf $P$, the comma category $y/P$ has objects $(c,\alpha:yc\to P)$. Under the Yoneda bijection, replace $\alpha$ by $x=\alpha_c(\operatorname{id}_c)$. An arrow $f:(c,\alpha)\to(c',\alpha')$ must satisfy $\alpha'\circ y(f)=\alpha$, which in terms of elements is precisely $P(f)(x')=x$. This identifies $y/P$ with the category of elements from Chapter 5.

The pointwise formula in Theorem 6.5 therefore takes the colimit of $(c,x)\mapsto yc$, and the arrow to $P$ induced by the cocone is precisely the density isomorphism of Theorem 5.3. For $\sigma:P\to Q$, the functor on comma categories postcomposes by $\sigma$, sending $(c,x)$ to $(c,\sigma_c(x))$. This is the same functor used for naturality in Theorem 5.3, so

$$
\operatorname{Lan}_y y\cong\operatorname{id}_{\widehat{\mathcal C}}.
$$

This isomorphism is compatible with the unit of the extension. At $P=yc$, the unit is the structure map for $(c,\operatorname{id}_{yc})$. Following it by the density isomorphism back to $yc$ gives the composite $\operatorname{id}_{yc}$.

For $\mathcal C=[1]$ and the $P$ of Example 2.16, the two nonidentity arrows of $y/P$ correspond to the two restrictions computed in Chapter 2. The pointwise formula reuses the colimit from [Chapter 5](05_representables_density_generators.md), namely $(y1\sqcup_{y0}y1)\sqcup y0$. Form the pushout of two copies of $y1$ over their common $y0$, then include the separate coproduct summand contributed by $b$, namely $y0$.

Now extend along the same $y$ the set-valued functor $F:[1]\to\mathbf{Set}_{\mathcal U}$. Take $F(0)=\{p,q\}$ and $F(1)=\{r,t\}$, and let $F(s)$ send both $p,q$ to $r$. The comma category $y/P$ still has two arrows from $(0,a)$ to $(1,u),(1,v)$, together with the isolated object $(0,b)$. Sets have small colimits, so Theorem 6.5 gives $L=\operatorname{Lan}_y F$ and

$$
L(P)\cong\bigl(F(1)_u\sqcup_{F(0)_a}F(1)_v\bigr)\sqcup F(0)_b,
$$

where the subscripts distinguish the copies. Both legs of the span send $p,q$ to $r$ in their respective copies, so both relations simply identify $r_u$ with $r_v$. Call their common class $[r]$. The other two elements $t_u,t_v$ remain distinct, and the isolated term contributes $p_b,q_b$. Thus $L(P)$ has five elements. For $P\to Q$, compute the action of $L$ on the arrow by relabeling the comma category objects with that map and taking the corresponding colimit classes in $L(Q)$.

## Exercises

[View solutions for this chapter](SOLUTIONS.md#chapter-6)

<div data-mb-exercise="ct-6-1">

**Exercise 6.1.** Check that composition and identities make $K/d$ a category.

</div>

<div data-mb-exercise="ct-6-2">

**Exercise 6.2.** For an inclusion functor $i:\mathcal A\hookrightarrow\mathcal C$, explain how $\operatorname{Lan}_i F$ can be viewed as an extension of a functor from the subcategory.

</div>

<div data-mb-exercise="ct-6-3">

**Exercise 6.3.** Prove that if $K=\operatorname{id}_{\mathcal C}$, then $\operatorname{Lan}_K F\cong F$ and $\operatorname{Ran}_K F\cong F$.

</div>

<div data-mb-exercise="ct-6-4">

**Exercise 6.4.** Keep the set-valued extension $L$ and the presheaf $P$ of Section 6.7. Take $Q$ from Exercise 5.3, so that $Q(s)$ sends $u$ to $a$ and $v$ to $b$. Let $\sigma:P\to Q$ be the identity at $0$ and at $1$ let it send both $u,v$ to $u$. Verify that $\sigma$ is natural, compute $L(Q)$, and give the values of $L(\sigma):L(P)\to L(Q)$ on each element.

</div>

<div data-mb-exercise="ct-6-5">

**Exercise 6.5.** Let $P$ be the presheaf from Example 2.16 and let $\sigma:P\to P$ fix $a,b$ and interchange $u,v$. Give the action of the functor induced by $\sigma$, denoted by $y/P\to y/P$, on objects and nonidentity morphisms. Under the isomorphism in Example 6.15, compute the components of $(\operatorname{Lan}_y y)(\sigma)$ at $0$ and $1$.

</div>

<div data-mb-exercise="ct-6-6">

**Exercise 6.6.** Check that the definition of $R(v)$ in Theorem 6.6 gives a functor $R:\mathcal D\to\mathcal E$.

</div>

<div data-mb-exercise="ct-6-7">

**Exercise 6.7.** Prove the characterization of the initial object of $Kc/K$ in Proposition 6.9.

</div>

<div data-mb-exercise="ct-6-8">

**Exercise 6.8.** Dualize Proposition 6.10 to state the stability of right Kan extensions under limit-preserving functors.

</div>

<div data-mb-exercise="ct-6-9">

**Exercise 6.9.** Let $K:\mathcal C\to *$ be the unique functor. Use the pointwise formulas to prove again that Kan extensions recover limits and colimits.

</div>

<div data-mb-exercise="ct-6-10">

**Exercise 6.10.** Let $V:\mathcal I\to K/d$ be final. Establish the isomorphism in Proposition 6.11 by giving the bijection in the universal property of the cocones explicitly.

</div>

<div data-mb-exercise="ct-6-11">

**Exercise 6.11.** Prove that $(Rd,\varepsilon_d)$ is terminal in $K/d$ in Proposition 6.12.

</div>

<div data-mb-exercise="ct-6-12">

**Exercise 6.12.** For Example 6.13, compute the values of the right Kan extension $\operatorname{Ran}_iF$ at $0$ and $1$, assuming $\mathcal E$ has binary products.

</div>

<div data-mb-exercise="ct-6-13">

**Exercise 6.13.** Give an example of a right Kan extension that fails to exist, using a target category without a terminal object.

</div>
