# 附录 P：Nöbeling 定理的证明模块

## P.0 目标

solid 理论使用 Nöbeling 定理：

$$
C(S,\mathbb Z)
$$

对任意 profinite 空间 $S$ 是自由阿贝尔群。附录 F 已说明该定理在 solid 计算中的位置。本附录把证明拆成可读模块：有限层、可数层、一般层的超限归纳，以及该定理进入 solid 对象的具体公式。

完整一般情形仍引用 Asgeirsson 的形式化证明；本附录给出有限、可数情形的书内证明，并说明一般情形的归纳义务。

## P.1 有限与可数 profinite 情形

若 $S$ 是有限离散集合，则

$$
C(S,\mathbb Z)\cong\mathbb Z^S
$$

是有限自由阿贝尔群。

设

$$
S=\varprojlim_n S_n
$$

为可数逆极限，其中每个 $S_n$ 有限离散，过渡映射 $S_{n+1}\to S_n$ 满射。则

$$
C(S,\mathbb Z)=\varinjlim_n C(S_n,\mathbb Z),
$$

因为从紧空间到离散 $\mathbb Z$ 的连续函数有有限像，其纤维 clopen，故通过某个有限商 $S_n$ 分解。

**命题 P.1（可数层自由性）.** 在上述可数表示下，$C(S,\mathbb Z)$ 是自由阿贝尔群。

**证明.** 每个

$$
C(S_n,\mathbb Z)
$$

有限自由。满射 $S_{n+1}\to S_n$ 诱导单射

$$
C(S_n,\mathbb Z)\hookrightarrow C(S_{n+1},\mathbb Z).
$$

设 $q:S_{n+1}\to S_n$ 为过渡映射。对每条纤维选一点，得到连续截面
$s:S_n\to S_{n+1}$。沿 $s$ 拉回给出群同态

$$
C(S_{n+1},\mathbb Z)\to C(S_n,\mathbb Z)
$$

它是 $q^*$ 的左逆。因此

$$
C(S_{n+1},\mathbb Z)\cong C(S_n,\mathbb Z)\oplus Q_n
$$

且 $Q_n$ 有限自由。归纳得

$$
\varinjlim_nC(S_n,\mathbb Z)
\cong
C(S_0,\mathbb Z)\oplus\bigoplus_{n\ge0}Q_n,
$$

故自由。证毕。

## P.2 一般 profinite 空间的超限过滤

一般 profinite 空间可写为有限离散商的 cofiltered inverse limit。对应函数群可写为有限商函数群的 filtered colimit：

$$
C(S,\mathbb Z)=\varinjlim_{S\to T,\ T\ \mathrm{finite}}C(T,\mathbb Z).
$$

困难在于该 filtered system 不再是可数链，不能直接用 P.1。

**输入定理 P.2（Nöbeling 定理的过滤形式）.** 对任意 profinite $S$，
存在序数 $\lambda$ 与子群过滤 $(F_\alpha)_{\alpha\le\lambda}$，满足

$$
0=F_0\subseteq F_1\subseteq\cdots\subseteq F_\lambda=C(S,\mathbb Z).
$$

每个非零极限序数 $\beta\le\lambda$ 上有 $F_\beta=\bigcup_{\alpha<\beta}F_\alpha$，
而每个后继商 $F_{\alpha+1}/F_\alpha$（$\alpha<\lambda$）是自由阿贝尔群。

**来源.** A23 的 Nöbeling 定理构造 $C(S,\mathbb Z)$ 的一组基。将这组基良序化，
以初段张成的子群为 $F_\alpha$，即得到上述过滤。该构造的理论内容来自原文的超限
归纳，以下引理说明这种过滤为何足以恢复自由基。

## P.3 从过滤到自由性的代数引理

**引理 P.3（超限自由扩张）.** 设 $(F_\alpha)_{\alpha\le\lambda}$ 是一族从
零群开始的递增子群，满足 P.2 的极限步与后继商条件。则 $F_\lambda$ 自由。

**证明.** 从 $F_0=0$ 的空基开始。因为每个后继商自由，短正合列

$$
0\to F_\alpha\to F_{\alpha+1}\to F_{\alpha+1}/F_\alpha\to0
$$

分裂。令 $Q_\alpha$ 是指定分裂选出的直和补，则

$$
F_{\alpha+1}\cong F_\alpha\oplus Q_\alpha,
$$

把 $F_\alpha$ 的基与 $Q_\alpha$ 的基合并为 $F_{\alpha+1}$ 的基。
在极限步取此前各基的并集。每个群元素属于某个较早的 $F_\alpha$，每条有限线性
关系也落在某个较早的 $F_\alpha$，故并集生成且线性无关。超限归纳给出
$F_\lambda$ 的基。证毕。

**注 P.4.** 这里的分裂来自每个后继商的自由性。

## P.4 solid 计算中的使用

对 profinite $S$，Scholze 定义的 solid 自由对象满足

$$
\mathbb Z^\square[S]\simeq \prod_{i\in I}\underline{\mathbb Z}
$$

其中 $I$ 是 $C(S,\mathbb Z)$ 的一组基。

**命题 P.5（沿坐标嵌入的限制）.** 对凝聚阿贝尔群 $A$，沿各坐标嵌入限制给出映射

$$
\operatorname{Hom}\left(\prod_{i\in I}\underline{\mathbb Z},A\right)
\to
\prod_{i\in I} A(*).
$$

当 $I=\mathbb N$ 且 $A=\underline{\mathbb Z}$ 时，此映射是
$\bigoplus_{\mathbb N}\mathbb Z\hookrightarrow\prod_{\mathbb N}\mathbb Z$。

**证明.** 每个坐标嵌入 $\underline{\mathbb Z}\to\prod_I\underline{\mathbb Z}$ 在其余坐标
上为零。将态射与各嵌入复合，再用
$\operatorname{Hom}(\underline{\mathbb Z},A)\cong A(*)$，即得所述限制映射。

若 $I=\mathbb N$，令 $G=\prod_{\mathbb N}\mathbb Z_{\mathrm{disc}}$ 带积拓扑，则
$\underline G=\prod_{\mathbb N}\underline{\mathbb Z}$，因为 $S\to G$ 连续等价于每个
坐标映射连续。$G$ 可度量，故为 $\kappa$-紧生成空间。具体地，若一个集合在某个
所含点处不是邻域，则可选该点的一列收敛序列落在集合之外，并用该序列连同极限组成
的可数紧空间检出。由定理 3.16，至 $\underline{\mathbb Z}$ 的凝聚同态恰为
连续群同态 $G\to\mathbb Z_{\mathrm{disc}}$。

连续群同态的核含一个只限制有限多个坐标的零邻域，因而该同态经有限坐标投影因子化。
反过来任意有限支撑的整数系数族都给出这样的连续同态。沿坐标嵌入限制读出这些
系数，所以限制映射正是有限支撑族到全体族的包含。证毕。

**边界 P.6.** $C(S,\mathbb Z)$ 的基不是典范的，因此 $\mathbb Z^\square[S]$ 与某个乘积 $\prod_I\underline{\mathbb Z}$ 的同构依赖选择。solid 理论中的构造应以泛性质为准，而非以某个基为准。

## 练习

1. 证明连续映射 $S\to\mathbb Z$ 通过有限离散商分解。
2. 在 P.1 中写出 $Q_n$ 的秩。
3. 证明 P.3 的极限步中线性无关性保持。
4. 说明 Nöbeling 定理如何用于乘积型测度对象与紧投射生成元的计算。
