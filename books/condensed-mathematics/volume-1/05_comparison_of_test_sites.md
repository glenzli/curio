# 第五章：测试站点的比较

如果只知道一张层在 profinite 空间上的取值，怎样求它在区间 $[0,1]$ 上的截面？
可以先找一个 profinite 空间覆盖区间，然后检查这个覆盖上哪些截面满足交叠相容性。
本章证明这一步对任意紧 Hausdorff 测试空间都能完成，最后回到区间算出等化子。

## 5.1 为什么要换测试站点

profinite 空间由有限离散商重建，且其有限开闭分割可以直接用于计算。
第三章定义的凝聚集合原先在 $\mathbf{CHaus}$ 上取值。现在固定
[附录 A](A_universes_and_size.md)的大小约定，取相容的小骨架，考虑限制函子所沿的包含

$$
i:\mathbf{ProFin}_\kappa\hookrightarrow\mathbf{CHaus}_\kappa.
$$

要用一个等化子重建原层的取值，先检查覆盖源可取 profinite，再检查覆盖的二重
交叠可在同一个子站点取值。

## 5.2 基与站点比较

在对象 $U$ 上，筛是以 $U$ 为靶且对预合成封闭的一族箭头。例如一个覆盖族生成的
筛由所有经其中某条箭头因子化的箭头组成。在本章的预拓扑中，一个筛是覆盖筛，
当且仅当它包含一族覆盖箭头。

**定义 5.1（稳定基子站点）.** 设 $(\mathcal C,J)$ 为有纤维积的小站点，
$\mathcal D\subset\mathcal C$ 为全子范畴。称配备以下性质的 $\mathcal D$ 为稳定基子站点。

1. $\mathcal D$ 配备附录 B.1 的诱导拓扑。一个筛在 $\mathcal D$ 中覆盖，
   当且仅当它在 $\mathcal C$ 中生成覆盖筛。
2. 对每个 $U\in\mathcal C$，存在覆盖族 $\{D_i\to U\}$，其中 $D_i\in\mathcal D$。
3. 若 $D_1,D_2\in\mathcal D$ 且有映射 $D_1\to U\leftarrow D_2$，其中 $U\in\mathcal C$，则 $D_1\times_UD_2$ 存在且属于 $\mathcal D$。

由第二条可把任意 $\mathcal C$-覆盖细化为源都在 $\mathcal D$ 中的覆盖，只需逐个
覆盖其源并复合。第三条允许直接在纤维积上检验匹配条件。[附录 B](B_site_comparison_theorem.md)
证明，只要子范畴配备诱导拓扑，第二条本身就足以给出比较等价，交叠可在
$\mathcal D$ 中局部检验。

**定理 5.2（站点比较定理，稳定基版本）.** 设 $\mathcal D\subset \mathcal C$ 是站点 $(\mathcal C,J)$ 的稳定基子站点。则限制函子

$$
\operatorname{Sh}(\mathcal C,J)
\longrightarrow
\operatorname{Sh}(\mathcal D,J|_{\mathcal D})
$$

是范畴等价。

**证明.** 定理 B.1 由覆盖条件得到范畴等价，并说明任一 $\mathcal D$-sheaf
$F$ 的延拓由任一 $\mathcal D$-覆盖算出。取 $U\in\mathcal C$ 的一个
$\mathcal D$-覆盖 $\{D_i\to U\}_i$，定义 5.1 的第三条保证交叠对象
也在 $\mathcal D$ 中。于是延拓的取值为

$$
\widetilde F(U)\cong
\operatorname{Eq}
\left(
\prod_i F(D_i)
\rightrightarrows
\prod_{i,j}F(D_i\times_U D_j)
\right),
$$

等化子的两支箭头分别沿交叠对象的两个投影限制。证毕。

**注 5.3.** 若二重交叠要再覆盖一次，可沿来自 $\mathcal D$ 的覆盖检验匹配。
附录 B 的比较定理已包含这一情形。

## 5.3 Profinite 空间是一个基

要把 $\mathbf{CHaus}$ 换成 $\mathbf{ProFin}$，需要一个非平凡拓扑事实。

**定理 5.4（profinite 覆盖）.** 对每个紧 Hausdorff 空间 $K$，存在 profinite 空间 $P$ 和满射连续映射

$$
P\to K.
$$

**证明.** [附录 A 的命题 A.3](A_universes_and_size.md#a2-为什么要求强极限)
从 $|K|$ 上的超滤子构造紧 Hausdorff 空间 $P$，并将每个超滤子送到它在 $K$ 内的唯一
极限点。这给出满射 $P\to K$，且 $|P|<\kappa$。构造还给出 $P$ 的开闭基，故任意
两点可由开闭集分开，连通分支都是单点。由定义 2.9，$P$ 是 profinite。证毕。

**引理 5.5.** 若 $P,Q$ 是 profinite 空间，且有连续映射

$$
f:P\to K,\qquad g:Q\to K
$$

到紧 Hausdorff 空间 $K$，则纤维积 $P\times_K Q$ 是 profinite 空间。

**证明.** 纤维积可看作 $P\times Q$ 的闭子空间：

$$
P\times_K Q
=
\{(p,q)\in P\times Q\mid f(p)=g(q)\}.
$$

因为 $K$ Hausdorff，对角线 $\Delta_K\subset K\times K$ 闭，故上述集合是连续映射

$$
P\times Q\to K\times K
$$

下 $\Delta_K$ 的逆像，因此闭。$P\times Q$ 是 profinite 空间，闭子空间仍 profinite。证毕。

**命题 5.6.** 在固定 universe 和小骨架约定下，$\mathbf{ProFin}_\kappa$ 是
$\mathbf{CHaus}_\kappa$ 在有限联合满射拓扑下的稳定基子站点。

**证明.** 在 $\mathbf{ProFin}_\kappa$ 上取诱导拓扑。定理 5.4 给出覆盖性，
引理 5.5 给出在紧 Hausdorff 底上的纤维积稳定性。定义 5.1 的三项条件均成立。证毕。

这时诱导拓扑仍由有限联合满射族给出。一个含有这种族的 profinite 筛在大站点
中生成覆盖筛。反过来，如果它生成覆盖筛，就能找到一族有限联合满射的紧 Hausdorff
箭头，每条都经原筛中的某条箭头因子化。这些被选中的 profinite 箭头有限且联合满射，
所以原筛已经含有一个 profinite 覆盖。

## 5.4 凝聚集合的 profinite 定义

**定理 5.7.** 限制函子给出范畴等价

$$
\operatorname{Sh}(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}})
\simeq
\operatorname{Sh}(\mathbf{ProFin}_\kappa,J_{\operatorname{surj}}).
$$

**证明.** 对命题 5.6 的稳定基子站点使用定理 5.2。证毕。

在 profinite 站点上仍可用命题 3.2A 的两个条件检验层，因为有限不交并和纤维积
都在该站点中。定理 5.2 的等化子则用来从 profinite 数据重建任意紧 Hausdorff
测试值。

**注 5.8.** S26 第一讲直接使用 profinite 站点。用本书的紧 Hausdorff 定义读取
该讲义时，通过定理 5.7 识别同一层在两种站点上的表示。

## 5.5 二进满射与区间上的截面

**例 5.9.** 令 $P=\{0,1\}^{\mathbb N_{\ge1}}$ 带积拓扑，取
$q((a_n))=\sum_{n\ge1}a_n2^{-n}$。有限部分和连续，尾和统一小于等于 $2^{-n}$，
故 $q:P\to[0,1]$ 连续。对 $0\le t<1$，置
$a_n=\lfloor 2^nt\rfloor-2\lfloor2^{n-1}t\rfloor\in\{0,1\}$。前 $n$ 项之和
为 $2^{-n}\lfloor 2^nt\rfloor$，极限为 $t$；全 $1$ 序列映到 $1$。因此 $q$
满射。这里涉及的空间基数至多为 $2^{\aleph_0}<\kappa$。由引理 5.5，
$P\times_{[0,1]}P$ 仍在 profinite 站点内。对该站点上的层 $F$，
扩张在区间上的取值为

$$
\widetilde F([0,1])\cong
\operatorname{Eq}\left(
F(P)\rightrightarrows F(P\times_{[0,1]}P)
\right).
$$

两支箭头由两个投影诱导。例如 $F=\underline{\{0,1\}}$ 时，首位函数
$(a_n)\mapsto a_1$ 是 $F(P)$ 的一个
截面。序列 $(1,0,0,\ldots)$ 和 $(0,1,1,\ldots)$ 都映到 $1/2$，首位函数在
这对交叠点上的两个限制不同。相容条件恰好排除了这样的局部截面。

## 5.6 从大站点到可计算测试

站点比较重建截面的依据是覆盖和交叠。对一个层满射，要让它在指定测试对象上逐点满，
还须能把覆盖上的提升拉回到被覆盖对象。下一章研究哪些测试空间上的覆盖有截面。

## 练习

[查看本章解答](SOLUTIONS.md#第五章)

<div data-mb-exercise="v1-5-1">

**练习 5.1.** 证明引理 5.5 中 $P\times_K Q$ 是 $P\times Q$ 的闭子空间。

</div>

<div data-mb-exercise="v1-5-2">

**练习 5.2.** 用定理 5.4 选取一个 profinite 覆盖，并用定理 5.2 的等化子说明
可表凝聚集合 $\underline K$ 怎样由其在 profinite 空间上的取值与限制映射恢复。

</div>

<div data-mb-exercise="v1-5-3">

**练习 5.3.** 设 $T$ 是 $\mathcal U$-小拓扑空间。在例 5.9 中取
$F=\underline T|_{\mathbf{ProFin}_\kappa}$。证明连续映射 $h:P\to T$
来自一条连续映射 $[0,1]\to T$，当且仅当 $h$ 在 $q$ 的每条纤维上取常值。

</div>

<div data-mb-exercise="v1-5-4">

**练习 5.4.** 若每个 $\mathcal C$-对象都有来自 $\mathcal D$ 的覆盖，证明任一覆盖
拉回后仍可由 $\mathcal D$-对象细化。说明这些细化如何检验两个局部截面在交叠上的相等。

</div>
