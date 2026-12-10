# 第四十九章：Derivator、同伦 Kan 延拓与稳定 Derivator

把一个离散二点集分别送到两份单点，空间中的同伦推出是圆周。在空间的同伦范畴中对同一个图形取普通推出，结果是一点。Derivator 将图形范畴的同伦范畴 $\mathbb D(I)$ 与底层的 $\mathbb D(*)$ 一起保留，因而可用沿 $I\to *$ 的左 Kan 延拓得到同伦推出。

## 49.1 预 Derivator

**定义 49.1.** 设 $\mathbf{Cat}$ 为小范畴的 2-范畴，$\mathbf{CAT}$ 取在较大的宇宙。一个预 derivator 是严格 2-函子

$$
\mathbb D:\mathbf{Cat}^{op}\to\mathbf{CAT}.
$$

在 $\mathbf{Cat}^{op}$ 中反转 1-态射，保留 2-态射的方向。对小范畴 $I$，$\mathbb D(I)$ 是赋给 $I$-形图的范畴。

**定义 49.2.** 对函子 $u:I\to J$，记

$$
u^*=\mathbb D(u):\mathbb D(J)\to\mathbb D(I)
$$

为限制函子。

**命题 49.3.** 预 derivator 把范畴复合反向送为限制函子复合。

**证明.** 因为 $\mathbb D$ 是 $\mathbf{Cat}^{op}$ 上的严格 2-函子，若 $I\xrightarrow uJ\xrightarrow vK$，则在 $\mathbf{Cat}^{op}$ 中复合方向相反。因此

$$
(vu)^*=\mathbb D(vu)=\mathbb D(u)\mathbb D(v)=u^*v^*.
$$

恒等函子同理送为恒等限制。$\square$

## 49.2 Derivator 公理

**定义 49.4.** Derivator 是满足如下四条公理的预 derivator。[Groth，*Derivators, pointed derivators, and stable derivators*，Definition 1.5](https://msp.org/agt/2013/13-1/agt-v13-n1-p10-p.pdf)

1. $\mathbb D$ 把小 coproducts of diagram categories 送为 products of categories。
2. 对每个 $I$，点值函子族 $i^*:\mathbb D(I)\to\mathbb D(*)$ 联合保守。
3. 每个 $u^*$ 有左、右伴随
   $$
   u_! \dashv u^*\dashv u_*.
   $$
4. 左右 Kan 延拓满足点态公式的同伦版本。

**外部输入定理 49.5.** 每个 combinatorial model category 由

$$
\mathbb D_{\mathcal M}(I)=\operatorname{Ho}(\mathcal M^I)
$$

产生强 derivator，其中先取 $I$-形图，再把逐点弱等价倒置。强性见 49.11；定理 49.14 给出来自 $\infty$-范畴的同伦 derivator。[Groth，Proposition 1.30](https://msp.org/agt/2013/13-1/agt-v13-n1-p10-p.pdf)

## 49.3 同伦 Kan 延拓

**定义 49.6.** Derivator 中，$u_!$ 称为同伦左 Kan 延拓，$u_*$ 称为同伦右 Kan 延拓。

**命题 49.7.** 若 $u:I\to *$ 为唯一函子，则 $u_!$ 和 $u_*$ 分别给出 $I$-形同伦余极限和同伦极限。

**证明.** 限制 $u^*:\mathbb D(*)\to\mathbb D(I)$ 给出常值图。对 $X\in\mathbb D(I)$ 和 $Y\in\mathbb D(*)$，左伴随由 $\operatorname{Hom}_{\mathbb D(*)}(u_!X,Y)\cong\operatorname{Hom}_{\mathbb D(I)}(X,u^*Y)$ 刻画，右伴随由 $\operatorname{Hom}_{\mathbb D(*)}(Y,u_*X)\cong\operatorname{Hom}_{\mathbb D(I)}(u^*Y,X)$ 刻画。箭头在 $\mathbb D(I)$ 中取，正是同伦余极限和同伦极限所用的泛性质。$\square$

**两条折叠映射的计算.** 在空间的 derivator 中取 $*\leftarrow\{0,1\}\to *$。同伦推出可用双映射柱计算。给中间集中的每个点放一条区间，所有左端粘到左边的点，所有右端粘到右边的点。得到两个顶点之间的两条边，合起来是 $S^1$。

若直接在普通范畴 $h\mathcal S$ 中取这个推出，则从两端到测试空间 $Y$ 的箭头各由 $\pi_0Y$ 的一个元素给出。在中间两点上的限制都相同，等价于两端选择了同一个连通分支。因此普通余锥的集合是 $\pi_0Y$，由一点表示，普通推出为 $*$。同伦推出到 $Y$ 的映射空间则保留两条具有相同始末点的路径，正对应上述两条边。

## 49.4 点态公式与 comma categories

**外部输入定理 49.8.** 展开 49.4 的点态公理。对 $u:I\to J$ 与 $j\in J$，左式使用对象 $(i,u(i)\to j)$ 组成的 $(u/j)$，右式使用对象 $(i,j\to u(i))$ 组成的 $(j/u)$。沿各自投影到 $I$ 限制 $X$，得到自然同构

$$
j^*u_!X\simeq \operatorname{hocolim}_{(u/j)} X|_{(u/j)}
$$

且右 Kan 延拓有对偶公式

$$
j^*u_*X\simeq \operatorname{holim}_{(j/u)} X|_{(j/u)}.
$$

**命题 49.9.** 若 $u:I\to J$ 是 equivalence of categories，则 $u^*$ 为等价。

**证明.** 设 $v:J\to I$ 为拟逆，并有自然同构 $vu\cong\operatorname{id}_I$、$uv\cong\operatorname{id}_J$。预 derivator 是 2-函子，故自然同构被送为自然同构。因此

$$
u^*v^*\cong(uv)^*\cong\operatorname{id},\qquad
v^*u^*\cong(vu)^*\cong\operatorname{id}.
$$

故 $u^*$ 为等价。$\square$

## 49.5 稳定 Derivator

**定义 49.10.** Derivator $\mathbb D$ 称为 pointed，若 $\mathbb D(*)$ 有零对象。由点值联合保守及限制函子保持初、终对象，各 $\mathbb D(I)$ 也有零对象。它称为 stable，若它是 pointed，且 $\mathbb D([1]\times[1])$ 中的余笛卡尔方块和笛卡尔方块一致。前者是沿去掉右下角的包含作同伦左 Kan 延拓所得的方块，后者沿去掉左上角的包含作同伦右 Kan 延拓。

**外部输入定理 49.11.** 若稳定 derivator $\mathbb D$ 还是强的（strong），则 $\mathbb D(*)$ 有由同伦余纤维给出的典范三角结构。这里强性要求每个小范畴 $I$ 上的底层箭头函子

$$
\mathbb D(I\times[1])\longrightarrow\operatorname{Fun}([1],\mathbb D(I))
$$

满且本质满。特别地，每个底层态射都可用一个相干箭头表示，再沿角包含延拓构造其余纤维。见 [Groth，Definition 1.8 与 Theorem 4.16](https://msp.org/agt/2013/13-1/agt-v13-n1-p10-p.pdf)，其稳定 derivator 的定义包含强性。

**命题 49.12.** 在 stable derivator 中，相干图的同伦推出方块同时是同伦拉回方块。

**证明.** 这是 stable 的定义展开。Cocartesian square 即同伦 pushout square，cartesian square 即同伦 pullback square。稳定性要求二者类相同，因此任意 pushout square 同时为 pullback square。$\square$

## 49.6 与 $\infty$-范畴的比较

**定义 49.13.** 给定 $\infty$-category $C$，其同伦 derivator 定义为

$$
\mathbb D_C(I)=h\operatorname{Fun}(N(I),C)
$$

其中 $h$ 表示同伦范畴。

**外部输入定理 49.14.** 若 $C$ 有全部小极限和小余极限，则 $\mathbb D_C$ 是强 derivator，其同伦 Kan 延拓由取 $C$ 中的 $\infty$-范畴 Kan 延拓再下到同伦范畴给出。强性来自将下引 Lemma 4.2 用于箭头形状及函子 $\infty$-范畴 $\operatorname{Fun}(N(I),C)$。若 $C$ 还稳定，则 $C$ 中相干图的推出与拉回一致，所以 $\mathbb D_C$ 稳定。[Tobias Lenz，*Homotopy (Pre-)Derivators of Cofibration Categories and Quasi-Categories*，Corollary 4.1 与 Lemma 4.2](https://arxiv.org/abs/1712.07845)

**命题 49.15.** $\mathbb D_C(*)\simeq hC$。

**证明.** 因为 $N(*)=\Delta^0$，函子 $\infty$-范畴 $\operatorname{Fun}(\Delta^0,C)$ 等价于 $C$。取同伦范畴得到

$$
\mathbb D_C(*)=h\operatorname{Fun}(\Delta^0,C)\simeq hC.
$$

$\square$

**命题 49.16.** Derivator 的 coproduct-product 公理推出

$$
\mathbb D(\varnothing)\simeq *
$$

且对小范畴 $I,J$ 有

$$
\mathbb D(I\amalg J)\simeq\mathbb D(I)\times\mathbb D(J).
$$

**证明.** Derivator 公理要求 $\mathbb D$ 把图形范畴的小 coproduct 送为范畴的 product。空 coproduct 是初始小范畴 $\varnothing$，其像是空 product，即终范畴。二元 coproduct $I\amalg J$ 的像即二元 product，得到第二个等价。$\square$

## 49.7 同时保留所有图形的同伦范畴

折叠映射例中，要先选相干图再求推出。在稳定情形，构造态射 $X\to Y$ 的余纤维也从相干箭头出发，补成与 $X\to0$ 组成的同伦推出方块。强性保证可从底层态射开始做这一步。

## 练习

[查看本章题解](SOLUTIONS.md#第四十九章)

<div data-mb-exercise="ct-49-1">

**练习 49.1.** 定义预 derivator。

</div>

<div data-mb-exercise="ct-49-2">

**练习 49.2.** 证明预 derivator 中 $(vu)^*=u^*v^*$。

</div>

<div data-mb-exercise="ct-49-3">

**练习 49.3.** 列出 derivator 的核心公理。

</div>

<div data-mb-exercise="ct-49-4">

**练习 49.4.** 定义同伦左、右 Kan 延拓。

</div>

<div data-mb-exercise="ct-49-5">

**练习 49.5.** 说明沿 $I\to *$ 的两种同伦 Kan 延拓各计算什么。把离散三点集分别送到两份点，计算在空间中的同伦推出，再计算在 $h\mathcal S$ 中的普通推出。

</div>

<div data-mb-exercise="ct-49-6">

**练习 49.6.** 写出左 Kan 延拓的点态公式。

</div>

<div data-mb-exercise="ct-49-7">

**练习 49.7.** 证明 equivalence of categories 诱导 derivator 值的等价。

</div>

<div data-mb-exercise="ct-49-8">

**练习 49.8.** 定义 stable derivator。

</div>

<div data-mb-exercise="ct-49-9">

**练习 49.9.** 说明 stable derivator 中 pushout 与 pullback 的关系。

</div>

<div data-mb-exercise="ct-49-10">

**练习 49.10.** 陈述 stable derivator 给出三角范畴结构。

</div>

<div data-mb-exercise="ct-49-11">

**练习 49.11.** 从 $\infty$-category $C$ 定义 $\mathbb D_C$。

</div>

<div data-mb-exercise="ct-49-12">

**练习 49.12.** 证明 $\mathbb D_C(*)\simeq hC$。

</div>

<div data-mb-exercise="ct-49-13">

**练习 49.13.** 证明 derivator 的 coproduct-product 公理推出 $\mathbb D(\varnothing)\simeq *$ 与 $\mathbb D(I\amalg J)\simeq\mathbb D(I)\times\mathbb D(J)$。

</div>
