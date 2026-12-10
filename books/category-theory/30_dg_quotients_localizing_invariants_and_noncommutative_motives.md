# 第三十章：dg 商、局部化不变量与非交换 motives

第二十六章的两个相交分支在局部化后分开，紧对象商因此需要补入一个新的直和因子。对于给定 dg 模型，Drinfeld 商用收缩元把指定对象变为零；计算非连通 $K$-理论等局部化不变量时，还要用幂等完备的稳定商来写精确序列。本章比较这两步的泛性质。

## 30.1 稳定范畴的 exact sequence

**定义 30.1.** 设 $A\to B\to C$ 是小的幂等完备稳定 $\infty$-范畴之间的正合函子列。称它为 exact sequence，若：

1. $A\to B$ 全忠实；
2. 复合 $A\to C$ 为零；
3. 诱导函子
   $$
   \operatorname{Kar}(B/A)\to C
   $$
   是稳定 $\infty$-范畴等价。

这里 $B/A$ 是稳定 Verdier quotient，$\operatorname{Kar}$ 表示幂等完备化。

**命题 30.2.** 设 $B$ 是小幂等完备稳定 $\infty$-范畴，$A\subseteq B$ 是幂等完备的稳定全子范畴。则

$$
A\to B\to\operatorname{Kar}(B/A)
$$

是 exact sequence。

**证明.** 嵌入 $A\to B$ 全忠实。商函子 $B\to B/A$ 按 Verdier quotient 的定义把 $A$ 中对象送为零。定义 30.1 的第三条在此成为恒等识别

$$
\operatorname{Kar}(B/A)\to\operatorname{Kar}(B/A),
$$

所以是等价。$\square$

**定义 30.3.** 小稳定 $\infty$-范畴 $C$ 称为 flasque，若存在正合函子 $T:C\to C$ 使得

$$
\operatorname{id}_C\oplus T\simeq T.
$$

这表示 $C$ 中存在 Eilenberg swindle 型无限吸收。

**命题 30.4.** 设 $E$ 取值于稳定 $\infty$-范畴 $\mathcal D$，并将正合函子的逐对象直和 $F\oplus G$ 送到 $\mathrm h\mathcal D$ 中的和 $[E(F)]+[E(G)]$。若 $C$ flasque，则 $E(C)\simeq0$。若 $C$ 幂等完备，该结论适用于定义 30.9 的 additive invariants。

**证明.** 由 $\operatorname{id}_C\oplus T\simeq T$，应用 $E$ 后在 $\mathrm h\mathcal D$ 中得到

$$
E(\operatorname{id}_C)+E(T)=E(T)
$$

两边相消得 $[\operatorname{id}_{E(C)}]=0$，故 $E(C)$ 在 $\mathrm h\mathcal D$ 中与零对象同构，在 $\mathcal D$ 中与零对象等价。对于定义 30.9 的不变量，命题 30.21 识别 $E$ 所保持的二元直和。具体地，对于 $F,G:C\to D$，将 $F\oplus G$ 写成对角函子 $C\to C\oplus C$、$F\times G$ 和折叠函子 $D\oplus D\to D$ 的复合。$E$ 保持直和的投影和嵌入，因此把这三个函子分别送到对角态射、分块对角态射和折叠态射；其复合正是两态射之和。$\square$

## 30.2 dg quotient 与 Drinfeld quotient

**定义 30.5.** 设 $\mathcal A\subseteq\mathcal B$ 是全 dg 子范畴。一个 dg quotient $\mathcal B/\mathcal A$ 是 dg 范畴连同 dg 函子

$$
q:\mathcal B\to\mathcal B/\mathcal A
$$

使 $\mathcal A$ 中对象在导出意义下变为零。具体地，在小 $k$-线性 dg 范畴关于拟等价的局部化中，沿 $q$ 预复合把从 $\mathcal B/\mathcal A$ 到 $\mathcal D$ 的导出映射空间识别为从 $\mathcal B$ 到 $\mathcal D$ 的映射空间中，所有把 $\mathcal A$ 的对象送为可缩对象的那些分支。对象可缩指其恒等态射在 $H^0(\mathcal D)$ 中为零。[Drinfeld，定理 1.6.2](https://arxiv.org/abs/math/0210114)

**外部输入定理 30.6（Drinfeld quotient）.** 设 $\mathcal A\subseteq\mathcal B$ 是交换基环 $k$ 上的全 dg 子范畴，且 $\mathcal B$ 的态射复形在 $k$ 上同伦平坦，即与任何无同调复形张量后仍无同调。对每个 $a\in\mathcal A$，自由添入次数 $-1$ 的收缩元 $\varepsilon_a:a\to a$，并规定 $d\varepsilon_a=\operatorname{id}_a$，所得 dg 范畴给出导出 dg 商。一般基环上可先取同伦平坦的替换，再对 $\mathcal A$ 的对应全子范畴实施此构造。域上的态射复形自动满足该平坦性条件。见 [Drinfeld，§§3.1–3.3](https://arxiv.org/abs/math/0210114)。

**命题 30.7.** 若 $\mathcal A\subseteq\mathcal B$ 是全 dg 子范畴，则 $H^0(\mathcal B/\mathcal A)$ 中 $\mathcal A$ 的对象成为零对象。

**证明.** 在 Drinfeld quotient 模型中，每个 $a\in\mathcal A$ 有次数 $-1$ 元 $\varepsilon_a:a\to a$ 满足 $d\varepsilon_a=\operatorname{id}_a$。因此 $\operatorname{id}_a$ 在 Hom 复形中为边界，其 $H^0$ 类为零。普通范畴中对象的恒等态射为零意味着该对象是零对象：对任意 $x$，任意态射 $x\to a$ 等于 $\operatorname{id}_a$ 后复合，故为零；任意态射 $a\to x$ 同理。$\square$

**外部输入定理 30.8.** 若 $\mathcal B$ 是小的 pretriangulated dg 范畴，$\mathcal A\subseteq\mathcal B$ 是全 pretriangulated dg 子范畴，记 $(\mathcal B/\mathcal A)^{\mathrm{pretr}}$ 为 dg 商的 pretriangulated hull，也就是在可表模外添入有限移位和锥。则有稳定 $\infty$-范畴等价

$$
N_{\operatorname{dg}}\bigl((\mathcal B/\mathcal A)^{\mathrm{pretr}}\bigr)
\simeq N_{\operatorname{dg}}(\mathcal B)/N_{\operatorname{dg}}(\mathcal A).
$$

导出延伸标量 $q_!$ 是正合的，把可表模送到相应可表模，因而给出从右侧稳定商到左侧 dg nerve 的正合函子。Drinfeld 的商定理在同伦范畴上给出三角 Verdier 商比较；取同伦范畴又与这里的稳定商相容。因此上述函子在同伦范畴上为等价。正合性使它也识别各移位的 Hom 群，从而在映射谱上给出等价。[Drinfeld，§1.3 与定理 1.6.2](https://arxiv.org/abs/math/0210114) [Blumberg–Gepner–Tabuada，推论 5.11 与命题 5.14](https://arxiv.org/abs/1001.2282)

要进入定义 30.1 的幂等完备范畴，对公式两侧取 $\operatorname{Kar}$。左侧便是 $\operatorname{Perf}(\mathcal B/\mathcal A)$。右侧即使由两个幂等完备范畴取商，也可能需要新增 retract，见第二十六章反演 $x+y$ 的例子。

## 30.3 Localizing invariants

**定义 30.9.** 设 $\operatorname{Cat}^{\operatorname{perf}}_\infty$ 为小幂等完备稳定 $\infty$-范畴和正合函子组成的 $\infty$-范畴。一个 additive invariant 是保持滤过余极限且把 split-exact sequences 送为直和分解的函子

$$
E:\operatorname{Cat}^{\operatorname{perf}}_\infty\to\mathcal D,
$$

其中 $\mathcal D$ 是稳定 presentable $\infty$-范畴。

按定义 30.1，精确序列 $A\xrightarrow{i}B\xrightarrow{q}C$ 称为分裂正合，若 $i,q$ 分别有正合右伴随 $i^R,q^R$，且伴随态射给出 $i^Ri\simeq\operatorname{id}_A$ 与 $qq^R\simeq\operatorname{id}_C$。[Blumberg–Gepner–Tabuada，定义 5.18](https://arxiv.org/abs/1001.2282)

**定义 30.10.** 一个 localizing invariant 是保持滤过余极限且把 exact sequences

$$
A\to B\to C
$$

送为纤维序列

$$
E(A)\to E(B)\to E(C)
$$

的函子。

**命题 30.11.** 每个 localizing invariant 都是 additive invariant。

**证明.** 分裂数据特别给出商函子的正合截面 $q^R$。应用 $E$ 得到纤维序列

$$
E(A)\to E(B)\to E(C).
$$

截面在 $E$ 下给出末箭头的截面，所以该纤维序列分裂为 $E(B)\simeq E(A)\oplus E(C)$。这个分解发生在不变量的目标范畴中。$\square$

**例子 30.12.** 非连通代数 $K$-理论和 $THH$ 是 $\operatorname{Cat}^{\operatorname{perf}}_\infty$ 上的 localizing invariants。固定交换基环 $k$ 后，Hochschild 同调 $HH_k$ 和普通循环同调 $HC_k$ 给出 $k$-线性 dg 范畴的 Morita 局部化上的例子。普通 $TC$ 也把精确序列送为纤维序列，但一般缺少保持滤过余极限这一项，详见命题 38.17。[Blumberg–Gepner–Tabuada，§§9–10](https://arxiv.org/abs/1001.2282) [Keller，*On Differential Graded Categories*，定理 5.2](https://arxiv.org/abs/math/0601185)

**外部输入定理 30.13.** 非连通代数 $K$-理论把 exact sequence of small stable idempotent-complete $\infty$-categories 送到谱的纤维序列：

$$
K(A)\to K(B)\to K(C).
$$

## 30.4 Noncommutative motives 的普遍性质

**外部输入定理 30.14（普遍 additive motive）.** 存在稳定 presentable $\infty$-范畴 $\operatorname{Mot}_{\operatorname{add}}$ 和函子

$$
U_{\operatorname{add}}:\operatorname{Cat}^{\operatorname{perf}}_\infty\to\operatorname{Mot}_{\operatorname{add}}
$$

使得对任意稳定 presentable $\infty$-范畴 $\mathcal D$，预复合诱导等价

$$
\operatorname{Fun}^L(\operatorname{Mot}_{\operatorname{add}},\mathcal D)
\simeq
\operatorname{Fun}_{\operatorname{add}}(\operatorname{Cat}^{\operatorname{perf}}_\infty,\mathcal D).
$$

**外部输入定理 30.15（普遍 localizing motive）.** 存在稳定 presentable $\infty$-范畴 $\operatorname{Mot}_{\operatorname{loc}}$ 和函子

$$
U_{\operatorname{loc}}:\operatorname{Cat}^{\operatorname{perf}}_\infty\to\operatorname{Mot}_{\operatorname{loc}}
$$

使得左伴随 $\operatorname{Mot}_{\operatorname{loc}}\to\mathcal D$ 等价于取值于 $\mathcal D$ 的 localizing invariants。

**命题 30.16.** 若两个小稳定幂等完备 $\infty$-范畴 $A,B$ 在 $\operatorname{Mot}_{\operatorname{loc}}$ 中等价，则任意 localizing invariant $E$ 满足 $E(A)\simeq E(B)$。

**证明.** 由定理 30.15，$E$ 唯一因子化为

$$
\operatorname{Cat}^{\operatorname{perf}}_\infty\xrightarrow{U_{\operatorname{loc}}}
\operatorname{Mot}_{\operatorname{loc}}\xrightarrow{\overline E}\mathcal D
$$

其中 $\overline E$ 保持小余极限。若 $U_{\operatorname{loc}}(A)\simeq U_{\operatorname{loc}}(B)$，应用函子 $\overline E$ 得 $E(A)\simeq E(B)$。$\square$

## 30.5 Trace、Hochschild 同调与局部化

**外部输入推论 30.17.** 设 $k$ 是交换基环。小 $k$-线性 dg 范畴的导出 Hochschild 链复形 $HH_k$ 把导出 Morita 等价送到 $\mathcal D(k)$ 中的等价。

**说明.** 第二十七章把 Hochschild chains 写作恒等 bimodule 的导出 trace：

$$
HH_k(\mathcal A)=\mathcal A\otimes^{\mathbb L}_{\mathcal A^{op}\otimes_k^{\mathbb L}\mathcal A}\mathcal A.
$$

Keller 的混合复形构造先经 Morita 局部化，再忘去混合算子得到 Hochschild 链。这个分解使它保持 Morita 等价。在单对象代数的情形，第四十八章还用双 bar 直接计算这一比较。见 [Keller，*On Differential Graded Categories*，Theorem 5.2(a)](https://arxiv.org/abs/math/0601185)。

**外部输入定理 30.18.** 对小幂等完备稳定 $\infty$-范畴的精确序列 $A\to B\to C$，谱值 $THH$ 给出纤维序列。若序列带有相容的 $k$-线性 dg 模型，则代数 Hochschild 同调给出纤维序列

$$
HH_k(A)\to HH_k(B)\to HH_k(C).
$$

普通循环同调 $HC_k$ 对带圆作用的 $HH_k$ 取同伦轨道，因而也保持局部化序列与滤过余极限。[Keller，*On Differential Graded Categories*，定理 5.2](https://arxiv.org/abs/math/0601185) [Blumberg–Gepner–Tabuada，§10.1](https://arxiv.org/abs/1001.2282)

**例子 30.19.** 若 $R$ 是 $k$-代数且 $n\ge1$，矩阵环 $M_n(R)$ 与 $R$ 在 $k$ 上 Morita 等价，所以

$$
K(M_n(R))\simeq K(R),\qquad HH_k(M_n(R))\simeq HH_k(R).
$$

## 30.6 形式后果与零判别

**命题 30.20.** 设 $E$ 是 localizing invariant，且

$$
A\to B\to C
$$

是 exact sequence。若 $E(A)\simeq0$，则 $E(B)\to E(C)$ 为等价；若 $E(C)\simeq0$，则 $E(A)\to E(B)$ 为等价。

**证明.** Localizing invariant 把 exact sequence 送为纤维序列

$$
E(A)\to E(B)\to E(C).
$$

在稳定范畴中，纤维为零的态射是等价，所以 $E(A)\simeq0$ 蕴含 $E(B)\simeq E(C)$。若 $E(C)\simeq0$，则 $E(B)\to0$ 的纤维为 $E(B)$，而该纤维又等价于 $E(A)$，故 $E(A)\to E(B)$ 是等价。$\square$

**命题 30.21.** 若 $E$ 是 additive invariant，则

$$
E(A\oplus B)\simeq E(A)\oplus E(B)
$$

对小幂等完备稳定 $\infty$-范畴 $A,B$ 成立。

**证明.** 有 split-exact sequence

$$
A\to A\oplus B\to B,
$$

其中第一箭头为第一因子嵌入，第二箭头为投影，并由第二因子嵌入分裂。Additive invariant 按定义把 split-exact sequences 送为直和分解，所以得到所需等价。$\square$

**命题 30.22.** 若 dg 范畴 $\mathcal A,\mathcal B$ derived Morita equivalent，则任意通过 perfect module 范畴定义的 additive 或 localizing invariant 在二者上取相同值。

**证明.** Derived Morita equivalence 的含义是

$$
\operatorname{Perf}(\mathcal A)\simeq\operatorname{Perf}(\mathcal B)
$$

作为小幂等完备稳定 $\infty$-范畴等价。Additive 和 localizing invariants 是定义在 $\operatorname{Cat}^{\operatorname{perf}}_\infty$ 上的函子，因此保持等价对象，给出

$$
E(\operatorname{Perf}(\mathcal A))\simeq E(\operatorname{Perf}(\mathcal B)).
$$

这正是通过 perfect modules 解释的 dg 不变量相等。$\square$

## 30.7 局部化后的直和因子

取 $R=k[x,y]/(xy)$、$s=x+y$，并令 $A$ 为 $\operatorname{Perf}(R)$ 中由 $\operatorname{cofib}(s:R\to R)$ 生成的厚子范畴。第二十六章证明 $\operatorname{Perf}(R[1/s])\simeq\operatorname{Kar}(\operatorname{Perf}(R)/A)$。在幂等完备后的商中，沿幂等元 $e=x/s$ 分裂自由模 $R[1/s]$，得到虚秩为 $(1,0)$ 的直和因子。局部化不变量的纤维序列以整个 $E(\operatorname{Perf}(R[1/s]))$ 为末项。

## 练习

[查看本章题解](SOLUTIONS.md#第三十章)

<div data-mb-exercise="ct-30-1">

**练习 30.1.** 定义小幂等完备稳定 $\infty$-范畴的 exact sequence。

</div>

<div data-mb-exercise="ct-30-2">

**练习 30.2.** 证明 $A\subseteq B$ 给出 $A\to B\to\operatorname{Kar}(B/A)$ 的 exact sequence。

</div>

<div data-mb-exercise="ct-30-3">

**练习 30.3.** 定义 flasque 稳定范畴。

</div>

<div data-mb-exercise="ct-30-4">

**练习 30.4.** 解释 Eilenberg swindle 为什么使加性不变量消失。

</div>

<div data-mb-exercise="ct-30-5">

**练习 30.5.** 定义 dg quotient 的泛性质。

</div>

<div data-mb-exercise="ct-30-6">

**练习 30.6.** 在 Drinfeld quotient 中证明 $\mathcal A$ 的对象在 $H^0$ 中为零。

</div>

<div data-mb-exercise="ct-30-7">

**练习 30.7.** 定义 additive invariant。

</div>

<div data-mb-exercise="ct-30-8">

**练习 30.8.** 定义 localizing invariant。

</div>

<div data-mb-exercise="ct-30-9">

**练习 30.9.** 证明 localizing invariant 是 additive invariant。

</div>

<div data-mb-exercise="ct-30-10">

**练习 30.10.** 写出 $K$-理论的局部化纤维序列。

</div>

<div data-mb-exercise="ct-30-11">

**练习 30.11.** 陈述 $\operatorname{Mot}_{\operatorname{add}}$ 的普遍性质。

</div>

<div data-mb-exercise="ct-30-12">

**练习 30.12.** 陈述 $\operatorname{Mot}_{\operatorname{loc}}$ 的普遍性质。

</div>

<div data-mb-exercise="ct-30-13">

**练习 30.13.** 证明 motives 中等价推出所有 localizing invariants 等价。

</div>

<div data-mb-exercise="ct-30-14">

**练习 30.14.** 写出交换基环 $k$ 上 Hochschild chains 的导出 trace 公式，标明导出包络范畴。

</div>

<div data-mb-exercise="ct-30-15">

**练习 30.15.** 对 $k$-代数 $R$ 和 $n\ge1$，说明为什么 $K(M_n(R))\simeq K(R)$ 与 $HH_k(M_n(R))\simeq HH_k(R)$。

</div>

<div data-mb-exercise="ct-30-16">

**练习 30.16.** 设 $E$ 为 localizing invariant。证明 exact sequence $A\to B\to C$ 中若 $E(A)=0$，则 $E(B)\simeq E(C)$。

</div>

<div data-mb-exercise="ct-30-17">

**练习 30.17.** 证明 additive invariant 把 $A\oplus B$ 送到 $E(A)\oplus E(B)$。

</div>

<div data-mb-exercise="ct-30-18">

**练习 30.18.** 证明 derived Morita equivalent 的 dg 范畴有相同的 additive 和 localizing invariants。

</div>
