# 附录 A：集合论层级、基数截断与小性

## 本附录目标

“所有 profinite 空间上的 sheaf”不是一个不加限制便良定义的定义：测试范畴不是小范畴，
而 solid/analytic 定义中的“对所有测试对象取 cone”也必须是集合指标，而不能是 proper
class 指标。本附录固定本书实际使用的层级，并区分固定层级的教材范畴与不依赖截断的
大范畴。

## A.1 Universe 与基数数据

**定义 A.1.** Grothendieck universe $\mathcal U$ 是满足下列条件的集合：

1. 若 $x\in y\in\mathcal U$，则 $x\in\mathcal U$；
2. 若 $x,y\in\mathcal U$，则 $\{x,y\}\in\mathcal U$；
3. 若 $x\in\mathcal U$，则 $\mathcal P(x)\in\mathcal U$；
4. 若 $I\in\mathcal U$ 且 $x_i\in\mathcal U$ 对每个 $i\in I$ 成立，
   则 $\bigcup_{i\in I}x_i\in\mathcal U$。

元素属于 $\mathcal U$ 的集合称为 $\mathcal U$-小集合。

**约定 A.2（本书的工作层级）.** 固定以下数据。

1. 一个不可数强极限基数 $\kappa$，即对每个 $\lambda<\kappa$ 都有
   $2^\lambda<\kappa$；
2. 两个 Grothendieck universes $\mathcal U\in\mathcal V$，并要求
   $\kappa\in\mathcal U$；
3. $\mathcal V$ 中选定的 $\kappa$-小测试范畴骨架。

记 $\mathbf{CHaus}_\kappa$、$\mathbf{ProFin}_\kappa$ 和
$\mathbf{ED}_\kappa$ 分别为底层集合基数严格小于 $\kappa$ 的 compact
Hausdorff、profinite 和 extremally disconnected 空间的选定骨架，没有下标时也
取这个截断。相容骨架可取由底层集合为某个序数 $\alpha<\kappa$ 的空间中选出的
代表，见命题 A.4。

sheaf 取值于 $\mathbf{Set}_{\mathcal U}$ 或
$\mathbf{Ab}_{\mathcal U}$，而预层范畴、sheaf 范畴及其函子在
$\mathcal V$ 中讨论。固定层级上的小极限、余极限和直和均以
$\mathcal U$-小范畴为指标。于是有以下大小约定。

| 表达式 | 类型与大小 |
| --- | --- |
| $S\in\mathbf{ProFin}_\kappa$ | $S$ 的底层集合基数 $<\kappa$ |
| $X(S)$ | $\mathcal U$-小集合 |
| “对所有 $S$ 取直和或 cone” | 对选定骨架的对象集取集合指标构造 |
| $\mathbf{CondSet}_\kappa$ | $\operatorname{Sh}(\mathbf{CHaus}_\kappa;\mathbf{Set}_{\mathcal U})$ |

这些约定只控制大小，不把不同 $\kappa$ 的范畴直接宣称为相等。

## A.2 为什么要求强极限

**命题 A.3.** 若 $X$ 是底层集合基数 $<\kappa$ 的 compact Hausdorff 空间，
则存在 $E\in\mathbf{ED}_\kappa$ 及连续满射 $E\twoheadrightarrow X$。

**证明.** 令 $D=|X|$，取布尔代数 $\mathcal P(D)$ 的 Stone 空间 $E$，也就是
离散集 $D$ 的 Stone–Čech 紧化。由[附录 N.2](N_stone_duality_full_proof.md#n2-stone-空间)，
$E$ 是紧 Hausdorff 空间，点是 $D$ 上的超滤子，开闭基为
$\widehat B=\{\mathfrak u\mid B\in\mathfrak u\}$（$B\subseteq D$）。

对超滤子 $\mathfrak u$，$X$ 中的闭集族 $(\overline B)_{B\in\mathfrak u}$ 有有限交性质，
故有公共点。该点的任意开邻域 $V$ 必属于 $\mathfrak u$，否则其闭补集属于
$\mathfrak u$，与该点落在所有 $\overline B$ 中矛盾。两个不同的公共点会给出属于
$\mathfrak u$ 的两个不交邻域，故公共点唯一。令 $p:E\to X$ 取这个点。
若 $U$ 是 $p(\mathfrak u)$ 的开邻域，取开邻域 $V$ 使 $\overline V\subseteq U$。
由构造 $\mathfrak u\in\widehat V$ 且 $p(\widehat V)\subseteq\overline V$，所以 $p$ 连续。
在由 $d\in D$ 决定的主超滤子上，$p$ 取值为 $d$，故满射。

为检验极不连通性，将任一开集写成

$$
U=\bigcup_{j\in J}\widehat{A_j}.
$$

令 $A=\bigcup_jA_j$，则 $\overline U=\widehat A$。确实，左到右的包含由
$U\subseteq\widehat A$ 得到；反之，若 ultrafilter $x\in\widehat A$，则其任一
clopen 邻域 $\widehat B$ 满足 $A\cap B\ne\varnothing$。由于

$$
A\cap B=\bigcup_j(A_j\cap B),
$$

某个 $A_j\cap B\ne\varnothing$，故 $\widehat B\cap U\ne\varnothing$。所以
$x\in\overline U$。于是每个开集的闭包仍 clopen，$E$ 极不连通。

最后，$E$ 的点可由 $D$ 上的 ultrafilter 表示，所以

$$
|E|\le 2^{2^{|X|}}<\kappa,
$$

最后一个不等式连续两次使用强极限条件。故 $E$ 仍在固定测试层级内。证毕。

这个基数估计是 CHaus、ProFin 与 ED 三种站点比较保持在同一层级内的关键；只写
“提升 universe”不能替代它。

## A.3 骨架与集合指标构造

**命题 A.4.** $\kappa$-小 compact Hausdorff 空间的同构类有一个
$\mathcal U$-小代表集；同样结论适用于 profinite 与 extremally disconnected
子类。

**证明.** 每个基数小于 $\kappa$ 的集合都与某个序数 $\alpha<\kappa$ 等势。
在固定底层集合 $\alpha$ 上，一个拓扑是 $\mathcal P(\mathcal P(\alpha))$
的元素。由 $\kappa\in\mathcal U$ 以及 $\mathcal U$ 对幂集和
$\mathcal U$-小并封闭，所有这些拓扑的总集合属于 $\mathcal U$。取满足
compact Hausdorff 条件的子集，并在 ambient ZFC 的选择公理下从每个同构类选一个
代表。ProFin 与 ED 由性质截取子集即可。证毕。

因此第七章的生成元直和、solid 的 Dirac-to-measure cones 以及 analytic ring 的
测试对象都由集合而非 proper class 指标。

## A.4 固定层级与大凝聚范畴

**外部输入定理 A.5（改变截断，Scholze）.** 设
$\kappa<\kappa'$ 都是不可数强极限基数，且 $\kappa'\in\mathcal U$，两个截断使用同一值域。
限制函子

$$
\mathbf{CondSet}_{\kappa'}\longrightarrow\mathbf{CondSet}_\kappa
$$

有由左 Kan 延拓后 sheafification 给出的左伴随
$i_{\kappa,\kappa'}$。该左伴随全忠实，保持所有小余极限，并保持指标范畴的态射集基数
小于 $\operatorname{cf}(\kappa)$ 的极限，特别保持有限极限。Scholze 的大凝聚集合范畴
通过这些全忠实过渡函子取滤过 2-余极限，涵盖所有不可数强极限基数。

**来源与边界.** 这是 S26 Proposition 2.9 与 Definition 2.11 的本书版本。本书不重证
左 Kan 延拓的滤过性估计。该估计用到的是旧截断的共尾数，因为聚合的是基数都小于
$\kappa$ 的旧测试空间。四卷正文在固定 $\kappa$ 层级工作。

**反例 A.6（可数乘积）.** 取 $\kappa=\beth_\omega$ 及 $\kappa'=\beth_{\omega_1}$，
其中 $\beth_0=\aleph_0$，后继步取 $\beth_{\alpha+1}=2^{\beth_\alpha}$，极限步取上确界。
这两个截断的共尾数分别为 $\aleph_0$ 和 $\aleph_1$。令 $S_n=\{0,1\}^{\beth_n}$
带积拓扑，则
$S_n\in\mathbf{ProFin}_\kappa$，而 $T=\prod_{n\ge0}S_n$ 的基数为
$2^\kappa$，介于 $\kappa$ 和 $\kappa'$ 之间。此时比较态射

$$
i_{\kappa,\kappa'}\!\left(\prod_{n\ge0}\underline{S_n}\right)
\longrightarrow\prod_{n\ge0}i_{\kappa,\kappa'}(\underline{S_n})
\simeq\underline T
$$

在测试对象 $T$ 上的像不含 $\operatorname{id}_T$。

**证明.** 由 Yoneda 引理及 $i_{\kappa,\kappa'}$ 的伴随性，旧站点上的可表层
映到新站点上的同名可表层，所以右侧由 $T$ 表示。设
$F=\prod_n\underline{S_n}$ 为旧站点上的乘积。按 A.5 的左 Kan 延拓公式和
[附录 H](H_exact_sheafification_and_derived_tools.md) 的 sheafification 局部表示，
左侧每个截面都在一个有限联合满射覆盖 $\{T_a\to T\}_a$ 上由预层截面表示。
每个局部预层截面来自某个 $S\in\mathbf{ProFin}_\kappa$ 上的元素 $F(S)$ 和
连续映射 $T_a\to S$。它在 $\underline T(T_a)$ 中的像因而经 $S$ 因子化，
像的基数小于 $\kappa$。若 $\operatorname{id}_T$ 可提升，就得到 $T$ 的有限覆盖，
且每个覆盖映射的像的基数都小于 $\kappa$。有限并的基数仍小于 $\kappa$，
与 $|T|=2^\kappa$ 矛盾。证毕。

## A.5 本附录小结

本书所有无下标的 condensed、solid、analytic 与 liquid 范畴均在固定
$\kappa$ 层级解释。测试对象已取小骨架，sheaf 值和 Hom 集有明确 universe，
跨层级使用则单独引用输入定理 A.5。

## 练习

**练习 A.1.** 说明为什么 $\kappa$-小集合范畴的 Hom 集都小于 $\kappa$，它的骨架
却没有基数小于 $\kappa$ 的总态射集。提示：检查从单点到不同基数的对象的映射。

**练习 A.2.** 检查第七章生成元直和的指标集如何由命题 A.4 控制。

**练习 A.3.** 在命题 A.3 中指出强极限条件被使用两次的位置。

**练习 A.4.** 说明 A.5 只保证指标范畴的态射集基数小于 $\operatorname{cf}(\kappa)$ 的极限相容，
为什么这不足以无条件交换任意乘积。
