# 第二章：相干层、perfect 复形与点支撑例子

序章的 $\mathcal O(-3)$ 在每张坐标图上都有一个自由生成元。圆盘原点处的点层
$\mathbb C_0$ 也有一个生成元，但还满足关系 $z\cdot 1=0$。这两个对象分别展示
局部自由和局部有限表示。乘以 $z$ 的两项自由分解还能算出 $\mathbb C_0$ 的层 Ext，
引出复形层面的第三种有限性。

## 2.1 相干性的局部含义

**定义 2.1.** 复解析空间上局部有限生成的 $\mathcal O_X$-模 $\mathcal F$ 称为相干，
如果对任意开集 $U$ 与任意态射 $\mathcal O_U^{\oplus n}\to\mathcal F|_U$，其核局部
有限生成。把这个条件应用于局部有限自由满射，可在每个点附近得到表示

$$
\mathcal O_U^{\oplus m}
\longrightarrow
\mathcal O_U^{\oplus n}
\longrightarrow
\mathcal F|_U
\longrightarrow0,
$$

反过来，若 $\mathcal O_X$ 本身相干，具有这种局部有限表示的层也是相干层。

**外部输入定理 2.2（Oka coherence）.** 复流形及复解析空间局部模型的结构层
$\mathcal O_X$ 是相干环层。一般局部模型的情形由复流形结构层对有限生成理想
取商得到。相干层对核、余核与扩张封闭，组成阿贝尔范畴 $\operatorname{Coh}(X)$。
[Demailly，第 II 章 §3.2 与 Oka 定理 (3.19)](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=88)

复流形的局部环
$\mathcal O_{X,x}\cong\mathbb C\{z_1,\ldots,z_n\}$ 是正则 Noether 局部环。正则
局部环的有限整体维数是另一项经典输入，它推出相干层在每个点附近都有长度至多 $n$
的有限局部自由 resolution；完整 stalk 到 sheaf 的提升见[附录 W](W_regular_local_rings_and_coherent_resolutions.md)。
局部 resolution 不自动拼成全局 resolution，这一区别在第四、五章会保留。

## 2.2 两个导出子范畴

**定义 2.3.** $D^b_{\operatorname{coh}}(X)$ 是 $D(\mathcal O_X)$ 中上同调层相干且
仅有限多个非零的对象所成的全子范畴。

**定义 2.4.** 对象 $P\in D(\mathcal O_X)$ 称为 perfect，如果每个点附近都有一个
有限秩局部自由 $\mathcal O_X$-模组成的有界复形 $E^\bullet$，使
$P|_U\simeq E^\bullet$。

由 Oka 相干性，perfect 复形的上同调层相干，其非零次数在每个局部模型中有界。
若 $X$ 拟紧，有限个局部模型给出统一的上下界，故
$\operatorname{Perf}(X)\subset D^b_{\operatorname{coh}}(X)$。在一般空间上要另行
核对整体有界性。例如，在可数个解析点的不交并上，逐点取 $\mathbb C[n]$ 可得到
局部 perfect 但整体无界的复形。

在复流形上，正则局部环输入使每个相干层局部有有限自由分解。有界相干复形又可由
这些相干上同调层通过有限次截断三角构造，故它们都是 perfect。奇异局部环上已有
反例。

**例 2.4.1（解析双点的相干点层）。** 取第一章例 1.2 的局部环
$A=\mathbb C[\varepsilon]/(\varepsilon^2)$，记 $k=A/(\varepsilon)$。$k$ 是有界
相干对象，但它的自由分解

$$
\cdots\xrightarrow{\ \varepsilon\ }A
\xrightarrow{\ \varepsilon\ }A
\xrightarrow{\ \varepsilon\ }A\longrightarrow k\longrightarrow0
$$

在每一步的核和像都是 $(\varepsilon)$，所以这是无穷长的正合分解。将最右侧
的自由项放在次数零，各左侧自由项依次处于次数 $-1,-2,\ldots$。逐项与 $k$ 张量
后，每项变为 $k$，每个微分变为零。因此
$H^{-i}(k\otimes_A^L k)=\operatorname{Tor}^A_i(k,k)\cong k$ 对每个 $i\ge0$ 成立。
若 $k$ 有有界有限自由模型，逐项张量会给出有界模型，与上述计算矛盾。

**命题 2.5.** 有限秩局部自由层 $E$ 在闭幺半导出范畴中可对偶，其对偶为
$E^\vee=\mathcal Hom(E,\mathcal O_X)$。任意 perfect 复形 $P$ 可对偶，其对偶为
$R\mathcal Hom_X(P,\mathcal O_X)$。

**证明.** 局部平凡化后 $E\cong\mathcal O_X^{\oplus r}$，evaluation 与 coevaluation
分别由矩阵配对和单位矩阵给出，三角恒等式逐基向量成立。有限直和、shift 和 cone
保持可对偶性，故 $P$ 在定义 2.4 的每个邻域上可对偶。因此自然映射
$R\mathcal Hom_X(P,\mathcal O_X)\otimes_X^L\mathcal G \to
R\mathcal Hom_X(P,\mathcal G)$ 在这些邻域上为等价。等价性可局部检验，故该映射对
每个 $\mathcal G$ 都是全局等价，这给出 $P$ 及所述对偶的闭幺半伴随。证毕。

## 2.3 Worked example：原点的 skyscraper sheaf

令 $X=\Delta$，$i:\{0\}\hookrightarrow\Delta$，并记

$$
\mathbb C_0=i_*\mathbb C
$$

为原点处的 skyscraper $\mathcal O_\Delta$-模，其中 $f\in\mathcal O_{\Delta,0}$
通过 $f(0)$ 作用。

**命题 2.6.** 有正合列

$$
0\longrightarrow\mathcal O_\Delta
\xrightarrow{\,z\,}
\mathcal O_\Delta
\longrightarrow\mathbb C_0
\longrightarrow0.
$$

**证明.** 在 $x\ne0$ 的 stalk 上，$z$ 可逆，所以乘法是同构且 cokernel 为零。在
$x=0$ 的 stalk 上，$\mathcal O_{\Delta,0}=\mathbb C\{z\}$ 是整环，故乘以 $z$
单射；其 cokernel 为
$\mathbb C\{z\}/(z)\cong\mathbb C$，作用由取值 $f\mapsto f(0)$ 给出。stalk
正合性等价于 sheaf 正合性，结论成立。证毕。

这个 resolution 立刻给出派生 Hom，而不需要抽象 injective resolution。

**命题 2.7.** 有

$$
\mathcal Ext^q_{\mathcal O_\Delta}
(\mathbb C_0,\mathcal O_\Delta)
\cong
\begin{cases}
\mathbb C_0,&q=1,\\
0,&q\ne1.
\end{cases}
$$

**证明.** 对命题 2.6 位于次数 $-1,0$ 的自由分解取内部 Hom。按第五章的总 Hom
符号，次数零到一次的微分是 $-z$。将次数一的坐标乘以 $-1$，得到同构的复形

$$
\mathcal O_\Delta
\xrightarrow{\,z\,}
\mathcal O_\Delta.
$$

其次数零 kernel 为零，次数一 cokernel 由命题 2.6 等于 $\mathbb C_0$，更高次数没有
项。证毕。

这里 $\mathbb C_0$ 是 perfect，且其导出对偶的非零上同调出现在次数一。例 2.4.1
改变了环境局部环，说明同样支撑在一个点上的相干层也可能需要无穷长的自由分解。

## 2.4 有限 resolution 的形式后果

**命题 2.8.** 若 $\mathcal F$ 有全局有限局部自由 resolution
$E^\bullet\to\mathcal F$，则

$$
R\mathcal Hom_X(\mathcal F,\mathcal G)
\simeq
\mathcal Hom_X(E^\bullet,\mathcal G)
$$

对任意 $\mathcal G\in D^+(\mathcal O_X)$ 成立。右侧用 $\mathcal G$ 的复形代表取
总 Hom 复形。

**证明.** 对有限秩局部自由 $E$，
$\mathcal Hom(E,-)\cong E^\vee\otimes-$ 为精确函子。把 $\mathcal G$ 换成有界下
内射分解后，每一列 Hom 都从原复形收到拟同构。按有限个 $E^p$ 作过滤，逐个使用
短正合列的上同调长正合列，得到总 Hom 的拟同构。证毕。

若对 $E^\bullet$ 施加 $R\Gamma$，得到超上同调谱序列

$$
E_1^{p,q}=H^q(X,E^p)
\Longrightarrow
\mathbb H^{p+q}(X,E^\bullet).
$$

当 $E^\bullet\simeq\mathcal F$ 时，abutment 就是 $H^{p+q}(X,\mathcal F)$。第四章
会完整证明有限维性如何沿这个有限谱序列传播。

## 2.5 进入 analytic 派生范畴

**外部输入 2.9（相干对象的局部 analytic 实现）.** 在定理 1.5 的局部模型中，
有限自由层对应解析单位的有限直和，限制按解析相对张量给出。对复流形的紧
Stein 局部模型，令 $\mathcal O(Z)$ 为 $Z$ 邻域上的全纯函数芽环。Clausen–Scholze
用其有限表示模描述相干层，并把它们实现在伪相干复形中。
[CS26 定理 10.5、推论 10.7 与讲次 XII](https://arxiv.org/pdf/2605.11731v1#page=95)

在原点附近取含 $0$ 于内部的闭小圆盘 $Z$。环 $\mathcal O(Z)$ 中乘 $z$ 是单射。
取值映射的核为 $(z)$，因为函数在 $0$ 消失时除以 $z$ 在 $0$ 也有全纯延拓。
因此由这张两项矩阵实现的余纤维是原点的相干点层。

接受该输入后，命题 2.6 的正合列变成 analytic 派生范畴中的三角

$$
\mathcal O_\Delta
\xrightarrow{z}
\mathcal O_\Delta
\longrightarrow
\mathbb C_0
\longrightarrow
\mathcal O_\Delta[1],
$$

对相应的内部 Hom，用对偶后的两项复形计算。这一操作只需有限自由项。在奇异空间上
处理一般派生内部 Hom 或比较全局截面时，仍要核对所用的相干比较与推前定理的
假设，见第四、五章。

## 2.6 从局部有限表示到全局上同调

有限自由分解适于计算内部 Hom。要计算向量丛层的 $R\Gamma(X,\mathcal O(E))$，则可
把它解析为对 $\Gamma$ 无高阶导出函子的光滑形式层。这个思路将在第三章实施。

## 练习

[查看本章解答](SOLUTIONS.md#第二章)

<div data-mb-exercise="v3-2-1">

**练习 2.1.** 对 $a\in\Delta$ 写出 $\mathbb C_a$ 的两项局部自由 resolution，并
计算 $\mathcal Ext^q(\mathbb C_a,\mathcal O_\Delta)$。

</div>

<div data-mb-exercise="v3-2-2">

**练习 2.2.** 证明有限秩局部自由层 $E$ 满足
$R\mathcal Hom(E,\mathcal G)\simeq E^\vee\otimes^L\mathcal G$。

</div>

<div data-mb-exercise="v3-2-3">

**练习 2.3.** 给出理由说明命题 2.6 只依赖 stalk 正合性；指出若把 $z$ 换成零函数，
证明在哪一步失败。

</div>
