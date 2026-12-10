# 第三章：凝聚集合

对拓扑空间 $T$，测试函子 $S\mapsto\operatorname{Cont}(S,T)$ 同时记住连续性和
沿测试空间映射的限制。有限联合满射上的粘合给这些取值加上了进一步的条件。
第二章证明商映射足以保证这一粘合，因此现在可以把“由紧 Hausdorff
空间测试”本身提升为对象的定义，并在同一范畴中比较可表空间、离散集合以及一般
拓扑空间。

这一做法还迫使我们精确处理大小和全忠实性的边界：测试对象固定在
$\mathbf{CHaus}_\kappa$ 中，所得函子只保证在相应的 $\kappa$-紧生成拓扑空间上
恢复全部映射。贯穿以下讨论的公式是

$$
\mathbf{CondSet}_\kappa
=
\operatorname{Sh}(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}}).
$$

本章始终在附录 A 固定的 $\kappa$-层级工作，并把
$\mathbf{CHaus}_\kappa$、$\mathbf{CondSet}_\kappa$ 简写为无下标符号。

## 3.1 定义

**定义 3.1.** 凝聚集合是站点

$$
(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}})
$$

上的集合值 sheaf。也就是说，它是一个反变函子

$$
X:\mathbf{CHaus}_\kappa^{\operatorname{op}}\to \mathbf{Set}_{\mathcal U}
$$

满足：对每个有限联合满射覆盖

$$
\{S_i\to S\}_{i=1}^n,\qquad n\ge0,
$$

序列

$$
X(S)\longrightarrow \prod_{i=1}^n X(S_i)
\rightrightarrows
\prod_{i,j}X(S_i\times_S S_j)
$$

是 $\mathbf{Set}$ 中的等化子。

凝聚集合范畴记为

$$
\mathbf{CondSet}.
$$

当 $n=0$ 时必有 $S=\varnothing$，上式给出不可省略的条件
$X(\varnothing)=*$。

**注 3.2.** $X(S)$ 是以 $S$ 为参数的截面集合。参数沿 $T\to S$ 变换时，
截面沿 $X(S)\to X(T)$ 拉回。等化子给出从相容的局部参数族恢复全局截面的规则。

### 把覆盖族合成一个满射

**命题 3.2A（凝聚层的显式判据）.** 紧 Hausdorff 测试站点上的集合值预层 $F$
是 sheaf，当且仅当满足下列两条。

1. 对每个有限族 $(S_i)_i$，限制映射 $F(\coprod_i S_i)\to\prod_i F(S_i)$
   是双射。空族给出 $F(\varnothing)\cong *$。
2. 对每个连续满射 $q:P\to S$，下式为等化子。两条平行箭头由纤维积的两条投影诱导。

   $$
   F(S)\xrightarrow{q^*} F(P)\rightrightarrows F(P\times_S P).
   $$

**证明.** 若 $F$ 是 sheaf，第二条就是单项覆盖的层条件。空覆盖给出
$F(\varnothing)\cong *$。对有限不交并 $P=\coprod_i S_i$ 的分量包含覆盖，
同一分量的两条投影相同，不同分量的交为空。因此每个截面族都匹配，唯一粘合
给出第一条。

反过来，设 $\{S_i\to S\}_i$ 是任意有限联合满射覆盖。若指标集为空，则
$S=\varnothing$，由第一条得到所需结论。其余情形令 $P=\coprod_i S_i$。
诱导映射 $q:P\to S$ 是满射，且按两个分量指标可把二重纤维积分解为有限不交并

$$
P\times_S P\cong\coprod_{i,j}(S_i\times_S S_j).
$$

将第一条用在 $P$ 和 $P\times_S P$ 上，第二条中的两条箭头便在 $(i,j)$ 坐标
分别把 $s_i$ 和 $s_j$ 限制到 $S_i\times_S S_j$。因此该等化子正是定义 3.1
的匹配族集合。证毕。

profinite 空间对有限不交并和纤维积封闭，所以上述证明也适用于有限联合满射的
profinite 站点。这是 Scholze 讲义 Definition 1.2 使用的形式。[文献定位](SOURCES.md#章节依赖映射)

**反例 3.2B（单项覆盖检测不到不交并）.** 令 $F(S)=\{0,1\}$ 对每个非空对象
$S$ 成立，非空对象之间的限制一律取恒等，并令 $F(\varnothing)=*$。对非空目标
的单个满射，源及其二重纤维积非空，等化子图的箭头都是恒等。空目标的情形则是
单点集上的恒等图。但在两点空间的两个单点组成的覆盖上，每一对值都是匹配族，
而 $F(\{0,1\})\to F(*)\times F(*)$ 只给出对角线，所以 $(0,1)$ 无法粘合。

## 3.2 可表凝聚集合

由定理 2.8，$\mathbf{CHaus}$ 的每个对象都给出凝聚集合。

**定义 3.3.** 对 $K\in\mathbf{CHaus}$，记

$$
\underline K=h_K,
\qquad
\underline K(S)=\operatorname{Hom}_{\mathbf{CHaus}}(S,K).
$$

这称为由紧 Hausdorff 空间 $K$ 表示的凝聚集合。

**命题 3.4.** 函子

$$
\mathbf{CHaus}\to \mathbf{CondSet},
\qquad
K\mapsto \underline K
$$

是全忠实的。

**证明.** 由第 1.1 节的 Yoneda 公式，在预层范畴中有自然双射

$$
\operatorname{Hom}_{\widehat{\mathbf{CHaus}}}(h_K,h_L)
\cong h_L(K)
=\operatorname{Hom}_{\mathbf{CHaus}}(K,L).
$$

由于 $h_K,h_L$ 都是 sheaf，且 sheaf 范畴是预层范畴的满子范畴，二者之间的自然变换集合不变。因此该函子全忠实。证毕。

**注 3.5.** 对每个凝聚集合 $X$，Yoneda 还给出
$\operatorname{Hom}_{\mathbf{CondSet}}(\underline S,X)\cong X(S)$。
第七章将把这个表示式推广到自由凝聚阿贝尔群。

## 3.3 拓扑空间给出的凝聚集合

紧 Hausdorff 空间不是唯一能进入凝聚世界的拓扑对象。

**定义 3.6.** 设 $T$ 是一个 $\mathcal U$-小拓扑空间。定义预层

$$
\underline T:\mathbf{CHaus}^{\operatorname{op}}\to \mathbf{Set}
$$

为

$$
\underline T(S)=\operatorname{Cont}(S,T),
$$

其中 $\operatorname{Cont}$ 表示连续映射集合。若 $f:S'\to S$ 是连续映射，则限制映射为预合成：

$$
\underline T(S)\to \underline T(S'),
\qquad
\varphi\mapsto \varphi\circ f.
$$

**命题 3.7.** 对任意 $\mathcal U$-小拓扑空间 $T$，预层 $\underline T$ 是凝聚集合。

**证明.** 从有限不交并到 $T$ 的连续映射由各分量上的连续映射唯一确定，空空间
也有唯一映射到 $T$。这给出命题 3.2A 的第一条。对连续满射 $q:P\to S$，若连续映射
$g:P\to T$ 沿 $P\times_S P$ 的两条投影限制相同，则 $g$ 在每条纤维上常值，
从而唯一分解为 $g=\varphi\circ q$。引理 2.6 保证 $q$ 是商映射，所以 $\varphi$
连续。第二条也成立。证毕。

**注 3.8.** 命题 3.7 的证明不要求 $T$ 紧或 Hausdorff。紧 Hausdorff 条件加在测试空间 $S$ 上，而不是目标空间 $T$ 上。

## 3.4 离散集合

**定义 3.9.** 设 $A$ 是 $\mathcal U$-小集合，赋予离散拓扑。其对应凝聚集合仍记为

$$
\underline A.
$$

对 $S\in\mathbf{CHaus}$，

$$
\underline A(S)=\operatorname{Cont}(S,A_{\operatorname{disc}}).
$$

由于 $A$ 离散而 $S$ 紧，连续映射 $S\to A$ 的像有限，且每个纤维开闭。
反过来，在有限开闭划分的每块上指定一个 $A$ 值，就给出一个连续映射。

**例 3.10.** 若 $S$ 非空且连通，则到离散空间的连续映射只有一个取值。因此

$$
\underline A(S)\cong A
$$

两边的双射把常值函数送到它的取值。

若 $S$ 是有限离散集合，有 $m$ 个点，则

$$
\underline A(S)\cong A^m.
$$

这说明离散集合在凝聚世界中并不只是一个常值函子；它仍然看见测试空间的 clopen 分解。

## 3.5 点与全局截面

**定义 3.11.** 凝聚集合 $X$ 的全局截面集合定义为

$$
\Gamma(X)=X(*),
$$

其中 $*$ 是单点紧 Hausdorff 空间。

若 $X=\underline T$ 来自拓扑空间 $T$，则

$$
\Gamma(\underline T)=\operatorname{Cont}(*,T)
\cong |T|,
$$

即 $T$ 的底层集合。

**注 3.12.** 同一底集上的两种拓扑给出相同的单点值，却可能允许不同的连续参数族。
若在某个 $S$ 上得到底层函数集的两个不同子集，则单点处的恒等映射不能给出凝聚同构。
沿每个点 $*\to S$ 的自然性会要求同构在 $S$ 上保持每条底层函数。

## 3.6 凝聚集合的态射

**定义 3.13.** 凝聚集合 $X,Y$ 之间的态射是 sheaf 之间的自然变换

$$
\eta:X\to Y.
$$

也就是说，对每个 $S\in\mathbf{CHaus}$，有映射

$$
\eta_S:X(S)\to Y(S),
$$

并且对每个 $f:S'\to S$，以下等式成立。
$$
Y(f)\circ \eta_S=\eta_{S'}\circ X(f).
$$

它说明先变换再限制与先限制再变换给出同一个截面。

**命题 3.14.** 对拓扑空间 $T,U$，任意连续映射 $a:T\to U$ 给出凝聚集合态射

$$
\underline a:\underline T\to \underline U.
$$

**证明.** 对每个 $S\in\mathbf{CHaus}$，定义

$$
\underline a_S:\operatorname{Cont}(S,T)\to \operatorname{Cont}(S,U),
\qquad
\varphi\mapsto a\circ \varphi.
$$

若 $f:S'\to S$，则

$$
(a\circ \varphi)\circ f=a\circ(\varphi\circ f).
$$

因此自然性成立，得到凝聚集合态射。证毕。

## 3.7 拓扑空间接口的精确边界

**定义 3.15.** 对 $\mathcal U$-小拓扑空间 $T$，令 $T_{\kappa\text{-cg}}$ 与 $T$ 有相同
底层集合，并赋予相对于所有连续映射

$$
S\longrightarrow T,\qquad S\in\mathbf{CHaus}_\kappa,
$$

的终拓扑。也就是说，$U\subseteq T$ 在 $T_{\kappa\text{-cg}}$ 中开，当且仅当
每个上述映射下的原像在 $S$ 中开。若自然连续双射
$T_{\kappa\text{-cg}}\to T$ 是同胚，则称 $T$ 为
$\kappa$-紧生成空间。

**定理 3.16（拓扑空间的凝聚化）.** 对任意 $\mathcal U$-小拓扑空间 $T,Y$，在单点上取值给出自然双射

$$
\operatorname{Hom}_{\mathbf{CondSet}_\kappa}(\underline T,\underline Y)
\cong \operatorname{Cont}(T_{\kappa\text{-cg}},Y).
$$

因此凝聚化函子 $T\mapsto\underline T$ 忠实，限制到 $\kappa$-紧生成空间后全忠实。
自然连续映射 $T_{\kappa\text{-cg}}\to T$ 还诱导同构

$$
\underline{T_{\kappa\text{-cg}}}\xrightarrow{\sim}\underline T.
$$

**证明.** 设 $\eta:\underline T\to\underline Y$ 是自然变换，令
$a=\eta_*:|T|\to|Y|$。任取 $S\in\mathbf{CHaus}_\kappa$ 和连续映射 $f:S\to T$。
对每个点 $s:*\to S$，自然性给出

$$
\eta_S(f)\circ s=a\circ f\circ s.
$$

故 $\eta_S(f)=a\circ f$，而左侧属于 $\operatorname{Cont}(S,Y)$。因此 $a$ 关于
定义 3.15 的终拓扑连续。反过来，任一连续映射 $a:T_{\kappa\text{-cg}}\to Y$
可与每个 $f:S\to T$ 复合，因为定义 3.15 使同一集合映射 $f:S\to T_{\kappa\text{-cg}}$
连续。预合成与复合相容，故这些复合给出自然变换，其在单点上的取值就是 $a$。
两构造互逆。$T_{\kappa\text{-cg}}\to T$ 在每个测试空间上诱导双射，因而给出所述凝聚同构。
证毕。

同一构造是 S26 Proposition 1.7 的拓扑空间特例。此处恢复一条凝聚态射的连续性时，
只需假设源空间 $\kappa$-紧生成。

**反例 3.17（凝聚化不恢复任意拓扑）.** 令 $\lambda=\kappa^+$，并给序数区间
$T=[0,\lambda]$ 赋序拓扑。单点集 $\{\lambda\}$ 在 $T$ 中不开，但在
$T_{\kappa\text{-cg}}$ 中开。恒等集合映射
$T\to T_{\kappa\text{-cg}}$ 诱导凝聚态射，却不是连续映射。

**证明.** 任取 $S\in\mathbf{CHaus}_\kappa$ 与连续映射 $f:S\to T$。集合
$f(S)\setminus\{\lambda\}$ 的基数小于 $\kappa$，而
$\operatorname{cf}(\lambda)=\lambda>\kappa$，故存在 $\beta<\lambda$ 使该集合
包含于 $[0,\beta]$。于是

$$
f^{-1}(\{\lambda\})=f^{-1}((\beta,\lambda])
$$

在 $S$ 中开。这对所有 $f$ 成立，所以 $\{\lambda\}$ 在终拓扑中开。另一方面，
$\lambda$ 是极限序数，序拓扑中每个包含 $\lambda$ 的基本邻域也含有小于
$\lambda$ 的点，故 $\{\lambda\}$ 在 $T$ 中不开。恒等集合映射对应的凝聚态射
由定理 3.16 给出。证毕。

## 3.8 三类对象与一个边界

站点定义给出了

$$
\mathbf{CondSet}_\kappa
=
\operatorname{Sh}(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}}).
$$

子典范性把每个紧 Hausdorff 空间 $K$ 送到可表对象 $\underline K$，商映射论证
又把任意拓扑空间 $T$ 送到 $\underline T$；离散 $A$ 的取值则可具体读成测试
空间的 clopen 分解。反例 3.17 表明，去掉 $\kappa$-紧生成假设后，这个嵌入不能
无条件保持全忠实。下一章保留同一个站点与粘合机制，只把值域从集合升级为阿贝尔群，
从而让核、余核与正合性成为可讨论的问题。

## 3.9 同一拓扑上的不同紧子集数据

**例 3.18.** 令 $T=[0,1]$ 带通常拓扑。考虑凝聚集合 $\underline T$ 的子预层

$$
X(S)=\{f\in\operatorname{Cont}(S,T)\mid f(S)\text{ 至多可数}\}.
$$

$X$ 是 sheaf，而且 $X(*)=T$。用 $X$ 的所有截面所对应的 $S\to X(*)$ 取
终拓扑，得到 $T$ 的通常拓扑。尽管如此，$X$ 与 $\underline T$ 不同构。

**证明.** 限制映射保持像至多可数。有限联合满射覆盖上的匹配族先在 $\underline T$
中粘合，而粘合映射的像等于各局部映射像的有限并，仍至多可数，所以 $X$ 也是 sheaf。
单点对应的所有连续映射都满足像条件。通常拓扑使 $X$ 的截面连续。反过来，若
$W\subset T$ 在通常拓扑中不开，可取 $t\in W$ 及 $t_n\in T\setminus W$ 使
$t_n\to t$。试验空间 $\{t\}\cup\{t_n:n\ge1\}$ 是可数紧 Hausdorff 空间，
其包含映射属于 $X$，而 $W$ 的逆像在其中不开。因此上述终拓扑等于通常拓扑。

由于 $|T|=2^{\aleph_0}<\kappa$，可以在 $T$ 上检验。设有同构
$\eta:\underline T\to X$，则 $g=\eta_T(\operatorname{id}_T)$ 的像至多可数。
然而 $g(t)=\eta_*(t)$ 对所有 $t\in T$ 成立，因为 $\eta$ 与沿点插入的限制相容。
$\eta_*$ 是双射，矛盾。证毕。

**延伸阅读.** Böhnlein、Bruske 与 Wegner 将这个例子中的可数紧子集和全部紧子集
分别看作两种 compactology。其论文 2026 年修订版的第 3 节证明，
$\kappa$-compactological spaces 与拟分离的 $\kappa$-凝聚集合等价。
这里拟分离要求对角 $X\to X\times X$ 沿每个可表对象的拉回都有来自单个可表对象的
满射。第 4 节进一步把全体 $\kappa$-凝聚集合识别为该范畴的 ex/reg 完备化。
例 3.18 对应原文 Example 2.6 与 Remark 2.10。[资料源第 8 项](SOURCES.md)

## 练习

[查看本章解答](SOLUTIONS.md#第三章)

<div data-mb-exercise="v1-3-1">

**练习 3.1.** 设 $q:P\to S$ 是紧 Hausdorff 空间之间的连续满射，$T$ 是拓扑
空间。给定连续映射 $g:P\to T$，其沿 $P\times_S P$ 的两条投影的限制相同。
写出下降到 $S$ 的函数，逐一验证开集的逆像是开集。

</div>

<div data-mb-exercise="v1-3-2">

**练习 3.2.** 设 $A$ 为离散集合，$S=S_1\sqcup S_2$ 为两个非空 clopen 子空间的不交并。证明

$$
\underline A(S)\cong \underline A(S_1)\times \underline A(S_2).
$$

</div>

<div data-mb-exercise="v1-3-3">

**练习 3.3.** 设 $K,L\in\mathbf{CHaus}$。用 Yoneda 引理证明

$$
\operatorname{Hom}_{\mathbf{CondSet}}(\underline K,\underline L)
\cong
\operatorname{Hom}_{\mathbf{CHaus}}(K,L).
$$

</div>

<div data-mb-exercise="v1-3-4">

**练习 3.4.** 给出两个底层集合相同但拓扑不同的空间 $T,U$，并说明为什么 $\underline T$ 与 $\underline U$ 可能不同。

</div>

<div data-mb-exercise="v1-3-5">

**练习 3.5.** 检查反例 3.17 中 $\lambda$ 为极限序数以及
$\operatorname{cf}(\lambda)>\kappa$ 的两个用途。

</div>
