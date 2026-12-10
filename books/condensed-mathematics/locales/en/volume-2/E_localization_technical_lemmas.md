# Appendix E. Technical Lemmas on Localization

## E.0 Purpose

Appendix C describes local objects using cofibers. Here we use a family of maps and use local equivalences to explain descent of the relative tensor product.

Fix a presentable stable category $\mathcal C$ and write $\operatorname{Map}_{\mathcal C}(-,-)$ for mapping spaces. In triangulated language, fiber and cofiber sequences can be read as rotations of distinguished triangles.

## E.1 Local Objects Defined by a Family of Maps

Let $\Sigma$ be a set of maps in $\mathcal C$ containing all integer shifts of each of its maps.

**Definition E.1.** An object $X$ is $\Sigma$-local if for every $f:A\to B$ in $\Sigma$ the induced map

$$
\operatorname{Map}_{\mathcal C}(B,X)
\to
\operatorname{Map}_{\mathcal C}(A,X)
$$

is an equivalence. A map $g:M\to N$ is an $\Sigma$-equivalence if for every $\Sigma$-local object $X$ the map

$$
\operatorname{Map}_{\mathcal C}(N,X)
\to
\operatorname{Map}_{\mathcal C}(M,X)
$$

is an equivalence.

The all-shifts criterion of Appendix K says that $X$ is $\Sigma$-local if and only if for every $f\in\Sigma$,

$$
\operatorname{map}(\operatorname{cofib}(f),X)\simeq0.
$$

Here $\operatorname{map}$ is the mapping spectrum. In other words, $X$ is local in the sense of Definition C.1.1 for the family $\mathcal K$ of cofibers.

**Proposition E.2.** The $\Sigma$-equivalences satisfy two-out-of-three and are closed under retracts.

**Proof.** For a local object $X$, the functor $\operatorname{Map}(-,X)$ sends composition to composition in the reverse order. Equivalences of spaces satisfy two-out-of-three, so the $\Sigma$-equivalences do as well. The retract assertion follows because a retract of an equivalence is an equivalence. ∎

**Proposition E.3.** For a reflective localization $L:\mathcal C\to\mathcal C_{\Sigma\text{-loc}}$, a map $g$ is an $\Sigma$-equivalence exactly when $Lg$ is an equivalence.

**Proof.** If $Lg$ is an equivalence, then for every local object $X$,

$$
\operatorname{Map}(N,X)
\simeq
\operatorname{Map}(LN,X)
\to
\operatorname{Map}(LM,X)
\simeq
\operatorname{Map}(M,X)
$$

is an equivalence. Conversely, if $g$ induces equivalences for all local objects, then $Lg$ induces equivalences on mapping spaces to all objects of the local subcategory. Yoneda makes $Lg$ an equivalence. ∎

## E.2 Kernel, Image, and Localization Triangle

Use the stable reflection from Input Theorem K.2 and Proposition K.3.
$L:\mathcal C\to\mathcal C_{\Sigma\text{-loc}}$.

Write

$$
\mathcal N=\{M\in\mathcal C\mid LM\simeq0\}.
$$

**Proposition E.4.** The subcategory $\mathcal N$ is localizing. It is closed under shifts, cofibers, and arbitrary small colimits.

**Proof.** The stable left adjoint $L$ preserves shifts, cofibers, and small colimits. If $M_i\in\mathcal N$, then

$$
L(\operatorname{colim}_iM_i)
\simeq
\operatorname{colim}_iLM_i
\simeq0.
$$

Applying $L$ to the cofiber sequence $M'\to M\to M''$ gives another cofiber sequence. If two terms vanish, so does the third. Shifts also preserve vanishing. ∎

**Proposition E.5.** For each $M\in\mathcal C$, the unit map

$$
\eta_M:M\to LM
$$

has cofiber in $\mathcal N$. Moreover, $M\to N$ is a local equivalence if and only if $\operatorname{cofib}(M\to N)\in\mathcal N$.

**Proof.** Applying $L$ to $\eta_M$ gives

$$
LM\to LLM,
$$

This is an equivalence because $L$ is isomorphic to the identity on local objects. Hence $L\operatorname{cofib}(\eta_M)=0$.

For a general $f:M\to N$, applying $L$ gives the cofiber sequence

$$
LM\to LN\to L\operatorname{cofib}(f).
$$

By Proposition E.3, $f$ is a local equivalence exactly when $Lf$ is an equivalence, and this is equivalent to $L\operatorname{cofib}(f)=0$. ∎

## E.3 Tensor Ideals and Monoidal Descent

Let $\mathcal C$ be a presentable stable symmetric monoidal category, and assume $\otimes$ preserves small colimits separately.

**Definition E.6.** A localization $L$ is monoidal if for every $M,N$ the natural map

$$
L(M\otimes N)\to L(LM\otimes LN)
$$

is an equivalence, and the local tensor product is given by tensoring local objects and applying $L$.

**Theorem E.7.** Suppose the kernel $\mathcal N=\ker L$ is a tensor ideal, meaning

$$
N\in\mathcal N,\ X\in\mathcal C
\quad\Rightarrow\quad
N\otimes X\in\mathcal N,
$$

Then $L$ is a monoidal localization. The tensor product in the local category is

$$
X\otimes_LY=L(iX\otimes iY).
$$

**Proof.** If $f:M\to M'$ is a local equivalence, Proposition E.5 gives $\operatorname{cofib}(f)\in\mathcal N$. For any $X$, tensoring preserves cofibers, so

$$
\operatorname{cofib}(f\otimes X)
\simeq
\operatorname{cofib}(f)\otimes X
\in\mathcal N.
$$

Hence $f\otimes X$ is still a local equivalence. The tensor product descends through localization in both variables and defines $\otimes_L$. The associativity, symmetry, and unit constraints come from the original category. Applying $L$ preserves their coherence diagrams because the diagrams commute in $\mathcal C$ and $L$ is a functor. ∎

**Corollary E.8.** If $A$ is a commutative algebra object of $\mathcal C$, then $LA$ is a commutative algebra object in the local category. If $M$ is an $A$-module, then $LM$ is an $LA$-module.

**Proof.** Apply the functoriality of commutative algebras and modules under symmetric monoidal functors, as in Proposition K.9. ∎

## E.4 Localization of Relative Tensor Products

Let $A$ be a commutative algebra object and $\operatorname{Mod}_A(\mathcal C)$ the category of $A$-modules.

**Proposition E.9.** Under the hypotheses of Theorem E.7, the relative tensor product of $LA$-modules in the local category satisfies

$$
LM\otimes_{LA}^{L}LN
\simeq
L(M\otimes_A^LN)
$$

naturally for $A$-modules $M,N$.

**Proof.** A relative tensor product is the geometric realization of the two-sided bar construction.

$$
M\otimes_A^LN
\simeq
|\,M\otimes A^{\otimes \bullet}\otimes N\,|.
$$

Since $L$ preserves small colimits and is compatible with tensor products by Theorem E.7,

$$
L|M\otimes A^{\otimes\bullet}\otimes N|
\simeq
|LM\otimes (LA)^{\otimes_L\bullet}\otimes_L LN|.
$$

The right-hand side is the bar construction of $LM\otimes_{LA}^LLN$ in the local category. ∎

This formula gives the categorical basis for definitions in Volume II of the form

$$
L^\square(M\otimes_A^LN)
$$


## E.5 Solid and Analytic Applications

**Application E.10 (Solid).** Take $\mathcal C=D(\mathbf{CondAb})$ and let $\Sigma$ consist of these maps and all their integer shifts.

$$
\mathbb Z[\underline S]\longrightarrow\mathbb Z^\square[S]
\qquad (S\in\mathbf{ProFin}_\kappa).
$$

Assume Scholze's input theorem that the kernel generated by $\Sigma$ is a tensor ideal. Then the following hold.

1. The functor $D_\square(\mathbb Z)$ is a monoidal localization.
2. The solid tensor product is
   $$
   M\otimes_{\mathbb Z}^{L,\square}N
   =
   L^\square(M\otimes_{\mathbb Z}^LN).
   $$
3. Solid rings and solid modules are algebra objects and module objects in the local monoidal category, respectively.
4. Proposition E.9 gives the relative solid tensor product.

**Application E.11 (Analytic).** Take a condensed commutative ring $A$ and an assignment of measure objects $\mathcal M$. Let $\Sigma_{\mathcal M}$ consist of these maps and all their integer shifts.

$$
A[\underline S]\longrightarrow\mathcal M[S].
$$

Suppose $(A,\mathcal M)$ satisfies the analytic ring condition, so that the $\Sigma_{\mathcal M}$-local objects form a monoidal reflective subcategory. Then the following hold.

1. Analyticization $L_{(A,\mathcal M)}$ is left adjoint to inclusion.
2. The analytic tensor product is
   $$
   M\otimes_{(A,\mathcal M)}^LN
   =
   L_{(A,\mathcal M)}(M\otimes_A^LN).
   $$
3. For analytic objects $C$,
   $$
   R\operatorname{Hom}(L_{(A,\mathcal M)}M,C)
   \simeq
   R\operatorname{Hom}(M,C).
   $$

## E.6 The Need for the Tensor-Ideal Hypothesis

**Proposition E.12.** A reflective localization $L$ alone does not imply that $L$ is compatible with the tensor product.

**Proof.** Compatibility with tensor products requires the kernel $\ker L$ to be a tensor ideal. If $N\in\ker L$ and $X\in\mathcal C$ satisfy $N\otimes X\notin\ker L$, then $0\simeq LN$, but

$$
L(N\otimes X)\not\simeq0\simeq LN\otimes_L LX.
$$

Thus $L$ cannot be a monoidal localization. ∎

**Corollary E.13.** In using a tensor product formula for an infinite product, a profinite measure object, or an analytic measure object, specify whether the tensor product has passed through the relevant localization.

**Proof.** The solid and analytic tensor products include localization by definition. Without that step the computation takes place in $\mathcal C$. Without a tensor-ideal hypothesis on the kernel, the result need not be local. ∎

## E.7 Summary

The formal argument in Volume II has the following steps.

1. Specify the maps $\Sigma$ and include all integer shifts.
2. Apply the general localization theorem of Appendix K to construct $L$.
3. Verify the tensor-ideal property of $\ker L$ in the theory at hand.
4. Descend the monoidal structure by Theorem E.7.
5. Compute relative tensor products by Proposition E.9.
6. Return to the solid or analytic objects using Application E.10 or E.11.

Step 3 uses an external theorem on solid objects or analytic rings. Steps 4 and 5 follow formally.

## Exercises

**Exercise E.1.** Prove closure under retracts in Proposition E.2.

**Exercise E.2.** Explain why applying $L$ to the cofiber sequence in Proposition E.5 gives a cofiber sequence.

**Exercise E.3.** Let $A$ be a solid commutative ring and $M,N$ derived solid modules over $A$. Derive the following formula from Proposition E.9.

$$
M\otimes_A^{L,\square}N
\simeq
L^\square(M\otimes_A^LN).
$$

**Exercise E.4.** Give a formal example of a reflective subcategory that is not monoidal reflective.
