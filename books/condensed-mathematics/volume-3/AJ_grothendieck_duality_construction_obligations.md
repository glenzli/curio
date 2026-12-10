# 附录 AJ：Grothendieck duality 的构造义务

## AJ.0 目标

附录 AD 把 Grothendieck-Serre duality 作为输入。本附录拆解一般 $f^!$ 和 dualizing complex 的构造义务：

1. smooth morphism 的 $f^!$；
2. closed immersion 的 $f^!$；
3. proper morphism 的因子分解；
4. trace map；
5. base change 与 projection formula。

本附录给出形式构造链条，不证明完整六函子定理。

## AJ.1 Smooth morphism

**输入定理 AJ.1.** 若 $f:X\to Y$ 是相对维数 $d$ 的 smooth morphism，则

$$
f^!(-)=Lf^\ast(-)\otimes\omega_{X/Y}[d].
$$

这里

$$
\omega_{X/Y}=\det\Omega^1_{X/Y}.
$$

在 Clausen--Scholze 的导出 liquid 拟相干范畴中，该式是
[CS26 定理 13.6](https://arxiv.org/pdf/2605.11731v1#page=124)。

**命题 AJ.2.** 若 $Y=*$，$X$ 是光滑 $d$-维空间，则

$$
f^!\mathbb C\simeq\omega_X[d].
$$

**证明.** 代入 AJ.1，且 $\omega_{X/*}=\omega_X$。证毕。

## AJ.2 Closed immersion

设 $i:Z\hookrightarrow X$ 是 regular closed immersion，codimension 为 $c$，法丛为 $N_{Z/X}$。

**输入定理 AJ.3（regular immersion duality）.** 有

$$
i^!(-)\simeq
Li^\ast(-)\otimes\det(N_{Z/X})[-c].
$$

等价地，对 $\mathcal O_Z$，

$$
R\mathcal Hom_X(i_\ast\mathcal O_Z,\mathcal O_X)
\simeq
i_\ast\det(N_{Z/X})[-c].
$$

**证明骨架.** regular immersion 局部由 regular sequence 定义；Koszul complex 解析 $i_\ast\mathcal O_Z$。对 Koszul complex 取 dual 得 determinant 和 shift。完整证明需检查局部 regular sequences 的 glueing。

## AJ.3 Proper morphism 的因子分解

**命题 AJ.4（嵌入分解的适用范围）.** 局部在经典复解析空间的源与靶上，映射
$f:X\to Y$ 可分解为

$$
X\xrightarrow{i}P\xrightarrow{p}Y
$$

其中 $i$ 是 closed immersion，$p$ 是开多圆盘与靶的乘积投影。若 $f$ 为
projective scheme morphism，则其射影分解可取 $p:\mathbb P_Y^N\to Y$。

**证明.** 取源的局部零点嵌入 $X_0\hookrightarrow U\subset\mathbb C^N$，缩小源与靶
使 $f(X_0)\subset V$，其中 $V$ 是靶的解析坐标邻域。$f|_{X_0}$ 的图是
$X_0\times V$ 中的闭解析子空间，将图嵌入和 $X_0\times V\hookrightarrow U\times V$
复合即得 $i$。射影情形是 projective morphism 的嵌入定义。证毕。

这两种分解中的 $i$ 均可能不是 regular immersion。AJ.3 的法丛公式只用于已验证
正则性的嵌入。一般闭嵌入的右伴随由对 $i_*\mathcal O_Z$ 取导出 sheaf Hom 计算。

**构造 AJ.5.** 定义

$$
f^!=i^!p^!.
$$

**输入定理 AJ.6（分解无关性）.** 不同嵌入分解给出的 $f^!$ 自然同构，并满足 composition law：

$$
(g\circ f)^!\simeq f^!g^!.
$$

## AJ.4 Trace

**构造 AJ.7（trace/counit）.** 若 proper $f:X\to Y$ 的推前在所选范畴中
有右伴随 $f^!$，则其余单位是

$$
Rf_\ast f^!(-)\to \operatorname{id}.
$$

对 $Y=*$，这给出

$$
R\Gamma(X,\omega_X^\bullet)\to\mathbb C.
$$

有界性需要另行核对。对[第二章例 2.4.1](02_coherent_sheaves_and_derived_categories.md)
中的解析双点 $A$ 与其约化点 $k$，取闭嵌入 $i$。其右伴随在
$A$-模上由 $R\operatorname{Hom}_A(k,-)$ 计算。对例中的周期自由分解施加
$\operatorname{Hom}_A(-,k)$，微分全为零，故
$\operatorname{Ext}_A^q(k,k)\cong k$ 对每个 $q\ge0$ 都成立。靶上的有界相干对象
$k$ 经 $i^!$ 得到上同调无上界的对象。

**输入 AJ.8（经典 Serre trace 的归一化）.** 若 $X$ 是 $n$ 维紧复流形，
则在第五章采用的 Dolbeault 归一化下，经典解析对偶的 trace 是积分

$$
\int_X:\ H^n(X,\omega_X)\to\mathbb C.
$$

见 [Serre 的经典对偶](SOURCES.md)。对 $X=\mathbb P^n$，附录 T 给出 Čech residue
的计算。

## AJ.5 Projection formula 与 duality

**输入定理 AJ.9（Grothendieck duality）.** 对经典解析 proper 映射 $f$，以及
$F\in D^b_{\operatorname{coh}}(X)$、$G\in D^b_{\operatorname{coh}}(Y)$，在
容纳 $f^!G$ 的派生范畴中有自然同构

$$
R\mathcal Hom_Y(Rf_\ast F,G)
\simeq
Rf_\ast R\mathcal Hom_X(F,f^!G).
$$

经典解析相对对偶见
[Ramis--Ruget--Verdier，*Dualité relative en géométrie analytique complexe*](https://doi.org/10.1007/BF01406078)。

**推论 AJ.10.** 取 $Y=*$、$G=\mathbb C$，得附录 AD 的 global duality。

**证明.** 代入 $Y=*$，左侧为 $R\operatorname{Hom}_{\mathbb C}(R\Gamma(X,F),\mathbb C)$，右侧为 $R\Gamma(X,R\mathcal Hom(F,f^!\mathbb C))$。证毕。

## 练习

1. 对 smooth curve $X\to *$，写出 $f^!\mathbb C$。
2. 设 $i:D\hookrightarrow X$ 为有效 Cartier 除子。用 Koszul 复形计算 $i^!\mathcal O_X$。
3. 解释 AJ.6 为什么是构造 $f^!$ 的核心难点。
4. 从 AJ.9 推出 AD.3。
