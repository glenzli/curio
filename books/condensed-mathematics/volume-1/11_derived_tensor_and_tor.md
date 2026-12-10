# 第十一章：派生张量积与 Tor

将 $\underline{\mathbb Z}\xrightarrow{2}\underline{\mathbb Z}$ 与
$\underline{\mathbb Z/2}$ 张量，原来的单射变成零映射。长正合列中，$\operatorname{Tor}_1$
的连接同态给出新出现的核。先用第十章的投射分解定义这些同调对象，再在第 11.6 节
算出这个连接同态的像。

## 11.1 张量积的右正合性

设 $R$ 是交换凝聚环。对固定的 $N\in\mathbf{CondMod}_R$，有函子

$$
-\otimes_R N:\mathbf{CondMod}_R\to\mathbf{CondMod}_R.
$$

**命题 11.1.** 函子 $-\otimes_R N$ 是右正合函子。

**证明.** 附录 E 的命题 E.8 构造内部 Hom，并给出伴随

$$
\operatorname{Hom}_R(M\otimes_R N,P)
\cong
\operatorname{Hom}_R(M,\mathcal Hom_R(N,P)).
$$

因此加性函子 $-\otimes_RN$ 保持余核，故右正合。证毕。

**注 11.2.** 内部 Hom 的 $S$-截面给出对每个测试映射 $T\to S$ 的
$R(T)$-线性映射 $N(T)\to P(T)$，并要求它们和沿 $S$ 上各态射的限制相容。
这样保留了参数 $S$，在单点上取值才得到通常的 $\operatorname{Hom}_R(N,P)$。
构造与张量伴随见
[附录 E.4](E_sheaf_modules_and_internal_hom.md#e4-内部-hom)。
$R$-模 $F$ 称为平坦，如果 $F\otimes_R-$ 还保持单射，因而是正合函子。

## 11.2 派生张量积

由于 $\mathbf{CondMod}_R$ 有足够多投射对象，可以对右正合函子 $-\otimes_R N$ 取左导出函子。

**定义 11.3.** 设 $M,N\in\mathbf{CondMod}_R$。取 $M$ 的投射分解

$$
\cdots\to P_2\to P_1\to P_0\to M\to 0.
$$

定义派生张量复形为

$$
P_\bullet\otimes_R N.
$$

其同调对象记为

$$
\operatorname{Tor}^R_i(M,N)
=
H_i(P_\bullet\otimes_R N).
$$

特别地，

$$
\operatorname{Tor}^R_0(M,N)\cong M\otimes_R N.
$$

把恒等映射向两种投射分解的两个方向提升，得到链同伦等价（附录 I 的命题 I.2）。
加性函子 $-\otimes_RN$ 保留链同伦等式，故取同调与分解的选择无关。

把 $P_\bullet$ 按 $P^{-i}=P_i$ 放在非正上同调次数后，增广成为拟同构
$P^\bullet\to M[0]$，即在所有同调对象上诱导同构。由
[附录 E 的推论 E.10A](E_sheaf_modules_and_internal_hom.md#e5-平坦对象与左导出张量)，
每个投射凝聚 $R$-模平坦，而有界上的平坦复形是 K-flat，意思是用它张量仍保持拟同构。
于是同一分解可用于[附录 H 的派生张量构造](H_exact_sheafification_and_derived_tools.md#h4-sheaf-模与投射平坦分解)。
在把拟同构变为同构的范畴 $D(R)$ 中，$P^\bullet\otimes_RN$ 表示
$M\otimes_R^L N$，故 $\operatorname{Tor}^R_i(M,N)=H^{-i}(M\otimes_R^L N)$。

## 11.3 对称性

**定理 11.4.** 对 $M,N\in\mathbf{CondMod}_R$，存在自然同构

$$
\operatorname{Tor}^R_i(M,N)
\simeq
\operatorname{Tor}^R_i(N,M).
$$

**证明.** 取 $M,N$ 的投射分解并改用上同调次数，得到 K-flat 替换

$$
P^\bullet\to M,\qquad Q^\bullet\to N.
$$

用 $P^\bullet$ 张量保持 $Q^\bullet\to N$ 的拟同构，故双复形的直和总复形
也代表 $M\otimes_R^L N$。交换两者同理，所以有

$$
M\otimes_R^LN\simeq P^\bullet\otimes_RQ^\bullet,
\qquad
N\otimes_R^LM\simeq Q^\bullet\otimes_RP^\bullet.
$$

这里两个复形的张量在次数 $n$ 取 $\bigoplus_{a+b=n}P^a\otimes_RQ^b$。
交换凝聚环上的张量积有链级对称同构

$$
P^\bullet\otimes_RQ^\bullet
\to
Q^\bullet\otimes_RP^\bullet,
\qquad
p\otimes q\mapsto (-1)^{|p||q|}q\otimes p.
$$

若 $p,q$ 的次数是 $a,b$，则总微分为
$d(p\otimes q)=dp\otimes q+(-1)^a p\otimes dq$。
交换后两项的符号分别为 $(-1)^{ab+b}$ 与 $(-1)^{ab}$，正是先交换再取
微分时 $q\otimes dp$ 与 $dq\otimes p$ 的符号。交换两次给回原复形。
故在导出范畴中得到自然同构

$$
M\otimes_R^LN\simeq N\otimes_R^LM.
$$

取同调即得

$$
\operatorname{Tor}^R_i(M,N)
\simeq
\operatorname{Tor}^R_i(N,M).
$$

证毕。

## 11.4 自由模的 Tor 消失

**命题 11.5.** 若 $P$ 是投射凝聚 $R$-模，则

$$
\operatorname{Tor}^R_i(P,N)=0
\qquad i>0.
$$

**证明.** 取 $P_0=P$、增广为 $\operatorname{id}_P$ 的投射分解，其余项均为零。
与 $N$ 张量后，复形仍只在零次有项，故正次同调为零。证毕。

**推论 11.6.** 若 $E$ 极不连通，则

$$
\operatorname{Tor}^R_i(R[\underline E],N)=0
\qquad i>0.
$$

**证明.** 第十章定理 10.7 说明 $R[\underline E]$ 投射，代入命题 11.5。证毕。

## 11.5 短正合列与长正合 Tor 列

**定理 11.7.** 设

$$
0\to M'\to M\to M''\to 0
$$

是 $\mathbf{CondMod}_R$ 中短正合列。对任意 $N$，存在自然长正合列

$$
\cdots\to
\operatorname{Tor}^R_1(M'',N)
\to
M'\otimes_R N
\to
M\otimes_R N
\to
M''\otimes_R N
\to 0.
$$

更完整地，对所有 $i\ge 1$ 有连接同态

$$
\operatorname{Tor}^R_i(M'',N)
\to
\operatorname{Tor}^R_{i-1}(M',N).
$$

**证明.** [Horseshoe 引理](I_horseshoe_and_derived_functor_formalism.md#i2-horseshoe-引理)
把三项同时换成一个逐次分裂的短正合投射复形列。张量这个分裂列仍逐次正合，
所以同调长正合列给出连接态射
$\operatorname{Tor}_i^R(M'',N)\to\operatorname{Tor}_{i-1}^R(M',N)$。
零次同调由定义 11.3 给出普通张量，且各分解在负同调次数为零，因此长正合列
在 $M''\otimes_RN\to0$ 结束。这个构造的自然性来自投射分解比较与同调连接态射。
[附录 I 的 Tor 构造](I_horseshoe_and_derived_functor_formalism.md#i5-tor-长正合列) 证毕。

## 11.6 ED 测试对象与 Tor 的关系

取 $R=\underline{\mathbb Z}$、$B=\underline{\mathbb Z/2}$。第八章证明离散群
的凝聚化保持正合，因此有

$$
0\to R\xrightarrow{2}R\longrightarrow B\to0.
$$

两项 $R=R[\underline *]$ 均为投射。这条分解和 $B$ 张量后给出
$B\xrightarrow{0}B$，所以 $\operatorname{Tor}_1^R(B,B)\cong B$。
定理 11.7 中的 $\operatorname{Tor}_1^R(R,B)=0$，且
$R\otimes_R B\xrightarrow{2}R\otimes_R B$ 为零，所以连接态射
$\operatorname{Tor}_1^R(B,B)\to R\otimes_R B$ 是同构。

还可用 Horseshoe 的中间分解读出它的公式。让中间分解在次数 $1$ 到 $0$ 的微分
为 $R\to R\oplus R$，$z\mapsto(-z,2z)$，增广为 $(x,y)\mapsto 2x+y$。
微分的像正是增广的核。左分解 $R[0]$ 包含到次数 $0$ 的第一坐标。到右分解的映射
在次数 $1$ 是恒等，在次数 $0$ 是第二坐标投影。和 $B$ 张量后，从右分解的次数 $1$ 提升一个截面 $b$，
它在中间分解中的微分是 $(-b,0)$。连接态射因而把同调类 $[b]$ 送到 $-b=b$。
同一两项分解对任意循环阶数的计算见[附录 M](M_worked_ext_tor_examples.md)。

## 11.7 Tor 记录张量失去的核

第 11.6 节中，连接态射的像恰为普通张量后左端映射的核。下一章保留这一导出张量，
再引入由整值测度确定的反射，供无限乘积和完备模使用。

## 练习

[查看本章解答](SOLUTIONS.md#第十一章)

<div data-mb-exercise="v1-11-1">

**练习 11.1.** 证明 $\operatorname{Tor}^R_0(M,N)\cong M\otimes_R N$。

</div>

<div data-mb-exercise="v1-11-2">

**练习 11.2.** 设 $E$ 极不连通。用第十章的表示公式证明 $R[\underline E]$ 投射，并据此证明推论 11.6。

</div>

<div data-mb-exercise="v1-11-3">

**练习 11.3.** 从定理 11.7 的 $\operatorname{Tor}^R_1(M',N)$ 开始，
连续写出六项，并指出其中的连接同态。

</div>

<div data-mb-exercise="v1-11-4">

**练习 11.4.** 查阅 horseshoe lemma，并说明其证明只使用阿贝尔范畴与足够多投射对象。

</div>
