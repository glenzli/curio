# Appendix AK: Deformation to the Normal Cone in the Proof of GRR

## AK.0 Aim

Appendix AE takes GRR as an input. A classical proof breaks into the following steps.

1. Prove GRR for projective bundles.
2. Prove GRR for regular closed immersions.
3. For a regular immersion, use deformation to the normal cone to reduce the calculation to the zero section of the normal bundle.
4. Factor a projective morphism of smooth algebraic varieties using a relative projective embedding.

The full proof also uses Chow groups or cohomology, Chern classes, excess intersection, and specialization.

## AK.1 Projective Bundles

**Input theorem AK.1 (projective bundle formula).** Let $p:\mathbb P(E)\to X$ and $\xi=c_1(\mathcal O_{\mathbb P(E)}(1))$. Then

$$
H^\ast(\mathbb P(E),\mathbb Q)
\cong
\bigoplus_{i=0}^{r-1}H^{\ast-2i}(X,\mathbb Q)\xi^i.
$$

**Input theorem AK.2 (relative Euler sequence).** There is an exact sequence

$$
0\to\mathcal O\to p^\ast E\otimes\mathcal O(1)\to T_{\mathbb P(E)/X}\to0.
$$

**Proposition AK.3.** GRR for a projective bundle projection $p$ reduces to an identity for integration over $\mathbb P^{r-1}$ in the fiber.

**Proof.** By AK.1, any cohomology class has a unique expression $\sum a_i\xi^i$. Fiber integration determines $p_\ast$, including $p_\ast(\xi^{r-1})=1$ and the Segre class formula. Compute the Todd class by AK.2. Substituting into GRR reduces the formula to a universal polynomial identity in $\xi$, which can be checked after universal splitting.

## AK.2 Regular Immersions

Let $i:Z\hookrightarrow X$ be a regular immersion with normal bundle $N$.

**Input theorem AK.4 (self-intersection formula).** For $\alpha\in H^\ast(Z)$,

$$
i^\ast i_\ast\alpha=c_c(N)\alpha
$$

where $c=\operatorname{rank}N$.

**Input theorem AK.5 (Koszul GRR for the zero section).** For the zero section $s:Z\to N$ of a vector bundle $N\to Z$, the Koszul complex and Thom class yield GRR with support. Forgetting supports gives ordinary GRR for the zero section.

## AK.3 Deformation to the Normal Cone

**Input theorem AK.6 (deformation to the normal cone).** Given a closed immersion $i:Z\hookrightarrow X$, blow up $X\times\mathbb A^1$ along $Z\times\{0\}$ and remove the strict transform of $X\times\{0\}$ to obtain

$$
\mathcal D=\operatorname{Bl}_{Z\times\{0\}}(X\times\mathbb A^1)
\setminus\widetilde{X\times\{0\}}.
$$

The nonzero fibers are $X$ and the zero fiber is the normal cone $C_{Z/X}$. The family $Z\times\mathbb A^1$ gives $i$ in the nonzero fibers and the zero section of the normal cone in the zero fiber. For a regular immersion,

$$
C_{Z/X}\simeq N_{Z/X}.
$$

**Proposition AK.7.** If the supported construction for GRR is compatible with deformation to the normal cone, then GRR for a regular immersion $i:Z\to X$ reduces to GRR for the zero section of the normal bundle.

**Proof.** The deformation comparison gives a supported difference class on $Z\times\mathbb A^1$. Refined restrictions at the parameters $1$ and $0$ yield the GRR difference classes with support for the original immersion and the zero section, respectively. By homotopy invariance of Chow groups both restrictions are inverse to the flat pullback along $Z\times\mathbb A^1\to Z$, so they coincide. By AK.5 the difference at $0$ vanishes, hence so does the difference at $1$. Forgetting supports gives GRR for $i$. The comparison needed here is the comparison of difference classes with support.
[Fulton, §15.2](https://doi.org/10.1007/978-1-4612-1700-8)

## AK.4 Factoring Projective Morphisms

In this section and Appendix AP, projective morphisms have a global embedding $X\hookrightarrow\mathbb P^N_Y$.
[Definition of $H$-projective in the Stacks Project](https://stacks.math.columbia.edu/tag/01W7)

**Proposition AK.8 (relative projective embedding).** A projective morphism $f:X\to Y$ between smooth complex algebraic varieties factors as

$$
X\xrightarrow{i}\mathbb P^N_Y\xrightarrow{p}Y,
$$

where $i$ is a regular closed immersion and $p$ is the projective space bundle projection.

**Proof.** Choose the relative projective embedding $i$ from the definition. Composing it with the projection gives $f$. Both $\mathbb P^N_Y\to Y$ and $Y\to\operatorname{Spec}\mathbb C$ are smooth, so $\mathbb P^N_Y$ is smooth. The schemes $X$ and $\mathbb P^N_Y$ are regular, so the closed immersion $i$ between them is regular.
[Stacks Project, Lemma 31.22.12](https://stacks.math.columbia.edu/tag/0E9J)

**Theorem AK.9 (reduction in the proof of GRR).** Suppose GRR holds for projective bundle projections and regular immersions and is compatible with composition. Then GRR holds for projective morphisms of smooth complex algebraic varieties.

**Proof.** Factor $f$ by AK.8. Apply GRR to each factor and combine the results by the compatibility with composition in Appendix AE.

## AK.5 Further Inputs

The full proof of GRR also needs the following constructions and results.

1. Definitions of $K$-theory and $G$-theory.
2. The ordinary and localized Chern characters.
3. Functoriality of specialization in the deformation.
4. The perfect complex or $G_0$ formulation for singular spaces.
5. The excess intersection formula.

This appendix gives the proof structure for smooth varieties and projective morphisms.

## Exercises

1. Write the projective bundle formula for $p:\mathbb P^1_X\to X$.
2. Compute $K$-theory pushforward along the zero section using the Koszul complex.
3. Describe the nonzero and zero fibers of the deformation to the normal cone and specify when the zero section of the normal bundle can be used for the calculation.
4. Explain where AK.9 uses compatibility of GRR with composition.
