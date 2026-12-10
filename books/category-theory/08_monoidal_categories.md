# 第八章：幺半范畴与相干性

三个集合取积，可以先配前两个，也可以先配后两个。两种括号下的积带有到同样三个集合的投影，因此有保持投影的典范同构。幺半范畴把这种重加括号与去掉单位的同构写入结构，再用相干公理保证各条复合路径一致。本编也会反复使用一个严格的例子，即奇偶度数的加法。

## 8.1 幺半范畴

**定义 8.1.** 一个幺半范畴（monoidal category）是六元组

$$
(\mathcal C,\otimes,\mathbb 1,\alpha,\lambda,\rho)
$$

其中 $\mathcal C$ 是范畴，$\otimes:\mathcal C\times\mathcal C\to\mathcal C$ 是函子，$\mathbb 1\in\mathcal C$ 是单位对象，

$$
\alpha_{X,Y,Z}:(X\otimes Y)\otimes Z\xrightarrow{\cong}X\otimes(Y\otimes Z)
$$

是结合约束，

$$
\lambda_X:\mathbb 1\otimes X\xrightarrow{\cong}X,\qquad
\rho_X:X\otimes\mathbb 1\xrightarrow{\cong}X
$$

是左右单位约束。这三个约束都对各变量自然，并满足五边形公理和三角公理。

**定义 8.2.** 五边形公理要求从 $((W\otimes X)\otimes Y)\otimes Z$ 到 $W\otimes(X\otimes(Y\otimes Z))$ 的两条重加括号的路径相等，即

$$
\alpha_{W,X,Y\otimes Z}\circ\alpha_{W\otimes X,Y,Z}
=
(\operatorname{id}_W\otimes\alpha_{X,Y,Z})
\circ\alpha_{W,X\otimes Y,Z}
\circ(\alpha_{W,X,Y}\otimes\operatorname{id}_Z).
$$

三角公理要求

$$
(X\otimes\mathbb 1)\otimes Y
\xrightarrow{\alpha_{X,\mathbb 1,Y}}
X\otimes(\mathbb 1\otimes Y)
\xrightarrow{\operatorname{id}_X\otimes\lambda_Y}
X\otimes Y
$$

等于

$$
(X\otimes\mathbb 1)\otimes Y
\xrightarrow{\rho_X\otimes\operatorname{id}_Y}
X\otimes Y.
$$

**例子 8.3.** 任意有有限积的范畴 $(\mathcal C,\times,1)$ 都有笛卡尔幺半结构。结合与单位同构由各个因子的投影确定。五边形和三角形的两条路径分别给出同一组投影，所以由积的唯一性相等。例如 $(\mathbf{Set},\times,*)$，其中 $*$ 是单点集合。对一个 $\mathcal U$-小域 $k$，向量空间范畴也有幺半结构 $(\mathbf{Vect}_k,\otimes_k,k)$。结合与单位同构在纯张量上分别重加括号和施加标量乘法。两条五边形路径在纯张量上保留同一列因子，三角形两条路径在 $(x\otimes a)\otimes y$ 上都给出 $a(x\otimes y)$，故等式成立。

奇偶度数也组成一个幺半范畴。设 $G=\mathbb Z/2=\{0,1\}$，令 $\mathcal G$ 为以 $G$ 为对象的离散范畴，每个对象只有自身的恒等态射。取 $i\otimes j=i+j$，按模 $2$ 加法计算，单位为 $0$。这里 $1\otimes1=0$，且重加括号与插入 $0$ 都给出相同对象，所以结合约束与单位约束取恒等态射。后文沿用 $\mathcal G$ 与模 $2$ 的加法约定。

## 8.2 严格幺半范畴与相干性

**定义 8.4.** 若 $\alpha,\lambda,\rho$ 都是恒等自然变换，则幺半范畴称为严格幺半范畴。

**外部输入定理 8.5（Mac Lane 相干性定理）.** 任意幺半范畴幺半等价于某个严格幺半范畴，即存在带张量和单位结构同构的范畴等价（定义 8.6 的强幺半函子）。固定一列有序的对象变量，在其中插入单位对象并加括号，得到形式张量表达式。两个这样的表达式之间，由 $\alpha,\lambda,\rho$、它们的逆、恒等态射及张量复合构成的所有结构态射相等。

本书略写张量的括号时，用这里的唯一结构态射在不同括号之间转换。[Mac Lane，《Categories for the Working Mathematician》，第二版，§VII.2 与 §XI.3](https://pages.jh.edu/rrynasi1/NewFoundations4Math/Literature/Textbooks/Mac_Lane1998CategoriesForTheWorkingMathematician.2ndEdition.pdf)。

## 8.3 幺半函子

**定义 8.6.** 设 $\mathcal C,\mathcal D$ 为幺半范畴。一个松幺半函子（lax monoidal functor）由函子 $F:\mathcal C\to\mathcal D$、对 $X,Y$ 自然的结构态射与单位态射

$$
\phi_{X,Y}:F X\otimes F Y\to F(X\otimes Y),
\qquad
\phi_0:\mathbb 1_{\mathcal D}\to F(\mathbb 1_{\mathcal C})
$$

组成，且满足下列等式。上标 $\mathcal C,\mathcal D$ 指明约束态射所在的范畴。

$$
\begin{aligned}
F(\alpha^{\mathcal C}_{X,Y,Z})\circ\phi_{X\otimes Y,Z}
 \circ(\phi_{X,Y}\otimes\operatorname{id}_{FZ})
&=\phi_{X,Y\otimes Z}\circ(\operatorname{id}_{FX}\otimes\phi_{Y,Z})
\circ\alpha^{\mathcal D}_{FX,FY,FZ},\\
F(\lambda^{\mathcal C}_X)\circ\phi_{\mathbb1_{\mathcal C},X}
\circ(\phi_0\otimes\operatorname{id}_{FX})
&=\lambda^{\mathcal D}_{FX},\\
F(\rho^{\mathcal C}_X)\circ\phi_{X,\mathbb1_{\mathcal C}}
\circ(\operatorname{id}_{FX}\otimes\phi_0)
&=\rho^{\mathcal D}_{FX}.
\end{aligned}
$$

结构态射均为同构时称为强幺半函子（strong monoidal functor），均为恒等态射时称为严格幺半函子。反向松幺半函子（oplax monoidal functor）的结构态射为 $F(X\otimes Y)\to FX\otimes FY$ 和 $F(\mathbb1_{\mathcal C})\to\mathbb1_{\mathcal D}$，其相干条件是 $F^{\operatorname{op}}:\mathcal C^{\operatorname{op}}\to\mathcal D^{\operatorname{op}}$ 为松幺半函子。反范畴沿用同一张量次序，约束态射取逆后视为反范畴中的态射。

**定义 8.7.** 两个松幺半函子 $F,G:\mathcal C\to\mathcal D$ 之间的幺半自然变换是自然变换 $\theta:F\Rightarrow G$，使得

$$
\theta_{X\otimes Y}\circ\phi^F_{X,Y}
=
\phi^G_{X,Y}\circ(\theta_X\otimes\theta_Y)
$$

且 $\theta_{\mathbb 1}\circ\phi^F_0=\phi^G_0$。

## 8.4 辫子、对称性与代数对象

**定义 8.8.** 辫幺半范畴（braided monoidal category）是幺半范畴 $\mathcal C$ 连同自然同构

$$
\beta_{X,Y}:X\otimes Y\xrightarrow{\cong}Y\otimes X
$$

使得两个六边形公理成立。第一个要求从 $X\otimes(Y\otimes Z)$ 到 $(Y\otimes Z)\otimes X$ 的下列复合等于 $\beta_{X,Y\otimes Z}$：

$$
\alpha_{Y,Z,X}^{-1}
\circ(\operatorname{id}_Y\otimes\beta_{X,Z})
\circ\alpha_{Y,X,Z}
\circ(\beta_{X,Y}\otimes\operatorname{id}_Z)
\circ\alpha_{X,Y,Z}^{-1}.
$$

第二个要求从 $(X\otimes Y)\otimes Z$ 到 $Z\otimes(X\otimes Y)$ 的下列复合等于 $\beta_{X\otimes Y,Z}$：

$$
\alpha_{Z,X,Y}
\circ(\beta_{X,Z}\otimes\operatorname{id}_Y)
\circ\alpha_{X,Z,Y}^{-1}
\circ(\operatorname{id}_X\otimes\beta_{Y,Z})
\circ\alpha_{X,Y,Z}.
$$

若还满足

$$
\beta_{Y,X}\circ\beta_{X,Y}=\operatorname{id}_{X\otimes Y},
$$

则称为对称幺半范畴（symmetric monoidal category）。

在例子 8.3 的 $\mathcal G$ 中，$i+j=j+i$，故辫子 $\beta_{i,j}$ 可取恒等态射。两条六边形及对称性等式的两边都是同一对象上的恒等态射。

**定义 8.9.** 幺半范畴 $\mathcal C$ 中的代数对象（algebra object）是对象 $A$ 与态射

$$
m:A\otimes A\to A,\qquad u:\mathbb 1\to A
$$

使得结合律和单位律成立：

$$
m\circ(m\otimes\operatorname{id}_A)
=
m\circ(\operatorname{id}_A\otimes m)\circ\alpha_{A,A,A},
$$

以及

$$
m\circ(u\otimes\operatorname{id}_A)=\lambda_A,\qquad
m\circ(\operatorname{id}_A\otimes u)=\rho_A
$$

在 $\mathcal C$ 中成立。

**定义 8.10.** 若 $\mathcal C$ 是辫幺半范畴，代数对象 $A$ 称为交换的，若

$$
m\circ\beta_{A,A}=m.
$$

**例子 8.11.** $\mathbf{Vect}_k$ 中的代数对象正是通常的结合含幺 $k$-代数；交换代数对象正是交换 $k$-代数。

## 8.5 函子性、单子与边界例子

**命题 8.12.** 松幺半函子 $F:\mathcal C\to\mathcal D$ 把 $\mathcal C$ 中的代数对象送到 $\mathcal D$ 中的代数对象。特别地，强幺半函子也有此性质。

**证明.** 设 $A$ 的乘法和单位为

$$
m:A\otimes A\to A,\qquad u:\mathbb1_{\mathcal C}\to A.
$$

令 $FA$ 的乘法为

$$
FA\otimes FA\xrightarrow{\phi_{A,A}}F(A\otimes A)\xrightarrow{F m}FA,
$$

单位为

$$
\mathbb1_{\mathcal D}\xrightarrow{\phi_0}F(\mathbb1_{\mathcal C})
\xrightarrow{F u}FA.
$$

记新乘法为 $m'=F(m)\circ\phi_{A,A}$。由 $\phi$ 对 $m$ 的自然性，$m'\circ(m'\otimes\operatorname{id})$ 可写成

$$
F\bigl(m\circ(m\otimes\operatorname{id})\bigr)
\circ\phi_{A\otimes A,A}\circ(\phi_{A,A}\otimes\operatorname{id}).
$$

代入 $A$ 的结合律，把 $F(\alpha^{\mathcal C}_{A,A,A})$ 与两个 $\phi$ 的复合用定义 8.6 改写，再用 $\phi$ 的自然性，得到 $m'\circ(\operatorname{id}\otimes m')\circ\alpha^{\mathcal D}_{FA,FA,FA}$。左单位式展开后同样由 $\phi$ 对 $u$ 的自然性化为 $F(m\circ(u\otimes\operatorname{id}))\circ\phi_{\mathbb1_{\mathcal C},A}\circ(\phi_0\otimes\operatorname{id})$，再用 $A$ 的左单位律与定义 8.6 得到 $\lambda^{\mathcal D}_{FA}$。右单位式使用对应的右单位相干条件。$\square$

**例子 8.13（笛卡尔幺半结构中的代数对象）.** 在 $(\mathbf{Set},\times,*)$ 中，$m:A\times A\to A$ 给出二元运算，$u:*\to A$ 选出单位元，定义 8.9 的等式正是幺半群公理。辫子交换两个坐标，故定义 8.10 的交换律就是通常的交换律。

**例子 8.14（余积幺半结构的边界）.** 在 $(\mathbf{Set},\sqcup,\varnothing)$ 中，每个集合 $A$ 都有典范代数对象结构：

$$
A\sqcup A\xrightarrow{\nabla}A,\qquad \varnothing\to A,
$$

其中 $\nabla$ 在两个副本上都是恒等映射。两种括号下的三重乘积都在三个副本上限制为恒等，故结合律成立。单位律既由这些限制式验证，也强制乘法取 $\nabla$，所以结构唯一。

**命题 8.15（单子作为代数对象）.** 设 $\mathcal C$ 为范畴。若函子范畴 $\operatorname{Fun}(\mathcal C,\mathcal C)$ 存在，则它在函子复合 $\circ$ 与单位函子 $\operatorname{id}_{\mathcal C}$ 下成为严格幺半范畴。该幺半范畴中的代数对象正是 $\mathcal C$ 上的单子。

**证明.** 函子复合严格结合，单位函子严格为左右单位。因此

$$
(\operatorname{Fun}(\mathcal C,\mathcal C),\circ,\operatorname{id}_{\mathcal C})
$$

是严格幺半范畴。一个代数对象是自函子 $T$ 与自然变换

$$
\mu:T\circ T\Rightarrow T,\qquad
\eta:\operatorname{id}_{\mathcal C}\Rightarrow T
$$

满足结合律和单位律。逐项展开这些图，正是定义 7.1 的单子公理。$\square$

**例子 8.16（非辫性的来源）.** 并非每个幺半范畴都有辫子。考虑 $\operatorname{Fun}(\mathbf{Set},\mathbf{Set})$ 在复合下的幺半结构。若它有辫子，则任意两个自函子 $F,G$ 都有自然同构 $F\circ G\cong G\circ F$。取常值二元集函子 $K_2$ 与平方函子 $S(X)=X\times X$，则

$$
K_2\circ S\cong K_2,\qquad
S\circ K_2\cong K_4,
$$

二者在每个集合上分别取二元集和四元集，不可能自然同构。故该幺半范畴不是辫幺半范畴。

在 $\mathcal G$ 上的集合值预层给每个度数配一个集合。[第十一章](11_ends_and_coends.md) 用 coend 汇集所有满足 $i+j=d$ 的元素对，[第九章](09_closed_categories_and_day_convolution.md) 再把这个计算认作预层范畴上的张量。

## 练习

[查看本章题解](SOLUTIONS.md#第八章)

<div data-mb-exercise="ct-8-1">

**练习 8.1.** 写出 $(\mathbf{Set},\sqcup,\varnothing)$ 的幺半结构，并判断它是否为笛卡尔幺半结构。

</div>

<div data-mb-exercise="ct-8-2">

**练习 8.2.** 设幺半范畴只有一个对象。用张量的函子性与左右单位约束的自然性，证明态射复合交换，且张量与复合在态射上是同一运算。说明怎样由一个交换幺半群反向构造严格幺半范畴。

</div>

<div data-mb-exercise="ct-8-3">

**练习 8.3.** 证明强幺半函子把代数对象送到代数对象。

</div>

<div data-mb-exercise="ct-8-4">

**练习 8.4.** 对偶定义余代数对象。

</div>

<div data-mb-exercise="ct-8-5">

**练习 8.5.** 写出辫幺半范畴和对称幺半范畴的六边形公理。

</div>

<div data-mb-exercise="ct-8-6">

**练习 8.6.** 证明 $(\operatorname{Fun}(\mathcal C,\mathcal C),\circ,\operatorname{id}_{\mathcal C})$ 中的余代数对象正是 $\mathcal C$ 上的余单子。

</div>

<div data-mb-exercise="ct-8-7">

**练习 8.7.** 证明 $(\mathbf{Set},\times,*)$ 中的代数对象与幺半群范畴等价。

</div>

<div data-mb-exercise="ct-8-8">

**练习 8.8.** 证明 $(\mathbf{Set},\sqcup,\varnothing)$ 中每个对象有且仅有一个代数对象结构，并判断它是否交换。

</div>

<div data-mb-exercise="ct-8-9">

**练习 8.9.** 设 $F:\mathcal C\to\mathcal D$ 为松幺半函子。逐图验证命题 8.12 中 $FA$ 的结合律。

</div>

<div data-mb-exercise="ct-8-10">

**练习 8.10.** 用常值二元集函子和平方函子证明 $\operatorname{Fun}(\mathbf{Set},\mathbf{Set})$ 在复合下不是辫幺半范畴。

</div>
