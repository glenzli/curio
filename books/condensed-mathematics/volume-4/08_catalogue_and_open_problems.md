# 第八章：凝聚谱、解析局部化与六函子

第三章用长度一的分解计算了循环凝聚阿贝尔群的 Ext 与 Tor。把同一分解放进稳定范畴，
便能计算 $H\underline{\mathbb Z}$-线性映射谱与相对张量积的同伦群。这两个对象所在的
范畴由系数决定。忘掉线性结构后，谱之间还可能出现 Steenrod 运算这样的稳定映射。

本章从谱值下降和极不连通测试对象开始，再用循环群例子比较全局映射、内部 Hom 和
相对张量。最后考察局部化函子何时诱导几何运算，并回到复解析与 solid 几何的已知定理。

## 8.1 从等化子到 hyperdescent

设 $\mathcal C$ 是固定 universe 中的 compact Hausdorff 站点，
$\operatorname{Sp}$ 为谱的稳定 $\infty$-范畴。

**定义 8.1.1（本卷约定的超完备凝聚谱）。** 本卷称满足 hyperdescent 的函子

$$
E:\mathcal C^{op}\longrightarrow\operatorname{Sp}
$$

为超完备凝聚谱，并把它们组成的范畴记为
$\operatorname{CondSp}^{\wedge}$。普通谱值 sheaf 的定义只要求 Čech descent，超完备
版本要求对所有 hypercover 下降。

具体地，对每个 hypercover $U_\bullet\to h_U$，自然映射必须是等价

$$
E(U)\xrightarrow{\sim}
\operatorname{Tot}_{[r]\in\Delta}E(U_r).
$$

这里 $h_U$ 是 $U$ 所代表的预层。在每层写成可表预层的形式余并
$U_r=\coprod_\alpha h_{U_{r,\alpha}}$ 的模型中，$E(U_r)$ 指
$\prod_\alpha E(U_{r,\alpha})$。例如对有限覆盖族 $\{V_i\to U\}$，Čech 图在次数
$r$ 的值是所有 $V_{i_0}\times_U\cdots\times_U V_{i_r}$ 上取值的乘积。
若只有一个覆盖箭头 $V\to U$，这一层就是 $E(V^{\times_U(r+1)})$。

**命题 8.1.2（离散空间的下降）。** 若 $F$ 是集合值预层，把各值看成离散空间，
则对有限覆盖族 $\{V_i\to U\}$ 的 Čech 下降等价于等化子条件

$$
F(U)\longrightarrow\prod_i F(V_i)
\rightrightarrows\prod_{i,j}F(V_i\times_UV_j).
$$

**证明。** 离散空间的同伦极限是集合极限。由次数零的一组截面，在每个多重纤维积
上可沿任一投影取限制。如果它们在所有二重交上相同，任意两个多重交的投影比较
都可经相应的二重交，故所取截面与投影选择无关。面映射和退化映射的相容性
来自预层函子性。反过来，相容族在次数一已经要求这两条箭头相等。因此
totalization 正是右边的等化子。证毕。

空覆盖对应空乘积。把有限族合并为单个余并映射时，还需 $F$ 把有限余并送到
乘积，见[卷一命题 3.2A](../volume-1/03_condensed_sets.md#把覆盖族合成一个满射)。
谱值时要计算整条 Čech 图的极限。

**例 8.1.2A（两点覆盖中的同伦等化子）。** 在有限集合站点上，取满射
$P=\{0,1\}\to *$，令 $K=H\mathbb Z$，并令 $E(S)=\prod_{s\in S}K$。
对该覆盖，$E(*)\simeq K$，Čech 图的第 $r$ 层为 $K^{P^{r+1}}$。
覆盖有截面 $*\to P$。在每个序列前插入选定的点，给出增广 Čech nerve 的收缩，
所以它的几何实现是可缩空间。向 $K$ 取函数谱把这个实现变为极限，故整条
Čech 图的 totalization 是 $K$。

现在只保留两条平行的余面映射 $K^2\rightrightarrows K^4$，取这对箭头的同伦等化子。
在谱中它等于两条映射之差的纤维。以 $(00,01,10,11)$ 排序，取 $\pi_0$ 后差映射为

$$
(a,b)\longmapsto(0,b-a,a-b,0).
$$

它的核为两个相等的坐标，因而是 $\mathbb Z$。取 $00$、$11$ 坐标与两个非对角坐标
之和，给出满射 $\mathbb Z^4\to\mathbb Z^3$，核恰是差映射的像。所以余核是
$\mathbb Z^3$。纤维长正合列把这两个群放在同伦等化子的 $0$ 次与 $-1$ 次。
退化映射和更高 Čech 层也属于整条下降图。练习 8.6 将加入次数 $2$ 的条件，算出
符合该条件的次数 $1$ 数据都来自差映射。

**外部输入 8.1.3（极不连通基的超完备比较）。** 在第一卷固定的紧 Hausdorff
站点中，设 $\mathbf{ED}$ 为极不连通对象的全子范畴。限制给出等价

$$
\operatorname{Shv}^{\wedge}(\mathcal C,\mathcal S)
\simeq \operatorname{Fun}^{\times}(\mathbf{ED}^{op},\mathcal S),
$$

右边的函子把有限余并（含空余并）送到有限乘积。站点基的超完备比较见 Aoki
Corollary A.7，应用到紧 Hausdorff、profinite 与极不连通对象见 Haine 等人 §2.1。
对于 $\mathbf{ED}$ 上的有限联合满射族，余并到被覆盖对象的满射有截面，截面的各
分支给出按开闭子集分解的覆盖细化。

**推论 8.1.4（谱值比较）。** 限制给出

$$
\operatorname{CondSp}^{\wedge}
\simeq\operatorname{Fun}^{\times}(\mathbf{ED}^{op},\operatorname{Sp}).
$$

**证明。** 谱对象可写成一列带有 $X_j\simeq\Omega X_{j+1}$ 的带基点空间值对象。
等价 8.1.3 保持极限，带基点对象与环路对象因而在两边逐项对应。空间值函子逐层保持
有限乘积正是相应谱值函子保持有限乘积。证毕。

所以可以从 $\mathbf{ED}$ 上保持有限乘积的数据延拓出超完备凝聚谱。若给定的是整个
$\mathcal C$ 上的预层，要判定它是否超完备，还须检查它是否等于这个延拓。
在右边的函子范畴中，每个 $\pi_i$ 都可逐对象计算，因为谱的逐次 Postnikov 截断
保持有限乘积。

## 8.2 Eilenberg--Mac Lane 对象与导出截面

凝聚阿贝尔群 $A$ 给稳定 sheaf 范畴 heart 中的 Eilenberg--Mac Lane 对象 $HA$，其
homotopy sheaves 满足

$$
\pi_0(HA)=A,
\qquad
\pi_i(HA)=0\quad(i\ne0).
$$

记 $\Gamma(U,HA)$ 为 $HA$ 在 $U$ 上的截面谱。若 $s\ge0$，把 $HA$ 悬移 $s$ 次，
再取第零空间，得到带基点的 Eilenberg--Mac Lane 层 $K(A,s)$。第零空间逐测试对象
取值，因此与取截面交换。谱的取截面保持极限，在稳定范畴中也保持有限余极限，因而
与悬移交换。由 $K(A,s)$ 表示层上同调，得到

$$
\pi_{-s}\Gamma(U,HA)
=\pi_0\bigl(\Omega^\infty\Sigma^s\Gamma(U,HA)\bigr)
\cong\pi_0\Gamma(U,K(A,s))
\cong H^s(U,A).
$$

这里的次数换算来自 $\pi_0(\Sigma^s E)=\pi_{-s}(E)$。
[Lurie, Higher Topos Theory, Definition 7.2.2.14 与 Remark 7.2.2.17](https://people.math.harvard.edu/~lurie/papers/highertopoi.pdf#page=745)

用第一卷的记号，取截面是函子
$A\mapsto A(U)=\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline U],A)$。
作用在 $A$ 的内射分解上，取第 $s$ 次上同调，既给出 $H^s(U,A)$，也给出
$\operatorname{Ext}^s_{\mathbf{CondAb}}(\mathbb Z[\underline U],A)$。
$U$ 极不连通时，$\mathbb Z[\underline U]$ 是投射对象，故 $s>0$ 时这些群均为零。
[卷一第七章的取值公式与投射性](../volume-1/07_free_objects_and_projectives.md) · [Stacks Project, §21.2](https://stacks.math.columbia.edu/tag/01FT)

在凝聚阿贝尔群的稳定导出范畴 $D=D(\mathbf{CondAb})$ 中，把 $A,B$ 放在次数零。
对 $r\ge0$，映射谱的同伦群、悬移与导出 Ext 之间的换算为

$$
\pi_{-r}\operatorname{Map}_{D}(A,B)
=[\Sigma^{-r}A,B]
\cong[A,\Sigma^r B]
\cong\operatorname{Ext}^r_{\mathbf{CondAb}}(A,B).
$$

$[X,Y]$ 是 $D$ 的同伦范畴中的态射群，$\Sigma^r B$ 是上链复形的移位 $B[r]$。
写 $R=H\underline{\mathbb Z}$，并记 $\operatorname{Mod}_R$ 为超完备凝聚谱中的
$R$-模范畴。对象 $HA,HB$ 自然是 $R$-模。下一节直接在 $\operatorname{Mod}_R$
用余纤维列计算映射与张量，再与第三章的 Ext/Tor 对照。记
$\operatorname{Map}_R$ 为全局线性映射谱，$\underline{\operatorname{Hom}}_R$ 为内部
线性 Hom。前者的同伦群是普通阿贝尔群，后者的同伦层是凝聚阿贝尔群。

## 8.3 两个循环模的线性映射谱与相对张量

取整数 $n,m\ge1$，并写

$$
A=\underline{\mathbb Z}/n,
\qquad
B=\underline{\mathbb Z}/m,
\qquad
g=\gcd(n,m).
$$

$A$ 有长度一自由分解

$$
0\longrightarrow\underline{\mathbb Z}
\xrightarrow{n}
\underline{\mathbb Z}
\longrightarrow A\longrightarrow0.
$$

在 $R$-模范畴中，$HA\simeq\operatorname{cofib}(R\xrightarrow{n}R)$。事实上，
$R$ 的同伦层集中在零次，乘 $n$ 在 $\underline{\mathbb Z}$ 上为单射。余纤维长
正合列给出零次同伦层 $A$，其余同伦层全为零，故由 heart 中的对应得到 $HA$。

### 线性映射

对这条余纤维列在第一变量取内部 $\underline{\operatorname{Hom}}_R(-,HB)$，利用
$\underline{\operatorname{Hom}}_R(R,HB)\simeq HB$，得到纤维列

$$
\underline{\operatorname{Hom}}_R(HA,HB)\longrightarrow HB\xrightarrow{n}HB.
$$

乘 $n$ 在 $\mathbb Z/m$ 上的核由 $m/g$ 生成，像由 $g$ 生成。因此核和余核都同构于
$\mathbb Z/g$。同样的核和余核在凝聚阿贝尔群中是离散群 $\underline{\mathbb Z/g}$。
这是因为给离散群赋以凝聚结构的函子保持短正合列，有限值域的商映射可逐值选取提升。
纤维长正合列给出

$$
\pi_0\underline{\operatorname{Hom}}_R(HA,HB)
\cong\pi_{-1}\underline{\operatorname{Hom}}_R(HA,HB)
\cong\underline{\mathbb Z/g}.
$$

其余同伦层全为零。全局映射谱为该内部对象在单点的截面谱。单点属于 $\mathbf{ED}$，
同伦层在单点的值由逐对象同伦群给出，因而

$$
\pi_0\operatorname{Map}_R(HA,HB)
\cong\pi_{-1}\operatorname{Map}_R(HA,HB)
\cong\mathbb Z/g
$$

且其余同伦群全为零。这与第三章用两项投射分解得到的 $\operatorname{Hom}(A,B)$、
$\operatorname{Ext}^1(A,B)$ 以及高阶 Ext 消失一致。

### 相对张量

相对张量函子 $-\otimes_R HB$ 保持余极限，故给出余纤维列

$$
HB\xrightarrow{n}HB\longrightarrow HA\otimes_R HB.
$$

这里的 $\otimes_R$ 已是导出相对张量。长正合列给

$$
\pi_0(HA\otimes_R HB)\cong\pi_1(HA\otimes_R HB)
\cong\underline{\mathbb Z/g},
$$

其余同伦层为零。第三章的两项张量复形也给这两个凝聚群，分别为
$\operatorname{Tor}_0(A,B)$ 和 $\operatorname{Tor}_1(A,B)$。普通张量只给前者。

**反例 8.3.1（忘却线性结构）。** 取 $n=m=2$。普通谱中，稳定 Steenrod 运算
$\mathrm{Sq}^2:H\mathbb F_2\to\Sigma^2H\mathbb F_2$ 非零。例如它把
$H^2(\mathbb{CP}^2;\mathbb F_2)$ 的生成元 $x$ 送到 $x^2\ne0$，见
[资料表](SOURCES.md)所列的稳定上同调运算。把谱 $K$ 先送到极不连通测试对象上的函子

$$
P\longmapsto \varinjlim_{\mathcal P} K^{\mathcal P},
$$

其中 $\mathcal P$ 遍历 $P$ 的有限开闭划分，沿细化复制各分块的坐标。跨两个分量的
划分都可细化为逐分量的划分，且谱中的有限乘积与滤过余极限交换，所以这个函子
把有限不交并变为乘积。由推论 8.1.4，它给出超完备凝聚谱，在单点取值为 $K$。
该构造关于 $K$ 自然，并与悬挂交换。对 $K=H\mathbb F_2$，逐点同伦层计算
识别该对象为 $H\underline{\mathbb F_2}$。
因此 $\mathrm{Sq}^2$ 给出普通凝聚谱的全局映射谱在次数 $-2$ 的非零类，可在单点
取值检出。$R$-线性映射谱在该次数为零。

## 8.4 Dirac cone 与稳定局部化

对带指定测度对象的解析环 $(A,\mathcal M)$，第五章在 $D(A)$ 中使用 Dirac 映射的余纤维

$$
K_S^{\mathcal M}
=\operatorname{cofib}\bigl(A[\underline S]\to\mathcal M[S]\bigr).
$$

**命题 8.4.1（Dirac 映射的正交判别）。** 对任意 $E\in D(A)$，有
下列等价关系

$$
\operatorname{Map}_{D(A)}(K_S^{\mathcal M},E)\simeq0
\quad\Longleftrightarrow\quad
\operatorname{Map}_{D(A)}(\mathcal M[S],E)
\xrightarrow{\sim}\operatorname{Map}_{D(A)}(A[\underline S],E).
$$

**证明。** 在余纤维列的第一变量取映射谱，得到纤维列。后两项之间的箭头为等价
当且仅当第一项为零。内部 Hom 版本与在解析环上从全局到内部的比较见
[第五章](05_analytic_ring_examples.md)。证毕。

对固定小测试族，第二卷的可展示稳定局部化定理给出以全局正交对象为局部对象的
反射局部化。要把这个构造识别为指定解析环的完备模范畴并使用其相对张量，
要检查测度对象和解析环公理，已知输入见[附录 G](G_condensed_spectra_and_pyknotic_interfaces.md)。

## 8.5 局部化中的伴随与六函子

设 $f:\mathcal X\to\mathcal Y$ 是由站点或几何对象诱导的 $\infty$-topos 态射。稳定化
后首先有伴随

$$
f^*: \operatorname{Sp}(\mathcal Y)
\rightleftarrows
\operatorname{Sp}(\mathcal X):f_*.
$$

第 8.6 节的几何理论在各自的系数范畴中还构造紧支推前与异常逆像。与拉回、推前及
内部 Hom 一起，三对伴随写成

$$
f^*\dashv f_* ,
\qquad
f_!\dashv f^!,
\qquad
-\otimes E\dashv\underline{\operatorname{Hom}}(E,-).
$$

构造 $f_!\dashv f^!$ 及其基变换、投影公式需要指定几何范畴、系数范畴和态射类。

**命题 8.5.1（左伴随下降判别）。** 设 $L_1,L_2$ 分别是可展示稳定范畴
$\mathcal D_1,\mathcal D_2$ 的正合反射局部化，$T:\mathcal D_1\rightleftarrows
\mathcal D_2:U$ 是环境范畴中的伴随。则 $L_2T$ 沿 $L_1$ 下降，当且仅当 $U$ 把
$\mathcal D_2$ 的局部对象送到 $\mathcal D_1$ 的局部对象。若源核由一组对象 $K_s$
生成，只须检查 $L_2T(K_s)\simeq0$。

**证明。** 由局部化的泛性质，下降等价于 $T$ 把源局部等价送到目标局部等价。
对源态射 $a:x\to x'$，后一条等价于对每个目标局部对象 $y$，
$\operatorname{Map}(Tx',y)\to\operatorname{Map}(Tx,y)$ 都是等价。通过伴随，这正是用
$Uy$ 测试 $a$。对全部源局部等价成立恰表示 $Uy$ 是源局部对象。
在稳定范畴中，局部等价是余纤维落在核中的态射。$L_2T$ 保持余极限并
正合，故若它杀掉 $K_s$，也杀掉由 $K_s$ 生成的整个局部化子范畴。证毕。

**例 8.5.2（有理化后的代表无法用来计算模 $p$ 换底）。** 取素数 $p$，用
$L_1=-\otimes_{\mathbb Z}^{\mathbb L}\mathbb Q$ 作源局部化，令目标局部化为恒等，
$T=-\otimes_{\mathbb Z}^{\mathbb L}\mathbb F_p$。
乘 $p$ 映射 $p:\mathbb Z\to\mathbb Z$ 经 $L_1$ 成为等价，因而它的余纤维
$\mathbb Z/p$ 落在源核中。经 $T$ 后，同一映射是
$0:\mathbb F_p\to\mathbb F_p$，其余纤维的零次同调是 $\mathbb F_p$。
因此 $T$ 对 $0$ 和 $\mathbb Z/p$ 给出不同结果，而这两个复形有相同的有理化。

例如取 $T=f^*$。若它把源 Dirac cone 送入目标局部化的核，就有

$$
f^*_{\mathrm{an}}(L_{\mathcal Y}E)\simeq L_{\mathcal X}(f^*E).
$$

构造其他函子的伴随、基变换与投影公式时，还要核对几何理论所给的自然变换和相容性。

## 8.6 两个已有的六函子构造

**外部输入 8.6.1（复解析空间上的相干六函子）。** Clausen–Scholze 的 2026 年版
讲义 Theorem 12.15 对 Hausdorff 复解析空间之间的态射构造所用拟相干范畴上的
保余极限 $f_!$，并给出基变换与投影公式。由可展示范畴的伴随函子定理，$f_!$ 有右伴随
$f^!$。第三卷[第八章](../volume-3/08_six_functors_and_outlook.md)继续讨论何时可
识别 $f^!\mathcal O_Y$，以及如何使用这些运算处理相干对象。

**外部输入 8.6.2（light solid 几何）。** Rodríguez Camargo 的
《Notes on Solid Geometry》在 light 口径下给出 affinoid analytic stacks 的拟相干
六函子结构，适用的 $!$-able 态射类见 Corollary 6.3.4，并在 Corollary 6.3.19、
Definition 6.3.23 给出从本质小的几何基出发的延拓。该讲义的 Theorem 5.6.8 还给出
离散 Huber pair 的有理覆盖下降，可和第二卷第六章配合阅读。
这些结论使用 light profinite 测试对象，比较到本书固定的全体测试对象时须给出相应的
比较函子。Scholze 的《Six-Functor Formalisms》Lecture IX 则从 solid modules
给出另一条进入六函子理论的路线。来源和编号见[资料表](SOURCES.md)。

## 8.7 比较问题与近期阅读

**pro-étale 的谱值稳定化。** 第七章 Wolf 的等价可以直接施加稳定化函子，给出
$X$ 的超完备 pro-étale $\infty$-topos 中的谱对象与
$\operatorname{Fun}^{\mathrm{cts}}(\operatorname{Gal}(X),\operatorname{Pyk}(\mathcal S))$
中的谱对象之间的等价。进一步的问题是选定系数和 Dirac-to-measure 映射后，确定它们在
这条等价下的对应物，并说明该等价怎样与所选 solid 或 analytic 局部化相容。
[附录 E](E_current_directions_pyknotic_and_homotopy.md)给出一个可定位到凝聚基本群
的对比例子。

**形式邻域的 solid 对偶。** Gao 的 2026 年 11 月预印本研究 smooth proper
的 $\mathbb Z$ 或 $\mathbb F_p$-概形沿闭子概形的形式完备化。Theorem 1.1 用
solid 富集的 Cauchy 完备化恢复形式邻域上的 perfect 复形及其逆极限映射对象；
Theorem 1.2 给出 puncture 的内部 solid Serre 对偶。它要求原有的富集 Serre
自等价保持完备化所沿的厚子范畴，诱导自等价移位 $[-1]$ 后给出对偶。
[原始预印本](https://arxiv.org/abs/2611.39426v1)

**忠实平坦下降与局部解析表示。** Mikami 2026 年发表的 *Fppf-descent for
condensed animated rings*，Theorems 1.5–1.6，给出离散 animated 环与 animated
affinoid 代数的 solid 模下降。离散情形假设忠实平坦且 $\pi_0$ 上有限呈示。
第二卷第六章的有理下降使用有理开覆盖，可以沿两个结果分别检查所用的覆盖与换底。
[期刊版](https://doi.org/10.1017/nmj.2026.10124)

Mikami 同年 12 月 4 日的接收稿用 solid $\mathcal D$-stacks 的六函子研究
$(\varphi,\Gamma)$-模族的上同调有限性和对偶。可从 §2.2 的局部解析表示进入 §3.3，
核对哪些几何态射的对偶性质进入有限性证明。[接收稿](https://arxiv.org/abs/2504.01780v3)

## 练习

[查看本章解答](SOLUTIONS.md#第八章)

<div data-mb-exercise="v4-8-1">

**练习 8.1.** 固定非零谱 $K=H\mathbb Z$。令谱值预层 $E(S)=K$ 当 $S$ 非空，
令 $E(\varnothing)=0$，非空对象之间的限制取恒等。检验每个单满射和空覆盖的整个
Čech 图都满足下降，再计算两点空间由两个单点覆盖时的 totalization 和比较态射。

</div>

<div data-mb-exercise="v4-8-2">

**练习 8.2.** 取 $n=6,m=15$，逐元素计算乘 $6$ 在 $\mathbb Z/15$ 上的核与余核。
再写出相应的 $R$-线性全局映射谱的非零同伦群，以及相对张量谱的非零同伦层及其
在单点的值。

</div>

<div data-mb-exercise="v4-8-3">

**练习 8.3.** 由余纤维列直接推导 8.3 节 tensor spectrum 的长正合列，不使用 Tor
记号。

</div>

<div data-mb-exercise="v4-8-4">

**练习 8.4.** 设 $T$ 满足命题 8.5.1 的生成元条件。写出下降后的函子在
$L_1E$ 上的值，并证明这个公式与代表 $E$ 的选择无关。

</div>

<div data-mb-exercise="v4-8-5">

**练习 8.5.** 为第七章有限对象 $U_I$ 写出谱值 Čech totalization 前三层，并说明当
覆盖由不交分支组成时为何它仍收缩到有限乘积。

</div>

<div data-mb-exercise="v4-8-6">

**练习 8.6.** 在例 8.1.2A 中，用 $(00,01,10,11)$ 四个坐标写出差映射
$K^2\to K^4$ 的纤维的 $-1$ 次同伦群。对次数 $1$ 的数据 $(u_{ij})$，写出
三元组 $(0,0,0)$、$(1,1,1)$、$(0,1,0)$ 上的 Čech 微分。用这些条件说明
为什么每个次数 $1$ 的余循环都已经是余边界。

</div>
