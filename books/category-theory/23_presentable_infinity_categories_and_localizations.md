# 第二十三章：可表现 $\infty$-范畴、可达局部化与 $\operatorname{Pr}^L$

预层的可表对象使映射空间变成逐点求值，因此可以直接检查紧性。利用这个例子，第十二章的滤过生成可以推广到 $\infty$-范畴。第二步是用反射伴随识别局部对象，并分别计算其中的极限和余极限。高阶 topos 与稳定局部化是这两步合在一起的应用。计算局部对象中的余极限时，可先记下它在原范畴中的值，再跟踪反射函子在哪一步作用。

## 23.1 预层 $\infty$-范畴与 Yoneda

**定义 23.1.** 设 $C$ 为小 $\infty$-范畴。其空间值预层 $\infty$-范畴定义为

$$
\mathcal P(C)=\operatorname{Fun}(C^{op},\mathcal S).
$$

Yoneda 嵌入写作

$$
j:C\to\mathcal P(C),\qquad x\mapsto\operatorname{Map}_C(-,x).
$$

**外部输入定理 23.2（$\infty$-Yoneda）.** 对任意 $F\in\mathcal P(C)$ 与 $x\in C$，存在自然等价

$$
\operatorname{Map}_{\mathcal P(C)}(j(x),F)\simeq F(x).
$$

这个比较把自然变换送到它在 $\operatorname{id}_x$ 上的值。取 $F=j(y)$ 便得到 $j$ 全忠实。[Lurie, Kerodon, 高阶 Yoneda 引理](https://kerodon.net/tag/03NJ)

例如 $C=N([1])$ 时，预层是一条空间态射 $F(1)\to F(0)$。两个可表预层分别是 $\varnothing\to *$ 和 $*\to *$。上述等价从它们分别读出 $F(0)$ 和 $F(1)$，正好说明可表对象怎样作逐点测试。

**命题 23.3.** $\mathcal P(C)$ 的小极限和小余极限逐点计算。

**证明.** 写 $\Delta_K:\mathcal S\to\operatorname{Fun}(K,\mathcal S)$ 为常值图形函子。$\mathcal S$ 有所有小余极限，故 $\Delta_K$ 有左伴随 $\operatorname{colim}_K$。把这对伴随的函子、单位、余单位和三角同伦分别同 $\operatorname{Fun}(C^{op},-)$ 复合，得到一对伴随。把其右侧用指数律

$$
\operatorname{Fun}(C^{op},\operatorname{Fun}(K,\mathcal S))
\simeq \operatorname{Fun}(K,\mathcal P(C))
$$

识别，右伴随就是 $\mathcal P(C)$ 上的常值图形函子。于是左伴随给出 $\mathcal P(C)$ 的余极限。对图形 $D:K\to\mathcal P(C)$ 及对象 $c\in C$，由这个构造，

$$
(\operatorname{colim}_K D)(c)\simeq
\operatorname*{colim}_{k\in K}D(k)(c).
$$

对右伴随 $\lim_K$ 应用同一个构造即得极限情形。一般函子 $\infty$-范畴的逐点判别也可见下列出处。$\square$ [Lurie, Kerodon, §7.1.8](https://kerodon.net/tag/02X8)

## 23.2 紧对象、可达性与 Ind 完备化

**定义 23.4.** 固定一个小的无穷正则基数 $\kappa$。若对每个非退化单纯形数少于 $\kappa$ 的单纯集 $K$，任意图形 $K\to I$ 都能延拓至加终顶点的锥 $K\star\Delta^0\to I$，则称 $\infty$-范畴 $I$ 为 $\kappa$-滤过。设 $C$ 有小的 $\kappa$-滤过余极限。对象 $x\in C$ 称为 $\kappa$-紧，若

$$
\operatorname{Map}_C(x,-):C\to\mathcal S
$$

保持小的 $\kappa$-滤过余极限。取 $\kappa=\omega$ 得通常的紧性。

**命题 23.5.** 对小 $\infty$-范畴 $C$，每个可表预层 $j(c)$ 是 $\mathcal P(C)$ 中的紧对象。

**证明.** 对任意小图形 $F:I\to\mathcal P(C)$，Yoneda 与逐点计算给出自然等价

$$
\operatorname{Map}_{\mathcal P(C)}(j(c),\operatorname*{colim}_I F)
\simeq(\operatorname*{colim}_I F)(c)
\simeq\operatorname*{colim}_{i\in I}\operatorname{Map}_{\mathcal P(C)}(j(c),F(i)).
$$

这尤其适用于小滤过图形，所以 $j(c)$ 紧。$\square$

**定义 23.6.** $\infty$-范畴 $C$ 称为 $\kappa$-可达，若：

1. $C$ 有 $\kappa$-滤过余极限；
2. 存在一个由 $\kappa$-紧对象组成的小全子范畴 $C_0$。
3. 每个对象都是 $C_0$ 中对象的小 $\kappa$-滤过余极限。

若对某个正则基数 $\kappa$ 成立，则称 $C$ 可达。

**定义 23.7.** 小 $\infty$-范畴 $C$ 的 $\operatorname{Ind}_\kappa$-完备化记为

$$
\operatorname{Ind}_\kappa(C)\subseteq\mathcal P(C),
$$

是由可表预层在 $\mathcal P(C)$ 中经 $\kappa$-滤过余极限生成的全子 $\infty$-范畴。

**外部输入定理 23.8.** 局部小 $\infty$-范畴 $D$ 是 $\kappa$-可达，当且仅当存在小 $\infty$-范畴 $C$，使 $D\simeq\operatorname{Ind}_\kappa(C)$。若 $D$ 是 $\kappa$-可达的，可取 $C$ 为 $D$ 中 $\kappa$-紧对象全子范畴的一个小模型。该定理是第十二章 Ind 刻画的 $\infty$-范畴版本。[Lurie, HTT, 命题 5.4.2.2](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=443)

## 23.3 Presentable $\infty$-categories

**定义 23.9.** $\infty$-范畴 $C$ 称为可表现（presentable），若它可达并且有所有小余极限。

**例子 23.10.** $\mathcal S$、$\mathcal P(C)$、$\operatorname{Sh}_\infty(\mathcal C,J)$、$\mathbf{Sp}$、以及环谱 $R$ 的模范畴 $\operatorname{Mod}_R$ 都是 presentable $\infty$-categories。

其中 $\operatorname{Sh}_\infty(\mathcal C,J)$ 是 $\mathcal P(\mathcal C)$ 的 left exact accessible localization；$\mathbf{Sp}$ 可由 pointed spaces 稳定化得到；$\operatorname{Mod}_R$ 是高阶代数中代数对象的模范畴。

**外部输入定理 23.11（presentable $\infty$-范畴伴随函子定理）.** 若 $C,D$ 是 presentable $\infty$-categories，则函子

$$
F:C\to D
$$

是左伴随，当且仅当它保持所有小余极限。等价地，$F$ 有右伴随当且仅当 $F$ 保持小余极限。

同样，$G:D\to C$ 是右伴随，当且仅当它保持小极限并且可达。这里可达是指保持某个无穷正则基数所对应的小滤过余极限。[Lurie, HTT, 推论 5.5.2.9](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

**命题 23.12.** 若 $F:C\to D$ 是 presentable $\infty$-categories 之间的左伴随，则 $F$ 保持所有 $\kappa$-滤过余极限。

**证明.** 左伴随保持所有小余极限。$\kappa$-滤过余极限是小余极限的一类，因此 $F$ 保持它们。$\square$

## 23.4 可达局部化与局部对象

**定义 23.13.** 设 $C$ 为 $\infty$-范畴。局部化函子由函子

$$
L:C\to C
$$

和自然变换 $\eta:\operatorname{id}_C\to L$ 组成，满足 $L\eta$ 与 $\eta L$ 都是等价。对象 $X$ 若满足 $\eta_X:X\to LX$ 为等价，则称为 $L$-局部对象。$L$-局部对象组成全子范畴 $C_L\subseteq C$。

**命题 23.14.** $C_L\hookrightarrow C$ 有左伴随，左伴随由 $L$ 给出。

**证明.** 对局部对象 $Y$，需证明

$$
\operatorname{Map}_{C_L}(LX,Y)\simeq\operatorname{Map}_C(X,Y)
$$

自然成立。局部化公理直接保证 $\eta_{LX}$ 是等价，故 $LX$ 已局部。考虑预复合 $\eta_X$ 的映射

$$
\operatorname{Map}_C(LX,Y)\to\operatorname{Map}_C(X,Y).
$$

反向取 $f:X\to Y$ 到 $\eta_Y^{-1}\circ Lf$。由 $\eta$ 的自然性，先反向再预复合得到与恒等同伦的映射。若先预复合再反向，则将 $g:LX\to Y$ 送到 $g\circ\eta_{LX}^{-1}\circ L\eta_X$。这个等式同样由 $\eta$ 的自然性得到，右边是在定义域 $LX$ 上预复合一个等价。两种复合均为等价，所需预复合映射便是等价。它对 $X,Y$ 自然，给出所述反射伴随。$\square$

**定义 23.15.** 若 $C$ presentable，且局部化 $L:C\to C$ 是可达函子，则称 $C_L$ 为 $C$ 的 accessible localization。

**外部输入定理 23.16.** 可表现 $\infty$-范畴的可达局部化仍可表现。反过来，每个可表现 $\infty$-范畴都是某个小 $\infty$-范畴 $C$ 的预层 $\infty$-范畴 $\mathcal P(C)$ 的可达局部化。[Lurie, HTT, 定理 5.5.1.1 与命题 5.5.4.15](https://www.math.ias.edu/~lurie/papers/HTT.pdf)

**定义 23.17.** 给定一族态射 $S$，对象 $Z$ 称为 $S$-局部，若对每个 $f:A\to B$ 属于 $S$，诱导映射

$$
\operatorname{Map}_C(B,Z)\to\operatorname{Map}_C(A,Z)
$$

是等价。若存在局部化 $L$ 使局部对象正是 $S$-局部对象，则称 $L$ 为 $S$ 的 Bousfield localization。若 $C$ 可表现而 $S$ 是一小集态射，该局部化存在且可达。[Lurie, HTT, 命题 5.5.4.15](https://www.math.ias.edu/~lurie/papers/HTT.pdf)

**例子 23.18.** 层化是关于覆盖筛包含 $R\hookrightarrow y(U)$ 的局部化。在空间中，取 $S$ 只含 $S^1\to *$。局部条件是常值环路映射 $Z\to\operatorname{Map}_{\mathcal S}(S^1,Z)$ 为等价。基点评价 $\operatorname{Map}_{\mathcal S}(S^1,Z)\to Z$ 的纤维是 $\Omega_zZ$，且它有这个常值截面。因而局部条件等价于每个 $\Omega_zZ$ 可缩，正好刻画 $0$-截断对象。局部化就是取连通分支，再视为离散空间。下节用这个反射比较两处的余极限。

## 23.5 局部等价与反射子范畴

**定义 23.26.** 设 $L:C\to C$ 为局部化。态射 $f:X\to Y$ 称为 $L$-等价，若

$$
Lf:LX\to LY
$$

是等价。

**命题 23.27（局部等价的映射空间判别）.** 态射 $f:X\to Y$ 是 $L$-等价，当且仅当对每个 $L$-局部对象 $Z$，预复合诱导

$$
\operatorname{Map}_C(Y,Z)\to\operatorname{Map}_C(X,Z)
$$

是等价。

**证明.** 因为 $Z$ 局部，反射伴随给出自然等价

$$
\operatorname{Map}_C(Y,Z)\simeq\operatorname{Map}_C(LY,Z),
\qquad
\operatorname{Map}_C(X,Z)\simeq\operatorname{Map}_C(LX,Z).
$$

在这些等价下，预复合 $f$ 对应预复合 $Lf$。若 $Lf$ 是等价，则所有映射空间上的预复合都是等价。反过来，取 $Z=LX$ 得到 $r:LY\to LX$ 满足 $rLf\simeq\operatorname{id}_{LX}$。取 $Z=LY$，由于 $Lfr$ 和 $\operatorname{id}_{LY}$ 预复合 $Lf$ 后同伦，映射空间等价推出两者本身同伦。因此 $Lf$ 是等价。$\square$

**命题 23.28.** 若 $C$ 有小极限，则局部对象全子范畴 $C_L$ 的小极限由 $C$ 中的小极限计算。

**证明.** 设 $D:K\to C_L$ 为图形，令 $M=\lim_K D$ 在 $C$ 中计算。对任意对象 $X\in C$，

$$
\operatorname{Map}_C(X,M)
\simeq
\lim_{k\in K}\operatorname{Map}_C(X,D_k).
$$

由于每个 $D_k$ 局部，由单位 $\eta_X$ 诱导的比较

$$
\operatorname{Map}_C(LX,D_k)\longrightarrow\operatorname{Map}_C(X,D_k)
$$

由反射伴随为等价。取极限可得

$$
\operatorname{Map}_C(LX,M)\longrightarrow
\operatorname{Map}_C(X,M)
$$

为等价。令 $X=M$，恒等态射可提升为 $r:LM\to M$，满足 $r\eta_M\simeq\operatorname{id}_M$。由于 $LM$ 局部，反射伴随也使 $\operatorname{Map}_C(LM,LM)\to\operatorname{Map}_C(M,LM)$ 为等价。$\eta_Mr$ 与 $\operatorname{id}_{LM}$ 在这个映射下同伦，因此它们同伦。故 $\eta_M$ 是等价，$M$ 留在 $C_L$ 中。全忠实性给出 $C_L$ 中的极限泛性质。$\square$

**推论 23.29.** 对可达局部化，记 $q:C\rightleftarrows C_L:i$ 为反射伴随，$L=iq$。包含 $i$ 保持并创建小极限，反射 $q$ 保持小余极限。

**证明.** 命题 23.28 说明在 $C$ 中算出的局部图形极限本身仍局部。余极限则在伴随 $q\dashv i$ 下由 $q$ 保持，计算结果属于 $C_L$。$\square$

例如将空间反射到离散空间，$q$ 取连通分支集，$i$ 把集合看成离散空间。取离散两点 $S^0$ 到单点的两条映射。在 $C=\mathcal S$ 中，推出 $*\amalg_{S^0}*$ 可用两个区间共用两个端点来实现，所以是圆周 $S^1$。在 $C_L$ 中，同一图形的推出是 $\pi_0 S^1=*$。这个计算给出先在 $C$ 做余极限、再用 $q$ 反射的例子。

## 23.6 左正合局部化与稳定局部化

**定义 23.19.** Presentable $\infty$-category $C$ 的局部化 $L:C\to C$ 称为 left exact，若 $L$ 保持有限极限。

**命题 23.20.** 若 $L:\mathcal P(C)\to\mathcal P(C)$ 是 left exact accessible localization，则局部对象全子范畴 $\mathcal P(C)_L$ 是 $\infty$-topos。

**证明.** 由定义 21.6，$\infty$-topos 等价地是 spaces 预层 $\infty$-范畴的 left exact accessible localization。$\mathcal P(C)$ 正是 $C$ 上的 spaces 预层 $\infty$-范畴，故结论直接由定义得到。$\square$

**定义 23.21.** 若 $C$ 是稳定 presentable $\infty$-category，局部化 $L:C\to C$ 称为 exact localization，若它是正合函子，即保持有限极限和有限余极限。

**命题 23.22.** 稳定 presentable $\infty$-category 中，保持有限余极限的局部化自动保持有限极限；因此 exact localization 可用保持有限余极限判别。

**证明.** 保持有限余极限包含保持初对象，而稳定范畴的初对象是零对象。对正合判别命题 20.AA 应用这两个保持性，便知 $L$ 保持有限极限。$\square$

## 23.7 $\operatorname{Pr}^L$ 与 $\operatorname{Pr}^R$

**定义 23.23.** $\operatorname{Pr}^L$ 表示 presentable $\infty$-categories 与保持小余极限的函子组成的 $\infty$-范畴。$\operatorname{Pr}^R$ 表示 presentable $\infty$-categories 与右伴随函子组成的 $\infty$-范畴。

由外部输入定理 23.11，$\operatorname{Pr}^L$ 中的态射正是左伴随，$\operatorname{Pr}^R$ 中的态射正是右伴随。

**外部输入定理 23.24.** 取右伴随给出等价

$$
(\operatorname{Pr}^L)^{op}\simeq\operatorname{Pr}^R.
$$

此外，$\operatorname{Pr}^L$ 有闭对称幺半结构。其张量积通过在每个变量上分别保持小余极限的函子刻画：

$$
\operatorname{Fun}^L(C\otimes D,E)
\simeq
\operatorname{Fun}^{L,L}(C\times D,E).
$$

右侧是 $\operatorname{Fun}(C\times D,E)$ 中由这类分别保持小余极限的函子组成的全子范畴。

**例子 23.25.** 若 $C$ 是 presentable 幺半 $\infty$-category 且张量积分别保持余极限，则对 $E_1$-代数 $A\in C$，模范畴 $\operatorname{LMod}_A(C)$ 仍是 presentable。该结论是第二十二章模 $\infty$-范畴存在性定理的环境。

## 练习

[查看本章题解](SOLUTIONS.md#第二十三章)

<div data-mb-exercise="ct-23-1">

**练习 23.1.** 用 $\infty$-Yoneda 证明 $j:C\to\mathcal P(C)$ 全忠实。

</div>

<div data-mb-exercise="ct-23-2">

**练习 23.2.** 证明 $\mathcal P(C)$ 的终对象逐点为 $\mathcal S$ 的终对象。

</div>

<div data-mb-exercise="ct-23-3">

**练习 23.3.** 解释为什么可表预层 $j(c)$ 是紧对象。

</div>

<div data-mb-exercise="ct-23-4">

**练习 23.4.** 比较第十二章的 $\kappa$-紧对象与定义 23.4。

</div>

<div data-mb-exercise="ct-23-5">

**练习 23.5.** 写出 $\operatorname{Ind}_\kappa(C)$ 在 $\mathcal P(C)$ 中的生成方式。

</div>

<div data-mb-exercise="ct-23-6">

**练习 23.6.** 说明 $\mathcal S$ 为什么是 presentable $\infty$-category。

</div>

<div data-mb-exercise="ct-23-7">

**练习 23.7.** 用定理 23.11 判断保持小余极限的函子 $F:C\to D$ 是否有右伴随。

</div>

<div data-mb-exercise="ct-23-8">

**练习 23.8.** 对局部化 $L$，证明若 $X$ 局部，则 $LX$ 局部。

</div>

<div data-mb-exercise="ct-23-9">

**练习 23.9.** 写出 $S$-局部对象的定义，并说明它是映射空间条件。

</div>

<div data-mb-exercise="ct-23-10">

**练习 23.10.** 解释 sheaf 化为什么可看成 Bousfield localization。

</div>

<div data-mb-exercise="ct-23-11">

**练习 23.11.** 说明 left exact localization 与 $\infty$-topos 的关系。

</div>

<div data-mb-exercise="ct-23-12">

**练习 23.12.** 在稳定 $\infty$-范畴中，为什么有限余极限能控制有限极限？

</div>

<div data-mb-exercise="ct-23-13">

**练习 23.13.** 写出 $\operatorname{Pr}^L$ 和 $\operatorname{Pr}^R$ 的对象与态射。

</div>

<div data-mb-exercise="ct-23-14">

**练习 23.14.** 解释 $(\operatorname{Pr}^L)^{op}\simeq\operatorname{Pr}^R$ 的含义。

</div>

<div data-mb-exercise="ct-23-15">

**练习 23.15.** 说明 $\operatorname{Pr}^L$ 的张量积泛性质。

</div>

<div data-mb-exercise="ct-23-16">

**练习 23.16.** 解释为什么第二十二章中要求张量积分别保持余极限。

</div>

<div data-mb-exercise="ct-23-17">

**练习 23.17.** 证明若 $f$ 是等价，则它是任意局部化 $L$ 的 $L$-等价。

</div>

<div data-mb-exercise="ct-23-18">

**练习 23.18.** 用命题 23.27 说明 $S$-局部化中的局部等价可由所有 $S$-局部对象检测。

</div>

<div data-mb-exercise="ct-23-19">

**练习 23.19.** 证明两个局部对象的乘积仍是局部对象。

</div>
