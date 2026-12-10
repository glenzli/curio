# Appendix M — Worked Examples of Ext and Tor

## M.0 Purpose

Appendix G gives rules for computing Ext and Tor. The following examples can be calculated by hand and illustrate the distinction between four constructions.

1. Resolutions in ordinary abelian groups.
2. Projective resolutions in condensed abelian groups.
3. Tor in condensed modules.
4. Tensor products after solid or analytic localization.

The calculations stay within the tools of Volume I. The deeper solid Ext formulas of Scholze are treated in Volume II.

## M.1 Free objects on finite discrete spaces

Let $S$ be a finite discrete space with $n$ points. Then

$$
\mathbb Z[\underline S]\cong\bigoplus_{s\in S}\mathbb Z[\underline *].
$$

**Proposition M.1.** For every condensed abelian group $A$,

$$
\operatorname{Hom}(\mathbb Z[\underline S],A)\cong A(*)^S,
$$

and

$$
\operatorname{Ext}^i(\mathbb Z[\underline S],A)=0,\qquad i>0.
$$

**Proof.** A finite discrete space is extremally disconnected compact Hausdorff, so $\mathbb Z[\underline S]$ is projective. The free-object universal property gives

$$
\operatorname{Hom}(\mathbb Z[\underline S],A)\cong A(S).
$$

Since $S$ is finite discrete, $A(S)\cong A(*)^S$. Projectivity gives higher Ext vanishing. $\square$

## M.2 Ext from a two-term resolution

Suppose $M$ has a two-term projective resolution

$$
0\to P_1\xrightarrow dP_0\to M\to0.
$$

**Proposition M.2.** For every $A$,

$$
\operatorname{Ext}^1(M,A)
\cong
\operatorname{Hom}(P_1,A)/
d^\vee\operatorname{Hom}(P_0,A),
$$

where $d^\vee(f)=f\circ d$.

**Proof.** Applying $\operatorname{Hom}(-,A)$ to the resolution gives the two-term cochain complex

$$
0\to\operatorname{Hom}(P_0,A)
\xrightarrow{d^\vee}
\operatorname{Hom}(P_1,A)\to0.
$$

whose first cohomology is the displayed cokernel. $\square$

**Example M.3 (an object with one relation map).** If $P_0=\mathbb Z[\underline E_0]$ and $P_1=\mathbb Z[\underline E_1]$ with $E_0,E_1$ extremally disconnected, then

$$
\operatorname{Ext}^1(M,A)
\cong
A(E_1)/d^\vee A(E_0),
$$

where $d^\vee$ is the map of restrictions or linear combinations induced by $d:\mathbb Z[\underline E_1]\to\mathbb Z[\underline E_0]$.

**Proof.** Substitute

$$
\operatorname{Hom}(\mathbb Z[\underline E_i],A)\cong A(E_i)
$$

into Proposition M.2. $\square$

## M.3 Multiplication by $n$

Write $\mathbb Z_{\operatorname{cond}}=\mathbb Z[\underline *]$. For an integer $n\ne0$, the condensed abelian group

$$
\mathbb Z_{\operatorname{cond}}/n
$$

is defined to be the cokernel of the multiplication map

$$
n:\mathbb Z_{\operatorname{cond}}\to\mathbb Z_{\operatorname{cond}}
$$

in condensed abelian groups.

**Proposition M.4.** The sequence

$$
0\to\mathbb Z_{\operatorname{cond}}
\xrightarrow n
\mathbb Z_{\operatorname{cond}}
\to
\mathbb Z_{\operatorname{cond}}/n
\to0
$$

is a projective resolution in $\mathbf{CondAb}$.

**Proof.** The point $*$ is extremally disconnected, so $\mathbb Z_{\operatorname{cond}}=\mathbb Z[\underline *]$ is projective. On each test object, multiplication by $n$ multiplies integer-valued functions pointwise. If $n f=0$ then $f=0$, so the map is monic. Its cokernel is $\mathbb Z_{\operatorname{cond}}/n$ by definition. $\square$

**Corollary M.5.** For any condensed abelian group $A$,

$$
\operatorname{Ext}^1(\mathbb Z_{\operatorname{cond}}/n,A)
\cong
A(*)/nA(*),
$$

and

$$
\operatorname{Ext}^i(\mathbb Z_{\operatorname{cond}}/n,A)=0,\qquad i\ge2.
$$

**Proof.** Apply Proposition M.2 to the two-term resolution of Proposition M.4. The Hom group is

$$
\operatorname{Hom}(\mathbb Z_{\operatorname{cond}},A)\cong A(*),
$$

and $d^\vee$ acts by multiplication by $n$. The resolution has length $1$, so the higher Ext groups vanish. $\square$

**Remark M.6.** [Proposition 8.6](08_exactness_and_first_ext.md#85-differences-from-ordinary-abelian-groups) gives the comparison with ordinary Ext for any discrete abelian source. Here the explicit two-term resolution by multiplication by $n$ can be used directly to compute Ext or Tor of a cyclic group.

## M.4 A two-term computation of Tor

Let $R$ be a commutative condensed ring and $M$ a module with a two-term projective resolution

$$
0\to P_1\xrightarrow dP_0\to M\to0.
$$

**Proposition M.7.** For any condensed $R$-module $N$,

$$
\operatorname{Tor}_1^R(M,N)
\cong
\ker(P_1\otimes_RN\to P_0\otimes_RN),
$$

$$
M\otimes_RN
\cong
\operatorname{coker}(P_1\otimes_RN\to P_0\otimes_RN),
$$

and $\operatorname{Tor}_i^R(M,N)=0$ for $i\ge2$.

**Proof.** Tensoring the resolution gives the two-term chain complex

$$
P_1\otimes_RN\to P_0\otimes_RN.
$$

Its first homology is the kernel and its degree-zero homology the cokernel. Right exactness of tensor identifies the degree-zero homology with $M\otimes_RN$. $\square$

**Example M.8 (Tor and multiplication by $n$).** Over $R=\mathbb Z_{\operatorname{cond}}$,

$$
\operatorname{Tor}_1^{\mathbb Z_{\operatorname{cond}}}
(\mathbb Z_{\operatorname{cond}}/n,N)
\cong
\ker(n:N\to N),
$$

and

$$
(\mathbb Z_{\operatorname{cond}}/n)\otimes N
\cong
N/nN.
$$

**Proof.** Tensor the resolution in Proposition M.4 with $N$. The resulting complex is

$$
N\xrightarrow nN.
$$

Its first homology is $n$-torsion and its degree-zero homology is $N/nN$. $\square$

## M.5 Comparison with solid and analytic tensor products

**Caution M.9.** Example M.8 computes the ordinary condensed tensor product. In the solid or analytic categories the tensor product generally becomes

$$
L(M\otimes^L N),
$$

where $L$ is solidification or analyticization. Localization can change the homology objects of an ordinary Tor complex.

**Convention M.10.** State the following data when using a Tor calculation.

1. The category, whether $\mathbf{CondMod}_R$, solid $R$-modules, or analytic $R$-modules.
2. The tensor product, whether ordinary derived tensor or the localized solid or analytic tensor product.
3. Whether a projective or flat resolution exists in that category.

## M.6 Exercises

**Exercise M.1.** For a two-point set $S$, write out $\operatorname{Hom}(\mathbb Z[\underline S],A)$.

**Exercise M.2.** Use Proposition M.4 to compute $\operatorname{Ext}^1(\mathbb Z_{\operatorname{cond}}/2,A)$.

**Exercise M.3.** If $N$ has no $n$-torsion, compute $\operatorname{Tor}_1(\mathbb Z_{\operatorname{cond}}/n,N)$.

**Exercise M.4.** Apply derived solidification to the two-term complex of Example M.8 and write the derived solid tensor product of $\mathbb Z_{\operatorname{cond}}/n$ with $N$. If $N$ is already solid, explain whether the homology formula of Example M.8 applies directly.
