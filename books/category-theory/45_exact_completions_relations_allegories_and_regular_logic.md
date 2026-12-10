# 第四十五章：正合完成、关系、Allegory 与 Regular 逻辑

第 41 章用像解释存在量词。这里用它消去两个关系之间的中间变量，再问什么时候内部等价关系来自一个商。对自由完成，输入端的函子是否须保持已有的像，决定了所用的泛性质。先在集合中写出关系复合时要量化的中间元素，然后辨认在一般正则范畴中哪一步拉回确定相容的输入，哪一步取像消去中间变量。

## 45.1 内部关系与复合

**定义 45.1.** 设 $\mathcal C$ 有有限极限。对象 $X,Y$ 之间的关系是乘积 $X\times Y$ 的子对象

$$
R\hookrightarrow X\times Y.
$$

记作 $R:X\nrightarrow Y$。

**定义 45.2.** 若 $\mathcal C$ regular，关系 $R:X\nrightarrow Y$ 与 $S:Y\nrightarrow Z$ 的复合 $S\circ R:X\nrightarrow Z$ 定义为子对象

$$
\exists_{\pi_{XZ}}\bigl(\pi_{XY}^*R\wedge\pi_{YZ}^*S\bigr)\hookrightarrow X\times Z
$$

其中所有投影来自 $X\times Y\times Z$。

**命题 45.3.** 在 $\mathbf{Set}$ 中，上述复合就是通常关系复合。

**证明.** 对 $R\subseteq X\times Y$ 与 $S\subseteq Y\times Z$，拉回到 $X\times Y\times Z$ 后取交得到三元组 $(x,y,z)$，满足 $xRy$ 且 $ySz$。沿 $\pi_{XZ}$ 取 image 即取存在量词，得到 $(x,z)$ 满足存在 $y$ 使 $xRy$ 且 $ySz$。这正是通常关系复合。$\square$

取 $R=\{(a,0),(b,0),(c,1)\}$，即第 41 章算例中函数的图，再取 $S=\{(0,u),(1,v),(1,w)\}$。合取留下 $(a,0,u),(b,0,u),(c,1,v),(c,1,w)$ 四个三元组。投影去掉中间变量，给出 $S\circ R=\{(a,u),(b,u),(c,v),(c,w)\}$。

## 45.2 函数作为关系

**定义 45.4.** 态射 $f:X\to Y$ 的图像关系 $\Gamma_f:X\nrightarrow Y$ 是单态

$$
X\xrightarrow{(\operatorname{id}_X,f)}X\times Y.
$$

**命题 45.5.** 在 regular category 中，对态射 $f:X\to Y$ 与 $g:Y\to Z$，有

$$
\Gamma_g\circ\Gamma_f=\Gamma_{gf}.
$$

**证明.** 两个图的纤维积沿 $f:X\to Y$ 与 $\operatorname{id}_Y:Y\to Y$ 形成，故由 $X$ 表示，到 $X\times Z$ 的箭头就是 $(\operatorname{id}_X,gf)$。该箭头是单态射，取像后得到 $\Gamma_{gf}$。$\square$

**命题 45.6.** 对任意对象 $X$，$\Gamma_{\operatorname{id}_X}$ 是由对角线 $\Delta_X:X\to X\times X$ 给出的恒等关系；并且对任意关系 $R$ 有 $(R^\circ)^\circ=R$。

**证明.** 由定义，$\Gamma_{\operatorname{id}_X}$ 是

$$
X\xrightarrow{(\operatorname{id}_X,\operatorname{id}_X)}X\times X,
$$

即对角线子对象，所以正是关系范畴中的恒等关系。若 $R\hookrightarrow X\times Y$，则 $R^\circ$ 是沿交换同构 $X\times Y\cong Y\times X$ 得到的子对象；交换同构自反，故再取一次反向回到原来的子对象 $R\hookrightarrow X\times Y$。$\square$

**命题 45.7.** Regular category 中关系复合以对角关系为单位，并且满足结合律；此外若 $R\le R'$ 且 $S\le S'$，则 $S\circ R\le S'\circ R'$。

**证明.** 单位律来自公式

$$
\exists x'\,(x=x'\wedge R(x',y))\;\Longleftrightarrow\;R(x,y)
$$

及其右侧类似式子。范畴上，这是沿对角线拉回后再取 image，所得子对象由 pullback 的泛性质与 image 的唯一性同构于 $R$。

对 $T:Z\nrightarrow W$，两种括号次序均给出 $R\times_Y S\times_Z T\to X\times W$ 的像。例如形成 $S\circ R$ 时，$R\times_Y S\to S\circ R$ 是正则上满，在 $Z$ 上与 $T$ 作拉回后仍是正则上满。因此先取 $S\circ R$ 再与 $T$ 复合，所得最终的像相同。先取 $T\circ S$ 的论证相同。两种括号次序解释同一个公式

$$
\exists y\,\exists z\,(R(x,y)\wedge S(y,z)\wedge T(z,w)).
$$

单调性来自 pullback、有限交和 image 运算都保持子对象序。$\square$

## 45.3 Regular completion

**定义 45.8.** 有限极限范畴 $\mathcal C$ 的 regular completion 是 regular category $\mathcal C_{\mathrm{reg}}$ 与保持有限极限的函子

$$
i:\mathcal C\to\mathcal C_{\mathrm{reg}}
$$

满足对任意 regular category $\mathcal R$，预合成给出等价

$$
\operatorname{Reg}(\mathcal C_{\mathrm{reg}},\mathcal R)\simeq\operatorname{Lex}(\mathcal C,\mathcal R),
$$

其中 $\operatorname{Lex}$ 的对象是保持有限极限的函子，$\operatorname{Reg}$ 的对象还须保持正则上满，两者的箭头都是自然变换。

**外部输入定理 45.9.** 每个小有限极限范畴有 regular completion，单位 $i$ 全忠实。可取其预层范畴中由表征函子间态射的像组成的全子范畴，包括与这些像同构的对象。[Hu–Tholen，《A note on free regular and exact completions and their infinitary generalizations》，定义 2.1、定理 2.3、推论 2.4 与定理 3.4(a)](https://tac.mta.ca/tac/volumes/1996/n10/n10.pdf)。

**注 45.10（单位成为等价的条件）.** 若所有从 $\mathcal C$ 到 regular category 的有限极限保持函子都已保持正则上满，则 $\mathcal C$ 本身在 regular 时满足自由泛性质。这个条件有实质内容。取有限阿贝尔群范畴的小骨架，它已经 exact。函子 $\operatorname{Hom}(\mathbb Z/2,-):\mathcal C\to\mathbf{FinSet}$ 保持有限极限。对商映射 $\mathbb Z/4\twoheadrightarrow\mathbb Z/2$，源 Hom 集中的两个同态把生成元送到 $0$ 或 $2$，取模 $2$ 后都得到零同态。故该函子不保持这个正则上满，定义 45.8 的单位在此例中不是等价。

## 45.4 Exact category 与正合完成

**定义 45.11.** Regular category $\mathcal E$ 称为 Barr-exact category，若每个内部等价关系都是某个态射的 kernel pair。这里的“exact”不同于加性范畴中的 Quillen exact structure。

**定义 45.12.** 写 $\operatorname{Ex}$ 表示 exact categories 之间的 regular functors 及自然变换。对 regular category $\mathcal C$，其 exact completion $\mathcal C_{\mathrm{ex/reg}}$（也记 $\mathcal C_{\mathrm{ex}}$）有 regular 单位 $j:\mathcal C\to\mathcal C_{\mathrm{ex/reg}}$，预合成给出

$$
\operatorname{Ex}(\mathcal C_{\mathrm{ex/reg}},\mathcal E)
\simeq \operatorname{Reg}(\mathcal C,\mathcal E)
$$

对每个 exact category $\mathcal E$ 成立。若只把 $\mathcal C$ 看作有限极限范畴，则用另一种完成 $\mathcal C_{\mathrm{ex/lex}}$。其单位保持有限极限，预合成给出

$$
\operatorname{Ex}(\mathcal C_{\mathrm{ex/lex}},\mathcal E)
\simeq \operatorname{Lex}(\mathcal C,\mathcal E).
$$

**外部输入定理 45.13.** 小 regular category 有 $\mathrm{ex/reg}$ 完成。可用 $\mathcal C$ 的内部等价关系表示对象，用对两端等价关系饱和、在商上全值单值的关系表示态射。[Lack，《A note on the exact completion of a regular category》，定理 3.3 与第 5 节](https://tac.mta.ca/tac/volumes/1999/n3/n3.pdf)。

对小有限极限范畴 $\mathcal C$，先取 regular completion 的小代表，再对它取 $\mathrm{ex/reg}$ 完成。两次预合成的等价给出

$$
\operatorname{Ex}\bigl((\mathcal C_{\mathrm{reg}})_{\mathrm{ex/reg}},\mathcal E\bigr)
\simeq \operatorname{Reg}(\mathcal C_{\mathrm{reg}},\mathcal E)
\simeq \operatorname{Lex}(\mathcal C,\mathcal E),
$$

所以两步构造给出 $\mathcal C_{\mathrm{ex/lex}}$。

**命题 45.14.** 若 $\mathcal C$ 已 exact，则 $\mathrm{ex/reg}$ 的单位 $\mathcal C\to\mathcal C_{\mathrm{ex/reg}}$ 是等价。

**证明.** 对 exact 的 $\mathcal C,\mathcal E$，$\operatorname{Ex}(\mathcal C,\mathcal E)=\operatorname{Reg}(\mathcal C,\mathcal E)$，所以 $\operatorname{id}_{\mathcal C}$ 满足定义 45.12 的 $\mathrm{ex/reg}$ 泛性质。由泛性质的唯一性，单位是等价。$\square$

## 45.5 Effective equivalence relations

**定义 45.15.** 内部等价关系 $R\rightrightarrows X$ 称为 effective，若存在 $q:X\to Q$，使 $R$ 是 $q$ 的 kernel pair。

**命题 45.16.** 在 exact category 中，每个内部等价关系有稳定商。

**证明.** 取一个以 $R$ 为核偶的态射，分解为 $X\xrightarrow{e}Q\xrightarrow{m}Y$，其中 $e$ 是正则上满、$m$ 是单态射。$m$ 为单态射保证 $e$ 的核偶仍为 $R$，故由引理 13.A，$e$ 是 $R$ 的商。沿任意 $Q'\to Q$ 拉回后，$e'$ 仍是正则上满，其核偶是 $R\times_Q Q'$，再用同一引理知 $e'$ 是相应等价关系的商。$\square$

## 45.6 Allegory

**定义 45.17.** Allegory 是一个 locally posetal 2-category，其每个 Hom-poset 有二元交，带反变且恒等于对象的 involution

$$
(-)^\circ:\mathcal A^{op}\to\mathcal A
$$

其中反向保持 Hom 上的序，因而保持二元交。要求 $(S\circ R)^\circ=R^\circ\circ S^\circ$，并满足 modular law

$$
(S\circ R)\wedge T
\le
S\circ\bigl(R\wedge S^\circ\circ T\bigr).
$$

若 $1_X\le f^\circ f$ 且 $ff^\circ\le 1_Y$，称 $f:X\to Y$ 为 map。这两个不等式在集合的关系演算中分别要求全值、单值。

**外部输入定理 45.18.** Regular category 的关系范畴 $\operatorname{Rel}(\mathcal C)$ 是 unitary tabular allegory，maps 恰为态射的图。反之，任一 unitary tabular allegory $\mathcal A$ 的 $\operatorname{Map}(\mathcal A)$ 是 regular category，取其关系范畴恢复 $\mathcal A$。[Freyd–Ščedrov，《Categories, Allegories》，2.148、2.154，参见 Hosseini 等，第 5 节与推论 6.3](https://arxiv.org/pdf/2112.04599)。

这里 unitary 要求有对象 $U$，其 $1_U$ 是 $\mathcal A(U,U)$ 的最大元，且对每个 $X$ 有某个 $s:X\to U$ 满足 $1_X\le s^\circ s$。Tabular 要求每个关系 $R:X\nrightarrow Y$ 可由一对 maps $p:T\to X$、$q:T\to Y$ 表成 $R=qp^\circ$，且 $p^\circ p\wedge q^\circ q=1_T$。在 $\operatorname{Rel}(\mathcal C)$ 中，这对 maps 就是关系子对象的两个坐标投影。

在该表示下，$\operatorname{Map}(\mathcal A)$ 是 exact 当且仅当每个等价关系 $R$ 都能写成 $R=e^\circ e$，其中 $e$ 是 map 且 $ee^\circ=1$。实际上，$e^\circ e$ 是 $e$ 的核偶关系，$ee^\circ=1$ 表明 $e$ 的像是整个余定义域，因而 $e$ 是正则上满。命题 45.16 说明每个有效等价关系可以用这样的 $e$ 表示。

**命题 45.19.** 在 $\operatorname{Rel}(\mathcal C)$ 中，交换乘积因子所得的反向满足 $(S\circ R)^\circ=R^\circ\circ S^\circ$。

**证明.** 对调拉回中的两个因子给出 $R\times_Y S\cong S\times_Y R$，并交换到外端 $X,Z$ 的投影。沿 $X\times Z\cong Z\times X$ 送出它们的像，得到所求等式。$\square$

## 45.7 Regular 逻辑的关系演算

**命题 45.20.** Regular 逻辑中的公式

$$
\exists y\,(R(x,y)\wedge S(y,z))
$$

正由关系复合 $S\circ R$ 解释。

**证明.** 定义 45.2 中复合先在 $X\times Y\times Z$ 上取 $\pi_{XY}^*R$ 与 $\pi_{YZ}^*S$ 的交，这解释合取 $R(x,y)\wedge S(y,z)$。再沿 $\pi_{XZ}$ 取 image，即 regular category 中的存在量词 $\exists_y$。因此所得子对象正是该公式的解释。$\square$

## 45.8 有效商与关系演算

在 $\mathbf{Set}$ 中，从 $X=\{a,b,c\}$ 到 $Y=\{0,1,2\}$ 的函数 $h(a)=h(b)=0$、$h(c)=1$ 与其到 $\{0,1\}$ 的像分解有同一个核偶，等价类是 $\{a,b\}$ 与 $\{c\}$。命题 45.16 取后一条箭头作商。第 55 章则从指定的图或锥开始构造模型范畴。

## 练习

[查看本章题解](SOLUTIONS.md#第四十五章)

<div data-mb-exercise="ct-45-1">

**练习 45.1.** 定义 $\mathcal C$ 中的关系 $R:X\nrightarrow Y$。

</div>

<div data-mb-exercise="ct-45-2">

**练习 45.2.** 写出 regular category 中关系复合的公式。

</div>

<div data-mb-exercise="ct-45-3">

**练习 45.3.** 证明集合中该公式恢复通常关系复合。

</div>

<div data-mb-exercise="ct-45-4">

**练习 45.4.** 定义态射的图像关系。

</div>

<div data-mb-exercise="ct-45-5">

**练习 45.5.** 证明 $\Gamma_g\circ\Gamma_f=\Gamma_{gf}$。

</div>

<div data-mb-exercise="ct-45-6">

**练习 45.6.** 定义 regular completion 的泛性质。

</div>

<div data-mb-exercise="ct-45-7">

**练习 45.7.** 定义 exact category。

</div>

<div data-mb-exercise="ct-45-8">

**练习 45.8.** 写出 $\mathrm{ex/reg}$ 和 $\mathrm{ex/lex}$ 各自的单位及泛性质。

</div>

<div data-mb-exercise="ct-45-9">

**练习 45.9.** 证明已 exact 范畴的 $\mathrm{ex/reg}$ 完成等价于自身。

</div>

<div data-mb-exercise="ct-45-10">

**练习 45.10.** 定义 effective equivalence relation。

</div>

<div data-mb-exercise="ct-45-11">

**练习 45.11.** 说明 exact category 中等价关系商为何稳定。

</div>

<div data-mb-exercise="ct-45-12">

**练习 45.12.** 定义 allegory。

</div>

<div data-mb-exercise="ct-45-13">

**练习 45.13.** 描述关系的反向 $R^\circ$。

</div>

<div data-mb-exercise="ct-45-14">

**练习 45.14.** 用关系复合解释 regular 公式 $\exists y(R(x,y)\wedge S(y,z))$。

</div>

<div data-mb-exercise="ct-45-15">

**练习 45.15.** 证明对角关系是关系复合的单位。

</div>

<div data-mb-exercise="ct-45-16">

**练习 45.16.** 将关系复合的两种括号次序写成 regular 公式，并说明两者等价。

</div>
