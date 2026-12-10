# 第三章：解析环的正式条件

前两章固定了整系数测度 $\mathbb Z^\square[S]$。换成一般凝聚环 $A$ 后，可以允许
不同的测度模 $\mathcal M[S]$。先指定 Dirac 映射 $A[\underline S]\to\mathcal M[S]$，
再用它检验由测度模的直和组成的复形。解析环公理要求这项检验在内部导出 Hom 中成立。
定理 3.5 将这一公理转化为对任意 $A$-模的延拓判别，并给出相应的解析化函子。

## 3.0 类型与方差

固定一个有单位结合凝聚环 $A\in\mathbf{CondRing}_\kappa$。记
$A\text{-}\mathbf{Mod}$ 为凝聚阿贝尔群中的左 $A$-模范畴，$D(A)$ 为其无界
导出范畴。只有在讨论对称幺半结构时才额外假设 $A$ 交换。

对 $S\in\mathbf{ED}_\kappa$，$A[\underline S]$ 表示由凝聚集合
$\underline S$ 生成的自由凝聚左 $A$-模。若 $M,N\in D(A)$，则
$R\underline{\operatorname{Hom}}_A(M,N)$ 取值于
$D(\mathbf{CondAb}_\kappa)$；去掉下划线的 $R\operatorname{Hom}_A$ 才表示
取全局截面后的普通导出 Hom 复形。

具体地，若 $T$ 是极不连通测试空间，在 $T$ 上取内部 Hom 的派生截面等于

$$
R\Gamma(T,R\underline{\operatorname{Hom}}_A(M,N))
\simeq R\operatorname{Hom}_A\!\left(M\otimes_{\underline{\mathbb Z}}^L
\mathbb Z[\underline T],N\right).
$$

第一卷的自由凝聚群代表取截面，随后用张量与内部 Hom 的伴随得到上式。
当 $T=*$ 时，张量因子是单位，所以只得到全局 Hom。解析公理的内部比较保留了
每个 $T$ 的参数信息。[S26 Definition 7.4 后的说明](https://arxiv.org/html/2605.03658v1)

## 3.1 Theory of measures

**定义 3.1（测度理论；S26 Definition 7.1）.** 凝聚环 $A$ 上的 theory of
measures 是以下数据：

1. 一个协变函子
   $$
   \mathcal M:\mathbf{ED}_\kappa\longrightarrow A\text{-}\mathbf{Mod},
   \qquad S\longmapsto\mathcal M[S];
   $$
2. 对极不连通空间的每个有限不交并，要求各包含映射诱导的自然箭头是同构。
   有限和在 $A$-模范畴中也是有限积，故可写为
   $$
   \mathcal M[S]\oplus\mathcal M[T]\xrightarrow{\ \sim\ }\mathcal M[S\sqcup T],
   \qquad \mathcal M[\varnothing]\cong0;
   $$
3. 一个对 $S$ 自然的 Dirac 映射
   $$
   \delta_S:\underline S\longrightarrow U(\mathcal M[S]),
   $$
   其中 $U$ 忘掉 $A$-模结构。

由自由模伴随，$\delta_S$ 唯一延拓为 $A$-线性态射

$$
A[\underline S]\longrightarrow\mathcal M[S].
$$

组合 $(A,\mathcal M)$ 在验证下一节公理之前只称为**预解析数据**。

**边界 3.2（非离散底环）.** 当 $A$ 离散时，有限不交并条件可把
$S\mapsto\mathcal M[S]$ 延拓为自由模 $A[\underline S]$ 之间态射上的加性
函子。一般凝聚环上，这个延拓不是定义 3.1 的形式后果；不能把“对连续映射协变”无标记地
升级为“对所有自由 $A$-模态射协变”。

## 3.2 Analytic 公理

**定义 3.3（analytic ring；S26 Definition 7.4）.** 预解析数据
$(A,\mathcal M)$ 称为 analytic ring，如果对任意非负同调次数的复形

$$
C_\bullet:\quad \cdots\longrightarrow C_2\longrightarrow C_1
\longrightarrow C_0\longrightarrow0,
$$

只要每个 $C_i$ 都是若干对象 $\mathcal M[T]$、
$T\in\mathbf{ED}_\kappa$ 的集合指标直和，就对每个
$S\in\mathbf{ED}_\kappa$ 有等价

$$
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C_\bullet)
\xrightarrow{\ \sim\ }
R\underline{\operatorname{Hom}}_A(A[\underline S],C_\bullet)
$$

于 $D(\mathbf{CondAb}_\kappa)$ 中成立。箭头由
$A[\underline S]\to\mathcal M[S]$ 在第一变量反变地诱导。

**量词说明.** 公理量化的是上述整类可能无界向左的复形，不只是单个
$\mathcal M[T]$、有限直和或 bounded complex。只验证 degree zero Hom 判别不足以
证明预解析数据是 analytic ring。

## 3.3 心脏与派生局部对象

**定义 3.4.** 凝聚左 $A$-模 $N$ 称为 $(A,\mathcal M)$-解析模，如果对每个
$S\in\mathbf{ED}_\kappa$，自然映射

$$
\operatorname{Hom}_A(\mathcal M[S],N)
\longrightarrow
\operatorname{Hom}_A(A[\underline S],N)
\cong N(S)
$$

是同构。记这些对象的满子范畴为
$(A,\mathcal M)\text{-}\mathbf{Mod}$。

**外部输入定理 3.5（analytic 结构定理；Scholze）.** 若
$(A,\mathcal M)$ 满足定义 3.3，则：

1. $(A,\mathcal M)\text{-}\mathbf{Mod}$ 是对所有极限、余极限和扩张封闭的
   阿贝尔范畴；$\mathcal M[S]$ 构成紧投射生成族。
2. 包含函子有左伴随
   $$
   L^0_{(A,\mathcal M)}:A\text{-}\mathbf{Mod}
   \longrightarrow(A,\mathcal M)\text{-}\mathbf{Mod},
   $$
   它是把 $A[\underline S]\mapsto\mathcal M[S]$ 余极限延拓所得的唯一函子。
3. 自然函子
   $$
   D((A,\mathcal M)\text{-}\mathbf{Mod})\longrightarrow D(A)
   $$
   全忠实。本质像由对每个极不连通 $S$ 满足
   $$
   R\operatorname{Hom}_A(\mathcal M[S],C)
   \xrightarrow{\sim}
   R\operatorname{Hom}_A(A[\underline S],C)
   $$
   的 $C$ 构成。在此条件下，相应内部导出 Hom 也等价。另一种判别是每个
   $H^n(C)$ 都是解析模。
4. 该导出满子范畴的包含有左伴随
   $$
   L_{(A,\mathcal M)}:D(A)\longrightarrow D(A,\mathcal M),
   $$
   即 $L^0_{(A,\mathcal M)}$ 的总左导出函子。
5. 若 $A$ 交换，则心脏和导出范畴各有唯一的对称幺半张量，使相应解析化函子为
   对称幺半函子。

**来源与外部边界.** 这是 S26 Proposition 7.5。本书在附录 C、E、K、O、X 中证明
反射局部化和张量下降的一般形式，但不重证“定义 3.3 的公理推出上述全部结论”的核心
论证。

**警告 3.6（underived 与 derived tensor 的边界）.** S26 Warning 7.6 指出，在最大
一般性下，导出 analytic tensor 未必已知是心脏层 analytic tensor 的总左导出函子。
这等价于要求：对所有极不连通 $S,T$，把 $S\times T$ 由极不连通对象作单纯分解
后计算的解析化集中在次数零。$S\times T$ 未必极不连通，这里的派生测度
由分解计算。第四章 §4.4 说明它为何出现于两个解析自由模的张量。

## 3.4 Cone 判别是推论，不是 analytic 公理

对 $S\in\mathbf{ED}_\kappa$，在稳定增强中定义

$$
K_S^{\mathcal M}
=\operatorname{cofib}\left(A[\underline S]\to\mathcal M[S]\right).
$$

**命题 3.7（局部对象的 cone 判别）.** 对 $C\in D(A)$，以下条件等价：

1. 对每个 $S$，
   $$
   R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
   \to R\underline{\operatorname{Hom}}_A(A[\underline S],C)
   $$
   是等价；
2. 对每个 $S$，
   $$
   R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)\simeq0.
   $$

**证明.** 对 defining cofiber sequence 应用第一变量反变的
$R\underline{\operatorname{Hom}}_A(-,C)$，得到 fiber sequence

$$
R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(\mathcal M[S],C)
\longrightarrow
R\underline{\operatorname{Hom}}_A(A[\underline S],C).
$$

稳定范畴中后一箭头为等价当且仅当其 fiber 为零。对每个 $S$ 取交即得。证毕。

**逻辑边界 3.8.** 对任意预解析数据，可将 Dirac 态射连同全部整数移位作为
一组待倒置的态射，构造一般的反射局部化。它用全局 Hom 来定义局部对象。
定理 3.5 才把这个全局判别与上述内部判别、解析模的导出范畴以及交换底环上的
张量理想性联系起来。见[一般的可展示局部化](K_monoidal_bousfield_localization_details.md)
及[测度数据的失败例](I_analytic_ring_axioms_and_failure_modes.md)。

## 3.5 Solid 与 liquid 接口

**解析环态射.** 设 $(A,\mathcal M)$、$(B,\mathcal N)$ 是解析环。解析环
态射是满足下列条件的凝聚环态射 $A\to B$：对每个
$S\in\mathbf{ED}_\kappa$，限制标量后的 $\mathcal N[S]$ 是
$(A,\mathcal M)$-解析模。这一约定见 S26 Proposition 7.7 前的定义。
下面把该命题的派生换底写成伴随。记 $L_B=L_{(B,\mathcal N)}$，记
$\operatorname{Res}_A$ 为限制标量。每个目标解析模都是 $\mathcal N[S]$ 的余极限。
限制标量保持余极限，源解析模又对余极限封闭，因此限制标量把目标解析模送到源解析模。
导出层的同一结论由限制标量的 $t$-正合性和定理 3.5(3) 得到。
对源解析复形 $C$ 和目标解析复形 $D$，先用目标解析化的伴随，再用普通扩张标量的伴随，
便得到

$$
\operatorname{Map}_{D(B)}\bigl(L_B(B\otimes_A^LC),D\bigr)
\simeq
\operatorname{Map}_{D(A)}(C,\operatorname{Res}_A D).
$$

因此解析换底是在普通派生扩张标量后施加 $L_B$。两个解析导出范畴均为所在环境
范畴的满子范畴，上式的两端可直接作为它们的映射空间使用。若起初 $C$ 是
任意 $A$-复形，上式右侧只依赖其源解析化 $L_{(A,\mathcal M)}C$，因为
$\operatorname{Res}_A D$ 已解析。这便给出两步函子经过源解析化的因子分解。
第四章例 4.8 计算底环恒等而测度改变时的这个函子。

**例 3.9（solid 是 analytic ring）.** 取离散凝聚环 $A=\underline{\mathbb Z}$，
并令

$$
\mathcal M[S]=\mathbb Z^\square[S].
$$

S26 Theorem 5.8 与 Proposition 7.5 断言这是 analytic ring，且

$$
(\mathbb Z,\mathbb Z^\square)\text{-}\mathbf{Mod}=\mathbf{Solid},
\qquad
D(\mathbb Z,\mathbb Z^\square)=D_\square(\mathbb Z).
$$

这两个等号是外部结构定理的识别，不是把符号代入定义后便自动成立。

**反例 3.10（普通 Radon 测度不够）.** 在通常拓扑实数
$\underline{\mathbb R}$ 上取有界 signed Radon measures
$\mathcal M_1[S]$，会得到一套 theory of measures，但它不是 analytic ring。
Ribe 的非局部凸扩张给出 analytic 公理失败的障碍。S26 Example 7.10 记录此失败，
Theorem 7.11 则以 $\mathcal M_{<p}$、$0<p\le1$ 修复它。第五章将精确定义相应
$p$-liquid 模。

## 3.6 定义、公理与结构定理的分界

定义 3.3 的检验对象是由测度模组成的复形。通过公理以后，定理 3.5(3) 才用全局
导出 Hom 识别哪些任意复形已经解析。第四章从这个识别出发，计算自由模的解析化。

## 练习

[查看本章解答](SOLUTIONS.md#第三章)

<div data-mb-exercise="v2-3-1">

**练习 3.1.** 检查定义 3.1 中空不交并为何强制
$\mathcal M[\varnothing]=0$。

</div>

<div data-mb-exercise="v2-3-2">

**练习 3.2.** 证明命题 3.7，并标明使用的是 internal derived Hom。

</div>

<div data-mb-exercise="v2-3-3">

**练习 3.3.** 说明只对 $C=\mathcal M[T][0]$ 检查 Hom 等价为何弱于定义 3.3。

</div>

<div data-mb-exercise="v2-3-4">

**练习 3.4.** 列出从 solid theory 得到例 3.9 时使用的 S26 Theorem 5.8 的两项结论。

</div>

<div data-mb-exercise="v2-3-5">

**练习 3.5.** 解释警告 3.6 中 degree-zero 集中性在何处进入
underived/derived tensor 比较。

</div>
