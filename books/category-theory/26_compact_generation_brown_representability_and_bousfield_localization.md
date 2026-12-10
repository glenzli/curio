# 第二十六章：紧生成、Brown 表示性与 Bousfield 局部化

第二十章算出 $D(\mathbb Z)$ 中乘以 $m\ge2$ 的余纤维是 $\mathbb Z/m$。反演 $m$ 时，这个余纤维变为零。要识别整个商范畴，还需判断哪些对象必然随它一同变为零，以及哪些紧对象能从商以前的紧对象得到。也可以用这个例子检验局部等价的余纤维判别，并区分商中变为零的对象与局部对象。

## 26.1 紧对象与紧生成

**定义 26.1.** 设 $C$ 有小滤过余极限。对象 $K\in C$ 称为紧，若映射空间函子

$$
\operatorname{Map}_C(K,-):C\to\mathcal S
$$

保持小滤过余极限。在稳定可表现情形，也可用映射谱函子

$$
\operatorname{Map}^{\operatorname{Sp}}_C(K,-)
$$

是否保持小滤过余极限来判别。由映射谱取无限环路空间恢复映射空间，该操作保持滤过余极限。反过来，$\Sigma^nK$ 对所有 $n\in\mathbb Z$ 都紧，故映射谱的比较映射在每个同伦群上都是同构。

**定义 26.2.** 稳定 presentable $\infty$-范畴 $C$ 称为 compactly generated，若存在一小集 compact objects $\mathcal G$，使得 $X\simeq0$ 当且仅当对所有 $G\in\mathcal G$ 和所有 $n\in\mathbb Z$，

$$
\pi_0\operatorname{Map}_C(\Sigma^nG,X)=0.
$$

等价地，$\mathcal G$ 生成的最小稳定、闭合于小余积的全子范畴是 $C$。

**例子 26.3.** 谱范畴 $\mathbf{Sp}$ 由 sphere spectrum $\mathbb S$ 紧生成。环谱 $R$ 的模范畴 $\operatorname{Mod}_R$ 由自由模 $R$ 紧生成。环 $A$ 的导出 $\infty$-范畴 $D(A)$ 由 $A$ 作为复形集中在 $0$ 次的对象紧生成。

**命题 26.4.** 稳定 $\infty$-范畴之间的正合函子 $F:C\to D$ 保守，当且仅当 $F(X)\simeq0$ 蕴含 $X\simeq0$。若 $C$ 由定义 26.2 中的紧对象族 $\mathcal G$ 生成，则一个充分条件是对所有 $G\in\mathcal G$、$n\in\mathbb Z$ 和 $X\in C$，比较

$$
\pi_0\operatorname{Map}_C(\Sigma^nG,X)\longrightarrow
\pi_0\operatorname{Map}_D(\Sigma^nFG,FX)
$$

为单射。

**证明.** 若 $F$ 保守且 $F(X)\simeq0$，则 $0\to X$ 经 $F$ 后成为等价，故 $X\simeq0$。反过来，若 $F(u)$ 是等价，正合性给出 $F(\operatorname{fib}u)\simeq0$。由反映零对象得 $\operatorname{fib}u\simeq0$，所以 $u$ 是等价。在所述单射条件下，$F(X)\simeq0$ 使所有左侧群为零，定义 26.2 就给出 $X\simeq0$。$\square$

## 26.2 Localizing subcategories 与 Verdier quotient

**定义 26.5.** 稳定 $\infty$-范畴 $C$ 的全子范畴 $L\subseteq C$ 称为 localizing subcategory，若它对等价、有限极限、有限余极限及 $C$ 中的所有小余积封闭。若 $C$ 可表现，该条件也给出对所有小余极限的封闭性。

**定义 26.6.** 若 $L\subseteq C$ 是稳定全子范畴，Verdier quotient 或稳定商

$$
C/L
$$

是带正合函子 $q:C\to C/L$ 的稳定 $\infty$-范畴，满足 $q$ 把 $L$ 中对象送为零，并且对任意稳定 $\infty$-范畴 $D$，预复合 $q$ 给出全忠实嵌入

$$
\operatorname{Fun}^{ex}(C/L,D)\hookrightarrow\operatorname{Fun}^{ex}(C,D)
$$

其像为那些把 $L$ 送为零的正合函子。

**外部输入定理 26.7.** 若 $C$ 是稳定 presentable $\infty$-范畴，$L\subseteq C$ 是由一小集对象生成的 localizing subcategory，则 Verdier quotient $C/L$ 存在且可表现。商函子 $q:C\to C/L$ 是可达的正合局部化，有全忠实右伴随，且其核（送为零的对象组成的全子范畴）恰为 $L$。[Blumberg–Gepner–Tabuada, §5.1](https://arxiv.org/abs/1001.2282)

**例子 26.8.** 设 $R$ 为环，$K(R)$ 为 $R$-模复形关于链同伦的普通同伦范畴，$\operatorname{Ac}(R)$ 为其中的无环复形全子范畴。导出范畴 $D(R)$ 在普通三角范畴层面是 Verdier 商 $K(R)/\operatorname{Ac}(R)$。若用 $\infty$-局部化反演拟同构，则由同一个弱等价类得到带映射空间的导出 $\infty$-范畴。

## 26.3 Bousfield localization

**定义 26.13.** 设 $C$ 为稳定 presentable $\infty$-范畴。Bousfield localization 是 exact accessible localization

$$
L:C\to C.
$$

对象 $X$ 称为 $L$-acyclic，若 $LX\simeq0$；称为 $L$-local，若单位 $X\to LX$ 是等价。

**命题 26.14.** $L$-acyclic objects 构成 localizing subcategory，$L$-local objects 构成稳定 presentable 反射子范畴。

**证明.** 写 $q:C\rightleftarrows C_L:i$ 为反射，$L=iq$。因为 $L$ 正合，其核对有限极限和有限余极限封闭。若每个 $qX_j\simeq0$，则 $q(\coprod_jX_j)\simeq\coprod_jqX_j\simeq0$，因为 $q$ 是左伴随，右侧余积在 $C_L$ 中计算。这证明核对 $C$ 的小余积封闭。局部对象由第二十三章的可达局部化定理组成可表现反射子范畴。对局部对象组成的有限图形，取它在 $C$ 中的极限或余极限。$\operatorname{id}_C\to L$ 在图形上逐点等价，且 $L$ 正合，故极限或余极限仍局部。因此 $C_L$ 稳定。$\square$

**命题 26.15.** 对任意 $X\in C$，存在余纤维序列

$$
A_X\to X\to LX
$$

其中 $A_X$ 为 $L$-acyclic，$LX$ 为 $L$-local。

**证明.** 取单位 $\eta_X:X\to LX$，令 $A_X=\operatorname{fib}(\eta_X)$。应用 $L$ 得到纤维序列

$$
L A_X\to LX\to L^2X.
$$

局部化幂等性给出 $LX\to L^2X$ 为等价，因此 $L A_X\simeq0$。而 $LX$ 按定义是局部对象。稳定范畴中纤维序列也可写为余纤维序列，得到结论。$\square$

**例子 26.16.** 在谱范畴中，给定同调理论 $E$，$E$-localization 把诱导 $E_*$-同构的态射变为等价。$E$-acyclic spectra 是 $E\wedge X\simeq0$ 的谱。常见例子包括有理化、$p$-localization 和 Morava $K$-theory localization。

## 26.4 局部等价的余纤维判别

**定义 26.21.** 对 exact localization $L:C\to C$，态射 $f:X\to Y$ 称为 $L$-equivalence，若 $Lf$ 是等价。

**命题 26.22.** 在稳定 presentable $\infty$-范畴中，态射 $f:X\to Y$ 是 $L$-equivalence，当且仅当

$$
\operatorname{cofib}(f)
$$

是 $L$-acyclic。

**证明.** 对余纤维序列

$$
X\to Y\to\operatorname{cofib}(f)
$$

应用正合函子 $L$，得到余纤维序列

$$
LX\to LY\to L\operatorname{cofib}(f).
$$

在稳定范畴中，$LX\to LY$ 是等价，当且仅当其余纤维为零。因此 $Lf$ 是等价，当且仅当 $L\operatorname{cofib}(f)\simeq0$，也就是 $\operatorname{cofib}(f)$ 为 $L$-acyclic。$\square$

**推论 26.23.** 在命题 26.15 的余纤维序列中，$X\to LX$ 是 $L$-equivalence。特别地，$X$ 局部当且仅当 $A_X\simeq0$。

**证明.** $\eta_X:X\to LX$ 的余纤维为 $\Sigma A_X$，它被正合函子 $L$ 送为零，故 $\eta_X$ 是 $L$-equivalence。它本身是等价当且仅当其纤维 $A_X$ 为零，这正是局部性的条件。$\square$

**例子 26.24.** 若 $L$ 是有理化 $H\mathbb Q\wedge-$，则 $f$ 是有理等价，当且仅当 $\operatorname{cofib}(f)$ 的有理化为零。这个表述只使用稳定范畴的余纤维演算，而不依赖具体谱同伦群计算。

## 26.5 Smashing localization

**定义 26.17.** 在谱范畴或闭对称幺半稳定可表现 $\infty$-范畴中，若有自然等价

$$
LX\simeq L(\mathbb 1)\otimes X
$$

对所有 $X$ 成立，则称 $L$ 为 smashing localization。在谱范畴中，张量积是 smash product。

**命题 26.18.** 若 $L$ 是 smashing localization，则 $L$ 保持所有小余极限。

**证明.** 函子 $L(\mathbb 1)\otimes-$ 有闭结构给出的右伴随，因此保持所有小余极限。这里结论针对以 $C$ 为目标的自函子 $L$。反射 $q:C\to C_L$ 在其局部对象目标中自动保持小余极限，见命题 26.14。$\square$

**例子 26.19.** 谱的有理化是以 $H\mathbb Q$ 为单位对象像的 smashing localization，$LX\simeq H\mathbb Q\wedge X$。以下整数局部化也有这样的张量公式。

## 26.6 导出局部化的计算

设 $R$ 是交换环，$s\in R$，写 $S=R[1/s]$。延伸标量 $qX=S\otimes_R^{\mathbb L}X$ 的右伴随 $i:D(S)\to D(R)$ 是限制标量。因为 $S$ 平坦且 $S\otimes_R S\cong S$，余单位 $qi\to\operatorname{id}$ 是等价。因此 $iq$ 是 Bousfield 局部化。上同调上的单位为 $H^n(X)\to H^n(X)[1/s]$。所以 $X$ 局部当且仅当每个 $H^n(X)$ 上乘以 $s$ 可逆，$qX\simeq0$ 当且仅当每个上同调类被某个 $s$ 的幂杀掉。

记 $K=\operatorname{cofib}(s:R\to R)$，$\operatorname{Loc}(K)$ 为含 $K$ 的最小 localizing subcategory。由于 $q$ 正合、保持余极限且 $qK\simeq0$，它把 $\operatorname{Loc}(K)$ 送为零。为求反向包含，先写出

$$
iqX\simeq\operatorname*{colim}\bigl(X\xrightarrow{s}X\xrightarrow{s}X\to\cdots\bigr).
$$

这是把 $X\otimes_R^{\mathbb L}-$ 应用于 $R[1/s]$ 的同一余极限公式。单位 $X\to iqX$ 由 $s^r:X\to X$（$r\ge0$）构成，源图形恒为 $X$，靶的过渡态射为 $s$。余纤维与余极限交换，故单位的余纤维是各 $\operatorname{cofib}(s^r:X\to X)$ 的余极限。

当 $r=1$ 时，该余纤维是 $X\otimes_R^{\mathbb L}K$。使这个张量积落入 $\operatorname{Loc}(K)$ 的对象 $X$ 组成含 $R$ 的 localizing subcategory，由例子 26.3 知它等于 $D(R)$。对一般 $r$，复合 $s^r=s\circ s^{r-1}$ 给出余纤维序列

$$
\operatorname{cofib}(s^{r-1}:X\to X)\longrightarrow
\operatorname{cofib}(s^r:X\to X)\longrightarrow
\operatorname{cofib}(s:X\to X).
$$

这是余纤维的推出方块拼接所得。由归纳法，所有层都在 $\operatorname{Loc}(K)$ 中，所以单位的余纤维也在其中。特别地，若 $qX\simeq0$，则 $\Sigma X$ 在 $\operatorname{Loc}(K)$ 中，因而 $X$ 也在其中。

任何把 $\operatorname{Loc}(K)$ 送为零的正合函子 $F$ 都把每条单位 $X\to iqX$ 送为等价，因此由 $Fi$ 经 $q$ 分解。$qi\simeq\operatorname{id}$ 使该分解在函子范畴中唯一，从而得到 $D(R)/\operatorname{Loc}(K)\simeq D(R[1/s])$。对于整数例子，$K\simeq\mathbb Z/m$，所以商中恰好消去上同调逐元素被 $m$ 的幂杀掉的复形。

## 26.7 紧对象的 Verdier 商

**外部输入定理 26.20.** 设 $C$ 是紧生成的稳定可表现 $\infty$-范畴，$L\subseteq C$ 由一小集在 $C$ 中紧的对象作为 localizing subcategory 生成。在这些假设下，$L^\omega=L\cap C^\omega$，商函子 $q$ 保持紧对象，$C/L$ 由紧对象生成，且

$$
(C/L)^\omega\simeq\operatorname{Kar}(C^\omega/L^\omega).
$$

具体地，$C^\omega/L^\omega$ 全忠实地嵌入 $(C/L)^\omega$，后者的每个对象是某个 $qK$（$K\in C^\omega$）的 retract。这是 Neeman–Thomason 型定理的 $\infty$-范畴版本。[Blumberg–Gepner–Tabuada, 命题 5.13 及 §5.2](https://arxiv.org/abs/1001.2282)

上一节的 $K=\operatorname{cofib}(s:R\to R)$ 是紧的。从余纤维出发的映射空间是拉回，而空间的滤过余极限保持有限极限，所以紧对象间态射的余纤维仍紧。取 $R=\mathbb Z$ 与 $s=m$，定理于是把 $D(\mathbb Z[1/m])^\omega$ 写成 $D(\mathbb Z)^\omega$ 对 $\operatorname{thick}(\mathbb Z/m)$ 的商再作幂等完备化。这里 $\operatorname{thick}$ 表示对有限稳定运算和 retract 取闭包。

幂等完备化在别的环上确实会补入对象。取域 $k$，设 $R=k[x,y]/(xy)$，反演 $s=x+y$。$\operatorname{Spec}R$ 的两条坐标轴在原点相交，所以完美复形的虚秩在两条轴上相同。虚秩是一个有限生成投射模的有界复形各项的秩的交错和，因而在 $\operatorname{Spec}R$ 上局部常值。反演 $s$ 后，原点被去掉，$e=x/(x+y)$ 是幂等元，在其中一条轴上为 $1$，在另一条轴上为 $0$。于是 $eR[1/s]$ 是 $qR$ 的紧直和因子，在两个分支上的秩分别为 $1$ 与 $0$。它无法由任何 $D(R)^\omega$ 对象直接局部化得到，却出现在商的幂等完备化中。[Stacks Project，完美复形的有界有限投射刻画](https://stacks.math.columbia.edu/tag/0656)

## 26.8 Brown 表示性

**定义 26.9.** 设 $C$ 是有小余积的稳定 $\infty$-范畴。函子

$$
H:C^{op}\to\mathbf{Sp}
$$

称为精确且满足 wedge axiom，若它把余纤维序列送到纤维序列，并把小余积送到小积。

**外部输入定理 26.10（Brown 表示性）.** 若 $C$ 是 compactly generated stable presentable $\infty$-范畴，则每个精确且满足 wedge axiom 的函子

$$
H:C^{op}\to\mathbf{Sp}
$$

可由某个对象 $X\in C$ 表示：

$$
H(-)\simeq\operatorname{Map}^{\mathbf{Sp}}_C(-,X).
$$

说明如何从空间的表示性得到谱的表示性。$H$ 把有限余极限送为有限极限，并把小余积送为积，所以 $\Omega^\infty H$ 把所有小余极限送为极限。用定理 23.16 取预层范畴到 $C$ 的可达反射 $q:\mathcal P(A)\to C$。对 $\Omega^\infty H\circ q^{op}$，先在可表预层上求值，再按余极限的表示性延拓，得到代表预层 $a\mapsto\Omega^\infty H(qj(a))$。这里用到任一预层都是可表预层的余极限。该代表预层对 $q$ 倒置的态射局部，因而属于 $C$，记所对应的对象为 $X$。这给出 $\Omega^\infty H\simeq\operatorname{Map}_C(-,X)$。最后对稳定的 $C^{op}$ 应用定理 20.7，$\Omega^\infty$ 全忠实地比较两个正合谱值函子，所得到的空间值等价提升为谱值等价。[Lurie, HTT, 定理 5.1.5.6](https://www.math.ias.edu/~lurie/papers/HTT.pdf)

**命题 26.11.** 若 $F:C\to D$ 是 presentable stable $\infty$-categories 之间保持小余积的正合函子，则 $F$ 有右伴随。

**证明.** 因 $C,D$ presentable，第二十三章的 presentable $\infty$-范畴伴随函子定理说明保持所有小余极限的函子是左伴随。正合函子保持有限余极限，题设保持小余积；在稳定 presentable 范畴中，小余极限由小余积和有限余极限生成。因此 $F$ 保持小余极限，故有右伴随。$\square$

**注 26.12.** 经典 Brown 表示性也可用于处理三角范畴中的右伴随问题：对 $Y$ 把 $\operatorname{Hom}(F(-),Y)$ 识别为可表函子，再用 Yoneda 将代表对象组织成右伴随。命题 26.11 在可表现的 $\infty$-范畴层面直接使用伴随函子定理。

## 练习

[查看本章题解](SOLUTIONS.md#第二十六章)

<div data-mb-exercise="ct-26-1">

**练习 26.1.** 写出 compact object 的定义。

</div>

<div data-mb-exercise="ct-26-2">

**练习 26.2.** 说明 $\mathbf{Sp}$ 为什么由 $\mathbb S$ 生成。

</div>

<div data-mb-exercise="ct-26-3">

**练习 26.3.** 在 $D(R)$ 中解释为什么 $R$ 是生成元。

</div>

<div data-mb-exercise="ct-26-4">

**练习 26.4.** 定义 localizing subcategory。

</div>

<div data-mb-exercise="ct-26-5">

**练习 26.5.** 写出 Verdier quotient 的泛性质。

</div>

<div data-mb-exercise="ct-26-6">

**练习 26.6.** 比较三角范畴中的 Verdier quotient 与稳定 $\infty$-范畴商。

</div>

<div data-mb-exercise="ct-26-7">

**练习 26.7.** 陈述 Brown 表示性的一个形式。

</div>

<div data-mb-exercise="ct-26-8">

**练习 26.8.** 证明保持小余积的正合函子在 presentable stable 语境下有右伴随。

</div>

<div data-mb-exercise="ct-26-9">

**练习 26.9.** 对 Bousfield localization $L$，定义 acyclic 与 local objects。

</div>

<div data-mb-exercise="ct-26-10">

**练习 26.10.** 证明 acyclic objects 对小余积封闭。

</div>

<div data-mb-exercise="ct-26-11">

**练习 26.11.** 构造 $A_X\to X\to LX$ 的余纤维序列。

</div>

<div data-mb-exercise="ct-26-12">

**练习 26.12.** 定义 smashing localization。

</div>

<div data-mb-exercise="ct-26-13">

**练习 26.13.** 说明为什么 smashing localization 保持小余极限。

</div>

<div data-mb-exercise="ct-26-14">

**练习 26.14.** 在 $R=k[x,y]/(xy)$ 反演 $x+y$ 的例子中，解释为什么秩分别为 $1$ 与 $0$ 的直和因子需要在紧对象商做幂等完备化后才出现。

</div>

<div data-mb-exercise="ct-26-15">

**练习 26.15.** 证明命题 26.22 的反向。

</div>

<div data-mb-exercise="ct-26-16">

**练习 26.16.** 对任意 $X$，说明 $A_X\to X$ 的余纤维为什么是局部对象。

</div>

<div data-mb-exercise="ct-26-17">

**练习 26.17.** 在有理化例子中，把 $L$-acyclic 条件写成 $H\mathbb Q\wedge X\simeq0$。

</div>
