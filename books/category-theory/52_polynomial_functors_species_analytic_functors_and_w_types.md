# 第五十二章：多项式函子、Species、解析函子与 W-types

有序对的两个坐标固定，给定相容投影便能唯一恢复配对。把坐标顺序除掉之后，同一对投影可能对应两种配对。这个差别能用一个拉回来检验，也解释了为什么集合值 species 的轨道商与保留对称群作用的群胚商有不同用途。位置集也能用来描述树的每个结点需要接入哪些子树，随后可以追踪这种描述何时给出 W-type。

## 52.1 多项式函子

**定义 52.1.** 在有 pullback 和依赖和/积的范畴中，映射串

$$
I\xleftarrow{s}E\xrightarrow{p}B\xrightarrow{t}J
$$

定义多项式函子

$$
P:\mathcal C_{/I}\to\mathcal C_{/J}
$$

为复合

$$
P=\Sigma_t\Pi_p s^*.
$$

**命题 52.2.** 在 $\mathbf{Set}$ 中，若 $I=J=1$，则

$$
P(X)=\sum_{b\in B}X^{E_b}
$$

其中 $E_b=p^{-1}(b)$。

**证明.** $s^*$ 在终 slice 上不改变集合 $X$。$\Pi_p$ 沿纤维 $E_b$ 取依赖积，给出 $X^{E_b}$。$\Sigma_t$ 沿 $B\to1$ 取依赖和，即对所有 $b\in B$ 求不交并。因此得到公式。$\square$

## 52.2 容器

**定义 52.3.** Set 中的 container 由 shapes 集合 $B$ 和 positions 函数 $E\to B$ 组成，其扩张为

$$
X\mapsto\sum_{b\in B}X^{E_b}.
$$

**命题 52.4.** Set 中一元 container 的扩张给出 $1\leftarrow E\to B\to1$ 型多项式函子。两份这样的扩张之间的自然变换，等价于一个形状映射 $g:B\to B'$ 及各纤维的反向位置映射 $h_b:E'_{g(b)}\to E_b$。

**证明.** 中间映射 $E\to B$ 正好给出形状与位置的资料，扩张公式见命题 52.2。对自然变换 $\eta$，在 $X=E_b$ 上看元素 $(b,\operatorname{id}_{E_b})$。其像由一个形状 $g(b)$ 与一条标记函数 $h_b:E'_{g(b)}\to E_b$ 组成。对任意 $x:E_b\to X$，沿 $x$ 的自然性要求 $\eta_X(b,x)=(g(b),x\circ h_b)$。反过来这个公式定义自然变换，且与复合相容。于是采用这类形状与位置映射的容器范畴，确与自然变换为态射的多项式函子范畴等价。$\square$

## 52.3 Species

**定义 52.5.** Species 是函子

$$
F:\mathbf{FinBij}\to\mathbf{Set},
$$

其中 $\mathbf{FinBij}$ 为有限集合与双射的 groupoid。

**定义 52.6.** Species $F$ 的解析函子为

$$
\widehat F(X)=\sum_{n\ge0}F[n]\times_{\Sigma_n}X^n.
$$

这里 $F[n]$ 是 $F$ 在标准 $n$ 元集合上的值，$\times_{\Sigma_n}$ 表示同时重编号结构和标签所得的轨道集。群胚值或空间值版本使用同伦商，也可以把集合值 $F$ 看成离散群胚后再取这个商。

$$
\widehat F(X)\simeq
\coprod_{n\ge0}\bigl(F[n]\times X^n\bigr)_{h\Sigma_n}.
$$

例如只在元数 $2$ 有一个结构的 species，在 $X=1$ 时的轨道集是一点。其群胚版本是 $B\Sigma_2$，因为换位固定唯一的标记结构，因而成为该对象的非平凡自同构。

**命题 52.7.** 若 $F[n]=1$ 对所有 $n$，则 $\widehat F(X)$ 是有限多重集函子。

**证明.** 公式化为

$$
\widehat F(X)=\sum_{n\ge0}X^n/\Sigma_n.
$$

$X^n/\Sigma_n$ 是大小为 $n$ 的无序带重复元素列表，即 $n$ 元多重集。对所有 $n$ 求并得到有限多重集。$\square$

## 52.4 解析函子与对称群作用

**命题 52.8.** 解析函子中的商 $\times_{\Sigma_n}$ 表示标号遗忘。

**证明.** $F[n]$ 是在标准 $n$ 元集合上的结构，$X^n$ 是给 $n$ 个位置贴 $X$-标签。对称群 $\Sigma_n$ 同时重排结构标号和标签位置。取轨道商后，依赖具体编号的差异被识别，只保留未编号有限集合上的 $F$-结构及其 $X$-标签。$\square$

**无序对的拉回计算.** 令 $Q(X)=X^2/\Sigma_2$，其元素是带重复的无序二元组。取 $D=\{0,1\}$，比较 $D\to1\leftarrow D$ 上的

$$
Q(D\times D)\longrightarrow Q(D)\times_{Q(1)}Q(D).
$$

左边的 $[(0,0),(1,1)]$ 和 $[(0,1),(1,0)]$ 不同，两边的坐标投影却都给出 $[0,1]$。因此比较映射不单射。对一般 $X\to Z\leftarrow Y$，若两个无序对在 $Z$ 上相同，可选择代表并排列其中一个代表，使两份 $Z$ 标签逐坐标相同，于是得到 $X\times_ZY$ 中的配对。这说明比较映射总是满射，称为保持弱拉回。对有关的群胚与同伦拉回版本，见 [Kock，*Data types with symmetries and polynomial functors over groupoids*，§§1.2、3.7](https://arxiv.org/abs/1210.0828)。

## 52.5 W-types

**定义 52.9.** 对多项式端函子 $P:\mathcal C\to\mathcal C$，一个 $P$-代数由对象 $A$ 和结构 $\alpha:P(A)\to A$ 组成。同态 $f:(A,\alpha)\to(B,\beta)$ 满足 $f\alpha=\beta P(f)$。$P$ 的 W-type 是这个代数范畴的初对象

$$
\alpha:P(W)\to W.
$$

**定理 52.10.** 设 $\mathcal C$ 有小余极限，$P:\mathcal C\to\mathcal C$ 保持 $\kappa$-滤过余极限，其中 $\kappa$ 是小的无限正则基数。则 $P$ 有初代数。特别地，局部可表现范畴上的可达多项式端函子有 W-type。

**证明.** 从始对象 $X_0=0$ 开始构造初始链。令 $X_{\alpha+1}=P X_\alpha$，对极限序数 $\lambda\le\kappa$ 令 $X_\lambda=\operatorname{colim}_{\alpha<\lambda}X_\alpha$。记链中的箭头为 $i_{\alpha,\beta}:X_\alpha\to X_\beta$，相邻箭头记为 $w_\alpha$。第一条箭头由始对象给出，在后继处取 $w_{\alpha+1}=P(w_\alpha)$。在极限处，$P(i_{\alpha,\lambda})w_\alpha$ 组成到 $P X_\lambda$ 的相容余锥，诱导 $w_\lambda$。构造保持等式 $w_\beta i_{\alpha,\beta}=P(i_{\alpha,\beta})w_\alpha$，后继步用函子性，极限步用定义余锥。因此对于 $\alpha<\beta$，有

$$
i_{\alpha+1,\beta+1}
=w_\beta i_{\alpha+1,\beta}
=P(i_{\alpha+1,\beta})P(w_\alpha)
=P(i_{\alpha,\beta}),
$$

这里用到 $w_\beta i_{\alpha+1,\beta}=P(i_{\alpha+1,\beta})w_{\alpha+1}$、$w_{\alpha+1}=P(w_\alpha)$ 和链的复合关系。这把 $P$ 作用后的图形识别为原链的后继子图形。

正则性使序数 $\kappa$ 上任意少于 $\kappa$ 个指标有共同上界，因此这条链的前 $\kappa$ 项组成 $\kappa$-滤过图形。$P$ 保持其余极限，于是

$$
P X_\kappa\cong \operatorname{colim}_{\alpha<\kappa}X_{\alpha+1}\cong X_\kappa.
$$

第二个同构来自后继指标共尾。记复合为 $\theta:P X_\kappa\to X_\kappa$，则 $\theta P(i_\alpha)=i_{\alpha+1}$。

给定代数 $\beta:P B\to B$，从 $X_0\to B$ 的唯一态射开始，令 $h_{\alpha+1}=\beta P(h_\alpha)$，在极限处用余极限定义 $h_\lambda$。首条箭头上的相容性来自 $X_0$ 的初性。应用 $P$ 并后复合 $\beta$ 保持这份相容性，而在极限步它由余锥的泛性质继承。所得 $h:X_\kappa\to B$ 满足 $h\theta=\beta P(h)$，因为预复合每条 $P(i_\alpha)$ 后，两边都等于 $h_{\alpha+1}$。反过来，任意代数同态在 $X_0$ 上唯一，在后继步由同态方程决定，在极限步由余极限决定，故只能为 $h$。$\square$

**例子 52.A（带左右顺序的二叉树）.** 在集合中令 $P(X)=1\sqcup X^2$。初始链的前四项大小为 $0,1,2,5$，每一步保留单叶，并用上一步的两个元素作左右子树。首条箭头是空包含，后续箭头在每个位置应用前一条包含。于是可以把 $X_n$ 看作高度小于 $n$ 的树，其中叶的高度为 $0$。$P$ 保持滤过余极限，取 $\kappa=\omega$ 给出全部有限二叉树。代数同态从叶的取值出发，对每个二叉结点递归应用给定二元运算。

有限集范畴说明余极限假设实际有用。若 $(W,\theta)$ 是初 $P$-代数，则存在唯一代数同态 $u:(W,\theta)\to(PW,P\theta)$。$\theta$ 是反向代数同态，初性给出 $\theta u=\operatorname{id}_W$，同态方程接着给出 $u\theta=P(\theta u)=\operatorname{id}_{PW}$。对 $P(X)=1\sqcup X$，有限集不可能满足 $W\cong1\sqcup W$，所以即使有限集范畴是初等 topos，这个多项式的 W-type 也不存在于其中。

**命题 52.11.** 在有终对象和二元余积的范畴中，$1+(-)$ 的初代数等价于带零点和后继的自然数对象。

**证明.** $P$-代数为对象 $A$ 配映射 $1+A\to A$，等价于点 $z:1\to A$ 和后继 $s:A\to A$。初 $P$-代数正是带点和自映射的初对象，这就是自然数对象的泛性质。$\square$

## 52.6 多项式单子与 Operads

**定义 52.12.** 多项式单子是多项式函子 $P$ 配单子结构

$$
\eta:\operatorname{id}\to P,\qquad \mu:P^2\to P
$$

且单位和乘法是与多项式强度相容的笛卡尔自然变换。笛卡尔的意思是每个自然性方块都是拉回。见 [Gambino–Kock，*Polynomial functors and polynomial monads*，§4.1](https://arxiv.org/abs/0906.4931)。

**外部输入定理 52.13.** 具有有限个有序输入的非对称有色 operad，在颜色集 $I$ 的切片 $\mathbf{Set}_{/I}$ 上给出多项式单子。$B$ 是操作集，$E$ 是配一个指定输入位置的操作集，$s$ 读取输入颜色，$t$ 读取输出颜色。单位来自恒等操作，乘法来自 operad 的代入。该构造给每次代入的输入位置一个由内层输入位置组成的有序拼接。见 [Gambino–Kock，§§5.15–5.18](https://arxiv.org/abs/0906.4931) 与 [Kock，§1.2](https://arxiv.org/abs/1210.0828)。对称群可能引入 52.8 后算出的轨道效应，Set 上带对称群商的解析函子可以不满足 52.15。

**命题 52.14.** List functor $X\mapsto\sum_{n\ge0}X^n$ 的单子单位由单元素列表给出，乘法由拼接给出。

**证明.** 逐项加上一层单元素列表，再拼接，恢复原列表。把原列表组成一个外层单元素列表，再拼接，也恢复原列表。这给出两条单位律。对三层列表，先消去哪一层都按同一顺序读出所有元素，给出结合律。长度为零的列表是这个函子的一个取值情形。$\square$

**命题 52.15.** Set 中一元多项式函子

$$
P(X)=\sum_{b\in B}X^{E_b}
$$

保持 pullbacks。

**证明.** 对 pullback $X\times_ZY$，有自然双射

$$
(X\times_ZY)^{E_b}\cong X^{E_b}\times_{Z^{E_b}}Y^{E_b}
$$

对每个 $b\in B$ 成立。于是

$$
P(X\times_ZY)
\cong
\sum_{b\in B}\bigl(X^{E_b}\times_{Z^{E_b}}Y^{E_b}\bigr).
$$

另一方面，$P(X)\times_{P(Z)}P(Y)$ 中元素必须有相同的 shape $b$，因为 $P(Z)$ 是按 $b\in B$ 的不交并；在固定 $b$ 上正是 $X^{E_b}\times_{Z^{E_b}}Y^{E_b}$。故两者自然同构。$\square$

## 52.7 组合结构与递归类型的统一表达

命题 52.15 的拉回是在同一形状上逐位置配对。无序对的算例中，可以重新编号让投影相容，但配对的唯一性已失去。要同时跟踪配对的对称性，可以保留定义 52.6 中的作用群胚。

## 练习

[查看本章题解](SOLUTIONS.md#第五十二章)

<div data-mb-exercise="ct-52-1">

**练习 52.1.** 定义多项式函子 $P=\Sigma_t\Pi_ps^*$。

</div>

<div data-mb-exercise="ct-52-2">

**练习 52.2.** 在 Set 中推导 $P(X)=\sum_{b\in B}X^{E_b}$。

</div>

<div data-mb-exercise="ct-52-3">

**练习 52.3.** 定义 container。

</div>

<div data-mb-exercise="ct-52-4">

**练习 52.4.** 证明容器的扩张给出一元多项式函子，并说明扩张之间的自然变换怎样确定形状映射和反向位置映射。

</div>

<div data-mb-exercise="ct-52-5">

**练习 52.5.** 定义 species。

</div>

<div data-mb-exercise="ct-52-6">

**练习 52.6.** 写出解析函子公式。

</div>

<div data-mb-exercise="ct-52-7">

**练习 52.7.** 证明常值 species 给出有限多重集函子。

</div>

<div data-mb-exercise="ct-52-8">

**练习 52.8.** 解释 $\Sigma_n$-商的意义。

</div>

<div data-mb-exercise="ct-52-9">

**练习 52.9.** 定义 W-type。对集合函子 $P(X)=1\sqcup X^3$，从空集出发计算初始链前四项的大小，描述余极限的元素，再说明如何向一个给定代数构造唯一同态。

</div>

<div data-mb-exercise="ct-52-10">

**练习 52.10.** 证明自然数对象是 $1+X$ 的 W-type。

</div>

<div data-mb-exercise="ct-52-11">

**练习 52.11.** 定义多项式单子。

</div>

<div data-mb-exercise="ct-52-12">

**练习 52.12.** 证明 list functor 带单子结构。

</div>

<div data-mb-exercise="ct-52-13">

**练习 52.13.** 证明 Set 中一元多项式函子保持拉回。对 $D=\{0,1\}$ 与无序对函子 $Q$，计算 $Q(D\times D)\to Q(D)\times Q(D)$ 的各纤维大小。

</div>
