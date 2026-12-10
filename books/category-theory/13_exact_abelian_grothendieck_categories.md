# 第十三章：正则、Barr 正合、阿贝尔和 Grothendieck 范畴

在模范畴里，短正合列可以用核与余核刻画。在群范畴里，正规子群也给出商，商映射的核偶记录哪些元素被识别。本章先用双积和零态射建立阿贝尔范畴的计算，再用核偶把取商的论证推广到群等例子。Grothendieck 范畴额外要求滤过余极限正合，并有生成元。所需的极限与生成元见 [第三章](03_limits_and_colimits.md)和[第五章](05_representables_density_generators.md)。

## 13.1 零对象、核与余核

**定义 13.1.** 范畴 $\mathcal C$ 的零对象是既始又终的对象，记作 $0$。若 $\mathcal C$ 有零对象，则任意 $X,Y$ 之间有零态射

$$
0_{X,Y}:X\to 0\to Y.
$$

**定义 13.2.** 在有零对象的范畴中，态射 $f:X\to Y$ 的核是等化子

$$
\ker(f)\to X
$$

等化 $f$ 与零态射 $0_{X,Y}$。余核是对偶概念，即 $f$ 与零态射的余等化子

$$
Y\to\operatorname{coker}(f).
$$

## 13.2 加性与阿贝尔范畴

**定义 13.3.** 范畴 $\mathcal A$ 称为预加性范畴，若每个 Hom 集是阿贝尔群且复合双线性。若它还有有限双积（biproduct），则称为加性范畴。双积是同一对象上的相容积与余积结构。对于二元双积，其包含 $i_j$ 和投影 $p_j$ 满足 $p_j i_j=\operatorname{id}$、$p_j i_k=0$（$j\ne k$）及 $i_1p_1+i_2p_2=\operatorname{id}$。空双积是零对象。

**定义 13.4.** 加性范畴 $\mathcal A$ 称为阿贝尔范畴，若：

1. 每个态射有核和余核；
2. 每个单态射是某个态射的核；
3. 每个满态射是某个态射的余核；
4. 对任意态射 $f$，典范态射
   $$
   \operatorname{coim}(f)\to\operatorname{im}(f)
   $$
   是同构。

这里 $\operatorname{coim}(f)$ 是核的余核，$\operatorname{im}(f)$ 是余核的核。设 $k$ 为 $f$ 的核，$q$ 为 $f$ 的余核。因为 $fk=0$，$f$ 经过 $p:A\to\operatorname{coker}(k)$ 分解为 $\bar f p$。由 $q\bar f p=qf=0$ 和 $p$ 的满性得 $q\bar f=0$，故 $\bar f$ 唯一经过 $\ker(q)\to B$ 分解。这给出第 4 条中的态射。

**例子 13.5.** $\mathbf{Ab}$、环 $R$ 上左模范畴 $R\text{-}\mathbf{Mod}$、以及小范畴上的阿贝尔群值函子范畴都是阿贝尔范畴。

对满足 $gf=0$ 的 $A\xrightarrow{f}B\xrightarrow{g}C$，由定义 13.4，$f$ 经余核 $A\to\operatorname{coim}(f)$ 与同构 $\operatorname{coim}(f)\cong\operatorname{im}(f)$ 分解。由于余核是满态射，像的包含 $\operatorname{im}(f)\to B$ 与 $g$ 的复合为零，故经 $\ker(g)\to B$ 分解。若该分解 $\operatorname{im}(f)\to\ker(g)$ 是同构，称这列在 $B$ 处正合。短正合列是两端为零、在其余三项都正合的列。

**命题 13.6.** 在阿贝尔范畴中，列

$$
0\to A\xrightarrow{f}B\xrightarrow{g}C\to0
$$

是短正合列，当且仅当 $f$ 是 $g$ 的核且 $g$ 是 $f$ 的余核。

**证明.** 在 $B$ 处正合意为 $\operatorname{im}(f)\to B$ 和 $\ker(g)\to B$ 代表同一个子对象。左端正合给出 $\ker(f)\cong0$，故 $f$ 为单态射。此时 $A\to\operatorname{coim}(f)$ 为同构，故 $f$ 本身是 $g$ 的核。右端正合给出 $\operatorname{im}(g)\to C$ 为同构，故 $g$ 为满态射。于是 $g$ 是 $\ker(g)\to B$ 的余核，而该核为 $f$。反过来，核 $f$ 为单态射、余核 $g$ 为满态射，分别给出两端的正合。由于 $f$ 为单态射，其像由自身表示，而 $f$ 是 $g$ 的核，所以中间也正合。$\square$

**定义 13.7.** 对阿贝尔范畴中的态射 $f:A\to B$，定义

$$
\operatorname{coim}(f)=\operatorname{coker}(\ker f),
\qquad
\operatorname{im}(f)=\ker(\operatorname{coker}f).
$$

阿贝尔范畴公理要求典范态射 $\operatorname{coim}(f)\to\operatorname{im}(f)$ 为同构。

**命题 13.8.** 在阿贝尔范畴中，态射 $f:A\to B$ 可分解为

$$
A\twoheadrightarrow\operatorname{im}(f)\hookrightarrow B,
$$

其中第一箭头为满态射，第二箭头为单态射。

**证明.** 由定义 13.7 和阿贝尔范畴公理，

$$
\operatorname{coim}(f)\cong\operatorname{im}(f).
$$

商映射 $A\to\operatorname{coim}(f)=\operatorname{coker}(\ker f)$ 是余核，故为满态射；包含 $\operatorname{im}(f)=\ker(\operatorname{coker}f)\to B$ 是核，故为单态射。典范态射使 $f$ 等于这两个态射的复合。$\square$

**定义 13.9.** 阿贝尔范畴之间的加性函子 $F:\mathcal A\to\mathcal B$ 若保持有限极限则称为左正合，若保持有限余极限则称为右正合，若两者都保持则称为正合。

加性函子保持零对象，因为 $\operatorname{id}_0=0$，也保持二元双积，因为包含与投影的双积等式只用到复合、零态射与相加。平行箭头 $u,v$ 的等化子即 $u-v$ 的核，而 $F(u-v)=F(u)-F(v)$。所以由定理 3.8，加性函子保持有限极限当且仅当保持核。对偶地，保持有限余极限当且仅当保持余核。左正合列 $0\to A\xrightarrow{f}B\xrightarrow{g}C$ 的条件就是 $f$ 为 $g$ 的核，右正合列用余核刻画。因此上述判别也可分别写成保持左、右正合列。

## 13.3 正则与 Barr 正合范畴

**定义 13.10.** 某对平行态射的余等化子称为正则上满（regular epimorphism，也称正规满态射）。有有限极限的范畴称为正则范畴（regular category），若每个态射都可分解为正则上满后接单态射，且正则上满在拉回下稳定。

**定义 13.11.** 在有有限极限的范畴中，内部等价关系是满足内部自反性、对称性和传递性的子对象 $R\hookrightarrow X\times X$。具体地，记其两条投影为 $r_1,r_2:R\rightrightarrows X$，要求对角态射 $X\to X\times X$ 经 $R$ 分解，交换两个坐标将 $R$ 映到自身，且从可复合关系对的拉回 $R\times_{r_2,X,r_1}R$ 到 $X\times X$ 的外侧投影 $(r_1p_1,r_2p_2)$ 经 $R$ 分解。

正则范畴称为 Barr 正合范畴，若每个内部等价关系都是有效的，即在投影到 $X$ 的两条腿下同构于某个态射 $f:X\to Y$ 的核偶 $X\times_Y X\rightrightarrows X$。

**例子 13.12.** $\mathbf{Set}$ 是 Barr 正合范畴。函数经过其像分解为满射后接包含，满射是其核偶的余等化子，且拉回后仍为满射。集合上的等价关系是到等价类集合的商映射的核偶。

**引理 13.A.** 如果 $p:X\to Y$ 是正则上满且有核偶，则 $p$ 是其核偶的余等化子。

**证明.** 取一对由 $p$ 余等化的平行态射 $r,s$，使 $p$ 为它们的余等化子。由于 $pr=ps$，二者组成从共同源到 $X\times_YX$ 的态射。任何等化核偶两条投影的态射都等化 $r,s$，因而唯一经 $p$ 分解。$\square$

**命题 13.B.** 每个阿贝尔范畴都是 Barr 正合范畴。

**证明.** 阿贝尔范畴有有限极限，且满态射是其核的余核，因而为正则上满。命题 13.8 给出所需分解。要核对拉回稳定性，取满态射 $p:X\to Y$ 和 $g:Z\to Y$。拉回 $P$ 是 $(p,-g):X\oplus Z\to Y$ 的核，后者为满态射，因为限制到 $X$ 给出 $p$。若 $h:Z\to T$ 消去 $P\to Z$，则 $h\operatorname{pr}_Z$ 消去这个核，故经 $(p,-g)$ 分解为 $u(p,-g)$。在 $X$ 上有 $up=0$，从而 $u=0$，故 $h=0$。用态射之差可得 $P\to Z$ 为满态射。

对内部等价关系 $R\hookrightarrow X\oplus X$，记投影为 $r_1,r_2$，对角分裂为 $d:X\to R$。设 $i:K\to R$ 是 $r_2$ 的核。因为 $r_2d=\operatorname{id}_X$，$\operatorname{id}_R-dr_2$ 经 $i$ 分解，给出 $[i,d]:K\oplus X\xrightarrow{\sim}R$ 的逆中的 $K$ 分量。令 $k=r_1i:K\hookrightarrow X$。它为单态射，因为 $(r_1,r_2)i=(k,0)$ 为单态射。在上述分解下，关系的两条腿合写为 $(u,x)\mapsto(k(u)+x,x)$。取 $q=\operatorname{coker}(k)$，则 $k$ 是 $q$ 的核。对任意测试对象 $T$，一对态射 $a,b:T\to X$ 满足 $qa=qb$，当且仅当 $a-b$ 唯一经 $k$ 分解。这恰给出到 $R\cong K\oplus X$ 的唯一态射，所以 $R\cong X\times_{\operatorname{coker}(k)}X$。$\square$

**例子 13.C（群的等价关系）.** 群同态经其像分解，满射由核商给出且拉回后仍为满射。群中的平行同态 $f,g:H\rightrightarrows G$ 的余等化子是对 $f(h)g(h)^{-1}$ 生成的正规子群取商，所以正则上满恰为满射。对群 $G$ 的内部等价关系 $R\le G\times G$，令 $N=\{g\in G\mid(g,1)\in R\}$。用对角元素 $(h,h)$ 共轭可知 $N$ 正规。将 $(g,h)$ 与 $(h^{-1},h^{-1})$ 相乘得 $(gh^{-1},1)$，故 $R$ 恰是 $G\to G/N$ 的核偶。因此 $\mathbf{Grp}$ 为 Barr 正合。双积的两条包含由投影与零态射确定。对 $C_2\times C_2$，这两条包含无法构成余积锥，因为把两个生成元分别送到 $S_3$ 中不交换的两个换位时，这两条态射无法延拓到积。故 $\mathbf{Grp}$ 缺少这样的双积。

若把“正则”省去，结论会改变。例如在幺半群范畴中，$\mathbb N\hookrightarrow\mathbb Z$ 是上满，因为任意从加法幺半群 $\mathbb Z$ 出发的同态由 $1$ 的像决定。这个包含是单态射，但它只有在为同构时才可能是正则上满。因为一个单态射若余等化两条态射，则那两条态射已相等，而恒等态射就是相等态射的余等化子。

## 13.4 Grothendieck 范畴

**定义 13.13.** Grothendieck 范畴是阿贝尔范畴 $\mathcal A$，满足：

1. $\mathcal A$ 有所有小余极限；
2. 滤过余极限正合，即满足 AB5；
3. $\mathcal A$ 有生成元。

AB3 要求所有小余积。在阿贝尔范畴中，用对象与箭头的余积再取余等化子即可得到所有小余极限。AB4 进一步要求小余积保持短正合列。

**例子 13.14.** 设 $R$ 为 $\mathcal U$-小的含幺环，$R\text{-}\mathbf{Mod}$ 表示含幺左 $R$-模范畴。它是 Grothendieck 范畴，由下一命题证明。小站点上的阿贝尔群值 sheaf 范畴也是 Grothendieck 范畴。[Stacks Project 的 Grothendieck 阿贝尔范畴例子](https://stacks.math.columbia.edu/tag/079Q)

**命题 13.15.** 对任意 $\mathcal U$-小含幺环 $R$，含幺左模范畴 $R\text{-}\mathbf{Mod}$ 是 Grothendieck 范畴。

**证明.** 模范畴是阿贝尔范畴，核为子模，余核为商模。它有任意小直和以及余等化子，平行同态 $f,g$ 的余等化子是 $\operatorname{coker}(f-g)$。用对象的直和和箭头的直和构造余等化子，便有任意小余极限。

对于滤过图形，底层集合的余极限可直接赋予模结构。两个元素的代表可移到同一个阶段再相加，由滤过性，改变代表或公共阶段后得到同一个余极限元素。标量乘法由代表诱导，模公理可移到公共阶段验证。集合余极限的泛映射保持这些运算，因为在每个阶段上它都是给定的模同态。因此这是模的余极限。模的核由底层集合取零点的原像构造，故引理 12.B 表明滤过余极限保持核。取余极限本身是左伴随（例子 6.7），所以也保持余核。由命题 13.6，滤过余极限保持短正合列，给出 AB5。

最后，$R$ 作为左 $R$-模是生成元：若 $f,g:M\rightrightarrows N$ 不同，取 $m\in M$ 使 $f(m)\ne g(m)$。由 $R\to M,\ r\mapsto rm$ 得到一个从生成元出发的态射检测 $f\ne g$。故 $R\text{-}\mathbf{Mod}$ 是 Grothendieck 范畴。$\square$

**外部输入定理 13.16（Gabriel–Popescu）.** 设 $\mathcal A$ 是 Grothendieck 范畴，$G$ 是生成元，并令 $R=\operatorname{End}_{\mathcal A}(G)$，乘法为复合。函子

$$
\mathcal A(G,-):\mathcal A\to\mathbf{Mod}\text{-}R
$$

全忠实且有正合左伴随。右 $R$-作用为 $u\cdot r=u\circ r$。因此 $\mathcal A$ 等价于右 $R$-模范畴的正合反射局部化，也可用左 $R^{\operatorname{op}}$-模表述。[Stacks Project 定理 19.14.3](https://stacks.math.columbia.edu/tag/0F5R)

## 13.5 判别式、稳定性与边界例子

**命题 13.17.** 在有零对象和核的范畴中，任意核态射都是单态射。对偶地，在有余核的范畴中，任意余核态射都是满态射。

**证明.** 核是 $f$ 与零态射的等化子。任意等化子都是单态射：若 $e:E\to X$ 是等化子且 $eu=ev$，则 $u$ 与 $v$ 都是从同一对象到 $E$ 的态射，其经 $e$ 后相等；由等化子的唯一性得 $u=v$。余核情形对偶。$\square$

**命题 13.18.** 在阿贝尔范畴中，态射 $f:A\to B$ 为单态射，当且仅当 $\ker f\cong0$；为满态射，当且仅当 $\operatorname{coker}f\cong0$。

**证明.** 若 $f$ 单，则 $0\to A$ 等化 $f$ 与零态射并满足核的泛性质，因此 $\ker f\cong0$。反过来，设 $\ker f=0$，且 $u,v:T\rightrightarrows A$ 满足 $fu=fv$。由于 Hom 集为阿贝尔群，$f(u-v)=0$。由核的泛性质，$u-v$ 唯一分解过 $\ker f=0$，故 $u-v=0$，即 $u=v$。所以 $f$ 为单态射。满态射判别为对偶命题。$\square$

**命题 13.19.** 正合函子 $F:\mathcal A\to\mathcal B$ 保持 image 与 coimage：对任意 $f:A\to B$，有自然同构

$$
F(\operatorname{im}f)\cong\operatorname{im}(Ff),
\qquad
F(\operatorname{coim}f)\cong\operatorname{coim}(Ff).
$$

**证明.** 正合函子保持核和余核。于是

$$
F(\operatorname{im}f)
=F(\ker(\operatorname{coker}f))
\cong
\ker(\operatorname{coker}(Ff))
=\operatorname{im}(Ff).
$$

coimage 的公式

$$
\operatorname{coim}f=\operatorname{coker}(\ker f)
$$

同理。$\square$

**例子 13.20（阿贝尔但非 Grothendieck）.** 有限阿贝尔群范畴 $\mathbf{Ab}_{\mathrm{fin}}$ 是阿贝尔范畴，因为有限直和、核、余核、像与余像均留在其中。若可数多个 $\mathbb Z/2$ 在 $\mathbf{Ab}_{\mathrm{fin}}$ 中有余积 $Q$，取目标 $\mathbb Z/2$，由余积泛性质有

$$
\mathbf{Ab}_{\mathrm{fin}}(Q,\mathbb Z/2)
\cong
\prod_{n\in\mathbb N}\mathbf{Ab}_{\mathrm{fin}}(\mathbb Z/2,\mathbb Z/2).
$$

左边是有限集合，右边是两个元素的集合的可数积，因而无限。这说明 $\mathbf{Ab}_{\mathrm{fin}}$ 缺少该小余积，因而不满足定义 13.13。

## 13.6 从核偶到有效下降

沿正则上满下降一个态射时，需要用核偶的余等化子唯一分解，正是引理 13.A。下降对象时还要实现由局部同构给出的内部等价关系，这一步使用 Barr 正合性。若只给出正则范畴，可先看怎样补入这些商。 [第五十一章](51_categorical_galois_theory_descent_and_effective_descent.md) · [第四十五章](45_exact_completions_relations_allegories_and_regular_logic.md)

## 练习

[查看本章题解](SOLUTIONS.md#第十三章)

<div data-mb-exercise="ct-13-1">

**练习 13.1.** 证明有零对象的范畴中零态射唯一。

</div>

<div data-mb-exercise="ct-13-2">

**练习 13.2.** 在 $\mathbf{Ab}$ 中写出群同态 $f:A\to B$ 的核和余核。

</div>

<div data-mb-exercise="ct-13-3">

**练习 13.3.** 证明加性范畴中的二元 biproduct 同时是积和余积。

</div>

<div data-mb-exercise="ct-13-4">

**练习 13.4.** 给出一个非阿贝尔的加性范畴例子。

</div>

<div data-mb-exercise="ct-13-5">

**练习 13.5.** 设阿贝尔范畴满足 AB5。将一族短正合列的余积写成按有限子集索引的滤过余极限，并由此证明 AB4。

</div>

<div data-mb-exercise="ct-13-6">

**练习 13.6.** 在 $\mathbf{Ab}$ 中计算 $\operatorname{coim}(f)$ 与 $\operatorname{im}(f)$，并说明二者为何同构。

</div>

<div data-mb-exercise="ct-13-7">

**练习 13.7.** 证明任意核态射都是单态射。

</div>

<div data-mb-exercise="ct-13-8">

**练习 13.8.** 说明正合函子为什么保持短正合列。

</div>

<div data-mb-exercise="ct-13-9">

**练习 13.9.** 证明 $R$ 作为左 $R$-模是 $R\text{-}\mathbf{Mod}$ 的生成元。

</div>

<div data-mb-exercise="ct-13-10">

**练习 13.10.** 解释 Gabriel-Popescu 定理中“局部化”为什么可看作从模范畴到 Grothendieck 范畴的表示。

</div>

<div data-mb-exercise="ct-13-11">

**练习 13.11.** 在群范畴中，取 $S_3$ 上由 $g\sim h$ 当且仅当 $g,h$ 的奇偶性相同给出的内部等价关系。求例子 13.C 中的 $N$ 和相应商群，算出核偶作为集合的元素数，并指出哪一个泛性质使商映射成为正则上满。

</div>

<div data-mb-exercise="ct-13-12">

**练习 13.12.** 在 $\mathbf{Ab}$ 中验证命题 13.18：群同态单当且仅当核为零，满当且仅当余核为零。

</div>

<div data-mb-exercise="ct-13-13">

**练习 13.13.** 证明正合函子保持 image。

</div>

<div data-mb-exercise="ct-13-14">

**练习 13.14.** 证明有限阿贝尔群范畴没有可数余积。

</div>
