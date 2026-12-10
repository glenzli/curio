# 附录 E：当代方向、pyknotic 对象与凝聚同伦

本附录用复仿射直线的凝聚基本群说明 pyknotic 参数在几何里记录了什么。先固定
与凝聚集合相同的测试站点，再读概形的凝聚同伦类型与 pro-étale 比较。

## E.1 pyknotic 对象的定义

固定两个 universe，并令 $\mathbf{Comp}$ 为较小层级 compact Hausdorff 空间在较大层级
中的站点，覆盖为有限 jointly surjective 族。这个层级选择是 pyknotic 定义的一部分，
不能在“大范畴”上无条件忽略。令 $\mathcal C$ 为可在其中形成 $\mathcal C$-值
hypersheaf 的 presentable $\infty$-category；集合和阿贝尔群的范畴视为映射空间
离散的 $\infty$-范畴。

**定义 E.1.1（本附录的 hypercomplete 约定）.** $\mathcal C$ 中的 pyknotic object
是一个满足 hyperdescent 的函子

$$
F:\mathbf{Comp}^{op}\to\mathcal C.
$$

Barwick--Haine 因此把 pyknotic objects 概括为 compacta 站点上的
(hyper)sheaves；具体文献可能先取 sheaf 再另作 hypercompletion。当
$\mathcal C=\mathbf{Set}$ 时，0-截断对象自动 hypercomplete，在固定同一站点和
universe 后这就是凝聚集合。当 $\mathcal C=\mathcal S$ 时称为 pyknotic space/anima；
当 $\mathcal C=\operatorname{Sp}$ 时称为 pyknotic spectrum。若使用“condensed
anima/spectrum”一词，必须同时声明是否已 hypercomplete。

**命题 E.1.2（0-截断比较）.** 若 pyknotic anima $F:\mathbf{CHaus}^{op}\to\mathcal S$ 的每个值都是 0-截断空间，则 $F$ 等价于一个凝聚集合。反过来，每个凝聚集合给出一个 0-截断的 pyknotic anima。

**证明.** 0-截断空间范畴等价于集合范畴，且离散空间的极限由集合极限计算。
因此逐对象取值离散的超完备层给出集合值层。反向，对一个集合值层和任意
hypercover，第一层覆盖零层覆盖的二重交。由层的分离性，在第一层检验两限制
相等就等价于在整个二重交检验相等。集合值 totalization 只用零层和第一层的
等化子，所以这正是零层覆盖的普通粘合。故离散化所得空间值层也满足 hyperdescent，
两构造互逆。证毕。

## E.2 sheaf 条件的同伦形式

设 $\mathfrak U=\{U_i\to U\}$ 是有限覆盖。对空间值预层 $F$，Čech 下降要求
$F(U)$ 到余单纯空间

$$
[r]\longmapsto
\prod_{(i_0,\ldots,i_r)}
F(U_{i_0}\times_U\cdots\times_U U_{i_r})
$$

的极限为等价。各项离散时，极限由前两层的等化子给出，见第八章命题 8.1.2。
本附录采用超完备口径，因此还要检验 hypercover 的 totalization。
[有限覆盖与超完备比较](08_catalogue_and_open_problems.md)

## E.3 凝聚谱与稳定化

**定义 E.3.1.** 记谱值 sheaf 与超完备谱值 sheaf 范畴分别为

$$
\operatorname{CondSp}
=
\operatorname{Shv}(\mathbf{Comp},\operatorname{Sp}),
\qquad
\operatorname{CondSp}^{\wedge}
=
\operatorname{Shv}^{\wedge}(\mathbf{Comp},\operatorname{Sp}).
$$

第八章和附录 G 的“超完备凝聚谱”取第二个范畴。第一种约定只要求覆盖下降；第二种还
要求所有 hypercover 下降。

**命题 E.3.2.** $\operatorname{CondSp}$ 与
$\operatorname{CondSp}^{\wedge}$ 都是稳定 $\infty$-范畴。

**证明.** 两种情形分别对 Čech 图与 hypercover 图施加极限条件，均满足附录 G 命题
G.2 的证明。证毕。

## E.4 pyknotic abelian groups 与凝聚阿贝尔群

**命题 E.4.1.** 在固定同一 compacta 站点与 universe 后，0-截断 pyknotic abelian
groups 的 1-范畴与凝聚阿贝尔群范畴等价。

**证明.** 阿贝尔群对象是集合值代数结构。若 $F:\mathbf{CHaus}^{op}\to\mathbf{Ab}$ 满足 sheaf 条件，则忘记到集合得到凝聚集合，并且群运算是 sheaf 中的态射。反过来，凝聚阿贝尔群按定义就是阿贝尔群值 sheaf。若从 anima 值观点出发，离散阿贝尔群对象正是 0-截断的 grouplike $E_\infty$-对象，等价于普通阿贝尔群。证毕。

## E.5 凝聚同伦类型

凝聚 anima 是带紧 Hausdorff 参数的同伦对象，记为超完备层

$$
X:\mathbf{CHaus}^{op}\to\mathcal S.
$$

凝聚集合可直接看成取值于离散空间的凝聚 anima。另一个几何来源是概形的凝聚同伦
类型。Haine、Holzschuh、Lara、Mair、Martini 与 Wolf 在
《The condensed homotopy type of a scheme》Proposition 3.38 证明，对于拟紧拟分离
概形 $X$，其凝聚同伦类型 $\Pi_\infty^{\mathrm{cond}}(X)$ 等价于
$\operatorname{Gal}(X)$ 在凝聚范畴中的群胚化。

**外部算例 E.5.1（复仿射直线的凝聚基本群）。** 取
$X=\mathbb A^1_{\mathbb C}$ 及几何点 $\bar x$。原文 Corollary 7.8 的证明给出
$\pi_1^{\mathrm{cond}}(X,\bar x)(*)$ 到下列群的满射

$$
\left(\prod_{a\in\mathbb C}\widehat{\mathbb Z}\right)
\bigg/\left(\bigoplus_{a\in\mathbb C}\widehat{\mathbb Z}\right).
$$

全 $1$ 元组有无限支撑，所以其商类非零。这已经检测出凝聚基本群非平凡。原文
Theorem 8.17 进一步证明，若拟紧拟分离概形只有有限多个不可约分量，其凝聚基本群的
Noohi 完备化恢复 Bhatt–Scholze 的 pro-étale 基本群。前一结果计算凝聚对象在单点的
值，后一结果对凝聚群施加一个完备化函子。两种计算的输入见[资料表](SOURCES.md)。

## E.6 同一个 Galois category 的两种用法

Haine 等人对 $\operatorname{Gal}(X)$ 取群胚化，得到概形的凝聚同伦类型。Wolf 的
比较则研究 $\operatorname{Gal}(X)$ 在 pyknotic 空间中的连续表示，借此识别
$X$ 的超完备 pro-étale $\infty$-topos。比较定理的前提及证明来源见
[第七章定理 7.6.1](07_pro_etale_and_condensed.md)。要研究线性系数，可接着读
第八章对这条等价作稳定化。

## 练习

[查看附录 E 解答](SOLUTIONS.md#附录-e)

**练习 E.1.** 固定同一 compact Hausdorff 测试站点与同一 universe。证明逐对象取
0-截断值的 pyknotic anima 与集合值凝聚层给出等价的范畴。

**练习 E.2.** 对 §E.2 的覆盖写出 Čech nerve 的增广目标和第 $0,1,2,3$ 层。
再写出取 $F$ 后各层的空间，并指出余面、余退化箭头来自哪些映射。

**练习 E.3.** 说明为什么 $\operatorname{Shv}(\mathbf{CHaus},\operatorname{Sp})$ 是稳定范畴。

**练习 E.4.** 比较“凝聚阿贝尔群”和“0-截断 pyknotic abelian group”的定义。
