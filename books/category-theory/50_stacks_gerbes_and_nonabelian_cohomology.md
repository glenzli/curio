# 第五十章：Stacks、Gerbes 与非阿贝尔上同调

局部对象都可取成同一个平凡对象，粘合后的整体还可能不同吗？圆周上的 $\mathbb Z/2$-torsor 给出这样的例子：两个开弧上都平凡，两个重叠分量却可以用不同的同构粘合。[第二十一章](21_higher_topos_theory.md)的 Čech 条件用于群胚值取值时，正好记录这些同构，以及比较不同粘合对象的态射。

## 50.1 预 Stack 与 Stack

**定义 50.1.** 设 $(\mathcal C,J)$ 为站点。本章把群胚值伪函子称为预栈（prestack）：

$$
F:\mathcal C^{op}\to\mathbf{Grpd}.
$$

以下按有重叠拉回的覆盖族写公式；一般站点可用覆盖筛。作为伪函子，反复限制之间的相干同构计入下文公式。

**定义 50.2.** 预栈 $F$ 称为栈（stack），若对每个覆盖 $\mathcal U=\{U_i\to U\}$，自然限制函子

$$
F(U)\longrightarrow\operatorname{Desc}(F,\mathcal U)
$$

是群胚的等价。右侧下降群胚的对象与态射见定义 50.4。

**命题 50.3.** Set-valued sheaf 可视为离散 groupoid-valued stack。

**证明.** 在离散群胚中，重叠上的同构等同于截面相等。于是比较函子在对象集上的双射就是[命题 21.5](21_higher_topos_theory.md)的等化子条件。$\square$

## 50.2 粘合对象与粘合同构

**定义 50.4.** 覆盖 $\mathcal U=\{U_i\to U\}$ 的下降群胚 $\operatorname{Desc}(F,\mathcal U)$ 的对象由局部对象 $x_i\in F(U_i)$、同构

$$
\phi_{ij}:x_i|_{U_{ij}}\xrightarrow{\sim}x_j|_{U_{ij}}
$$

以及三重交上的 cocycle 条件

$$
\phi_{jk}\phi_{ij}=\phi_{ik}
$$

组成。把三重交条件沿对角线限制，得到各 $\phi_{ii}$ 沿对角线的拉回为恒等。态射 $(x_i,\phi_{ij})\to(y_i,\psi_{ij})$ 是一族同构 $\alpha_i:x_i\to y_i$，在每个二重交上满足

$$
\psi_{ij}\,\alpha_i|_{U_{ij}}=\alpha_j|_{U_{ij}}\,\phi_{ij}.
$$

**命题 50.5.** Stack 条件保证带 descent datum 的局部对象可有效粘合。

**证明.** 本质满性给出全局对象 $x$ 及其限制与指定下降数据的识别。完全忠实性保证两个这样的粘合对象之间，存在唯一与所选识别相容的同构。若只指定同构类而不指定识别，全局对象可以仍有自同构。$\square$

只验证局部同构的粘合，给出的是比较函子的完全忠实性；要让每份局部对象数据都能实现，还要检查本质满性。这是后文用 torsor 检验的两项条件。

## 50.3 Classifying stacks 与 torsors

**定义 50.6.** 设 $G$ 为站点上的 sheaf of groups。$G$-torsor 是带右 $G$-作用的 sheaf $P$，局部同构于 $G$ 自身的右正则作用。

**定义 50.7.** Classifying stack $BG$ 把 $U$ 送到 $U$ 上 $G|_U$-torsors 的 groupoid。

**外部输入定理 50.8.** $BG$ 是栈。定义非阿贝尔上同调 $H^1(U,G)$ 为带基点的同构类集合 $\pi_0 BG(U)$，基点是平凡 torsor。若 $G$ 是阿贝尔群层，这个定义与通常的层上同调 $H^1(U,G)$ 一致。见 [Giraud，*Cohomologie non abélienne*，Chapitre III](https://link.springer.com/chapter/10.1007/978-3-662-62103-5_5) 和 [Stacks Project，Tag 03AG](https://stacks.math.columbia.edu/tag/03AG)。

**对象与态射怎样粘合.** 给定局部 torsors $P_i$ 和过渡 $\phi_{ij}$，对 $V\to U$ 记 $V_i=V\times_U U_i$、$V_{ij}=V\times_U U_i\times_U U_j$。令 $P(V)$ 是相容的局部截面族

$$
\bigl\{(s_i)_i\in\prod_iP_i(V_i):\ \phi_{ij}(s_i|_{V_{ij}})=s_j|_{V_{ij}}\text{ 对所有 }i,j\bigr\}.
$$

定义中的两组限制都是层的态射，按此等化子取截面得到一个层。若 $V\to U$ 经某个 $U_i$，则一个 $s\in P_i(V)$ 沿 $V_j\to V$ 拉回后再用 $\phi_{ij}$ 传送到 $P_j(V_j)$。三重交条件使这些截面相容。反向看相容族，它在 $V_i$ 的分量沿 $V\to V_i$ 的对角截面限制为 $s$，原来的各分量由相容性恢复。这给出 $P|_{U_i}\cong P_i$。逐分量的右作用在 $\phi_{ij}$ 下相容，故成为全局作用，且局部仍为 torsor。相容的局部等变同构逐分量作用在这个等化子上，其逆也相容，因而唯一地下降。这两项分别验证本质满性与完全忠实性。一般的层粘合见 [Stacks Project，Tag 04TS](https://stacks.math.columbia.edu/tag/04TS)。

**命题 50.9.** 若 $G$ 为平凡群 sheaf，则 $BG$ 等价于终 stack。

**证明.** 平凡群的 torsor 在每个覆盖块上各有一个截面，它们的限制在重叠处也唯一而相等。沿任一测试对象拉回覆盖后，同样的粘合给出唯一截面，故该 torsor 同构于终层，且只有恒等自同构。$\square$

## 50.4 Gerbes

**定义 50.10.** Stack $\mathcal G$ 称为 gerbe，若对每个 $V\in\mathcal C$ 都有覆盖 $\{V_i\to V\}$ 使各 $\mathcal G(V_i)$ 非空，且任意 $x,y\in\mathcal G(V)$ 都在某个覆盖上同构。

**定义 50.11.** 若 $A$ 是阿贝尔群层，$A$-banded gerbe 是带有同构 $\underline{\operatorname{Aut}}(x)\simeq A|_V$ 的 gerbe，其中 $x$ 遍历各 $\mathcal G(V)$ 中的对象。这些同构与限制相容，并使任意 $x\cong y$ 诱导的共轭作用对应于 $A|_V$ 上的恒等。

**外部输入定理 50.12.** 若 $A$ 是 abelian sheaf of groups，则 $A$-banded gerbes 的等价类由通常的 sheaf cohomology group

$$
H^2(U,A)
$$

分类。这里的 $H^2(U,A)$ 是切片站点上的阿贝尔层上同调，零类对应于 $BA|_U$。分类使用保持给定 band 的等价。见 [Giraud，*Cohomologie non abélienne*，Chapitre IV、§3.4.2](https://link.springer.com/chapter/10.1007/978-3-662-62103-5_6)。

例如，若 $\mathcal G(U)$ 有对象 $x$，则 $\underline{\operatorname{Iso}}(x|_V,y)$ 是 $A|_V$-torsor，作用是预合成 $x|_V$ 的自同构。这个构造给出 $\mathcal G|_U\to BA|_U$。局部选定同构 $x|_V\cong y$ 后，态射对应 $A|_V$ 的平移，因而此函子在态射的层上是同构。任意 $A$-torsor 局部平凡，对它的平移过渡使用这同一个态射对应，再按栈条件粘合，就得到它的原像。因此有全局对象当且仅当 gerbe 等价于 $BA|_U$。

## 50.5 二重交上的过渡函数与圆周例子

**命题 50.13.** 对 sheaf of groups $G$，在平凡化一个右 $G$-torsor 的覆盖 $\{U_i\to U\}$ 上，平凡化的过渡映射给出 1-cocycle

$$
g_{ij}\in G(U_{ij})
$$

满足 $g_{ij}g_{jk}=g_{ik}$。

**证明.** 记 $\phi_i:P|_{U_i}\to G|_{U_i}$ 为右 $G$-等变平凡化。这里 $g_{ij}$ 记录从 $j$ 块到 $i$ 块的过渡，按定义 50.4 的索引方向则比较 $g_{ji}$。右正则 $G$-作用的等变自同构 $h$ 满足 $h(x)=h(1)x$，故 $\phi_i\phi_j^{-1}$ 由左乘 $g_{ij}=(\phi_i\phi_j^{-1})(1)$ 给出。三重交上过渡的复合对应

$$
g_{ij}g_{jk}=g_{ik}.
$$

$\square$

取 $X=S^1$，覆盖元为 $U=X\setminus\{1\}$ 和 $V=X\setminus\{-1\}$，群层 $G$ 为局部常值的 $\mathbb Z/2$ 值函数层。$U$ 与 $V$ 各连通，交集恰有上、下两个连通分量。在两个覆盖元上取平凡 torsor，令从 $V$ 到 $U$ 的过渡在上、下分量分别为加 $0$、加 $1$。反向取逆，同一覆盖元的过渡取恒等。这满足三重交的复合条件：重复覆盖元时，所需复合是与恒等复合，或与逆映射复合。由 50.8 得到一个全局 torsor。

若这个 torsor 有全局截面，则该截面在 $U,V$ 的两个坐标分别是常数 $h_U,h_V\in\mathbb Z/2$。重叠相容要求 $h_U-h_V$ 在上半周为 $0$，在下半周为 $1$，矛盾。因此没有全局截面，所得 torsor 非平凡。两个平凡局部对象只有在保留过渡同构之后，才确定这次粘合。

更一般地，在这一覆盖上已平凡的 torsor 由两个重叠分量上的过渡值 $(a,b)\in(\mathbb Z/2)^2$ 给出。改换两个平凡化会同时加上 $h_U-h_V$，于是同构类恰由 $b-a$ 区分。$b-a=0$ 可化为恒等过渡，$b-a=1$ 正是上述无全局截面的情形。

## 50.6 Higher stacks

**定义 50.14.** 本章称满足[定义 21.B](21_higher_topos_theory.md)的超下降的空间值层为 higher stack

$$
F:\mathcal C^{op}\to\mathcal S.
$$

**命题 50.15.** 将栈态射与它们之间的可逆自然变换一并考虑，群胚值栈经 nerve 与超完备空间值层的 $1$-截断部分等价。

**证明.** 群胚和等价、自然同构构成的同伦理论经 nerve 等价于 $1$-截断空间。取值在群胚的伪函子对应取值在这些空间的相干函子。逐点取 nerve 将下降群胚识别为空间中的 Čech 极限，反向可用基本群胚恢复局部对象、过渡及其相容性。所得空间值层恰是 $1$-截断层，第二十一章证明每个有限截断层都超完备。$\square$

**命题 50.16.** 若 $F$ 是 groupoid-valued stack，则任意两个对象 $x,y\in F(U)$ 的 isomorphism presheaf

$$
V\longmapsto \operatorname{Iso}_{F(V)}(x|_V,y|_V)
$$

是 $U$ 上的 sheaf。

**证明.** 对任意 $V\to U$ 及其覆盖，重叠相容的局部同构恰好给出定义 50.4 的一个态射，源与靶分别是 $x|_V$ 和 $y|_V$ 的限制数据。比较函子的完全忠实性把它唯一地还原为 $F(V)$ 中的同构。$\square$

圆周上没有全局截面的 torsor，仍是由有效的下降数据得到的全局对象。[下一章](51_categorical_galois_theory_descent_and_effective_descent.md)把问题移到沿一个态射的切片上，区分给定数据能否得到全局对象，以及相容的局部态射能否唯一下降。

## 练习

[查看本章题解](SOLUTIONS.md#第五十章)

<div data-mb-exercise="ct-50-1">

**练习 50.1.** 定义 groupoid-valued prestack。

</div>

<div data-mb-exercise="ct-50-2">

**练习 50.2.** 定义 stack 条件。

</div>

<div data-mb-exercise="ct-50-3">

**练习 50.3.** 证明 set-valued sheaf 是离散 stack。

</div>

<div data-mb-exercise="ct-50-4">

**练习 50.4.** 写出 descent datum。

</div>

<div data-mb-exercise="ct-50-5">

**练习 50.5.** 说明 stack 条件如何给有效粘合。

</div>

<div data-mb-exercise="ct-50-6">

**练习 50.6.** 定义 $G$-torsor。

</div>

<div data-mb-exercise="ct-50-7">

**练习 50.7.** 定义 classifying stack $BG$。

</div>

<div data-mb-exercise="ct-50-8">

**练习 50.8.** 说明 $H^1(U,G)$ 与 torsors 的关系。

</div>

<div data-mb-exercise="ct-50-9">

**练习 50.9.** 证明平凡群的 classifying stack 为终 stack。

</div>

<div data-mb-exercise="ct-50-10">

**练习 50.10.** 定义 gerbe 和 $A$-banded gerbe。

</div>

<div data-mb-exercise="ct-50-11">

**练习 50.11.** 说明 $H^2(U,A)$ 与 gerbes 的关系。

</div>

<div data-mb-exercise="ct-50-12">

**练习 50.12.** 写出 $G$-torsor 在平凡化覆盖上的 Čech 1-余循环。对在本章圆周覆盖上已平凡的 $\mathbb Z/2$-torsors，计算改换平凡化后的过渡值，求同构类数，并判断哪些有全局截面。

</div>

<div data-mb-exercise="ct-50-13">

**练习 50.13.** 定义 higher stack。

</div>

<div data-mb-exercise="ct-50-14">

**练习 50.14.** 说明 1-stack 如何嵌入 higher stack。

</div>

<div data-mb-exercise="ct-50-15">

**练习 50.15.** 证明 stack 中两个对象之间的 isomorphism presheaf 是 sheaf。

</div>
