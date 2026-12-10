# 第五十三章：$\infty$-Cosmos 与模型无关的高阶范畴论

第十五章用单位、余单位和三角恒等式表示伴随，第十八章用映射空间表示它。$\infty$-cosmos 的同伦 $2$-范畴组织前一种数据，逗号对象给出后一种数据的富范畴版本。本章通过构造逗号对象所用的拉回，检查这两种描述依赖哪些模型结构。先在普通范畴的例子中固定逗号对象的两个端点，算出其上的 Hom 集，再辨认高阶模型里替代它的映射空间。

## 53.1 $\infty$-Cosmos 的对象

**定义 53.1.** 一个 $\infty$-cosmos 是映射对象均为 quasi-category 的单纯富范畴 $\mathcal K$，配有一类称为 isofibrations 的态射，满足下列公理。

1. 在单纯富范畴意义下，存在终对象、小积、isofibration 沿任意态射的拉回、由 isofibration 组成的可数塔的极限，以及由小单纯集给出的余张量。
2. Isofibrations 包含同构和所有到终对象的态射，并对复合、小积、拉回、可数塔的逆极限和沿单纯集单态的 Leibniz 余张量封闭。具体地，若 $g:E\to B$ 是 isofibration，$i:U\hookrightarrow V$ 是单态，则诱导映射 $E^V\to E^U\times_{B^U}B^V$ 仍是 isofibration。
3. 若 $g:E\to B$ 是 isofibration，则对任意 $X\in\mathcal K$，后合成给出 quasi-categories 的 isofibration $\operatorname{map}_{\mathcal K}(X,E)\to\operatorname{map}_{\mathcal K}(X,B)$。

见 [Riehl–Verity，《Elements of $\infty$-Category Theory》，Definition 1.2.1](https://emilyriehl.github.io/files/elements.pdf)。

**外部输入定理 53.2.** Quasi-categories、完全 Segal 空间以及自然标记的 quasi-categories 都有相应的 $\infty$-cosmos 结构。在 quasi-category 的 cosmos 中，$\operatorname{map}_{\mathcal K}(A,B)=\operatorname{Fun}(A,B)$，所以这个富映射对象本身可以含有不可逆的自然变换。其最大 Kan 子复形只保留自然等价。其他模型要用相应的富映射对象与指定的 isofibrations。[Riehl–Verity, *Elements of $\infty$-Category Theory*, §1.2 与附录 E](https://emilyriehl.github.io/files/elements.pdf)

**定义 53.3.** $\infty$-cosmos 中的对象称为 $\infty$-categories，映射对象记作

$$
\operatorname{map}_{\mathcal K}(A,B).
$$

## 53.2 Homotopy 2-category

**定义 53.4.** $\infty$-cosmos $\mathcal K$ 的 homotopy 2-category $\mathcal K_2$ 有同样对象，Hom category 为

$$
\mathcal K_2(A,B)=h\operatorname{map}_{\mathcal K}(A,B).
$$

**命题 53.5.** 若 $\operatorname{map}_{\mathcal K}(A,B)$ 是 quasi-category，则 $h\operatorname{map}_{\mathcal K}(A,B)$ 是普通范畴。

**证明.** 在 $\operatorname{map}_{\mathcal K}(A,B)$ 上应用定理 18.2。富复合是单纯集映射，并且 $h$ 保持有限积，因为两分量各自的边同伦与复合逐项计算。因此这些同伦范畴组成一个严格 $2$-范畴。$\square$

## 53.3 等价与 Isofibration

**定义 53.6.** $\infty$-cosmos 中态射 $f:A\to B$ 称为 equivalence，若对每个 $X$，后合成 $\operatorname{map}_{\mathcal K}(X,A)\to\operatorname{map}_{\mathcal K}(X,B)$ 是 quasi-categories 的等价。由 [Riehl–Verity，Lemma 1.2.15](https://emilyriehl.github.io/files/elements.pdf)，这也等价于 $f$ 在 $\mathcal K_2$ 中为等价。

**约定 53.7.** Isofibration 指定义 53.1 中指定的态射类。对 quasi-category 模型，这类态射是满足等价提升条件的 inner fibrations。在一般 $\mathcal K$ 中，提升性质可在各 $\operatorname{map}_{\mathcal K}(X,-)$ 上使用。

**命题 53.8.** Isofibration 的 pullback 仍为 isofibration。

**证明.** 这是 $\infty$-cosmos 公理之一。它确保 slice、comma object 和变基构造保持在允许的 fibrational 类中。$\square$

## 53.4 伴随

**定义 53.9.** $\infty$-cosmos 中的 adjunction 是 homotopy 2-category $\mathcal K_2$ 中的 adjunction，即 1-态射

$$
f:A\rightleftarrows B:u
$$

配单位和余单位 2-态射，满足三角恒等式。

**外部输入定理 53.10.** 在任意 $\infty$-cosmos 中，$f:A\to B$ 与 $u:B\to A$ 的伴随给出 $A\times B$ 上的逗号对象等价 $f\downarrow B\simeq A\downarrow u$。在 quasi-category 模型中，这个比较等价于第十八章的自然等价 $\operatorname{Map}_B(fa,b)\simeq\operatorname{Map}_A(a,ub)$，从而也可反过来刻画伴随。[Riehl–Verity, *Elements of $\infty$-Category Theory*, §4.1 与附录 F.1](https://emilyriehl.github.io/files/elements.pdf)

在 $(a,b)$ 处，比较把 $\phi:fa\to b$ 送到 $u(\phi)\eta_a$，反向把 $\psi:a\to ub$ 送到 $\varepsilon_b f(\psi)$。自然性和三角恒等式使这两步在映射空间层面互逆。在普通范畴中同一公式就是伴随的 Hom 集双射。

**命题 53.11.** 在 quasi-category 模型中，设 $f:A\rightleftarrows B:u$ 是伴随，且 $f\dashv u$。若 $D:J\to A$ 有 colimit $c$，则 $fc$ 是 $fD$ 的 colimit。

**证明.** 对每个 $y\in B$，伴随与 colimit 的映射空间刻画给出

$$
\operatorname{Map}_B(fc,y)
\simeq
\operatorname{Map}_A(c,uy)
\simeq
\lim_{j\in J^{op}}\operatorname{Map}_A(Dj,uy)
\simeq
\lim_{j\in J^{op}}\operatorname{Map}_B(fDj,y).
$$

这正是 $fc$ 的 colimit 泛性质。若只在 Hom categories $\mathcal K_2(-,-)$ 中写普通集合式同构，会丢失映射空间层的高阶相干；这里的等价发生在 spaces 中。$\square$

## 53.5 Modules 与 weighted limits

**定义 53.12.** 沿用第二十四章的方差，module $M:A\nrightarrow B$ 由 isofibration $M\to A\times B$ 给出。它在 $B$ 上的切片内是 Cartesian fibration，对应 $A$ 的反变性。在 $A$ 上的切片内是 cocartesian fibration，对应 $B$ 的协变性。它作为 $\mathcal K/(A\times B)$ 中的对象还应当是群胚性的，即从该切片中任意对象映入它所得的映射 quasi-category 为 Kan complex。这是 [Riehl–Verity，《Kan extensions and the calculus of modules for $\infty$-categories》，Definition 3.1.1](https://arxiv.org/abs/1507.01460) 中两端按本书方差排列后的写法。

**外部输入定理 53.13.** 在任意 $\infty$-cosmos 中，modules 给出可讨论点态 Kan 延拓的虚双范畴结构。小的柔性权（flexible weights）所加权的富极限总存在，并由保持公理中指定极限的 cosmos 函子保留。柔性权可由边界包含张量可表权后逐次附着得到。模块是否存在复合与所讨论的点态 Kan 延拓是否存在，仍须各自检验表示性。[Riehl–Verity, *Elements of $\infty$-Category Theory*, 命题 6.2.8 与第八章](https://emilyriehl.github.io/files/elements.pdf)

给定小单纯富指标范畴 $\mathcal J$、图形 $D:\mathcal J\to\mathcal K$ 和权 $W:\mathcal J\to\mathbf{sSet}$，该富极限 $L$ 的条件是对每个 $X$，$\operatorname{map}_{\mathcal K}(X,L)$ 自然同构于从 $W$ 到 $\operatorname{map}_{\mathcal K}(X,D-)$ 的富自然变换单纯集。这里的同构是富极限的定义，所表示的高阶泛性质依赖权的选取。

**命题 53.14.** Representable module 由态射 $f:A\to B$ 诱导。

**证明.** 终态射 $B\to1$ 与单态 $\partial\Delta^1\hookrightarrow\Delta^1$ 的 Leibniz 余张量是取端点的 isofibration $B^{\Delta^1}\to B\times B$。沿 $f\times\operatorname{id}_B:A\times B\to B\times B$ 拉回便得到逗号对象 $f\downarrow B$。箭头对象是恒等函子表示的 module，沿两个分量上的函子变基保留定义 53.12 的两个提升性质和群胚性。因此 $f\downarrow B$ 表示所求 module。在 quasi-category 模型中，其 $(a,b)$ 处的纤维等价于 $\operatorname{Map}_B(fa,b)$。$\square$ [Riehl–Verity, *Elements of $\infty$-Category Theory*, §§3.4、7.2](https://emilyriehl.github.io/files/elements.pdf)

## 53.6 模型无关性的意义

**命题 53.15.** 设 $F:\mathcal K\to\mathcal L$ 是保持定义 53.1 中指定结构的单纯富函子，在对象上本质满，且在各映射 quasi-category 上给出等价。则 $F$ 在同伦 $2$-范畴上给出双等价，保留并反映给定的单位、余单位所构成的伴随。

**证明.** 取同伦范畴后，映射 quasi-category 的等价变为 Hom 范畴的等价；加上对象本质满，便得到双等价。$2$-函子保持单位、余单位和复合，因此保持三角恒等式。每个 Hom 函子又忠实，故若两条三角恒等式在目标中成立，它们在源中也成立。对模块与点态 Kan 延拓的模型不变性，进一步使用虚双范畴层面的比较。$\square$ [Riehl–Verity, *Elements of $\infty$-Category Theory*, §11.3](https://emilyriehl.github.io/files/elements.pdf)

**命题 53.16.** $\infty$-cosmos 中的 equivalences 满足 $2$-out-of-$3$。

**证明.** 按定义，$f$ 是 equivalence 当且仅当它在 homotopy 2-category $\mathcal K_2$ 中为等价。任意 2-category 中的等价 1-态射满足 $2$-out-of-$3$：若 $f,g$ 为等价，则 $gf$ 的拟逆由拟逆反向复合给出；若 $gf$ 与 $f$ 为等价，则 $g\simeq (gf)f^{-1}$ 为等价；另一种情形同理。因此 $\mathcal K$ 中 equivalences 也满足 $2$-out-of-$3$。$\square$

## 53.7 同一逗号对象的两个读法

取普通函子 $f:A\to B$，在 quasi-category 模型中用其 nerve。此时 $f\downarrow B$ 的对象为 $(a,b,fa\to b)$，态射正是让相应方块交换的两条边，固定 $(a,b)$ 后得到离散集合 $B(fa,b)$。一般模型仍可先取箭头对象再沿两个端点拉回，所得纤维由映射空间代替 Hom 集。这把第二十四章的可表示 profunctor 与定义 53.12 的 module 连起来。

## 练习

[查看本章题解](SOLUTIONS.md#第五十三章)

<div data-mb-exercise="ct-53-1">

**练习 53.1.** 定义 $\infty$-cosmos。

</div>

<div data-mb-exercise="ct-53-2">

**练习 53.2.** 举出 $\infty$-cosmos 的模型来源。

</div>

<div data-mb-exercise="ct-53-3">

**练习 53.3.** 定义 homotopy 2-category $\mathcal K_2$。

</div>

<div data-mb-exercise="ct-53-4">

**练习 53.4.** 证明 quasi-category 的同伦范畴是普通范畴。

</div>

<div data-mb-exercise="ct-53-5">

**练习 53.5.** 定义 $\infty$-cosmos 中的 equivalence。

</div>

<div data-mb-exercise="ct-53-6">

**练习 53.6.** 定义 isofibration。

</div>

<div data-mb-exercise="ct-53-7">

**练习 53.7.** 说明 isofibration pullback 稳定。

</div>

<div data-mb-exercise="ct-53-8">

**练习 53.8.** 定义 $\infty$-cosmos 中的 adjunction。

</div>

<div data-mb-exercise="ct-53-9">

**练习 53.9.** 证明左伴随保持表示性 colimit。

</div>

<div data-mb-exercise="ct-53-10">

**练习 53.10.** 定义 module/profunctor。

</div>

<div data-mb-exercise="ct-53-11">

**练习 53.11.** 说明态射如何诱导 representable module。

</div>

<div data-mb-exercise="ct-53-12">

**练习 53.12.** 解释 $\infty$-cosmos 的模型无关意义。

</div>

<div data-mb-exercise="ct-53-13">

**练习 53.13.** 证明 $\infty$-cosmos 中 equivalences 满足 $2$-out-of-$3$。

</div>
