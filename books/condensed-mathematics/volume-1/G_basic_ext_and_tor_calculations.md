# 附录 G：基本 Ext 与 Tor 计算

## G.0 目标

第八章给出 $\operatorname{Ext}$ 的定义，第十一章给出 $\operatorname{Tor}$ 的定义。本附录补上第一卷所需的基本计算规则。更深的 Scholze 型 $\operatorname{Ext}$ 计算属于第二卷。

## G.1 投射对象上的 Ext 消失

**命题 G.1.** 若 $P\in\mathbf{CondAb}$ 是投射对象，则对任意 $A\in\mathbf{CondAb}$，

$$
\operatorname{Ext}^i_{\mathbf{CondAb}}(P,A)=0,\qquad i>0.
$$

**证明.** 用 $P$ 自身作为投射分解的零次项。取 $\operatorname{Hom}(-,A)$ 后，
上链复形仍集中在零次，所以高阶上同调为零。证毕。

**推论 G.2.** 若 $E$ 是极不连通紧 Hausdorff 空间，则

$$
\operatorname{Ext}^i_{\mathbf{CondAb}}(\mathbb Z[\underline E],A)=0,\qquad i>0.
$$

**证明.** 第七章证明 $\mathbb Z[\underline E]$ 投射。代入命题 G.1。证毕。

## G.2 自由分解与 Ext 复形

设 $M\in\mathbf{CondAb}$。取投射分解

$$
\cdots\to P_2\to P_1\to P_0\to M\to0.
$$

则

$$
\operatorname{Ext}^i(M,A)
=
H^i\operatorname{Hom}(P_\bullet,A),
$$

其中

$$
\operatorname{Hom}(P_\bullet,A):
0\to\operatorname{Hom}(P_0,A)\to\operatorname{Hom}(P_1,A)\to\operatorname{Hom}(P_2,A)\to\cdots.
$$

**命题 G.3.** 若每个 $P_n$ 是若干 $\mathbb Z[\underline{E}]$ 的直和，其中 $E$ 极不连通，则

$$
\operatorname{Hom}(P_n,A)
$$

可由 $A(E)$ 的乘积计算。

**证明.** 由自由对象的泛性质，

$$
\operatorname{Hom}(\mathbb Z[\underline E],A)\cong A(E).
$$

Hom 把直和变为乘积，故若

$$
P_n=\bigoplus_{\alpha\in I_n}\mathbb Z[\underline{E_\alpha}],
$$

则

$$
\operatorname{Hom}(P_n,A)\cong\prod_{\alpha\in I_n}A(E_\alpha).
$$

证毕。

## G.3 Cech 型分解

设 $p:E\to S$ 是 $\mathbf{CHaus}$ 中的满射，且 $E$ 极不连通。记

$$
E^{[n]}=
\underbrace{E\times_S\cdots\times_S E}_{n+1\text{ 个}}.
$$

有增广单纯对象

$$
\cdots\rightrightarrows E^{[2]}\rightrightarrows E^{[1]}\rightrightarrows E\to S.
$$

**命题 G.4.** 令 $C_n=\mathbb Z[\underline{E^{[n]}}]$。交替加总忘掉一个坐标的
映射给出增广链复形 $C_\bullet\to\mathbb Z[\underline S]$。此复形正合。
若每个 $E^{[n]}$ 都极不连通，它就是投射分解。

**证明.** 在自由预层层化之前，对每个极不连通测试对象 $T$ 取值。
Gleason 提升定理使 $\operatorname{Cont}(T,E)\to\operatorname{Cont}(T,S)$ 满射。
选择这张集合满射的一个截面 $\sigma$。第 $n$ 项的生成元是
$(e_0,\ldots,e_n)$，其中各 $e_i:T\to E$ 在 $S$ 上的像是同一条映射 $b$。
在最前面添加 $\sigma(b)$，并线性延拓，得到收缩 $h$。忘掉首坐标给出恒等，
忘掉其他坐标给出 $-h\,d$，所以 $dh+hd=\operatorname{id}$。
增广项的收缩把 $b$ 送到 $\sigma(b)$。

因此自由预层复形的各次同调在所有极不连通 $T$ 上为零。任意测试对象有
极不连通覆盖，同调预层的每个截面便在某个覆盖上为零。由引理 H.5，其层化
为零。定理 H.6 说明层化与取同调交换，于是 $C_\bullet$ 增广后正合。
若各 $E^{[n]}$ 极不连通，定理 7.5 给出每一项的投射性。证毕。

在投射分解的情形，$\operatorname{Hom}(C_\bullet,A)$ 就是
$A(E^{[\bullet]})$ 组成的 Čech 上链复形。一般的纤维积 $E^{[n]}$ 仍需检测，
逐项选取极不连通覆盖不会自动给出相容的微分。一个一般计算方法是取 $A$ 的
注入分解 $A\to I^\bullet$，用第一象限双复形
$\operatorname{Hom}(C_p,I^q)$。按 $p$ 先取上同调，各 $I^q$ 的注入性使它
集中在 $p=0$，所得复形为 $\operatorname{Hom}(\mathbb Z[\underline S],I^\bullet)$。
此复形计算 Ext，与定义 8.3 一致。用一个投射分解代替 $C_\bullet$ 再作同样的
双复形，即可通过两个方向的退化核对这一点。改为先按 $q$ 取上同调，得到

$$
E_1^{p,q}=
\operatorname{Ext}^q_{\mathbf{CondAb}}(\mathbb Z[\underline{E^{[p]}}],A)
\Longrightarrow
\operatorname{Ext}^{p+q}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A).
$$

每条总次数对角线有限，故双复形谱序列收敛。
[双复形谱序列与收敛](https://stacks.math.columbia.edu/tag/012X)

## G.4 Tor 的基本消失

设 $R$ 是凝聚交换环。

**命题 G.5.** 若 $F$ 是平坦凝聚 $R$-模，则

$$
\operatorname{Tor}_i^R(F,M)=0,\qquad i>0.
$$

**证明.** 平坦性表示 $F\otimes_R-$ 正合。因此 $F\otimes_R^L M$ 可由普通张量 $F\otimes_R M$ 表示，高阶同调为零。证毕。

**推论 G.6.** 对极不连通 $E$，自由模

$$
R[\underline E]=R\otimes\mathbb Z[\underline E]
$$

满足

$$
\operatorname{Tor}_i^R(R[\underline E],M)=0,\qquad i>0.
$$

**证明.** 附录 E 证明 $R[\underline E]$ 平坦。代入命题 G.5。证毕。

## G.5 长正合列与维数平移

**命题 G.7.** 短正合列

$$
0\to A'\to A\to A''\to0
$$

诱导长正合列

$$
0\to\operatorname{Hom}(M,A')\to\operatorname{Hom}(M,A)
\to\operatorname{Hom}(M,A'')
\to\operatorname{Ext}^1(M,A')\to\cdots.
$$

**证明.** 对 $M$ 取投射分解 $P_\bullet\to M$。由于 $P_n$ 投射，逐项 Hom 后得到短正合复形

$$
0\to\operatorname{Hom}(P_\bullet,A')
\to\operatorname{Hom}(P_\bullet,A)
\to\operatorname{Hom}(P_\bullet,A'')\to0.
$$

短正合复形给出同调长正合列。证毕。

若

$$
0\to K\to P\to M\to0
$$

且 $P$ 投射，则由长正合列得

$$
\operatorname{Ext}^{i+1}(M,A)\cong\operatorname{Ext}^{i}(K,A),
\qquad i\ge1.
$$

这称为维数平移。

完整的 horseshoe lemma、长正合列和维数平移证明见附录 I。

## G.6 第一卷计算边界

对 $\mathbb Z[\underline S]$，命题 G.4 给出覆盖分解与其逐项 Ext 的计算条件。
对离散循环群，[附录 M](M_worked_ext_tor_examples.md)使用乘整数的两项分解，
可直接读出 Ext 和 Tor。第二卷将把张量和 Ext 计算放进 solid 与解析模范畴。

## 练习

**练习 G.1.** 证明 $\operatorname{Ext}^0(M,A)=\operatorname{Hom}(M,A)$。

**练习 G.2.** 对极不连通 $E$，直接用提升性质证明 $\mathbb Z[\underline E]$ 投射。

**练习 G.3.** 写出两项投射分解

$$
0\to P_1\to P_0\to M\to0
$$

给出的 $\operatorname{Ext}^1(M,A)$ 的 cokernel 表达式。

**练习 G.4.** 证明若 $M$ 有长度为 $n$ 的投射分解，则 $\operatorname{Ext}^i(M,A)=0$ 对 $i>n$ 成立。
