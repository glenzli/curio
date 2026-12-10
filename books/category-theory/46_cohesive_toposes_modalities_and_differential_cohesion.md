# 第四十六章：Cohesive Topos、模态与 de Rham 反射

一个单纯空间有第零层的点，也有把所有层粘起来得到的同伦型。前者给出全局截面，后者给出形状，这两种操作通过伴随与离散、余离散对象相连。[第二十一章](21_higher_topos_theory.md)的空间值预层提供一个可以逐层计算的例子。章末换到[第三十四章](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md)的导出预栈，考察另一种反射。它在测试环上先去掉高阶次数与幂零元。

## 46.1 Cohesive 几何态射串

**定义 46.1.** 本章所称 cohesive $\infty$-topos 是一个 essential 几何态射

$$
p:\mathcal H\to\mathcal S
$$

其逆像 $p^*:\mathcal S\to\mathcal H$ 及全局截面 $p_*:\mathcal H\to\mathcal S$ 各再有一个伴随，组成

$$
p_!=\Pi\dashv p^*=\operatorname{Disc}
\dashv p_*=\Gamma\dashv p^!=\operatorname{Codisc}.
$$

要求 $\operatorname{Disc}$ 与 $\operatorname{Codisc}$ 都全忠实，且 $\Pi$ 保持有限积。这里 $\Gamma$ 为全局截面，$\operatorname{Disc}$ 与 $\operatorname{Codisc}$ 分别给出离散和余离散对象，$\Pi$ 为形状（shape）。后文只用这几项公理。

**外部输入定理 46.2.** 单纯形范畴的 nerve 的反范畴 $N(\Delta)^{op}$ 非空，且其对角函子到 $N(\Delta)^{op}\times N(\Delta)^{op}$ 共尾。因而在空间范畴中，单纯空间的几何实现与有限积交换。二元积的交换由对角共尾性和积逐变量保持余极限得到。终对象的比较使用 $N(\Delta)^{op}$ 有初对象 $[0]$，其 nerve 可缩。见 [Lurie，*Higher Topos Theory*，Lemma 5.5.8.4](https://www.math.ias.edu/~lurie/papers/HTT.pdf#page=524)。

**例子 46.A（单纯空间的四个函子）.** 取 $\mathcal H=\operatorname{Fun}(N(\Delta)^{op},\mathcal S)$。常值图形函子 $\operatorname{Disc}$ 的左伴随是实现 $\Pi X=|X|$，右伴随是图形极限。本指标范畴有初对象 $[0]$，所以 $\Gamma X\simeq X_0$。沿 $[0]$ 的包含作点态右 Kan 延拓给 $\Gamma$ 的右伴随。在第 $n$ 层，逗号范畴是从 $[n]$ 到 $[0]$ 的离散态射集，对应 $\Delta$ 中选取 $[n]$ 的一个顶点。因此

$$
(\operatorname{Codisc}S)_n\simeq S^{n+1}.
$$

常值图形保持有限极限。$\Gamma\operatorname{Disc}$ 与 $\Gamma\operatorname{Codisc}$ 都等价于恒等函子，因此两种嵌入全忠实。定理 46.2 给出剩余的有限积条件，所以这四个函子构成定义 46.1 的一个模型。

**命题 46.3.** 若 $\operatorname{Disc}\dashv\Gamma\dashv\operatorname{Codisc}$，则 $\operatorname{Disc}$ 全忠实当且仅当伴随单位 $\operatorname{id}\to\Gamma\operatorname{Disc}$ 为等价。

**证明.** 对 $S,T\in\mathcal S$，由伴随，$\operatorname{Disc}$ 在映射空间上的作用识别为

$$
\operatorname{Map}_{\mathcal S}(S,T)\longrightarrow
\operatorname{Map}_{\mathcal S}(S,\Gamma\operatorname{Disc}T),
$$

这条映射由单位 $\eta_T$ 后复合给出。如果每个 $\eta_T$ 是等价，它对所有 $S,T$ 诱导等价。若 $\operatorname{Disc}$ 全忠实，这些映射对所有 $S$ 都是等价，Yoneda 判别推出每个 $\eta_T$ 是等价。$\square$

## 46.2 Shape、flat 与 sharp 模态

**定义 46.4.** 在 cohesive 语境中常定义三个模态：

$$
\int=\operatorname{Disc}\Pi,\qquad
\flat=\operatorname{Disc}\Gamma,\qquad
\sharp=\operatorname{Codisc}\Gamma.
$$

$\int$ 是形状（shape）反射，$\flat$ 是离散对象的余反射，$\sharp$ 是余离散对象的反射。伴随串给出 $\int\dashv\flat\dashv\sharp$。其中 $\flat$ 的结构是余单子，$\int$ 与 $\sharp$ 的结构是单子。定义 46.1 要求 $\Pi$ 保持有限积，以下保有限极限的结论须另核对所用的反射函子。

**命题 46.5.** 若 $\operatorname{Disc}$ 全忠实，则 $\flat$ 是幂等余单子。

**证明.** $\flat=\operatorname{Disc}\Gamma$。计算

$$
\flat\flat
=\operatorname{Disc}\Gamma\operatorname{Disc}\Gamma
\simeq \operatorname{Disc}(\Gamma\operatorname{Disc})\Gamma
\simeq \operatorname{Disc}\Gamma
=\flat,
$$

其中中间等价使用 $\operatorname{Disc}$ 全忠实时 $\Gamma\operatorname{Disc}\simeq\operatorname{id}$。$\square$

## 46.3 Modalities 与 left exact localization

**定义 46.6.** 对 $\infty$-topos $\mathcal H$ 上的反射局部化

$$
L:\mathcal H\to\mathcal H_L
$$

若 $L$ 保持有限极限，则称这一反射模态左正合。局部对象的包含是右伴随，所以这也等价于相应的幂等端函子保持有限极限。

**命题 46.7.** Left exact localization 保持 pullback。

**证明.** Left exact 的定义就是保持有限极限。Pullback 是有限极限的一种，故 $L$ 保持 pullback 方块为 pullback 方块。$\square$

**命题 46.8.** 若 $L$ 是 left exact localization，且 $Y\to W\leftarrow Z$ 的三个对象都 $L$-局部，则 pullback $Y\times_WZ$ 仍 $L$-局部。

**证明.** 设 $Y,Z$ 为局部对象，且 $X=Y\times_WZ$。应用 $L$ 得到

$$
LX\simeq L(Y\times_WZ)\simeq LY\times_{LW}LZ.
$$

题设保证右侧为 $Y\times_WZ=X$，且该等价由单位在三个对象上的分量诱导。故单位 $X\to LX$ 为等价。$\square$

**命题 46.9.** 对任意反射局部化 $L:\mathcal H\to\mathcal H_L$，$L$-局部对象构成的全子范畴对小极限封闭。

**证明.** 设 $D:K\to\mathcal H$ 是小图形，且每个 $D(k)$ 都是 $L$-局部对象。令 $X=\lim_KD$。若 $u:A\to B$ 在 $L$ 下成为等价，则各 $D(k)$ 的局部性给出

$$
\operatorname{Map}_{\mathcal H}(B,D(k))\simeq \operatorname{Map}_{\mathcal H}(A,D(k)).
$$

取 $K$ 上的极限，得 $\operatorname{Map}_{\mathcal H}(B,X)\simeq\operatorname{Map}_{\mathcal H}(A,X)$。按对局部等价的正交刻画，$X$ 是局部对象。$\square$

**反例 46.B.** 在例 46.A 中，把群胚 $BC_2$ 的 nerve 各层视为离散空间，得到单纯空间 $Q$。两条边 $*\to Q$ 都选其唯一顶点及退化单纯形。逐层计算的拉回是常值点。取实现后，两条边成为 $*\to BC_2$，其同伦拉回是 $\Omega BC_2\simeq C_2$。因此形状函子 $\Pi$ 保持有限积，但在这个例子中未保持拉回。

## 46.4 Modal type theory

**定义 46.10.** 模态类型论在依赖类型论中考虑带单位的类型操作。本章只用如下语义：把左正合反射 $L$ 视为 $\mathcal H$ 的幂等端函子，对上下文 $\Gamma$ 上的类型 $A\to\Gamma$，把它送到

$$
\bigcirc_\Gamma A=\Gamma\times_{L\Gamma}LA\longrightarrow\Gamma .
$$

单位由 $A\to LA$ 与 $A\to\Gamma$ 诱导。对 $f:\Delta\to\Gamma$，左正合性给出 $L(\Delta\times_\Gamma A)\simeq L\Delta\times_{L\Gamma}LA$。再沿 $\Delta\to L\Delta$ 拉回，两边都成为 $\Delta\times_{L\Gamma}LA$，所以这份模态结构与替换相容。

同样，把 $L$ 施到 $\bigcirc_\Gamma A$ 上得到 $L\Gamma\times_{LL\Gamma}LLA\simeq LA$，故二次应用 $\bigcirc_\Gamma$ 与一次等价。若 $B\simeq\Gamma\times_{L\Gamma}LB$，则拉回的泛性质和反射伴随给出 $\operatorname{Map}_{/\Gamma}(A,B)\simeq\operatorname{Map}_{/L\Gamma}(LA,LB)$。把 $A$ 换成 $\bigcirc_\Gamma A$ 得到同一个空间，所以单位在 $\Gamma$ 的切片中也有反射的泛性质。

**命题 46.11.** Left exact modality 保持以对角线拉回解释的恒等类型。

**证明.** 设 $x,y$ 是 $\Gamma$ 上类型 $A\to\Gamma$ 的两个截面。在切片 $\mathcal H_{/\Gamma}$ 中，恒等类型由 $\Gamma\times_{A\times_\Gamma A}A$ 给出。两条定义拉回的箭头是 $(x,y)$ 与相对对角线。分别对形成 $A\times_\Gamma A$ 和形成恒等类型的拉回应用 $L$，得到

$$
L(\Gamma\times_{A\times_\Gamma A}A)
\simeq L\Gamma\times_{LA\times_{L\Gamma}LA}LA.
$$

沿 $\Gamma\to L\Gamma$ 拉回即可得到 $\Gamma$ 上的模态恒等类型。$\square$

## 46.5 导出预栈的 de Rham 反射

**定义 46.12.** 固定域 $k$，令 $\mathcal R$ 为连通谱交换 $Hk$-代数的 $\infty$-范畴。记 $\mathcal R_{\mathrm{red}}$ 为约化普通交换 $k$-代数构成的子范畴，沿 Eilenberg–Mac Lane 嵌入记作 $j:\mathcal R_{\mathrm{red}}\hookrightarrow\mathcal R$。对 $R\in\mathcal R$，令

$$
R_{\mathrm{red}}=\pi_0(R)/\sqrt{0}.
$$

因此 $R_{\mathrm{red}}$ 先取经典截断，再除去其中所有幂零元。记这项操作为 $\mathrm{red}:\mathcal R\to\mathcal R_{\mathrm{red}}$。

**命题 46.13.** $\mathrm{red}\dashv j$，且沿 $j$ 限制预栈的函子 $j^*$ 有全忠实右伴随 $\mathrm{red}^*$，后者沿 $\mathrm{red}$ 预合成。

**证明.** 向离散环的映射空间为离散集合，并由 $\pi_0$ 上的环同态给出。若目标约化，每个同态都杀死幂零元，因此唯一经过 $R_{\mathrm{red}}$。这给出第一个伴随。对 $\mathcal R_{\mathrm{red}}$ 上的空间值函子 $Y$，沿 $j$ 的点态右 Kan 延拓在 $R$ 处取 $R\downarrow j$ 上的极限。$R\to jR_{\mathrm{red}}$ 是该逗号范畴的初对象，所以此极限是 $Y(R_{\mathrm{red}})$。这给出第二个伴随。$\mathrm{red}\,j\simeq\operatorname{id}$ 使其余单位为等价，故 $\mathrm{red}^*$ 全忠实。$\square$

**定义 46.14.** 对 $\mathcal R$ 上的空间值预栈 $X$，其 de Rham 预栈是上述反射 $\mathrm{red}^*j^*X$，逐环写成

$$
X_{\mathrm{dR}}(R)=X(jR_{\mathrm{red}}).
$$

商映射 $R\to jR_{\mathrm{red}}$ 诱导反射的单位 $X\to X_{\mathrm{dR}}$。这是逐点保有限极限的幂等反射，因为两项都是预合成。经典源见 [Gaitsgory–Rozenblyum，*Crystals and D-modules*，§1.1](https://arxiv.org/abs/1111.2087)。此处始终在预栈范畴计算。若采用含无穷小邻域及其伴随的微分凝聚结构，还需指定相应几何态射，见 [Schreiber，Definition 3.5.1 与 §3.10.1](https://arxiv.org/abs/1310.7930)。

**命题 46.15.** 若 $X$ 对约化不变，即对每个 $R\in\mathcal R$，映射 $X(R)\to X(jR_{\mathrm{red}})$ 都是等价，则 $X$ 是 de Rham 反射的局部对象。

**证明.** 按定义 46.14，条件正是单位逐点为等价。函子范畴逐点检验等价，故 $X$ 为局部对象。$\square$

**例子 46.C.** 仿射直线 $X=\mathbb A^1_k$ 在普通双数环 $R=k[\epsilon]/(\epsilon^2)$ 上的点为 $a+b\epsilon$。单位 $X(R)\to X_{\mathrm{dR}}(R)$ 送 $a+b\epsilon$ 到 $a$。固定 $a$ 后，全部 $b$ 所给的提升被识别。这与[第三十四章](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md)计算平方零扩张上的切向量使用同一测试环。

## 46.6 Cohomology 的模态解释

**定义 46.16.** 给定 $\mathcal H$ 中的系数对象 $A$ 及其指定的 $n$ 重 delooping $B^nA$，令

$$
H^n(X;A)=\pi_0\operatorname{Map}_{\mathcal H}(X,B^nA)
$$

这一定义给出同伦类集合。例如对离散阿贝尔群的空间值系数，取 $B^nA=K(A,n)$，所得为普通 $n$ 次上同调。

**命题 46.17.** 设系数的分类对象是 $\operatorname{Disc}(B^nA)$，其中 $B^nA$ 是空间中的 $n$ 重 delooping。则对应的 cohesive cohomology 可由形状空间 $\Pi X$ 上以 $B^nA$ 表示的上同调计算。

**证明.** 由 $\Pi\dashv\operatorname{Disc}$ 有

$$
\operatorname{Map}_{\mathcal H}(X,\operatorname{Disc}B^nA)
\simeq
\operatorname{Map}_{\mathcal S}(\Pi X,B^nA).
$$

取 $\pi_0$ 后得到 $X$ 的 cohesive cohomology 等于其 shape $\Pi X$ 上的普通同伦 cohomology。$\square$

## 46.7 形状、离散化与模态

在单纯空间模型中取 $X=Q$ 为反例 46.B 的单纯 $BC_2$，取常值分类对象 $\operatorname{Disc}K(C_2,1)$。命题 46.17 把同伦类移到 $BC_2$ 上。单对象群胚之间的函子是群同态，自然同构识别彼此共轭的同态。由于 $C_2$ 阿贝尔，该映射空间有两个连通分支，分别对应平凡同态和恒等同态 $C_2\to C_2$。

## 练习

[查看本章题解](SOLUTIONS.md#第四十六章)

<div data-mb-exercise="ct-46-1">

**练习 46.1.** 写出 cohesive topos 的典型伴随串。

</div>

<div data-mb-exercise="ct-46-2">

**练习 46.2.** 解释 $\Pi,\operatorname{Disc},\Gamma,\operatorname{Codisc}$ 的含义。

</div>

<div data-mb-exercise="ct-46-3">

**练习 46.3.** 证明左伴随全忠实当且仅当伴随单位为等价。

</div>

<div data-mb-exercise="ct-46-4">

**练习 46.4.** 定义 shape、flat、sharp 模态。

</div>

<div data-mb-exercise="ct-46-5">

**练习 46.5.** 证明 $\flat$ 幂等。

</div>

<div data-mb-exercise="ct-46-6">

**练习 46.6.** 定义 left exact modality。

</div>

<div data-mb-exercise="ct-46-7">

**练习 46.7.** 证明 left exact localization 保持 pullback。

</div>

<div data-mb-exercise="ct-46-8">

**练习 46.8.** 说明 left exact modality 与恒等类型的关系。

</div>

<div data-mb-exercise="ct-46-9">

**练习 46.9.** 定义 modal type theory。

</div>

<div data-mb-exercise="ct-46-10">

**练习 46.10.** 在例 46.A 中写出 $\operatorname{Codisc}(S)$ 的前两层，说明两张面映射和退化映射，并解释全忠实性。

</div>

<div data-mb-exercise="ct-46-11">

**练习 46.11.** 定义 de Rham shape。

</div>

<div data-mb-exercise="ct-46-12">

**练习 46.12.** 说明局部对象条件如何推出 $X\simeq X_{\mathrm{dR}}$。

</div>

<div data-mb-exercise="ct-46-13">

**练习 46.13.** 写出 cohomology 的映射空间表达。

</div>

<div data-mb-exercise="ct-46-14">

**练习 46.14.** 证明 shape modality 给出同伦型上的 cohomology。

</div>

<div data-mb-exercise="ct-46-15">

**练习 46.15.** 证明 left exact localization 的局部对象对有限极限封闭。

</div>
