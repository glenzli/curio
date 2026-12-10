# 第一章：solid 派生范畴

第一卷用映射
$\mathbb Z[\underline S]\to\mathbb Z^\square[S]$ 测试单个凝聚阿贝尔群是否 solid。
对复形逐项检查这一条件并不稳定于拟同构，也不能直接产生派生张量。正确的派生条件
应只依赖该映射的 cofiber：若记它为 $K_S$，那么复形 $C$ 为 solid 恰好要求
$R\operatorname{Hom}(K_S,C)\simeq0$。右正交性把对象层延拓问题改写成稳定范畴中的
localization 问题。

以下使用第一卷第十二章的自由 solid 对象、附录 F 的 Nöbeling 计算和附录 G 的导出
工具，并始终在固定 $\kappa$-层级与无界导出 $\infty$-范畴中工作。我们证明 cone 判别
等形式后果，接受 solidification 反射存在性的外部输入，再用有限与无限 profinite
例子说明：只有无限测试对象才能看出普通自由对象与 solid 自由对象的严格差异。

## 1.0 范畴与 Hom 的类型约定

沿用第一卷附录 A 的固定 $\kappa$-层级，故
$\mathbf{CondAb}=\mathbf{CondAb}_\kappa$，所有 profinite 测试对象都属于
$\mathbf{ProFin}_\kappa$。$D(\mathbf{CondAb})$ 表示**无界**导出范畴的
稳定 $\infty$-范畴增强；写 distinguished triangle 时指其同伦范畴。

对 $M,C\in D(\mathbf{CondAb})$，
$R\operatorname{Hom}(M,C)$ 是 $D(\mathbf{Ab}_{\mathcal U})$ 中的导出 Hom
复形，而 $R\underline{\operatorname{Hom}}(M,C)$ 才表示内部凝聚 Hom。符号
“$\simeq0$”表示前者是零复形。沿用上同调移位 $H^i(C[n])=H^{i+n}(C)$。
对箭头 $P\to Q$，用稳定增强中的 cofiber 表示三角
$P\to Q\to\operatorname{cofib}(P\to Q)\to P[1]$。

## 1.1 solid 复形

设 $C\in D(\mathbf{CondAb})$。

**定义 1.1.** 若对任意 $S\in\mathbf{ProFin}_\kappa$，自然映射

$$
R\operatorname{Hom}(\mathbb Z^\square[S],C)
\longrightarrow
R\operatorname{Hom}(\mathbb Z[\underline S],C)
$$

是同构，则称 $C$ 为 solid 复形。

右侧可写为

$$
R\Gamma(S,C).
$$

这个记号来自自由伴随 $\operatorname{Hom}(\mathbb Z[\underline S],M)\cong M(S)$。
在极不连通的 $S$ 上，取截面正合，故 $R\Gamma(S,C)$ 可用复形逐项取 $S$ 上的截面
计算。对一般的 $S$，$R\Gamma(S,C)$ 表示导出截面。定义 1.1 要求沿 Dirac
映射限制后，所有次数的延拓问题都与该导出截面相同。
[第一卷的投射自由对象](../volume-1/07_free_objects_and_projectives.md)

## 1.2 solid 派生范畴

**定义 1.2.** solid 派生范畴记为

$$
D_{\square}(\mathbb Z)
\subset D(\mathbf{CondAb}),
$$

它是所有 solid 复形构成的全子范畴。

**命题 1.3.** 若 $C\simeq C'$ 在 $D(\mathbf{CondAb})$ 中同构，则 $C$ solid 当且仅当 $C'$ solid。

**证明.** 定义 1.1 只涉及导出范畴中的 $R\operatorname{Hom}$ 和同构条件。同构对象给出的两个 Hom 复形自然同构，因此 solid 条件保持。证毕。

## 1.3 localization 观点

对每个 profinite 集合 $S$，有自然态射

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S].
$$

记其 cone 为

$$
K_S=\operatorname{Cone}(\mathbb Z[\underline S]\to\mathbb Z^\square[S]).
$$

**命题 1.4.** 复形 $C$ solid 当且仅当对所有 profinite $S$，

$$
R\operatorname{Hom}(K_S,C)\simeq0.
$$

**证明.** 对三角

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S]\to K_S\to
$$

应用 $R\operatorname{Hom}(-,C)$，得到三角

$$
R\operatorname{Hom}(K_S,C)\to
R\operatorname{Hom}(\mathbb Z^\square[S],C)\to
R\operatorname{Hom}(\mathbb Z[\underline S],C)\to.
$$

中间箭头为同构当且仅当前一项为零。证毕。

若用映射空间表达，这说明 solid 复形是对下列态射及其全部整数移位的共同局部对象。

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S]
$$

等价地，用未移位的态射检验映射谱即可。反射的识别见下一节。

## 1.4 solidification

**外部输入定理 1.5（solid 派生识别；Scholze）.** 包含函子

$$
D_{\square}(\mathbb Z)\hookrightarrow D(\mathbf{CondAb})
$$

有左伴随

$$
L^\square:D(\mathbf{CondAb})\to D_{\square}(\mathbb Z).
$$

并且 $L^\square$ 是使所有映射

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S]
$$

变为等价的反射 Bousfield localization：对任意 solid 对象 $C$，自然映射

$$
R\operatorname{Hom}(L^\square M,C)\to R\operatorname{Hom}(M,C)
$$

为等价。

更精确地，自然函子

$$
D(\mathbf{Solid})\longrightarrow D(\mathbf{CondAb})
$$

全忠实，其本质像正是定义 1.1 的 solid 复形；$L^\square$ 是心脏层
solidification $(-)^\square$ 的总左导出函子。

**来源与边界.** 这是 S26 Theorem 5.8(ii)；把普通 Hom 判别提升为内部
$R\underline{\operatorname{Hom}}$ 判别还使用 S26 Corollary 6.1(iv)。本书不重证
Theorem 5.8 的分解与测度计算，后文只使用这里逐项列出的本质像、伴随和导出函子结论。

**定义 1.6.** $L^\square C$ 称为 $C$ 的派生 solidification。

若 $M$ 是凝聚阿贝尔群，第一卷的 $M^\square$ 是对象层面的 solidification；由
定理 1.5 的“总左导出”陈述，存在自然同构
$H^0(L^\square(M[0]))\cong M^\square$。除非另有幅度或正合性结论，本书不从
这个同构擅自推出任意左导出同调群消失。

## 1.5 solid 对象的生成元

第一卷附录 F 证明：对任意 profinite 集合 $S$，存在集合 $I$ 使

$$
\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}.
$$

因此 solid 理论可用乘积型对象

$$
P_I=\prod_I\underline{\mathbb Z}
$$

来测试。

**外部输入定理 1.7（solid 生成元；Scholze）.** 对每个满足
$|I|<\kappa$ 的集合 $I$，对象

$$
P_I=\prod_I\underline{\mathbb Z}
$$

是 $\mathbf{Solid}$ 中的紧投射对象；这些对象构成生成族，而且每个紧投射 solid
对象都同构于某个 $P_I$。相应地，$D_\square(\mathbb Z)$ 的紧对象恰为可由
这些 $P_I$ 表示的有界复形。

**来源与边界.** 心脏层结论来自 S26 Theorem 5.8(i) 与 Corollary 6.1(i)，导出紧对象
描述来自 Corollary 6.1(ii)。S26 在大凝聚范畴中允许任意小集合 $I$；本书固定
$\kappa$-层级的版本只量化 $|I|<\kappa$，跨层级结论须再使用附录 A.5。

**使用说明.** 本卷后续用该定理计算 solid 张量积和 solid 模。第一卷已经给出 $P_I$ 出现的原因；第二卷需要 Scholze 的结构定理来保证它们控制整个 solid 范畴。

## 1.6 截断与心脏

**外部输入定理 1.8（cohomology 判别；Scholze）.** 对
$C\in D(\mathbf{CondAb})$，以下条件等价：

1. $C$ solid；
2. 对每个 $n\in\mathbb Z$，$H^n(C)$ 是 solid 阿贝尔群。

因此标准 $t$-结构限制到 $D_\square(\mathbb Z)$，其心脏等价于
$\mathbf{Solid}$。

**来源与边界.** 这是 S26 Theorem 5.8(ii) 的 cohomology 判别，不是仅由定义 1.1
形式推出的结论。

这表示：solid 复形的零次同调对象就是第一卷定义的 solid 阿贝尔群，而高次同调对象仍然在 solid 范畴中。

## 1.7 例子

**例 1.9.** $\mathbb Z^\square[S]$ 是 solid 阿贝尔群。由定理 1.8，把它置于
次数 $0$ 即得到满足定义 1.1 的 solid 复形。

**例 1.10.** 若 $P_I=\prod_I\underline{\mathbb Z}$，则 $P_I$ 是 solid。定理
1.7 还给出一个 $\kappa$-小 extremally disconnected 集合 $S$，使 $P_I$ 是
某个 $\mathbb Z^\square[S]$ 的 retract；这里不需要也不声称预先指定的 $I$ 总有
一个典范的 $S$。

**例 1.11（无限测试对象上的严格差异）.** 令
$S=\mathbb N\cup\{\infty\}$ 为离散 $\mathbb N$ 的一点紧化。连续整值函数最终
常值，故

$$
C(S,\mathbb Z)
\cong
\mathbb Z\cdot1\oplus\bigoplus_{n\ge1}\mathbb Z\cdot e_n,
$$

其中 $e_n$ 是 $\{n\}$ 的示性函数。因此

$$
\mathbb Z^\square[S]\bigl(\ast\bigr)
\cong
\operatorname{Hom}(C(S,\mathbb Z),\mathbb Z)
\cong
\mathbb Z\times\prod_{n\ge1}\mathbb Z.
$$

若一份测度的坐标为 $(m,(a_n)_{n\ge1})$，则 $m$ 是总质量，$a_n$ 是单点
$\{n\}$ 的质量。在保留 $\{1\},\ldots,\{N\}$ 与一个尾块的有限商上，尾块
质量是 $m-\sum_{n=1}^N a_n$。拆出下一点时，新的两块质量相加等于原尾块质量，
所以任意这样的整数坐标都给出相容测度。这里要求的是有限开闭分划之间的相容性，
尾块质量可以随 $N$ 无界。

对 Dirac 测度，$\delta_n$ 的坐标为 $(1,u_n)$，$\delta_\infty$ 的坐标为
$(1,0)$，其中 $u_n=(\mathbf 1_{k=n})_{k\ge1}$。有限 Dirac 组合的第二坐标
只有有限支撑，因而漏掉例如 $(0,(1,1,\ldots))$。定理 1.5 倒置这个
Dirac 映射，例 1.9 又说明其目标已 solid，所以它计算了自由凝聚群的固化。

## 1.8 Cone 检测出的反射子范畴

映射的 cofiber $K_S$ 把 solid 条件压缩为

$$
R\operatorname{Hom}(K_S,C)=0.
$$

因此 solid 复形组成由一族右正交条件切出的稳定反射子范畴，外部输入给出的
$L^\square$ 正是其左伴随。无限一点紧化例子还表明这不是空洞条件：有限测试上的 Dirac
映射为同构，到了无限 $S$ 才出现无限支撑测度。下一章将检验该 localization 与张量
相容，并由此在反射子范畴内部定义环与模。

## 练习

[查看本章解答](SOLUTIONS.md#第一章)

<div data-mb-exercise="v2-1-1">

**练习 1.1.** 证明命题 1.4 中的等价。

</div>

<div data-mb-exercise="v2-1-2">

**练习 1.2.** 对有限离散 $S$，说明 $K_S\simeq0$。

</div>

<div data-mb-exercise="v2-1-3">

**练习 1.3.** 若 $C$ solid，解释为什么 $C[n]$ 仍 solid。

</div>

<div data-mb-exercise="v2-1-4">

**练习 1.4.** 设 $M$ 是凝聚阿贝尔群。写出 $M\to L^\square M$ 的伴随泛性质。

</div>
