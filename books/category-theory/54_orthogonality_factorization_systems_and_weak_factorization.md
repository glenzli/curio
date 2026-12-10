# 第五十四章：正交性、因子化系统与弱因子化系统

把函数写成到像的满射再接上像的包含时，像由唯一的同构确定。把同一函数写成进入不交并的单射再接上满射时，提升可以有多种选择。两种分解分别展示了正交因子化系统和弱因子化系统，后者也出现在第十六章的模型范畴公理中。试在右侧满射的一个纤维中放入两个元素，检查左侧单射像之外的元素能否分别选取这两个像。

## 54.1 正交性

**定义 54.1.** 设 $\mathcal C$ 为范畴，$f:A\to B$ 与 $g:X\to Y$ 为态射。称 $f$ 左正交于 $g$，记作 $f\perp g$，若对每个交换方块

$$
\begin{array}{ccc}
A&\to&X\\
\downarrow f&&\downarrow g\\
B&\to&Y
\end{array}
$$

存在唯一对角填充 $B\to X$ 使两个三角交换。

**定义 54.2.** 对态射类 $\mathcal S$，定义

$$
{}^\perp\mathcal S=\{f\mid f\perp s,\ \forall s\in\mathcal S\},
\qquad
\mathcal S^\perp=\{g\mid s\perp g,\ \forall s\in\mathcal S\}.
$$

**命题 54.3.** 若 $\mathcal S\subseteq\mathcal T$，则

$$
{}^\perp\mathcal T\subseteq{}^\perp\mathcal S,\qquad
\mathcal T^\perp\subseteq\mathcal S^\perp.
$$

**证明.** 若 $f\in{}^\perp\mathcal T$，则 $f$ 正交于 $\mathcal T$ 中所有态射。由于 $\mathcal S\subseteq\mathcal T$，它特别正交于 $\mathcal S$ 中所有态射，故 $f\in{}^\perp\mathcal S$。右正交的证明相同。$\square$

## 54.2 正交因子化系统

**定义 54.4.** 范畴 $\mathcal C$ 上的正交因子化系统是两类态射 $(\mathcal E,\mathcal M)$，满足：

1. 每个态射 $f$ 可分解为
   $$
   f=m e,\qquad e\in\mathcal E,\ m\in\mathcal M.
   $$
2. $\mathcal E={}^\perp\mathcal M$ 且 $\mathcal M=\mathcal E^\perp$。

**命题 54.5.** 正交因子化在唯一同构意义下唯一。

**证明.** 设 $f=me=m'e'$ 为两个分解，其中 $e,e'\in\mathcal E$，$m,m'\in\mathcal M$。考虑交换方块

$$
\begin{array}{ccc}
\operatorname{dom}f&\xrightarrow{e'}&\operatorname{dom}m'\\
\downarrow e&&\downarrow m'\\
\operatorname{dom}m&\xrightarrow{m}&\operatorname{cod}f .
\end{array}
$$

由 $e\perp m'$，存在唯一 $u:\operatorname{dom}m\to\operatorname{dom}m'$，使 $ue=e'$ 且 $m'u=m$。对称地由 $e'\perp m$ 得 $v:\operatorname{dom}m'\to\operatorname{dom}m$。复合 $vu$ 与 $\operatorname{id}$ 都填充同一正交方块，唯一性给出 $vu=\operatorname{id}$；同理 $uv=\operatorname{id}$。$\square$

## 54.3 例子：epi-mono 分解

**命题 54.6.** 在 $\mathbf{Set}$ 中，surjections 与 injections 构成正交因子化系统。

**证明.** 任意函数 $f:X\to Y$ 分解为

$$
X\twoheadrightarrow \operatorname{im}(f)\hookrightarrow Y.
$$

设 $e:A\twoheadrightarrow B$ 为满射，$m:X\hookrightarrow Y$ 为单射。给交换方块，欲定义填充 $h:B\to X$。对 $b\in B$，令 $h(b)$ 为上边 $A\to X$ 在 $e^{-1}(b)$ 上的值。该纤维非空，且纤维中的元素在 $Y$ 中的像相同，所以单射性使它们在 $X$ 中也有相同的像。由方块交换得下三角交换，满射性使这样的 $h$ 唯一。

还要检查正交类没有别的态射。若 $f=me$ 左正交于任意单射，取左边为 $f$、右边为其像包含 $m$，上边为 $e$、下边为恒等的方块。提升给出 $m$ 的右逆，故 $m$ 是同构，$f$ 满射。若 $f=me$ 右正交于任意满射，取左边为到像的满射 $e$、右边为 $f$，上边为恒等、下边为 $m$ 的方块。提升使 $e$ 有左逆，故 $e$ 是同构，$f$ 单射。$\square$

## 54.4 反射局部化与正交对象

**定义 54.7.** 对态射类 $\mathcal S$，对象 $X$ 称为 $\mathcal S$-局部，若对每个 $s:A\to B$，诱导映射

$$
\mathcal C(B,X)\to\mathcal C(A,X)
$$

为双射。

**命题 54.8.** $X$ 为 $\mathcal S$-局部当且仅当每个 $s\in\mathcal S$ 正交于终态射 $X\to1$，假设 $\mathcal C$ 有终对象。

**证明.** 给出方块

$$
\begin{array}{ccc}
A&\to&X\\
\downarrow s&&\downarrow\\
B&\to&1
\end{array}
$$

等价于给映射 $A\to X$。对角填充 $B\to X$ 正是把该映射沿 $s$ 延拓。存在唯一填充等价于 $\mathcal C(B,X)\to\mathcal C(A,X)$ 为双射。$\square$

在 $\infty$-范畴中，同一个条件写成映射空间的比较

$$
\operatorname{Map}(B,X)\longrightarrow
\operatorname{Map}(A,X)\times_{\operatorname{Map}(A,Y)}
\operatorname{Map}(B,Y)
$$

为等价。右侧的点给出相干交换的方块，每个同伦纤维是它的填充空间。取 $Y$ 为终对象便得到第二十三章的局部对象判据。普通范畴的 nerve 中这些映射空间离散，因此恢复定义 54.1。[Lurie, HTT, 定义 5.2.8.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

## 54.5 弱因子化系统

**定义 54.9.** 弱因子化系统是两类态射 $(\mathcal L,\mathcal R)$，满足：

1. 每个态射可分解为 $r l$，其中 $l\in\mathcal L$、$r\in\mathcal R$。
2. $\mathcal L$ 由对 $\mathcal R$ 有左提升性质的态射组成。
3. $\mathcal R$ 由对 $\mathcal L$ 有右提升性质的态射组成。

提升只要求存在。对一族态射 $\mathcal S$，记 ${}^\square\mathcal S$ 为对其中每条态射有左提升性质的态射类，$\mathcal S^\square$ 为相应右提升类。

**命题 54.10.** 每个正交因子化系统给出弱因子化系统。

**证明.** 正交因子化给出分解及两类态射间填充的存在性。还需证明具有相应存在性提升性质的态射都属于原来的类。设 $f:X\to Y$ 对所有 $\mathcal M$ 中态射有左提升性质，取分解 $f=me$，其中 $e:X\to Z$、$m:Z\to Y$。由以 $f$ 为左边、$m$ 为右边、$e$ 为上边、$\operatorname{id}_Y$ 为下边的方块，得到 $s:Y\to Z$，满足 $sf=e$ 与 $ms=\operatorname{id}_Y$。

在以 $e$ 为左边、$m$ 为右边、$e$ 为上边、$m$ 为下边的方块中，$\operatorname{id}_Z$ 与 $sm$ 都是填充。由 $e\perp m$ 的唯一性，$sm=\operatorname{id}_Z$，故 $m$ 是同构。与同构后复合保持左正交性，因此 $f\in\mathcal E$。对偶论证得到 $\mathcal M$ 恰为有右提升性质的整个类。$\square$

## 54.6 闭包性质

**命题 54.11.** 在弱因子化系统 $(\mathcal L,\mathcal R)$ 中，$\mathcal L$ 与 $\mathcal R$ 都对 retracts 封闭。

**证明.** 设 $f$ 是 $g\in\mathcal L$ 的 retract。对任意 $r\in\mathcal R$ 和以 $f$ 为左边的交换方块，利用 retract 数据把它扩张为以 $g$ 为左边的交换方块。因 $g$ 对 $r$ 有左提升性质，得到填充。再沿 retract 投回，得到原方块的填充。因此 $f\in{}^\square\mathcal R=\mathcal L$。$\mathcal R$ 的证明对偶。$\square$

**命题 54.12.** 正交因子化系统 $(\mathcal E,\mathcal M)$ 中，$\mathcal E$ 与 $\mathcal M$ 都包含所有同构，并且都对复合封闭。

**证明.** 同构与任意态射正交：给定交换方块，沿同构搬运即可得到唯一填充。因此所有同构属于 ${}^\perp\mathcal M=\mathcal E$ 且属于 $\mathcal E^\perp=\mathcal M$。

若 $e_1,e_2\in\mathcal E$，则对任意 $m\in\mathcal M$ 和以 $e_2e_1$ 为左边的方块，先用 $e_1\perp m$ 得到第一步唯一填充，再用 $e_2\perp m$ 得到第二步唯一填充；唯一性同样逐步推出。因此 $e_2e_1\perp m$，故 $e_2e_1\in\mathcal E$。$\mathcal M$ 对复合封闭的证明对偶。$\square$

## 54.7 单射与满射的弱因子化

在附录 A 的选择口径下，$\mathbf{Set}$ 中的（单射，满射）也构成弱因子化系统。函数 $f:X\to Y$ 先沿左包含进入 $X\amalg Y$，再经 $[f,\operatorname{id}_Y]$ 满射到 $Y$。给定左边为单射、右边为满射的方块，填充在子集上的值已给定，在补集上的值可逐点取右边满射的原像。对 $\varnothing\to *$ 有右提升性质的函数必满射。若函数合并两个不同元素，用上边 $X\to\{0,1\}$ 分开它们、右边取 $\{0,1\}\to*$，便得到无法填充的方块，所以左类恰为单射。

以 $\varnothing\to *$ 为左边、$\{0,1\}\to*$ 为右边，同一方块有两个填充。这使得弱因子化的提升性质与像分解中的正交性可以直接比较。

## 练习

[查看本章题解](SOLUTIONS.md#第五十四章)

<div data-mb-exercise="ct-54-1">

**练习 54.1.** 定义 $f\perp g$。

</div>

<div data-mb-exercise="ct-54-2">

**练习 54.2.** 证明 $\mathcal S\subseteq\mathcal T$ 时正交类反向包含。

</div>

<div data-mb-exercise="ct-54-3">

**练习 54.3.** 定义正交因子化系统。

</div>

<div data-mb-exercise="ct-54-4">

**练习 54.4.** 证明正交分解唯一到唯一同构。

</div>

<div data-mb-exercise="ct-54-5">

**练习 54.5.** 证明 $\mathbf{Set}$ 中 surjection-injection 是正交因子化系统。

</div>

<div data-mb-exercise="ct-54-6">

**练习 54.6.** 定义 $\mathcal S$-局部对象。

</div>

<div data-mb-exercise="ct-54-7">

**练习 54.7.** 证明局部对象可由终态射正交刻画。

</div>

<div data-mb-exercise="ct-54-8">

**练习 54.8.** 定义弱因子化系统。

</div>

<div data-mb-exercise="ct-54-9">

**练习 54.9.** 说明正交因子化系统为何给出弱因子化系统。

</div>

<div data-mb-exercise="ct-54-10">

**练习 54.10.** 证明弱因子化系统的两类态射对 retracts 封闭。

</div>

<div data-mb-exercise="ct-54-11">

**练习 54.11.** 证明正交因子化系统中的两类态射包含同构并对复合封闭。

</div>
