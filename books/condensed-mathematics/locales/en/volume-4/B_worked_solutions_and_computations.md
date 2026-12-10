# Appendix B: Worked solutions and computation templates

## B.1 The Čech complex of a three-member cover

Suppose $\{U_1,U_2,U_3\}$ covers $U$ and $F$ is a sheaf of abelian groups. Write

$$
U_{ij}=U_i\times_UU_j,\qquad
U_{ijk}=U_i\times_UU_j\times_UU_k.
$$

Then

$$
C^0=\prod_iF(U_i),
\qquad
C^1=\prod_{i,j}F(U_{ij}),
\qquad
C^2=\prod_{i,j,k}F(U_{ijk}).
$$

The differentials are

$$
(d^0s)_{ij}=s_j|_{U_{ij}}-s_i|_{U_{ij}},
$$

$$
(d^1t)_{ijk}
=t_{jk}|_{U_{ijk}}
-t_{ik}|_{U_{ijk}}
+t_{ij}|_{U_{ijk}}.
$$

On each triple intersection the three terms cancel, so $d^1d^0=0$.

$$
(s_k-s_j)-(s_k-s_i)+(s_j-s_i)=0.
$$

## B.2 Where compactness and the Hausdorff property enter for representables

In the proof of Proposition 2.3.1, compactness and the Hausdorff property are used in the following ways.

1. The space $\coprod_iS_i$ is compact because finite coproducts of compact spaces are compact.
2. The space $S$ is Hausdorff. A continuous map from a compact space to a Hausdorff space sends closed sets to closed sets.
3. A continuous closed surjection is a quotient map. This step lets us infer continuity of $f$ from continuity of $f\circ q$.

Without the Hausdorff condition, compact subsets need not be closed and $q$ need not be closed. Without compactness of the source, the argument via compact images cannot establish the quotient map property.

## B.3 Ext from a free object on a finite set

For finite $S$, we have

$$
\mathbb Z[\underline S]\cong
\bigoplus_{s\in S}\mathbb Z[\underline{\ast}].
$$

The point $\ast$ is extremally disconnected compact Hausdorff. Thus $\mathbb Z[\underline{\ast}]$ is projective. Finite direct sums of projectives are projective. If $P,Q$ are projective, then

$$
\operatorname{Hom}(P\oplus Q,-)
\cong
\operatorname{Hom}(P,-)\times\operatorname{Hom}(Q,-)
$$

preserves surjections. Hence $\mathbb Z[\underline S]$ is projective, and Proposition 3.2.1 gives

$$
\operatorname{Ext}^i(\mathbb Z[\underline S],A)=0
\quad(i>0).
$$

## B.4 Ext classes from a two-term resolution

Suppose

$$
0\to P_1\xrightarrow dP_0\to M\to0
$$

is a projective resolution. Proposition 3.3.1 gives

$$
\operatorname{Ext}^1(M,A)
\cong
\operatorname{Hom}(P_1,A)/d^\vee\operatorname{Hom}(P_0,A).
$$

Given $\phi:P_1\to A$, form the pushout square

$$
\begin{array}{ccc}
P_1 & \longrightarrow & P_0\\
\downarrow \phi & & \downarrow\\
A & \longrightarrow & E
\end{array}
$$

to obtain the short exact sequence

$$
0\to A\to E\to M\to0.
$$

Changing $\phi$ by a boundary $\psi\circ d$ gives an isomorphic extension from the new pushout. Thus classes in the cokernel correspond to extension classes. This is a concrete instance of the classification of extensions by $\operatorname{Ext}^1$.

## B.5 Computing Tor with two terms

Suppose

$$
0\to P_1\xrightarrow dP_0\to M\to0
$$

is a projective resolution of $R$-modules. Tensoring with $N$ gives

$$
P_1\otimes_RN\xrightarrow{d\otimes1}
P_0\otimes_RN\to0.
$$

Hence

$$
\operatorname{Tor}_1^R(M,N)=
\ker(d\otimes1),
$$

$$
M\otimes_RN=
\operatorname{coker}(d\otimes1).
$$

If $d\otimes1$ is still injective, then $\operatorname{Tor}_1^R(M,N)=0$. This gives a way to test preservation of this injection by tensoring.

## B.6 Ordinary tensor products fail to preserve infinite products

Consider the natural map

$$
\left(\prod_{n\ge1}\mathbb Z\right)\otimes\mathbb Q
\to
\prod_{n\ge1}\mathbb Q.
$$

Every element of the source can be represented by $(a_n)_n/m$ with common denominator $m\ne0$. Each coordinate of its image therefore has denominator dividing the same integer $m$.

The element

$$
x=\left(1,\frac12,\frac13,\frac14,\ldots\right)
$$

does not have this property. If $x=(a_n)/m$, then $1/n=a_n/m$, or $m=na_n$. Every $n$ would divide $m$, which is impossible. Thus the natural map fails to be surjective.

This is the basic counterexample used in Chapter 4 to distinguish solid and ordinary tensor products.

## B.7 Fréchet inverse limits and compact parameters

Suppose $V=\varprojlim_nV_n$ with each $V_n$ Banach. For compact Hausdorff $S$, prove

$$
\operatorname{Cont}(S,V)
\cong
\varprojlim_n\operatorname{Cont}(S,V_n).
$$

If $f:S\to V$ is continuous, its coordinate composites $f_n:S\to V_n$ are continuous and compatible. Conversely, a compatible family $(f_n)$ gives a unique set map $f:S\to V$. Since $V$ has the inverse limit topology, $f$ is continuous if and only if all the $f_n$ are continuous. Thus the comparison is bijective. Pointwise linear operations make it an isomorphism.

## B.8 Recognizing the pro-étale and condensed settings

An object of the form $U\to X$ in the pro-étale site of a scheme or adic space $X$ belongs to the pro-étale setting.

An object of the form $S\in\mathbf{CHaus}$ used to test continuous families via

$$
F(S)
$$

belongs to the condensed setting.

The two settings share proof techniques using projective test objects. They use different classes of objects.
