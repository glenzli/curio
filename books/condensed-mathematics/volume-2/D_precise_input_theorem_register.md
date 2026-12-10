# 附录 D：第二卷输入定理登记表

## D.0 目标

本附录把第二卷使用的外部输入定理拆成较小颗粒，避免“Scholze 结构定理”这样过粗的引用。每个条目包含：精确形式、使用位置、不可省略的假设和本书不证明的部分。

## D.1 solidification 存在

**输入定理 D.1.** 设 $K_S$ 为

$$
\operatorname{Cone}(\mathbb Z[\underline S]\to\mathbb Z^\square[S])
$$

其中 $S$ 遍历 profinite 集合。全子范畴

$$
D_\square(\mathbb Z)
=
\{C\in D(\mathbf{CondAb})\mid
R\operatorname{Hom}(K_S,C)=0\ \forall S\}
$$

的包含函子有左伴随 $L^\square$。

**使用位置.** 第一章定义派生 solidification；第四章与 analyticization 类比。

**不可省略的假设.** $S$ 取自一个集合大小控制下的测试对象族；$D(\mathbf{CondAb})$ 的可展示性和稳定性被使用。

**本书不证明.** presentable stable category 层面的局部化存在性和 condensed derived category 的可展示性。

**证明模块位置.** 附录 V 证明集合生成局部化的稳定形式后果、$K_S$-正交判别和 Dirac-to-measure cone 局部对象口径；与 Scholze solidification 的识别仍为输入。

## D.2 solid tensor 下降

**输入定理 D.2.** D.1 中 localization 的核是张量理想。因此

$$
M\otimes^{L,\square}N=L^\square(M\otimes^LN)
$$

给出 $D_\square(\mathbb Z)$ 上的闭对称幺半结构。

**使用位置.** 第二章 solid 环、solid 模、solid 张量积。

**不可省略的假设.** 张量积必须是 $D(\mathbf{CondAb})$ 中的派生张量；无限乘积对象必须在 solid localization 后处理。

**本书不证明.** $K_S$ 生成的核对张量稳定。

**证明模块位置.** 附录 W 证明张量理想性的生成元判别，并把本条归约到 profinite 测度张量计算和 $\ker L^\square=\mathcal N_\square$。

## D.3 profinite solid tensor 公式

**输入定理 D.3.** 对 profinite 集合 $S,T$，有自然等价

$$
\mathbb Z^\square[S]\otimes^{L,\square}
\mathbb Z^\square[T]
\simeq
\mathbb Z^\square[S\times T].
$$

**使用位置.** 第二章、第四卷 solid 张量例子。

**不可省略的假设.** $S,T$ 是 profinite；张量积是导出 solid 张量积。

**边界反例.** 普通阿贝尔群中

$$
\left(\prod_n\mathbb Z\right)\otimes\mathbb Q
\to
\prod_n\mathbb Q
$$

不是满射；因此不能用普通张量积推导 D.3。

**证明模块位置.** 附录 W 说明本公式如何推出 $K_S\otimes \mathbb Z[\underline T]$ 被 solidification 杀掉，并由此推出 solid kernel 张量理想性。

## D.4 analytic ring localization

**输入定理 D.4.** 若 $(A,\mathcal M)$ 是 analytic ring，则由

$$
K_S^{\mathcal M}=
\operatorname{Cone}(A[\underline S]\to\mathcal M[S])
$$

定义的解析对象范畴

$$
D(A,\mathcal M)
=
\{C\in D(A)\mid
R\underline{\operatorname{Hom}}_A(K_S^{\mathcal M},C)=0\ \forall S\}
$$

是反射局部子范畴。若底环 $A$ 交换，局部化与对称幺半张量相容。

**使用位置.** 第三、四章。

**不可省略的假设.** $(A,\mathcal M)$ 必须满足第二卷定义 3.3 的复形级 analytic
公理：对所有由 $\mathcal M[T]$ 的直和组成的非负同调复形，internal derived Hom
比较为等价。任意测度赋值、cone 正交类或反射存在性都不能替代该公理。

**本书不证明.** S26 Proposition 7.5 从 Definition 7.4 推出阿贝尔心脏、导出全嵌入、
Bousfield localization 与张量相容的核心论证。S26 Warning 7.6 的
underived/derived tensor 集中性不包含在本条中。

**来源定位.** S26 Definition 7.4、Proposition 7.5、Warning 7.6。

**证明模块位置.** 附录 X 证明 analytic cone 局部对象、analyticization 泛性质、analytic tensor 下降的形式部分，并说明 solidification 是特例。

## D.5 liquid analytic ring

**输入定理 D.5.** 对 $0<p\le 1$，$(\mathbb R,\mathcal M_{<p})$ 是 analytic ring，其解析模范畴给出 $p$-liquid 实向量空间。

**使用位置.** 第五章、第三卷 Dolbeault/liquid 模型。

**不可省略的假设.** 必须固定 $0<p\le1$，并使用
$\mathcal M_{<p}[S]=\bigcup_{0<q<p}\mathcal M_q[S]$。普通 Radon measures
$\mathcal M_1$ 和单个 $\mathcal M_p$ 都不能替代 $<p$ 构造。

**本书不证明.** $\mathcal M_{<p}$ 满足 analytic ring 条件，以及 liquid 延拓、
cokernel presentation 和 Hom 判别的等价。

**来源定位.** S26 Theorem 7.11、SA26 Theorems 6.5–6.6 与 9.1、
CS26 Definition 2.13 与 Theorem 3.11。

**证明模块位置.** 附录 S、Z 证明接受该 analytic ring 输入后，finite-dimensional realization、Fredholm cohomology 和 Dolbeault 类型检查的形式后果。

## D.6 经典完备空间的 liquid membership

**输入定理 D.6.** 固定 $0<p\le1$。若 $E$ 是 $p$-Banach 空间，则

$$
\underline E(S)=\operatorname{Cont}(S,E)
$$

是 $p$-liquid；逆极限保持 $p$-liquid。因此每个实 Fréchet 空间的凝聚化对所有
$0<p\le1$ 都 $p$-liquid。

**使用位置.** 第五章、附录 J、P、S、Z；第三卷 Dolbeault Fréchet 复形的对象类型。

**适用范围.** 这里 $\mathcal L_p(E)$ 表示
$\underline E\in\mathbf{Liquid}_p$。D.6 的结论针对 $p$-Banach 空间及其逆极限。

**本书不证明.** $p$-Banach 紧子集的 $p$-convex 控制及其推出的 liquid Hom
判别。

**书内完成部分.** 命题 5.9 与 Z.6 把凝聚满态射刻画为参数族的局部连续提升。
命题 5.10、推论 5.11 证明 Fréchet 空间之间的连续满射满足该判别。附录 P、S、Z
由此得到闭值域 Fréchet 复形的上同调比较。

**来源定位.** CS26 Theorem 2.14、Lemma 2.16 及其后关于 inverse limits 的推论。

## D.7 Huber pair 的解析化

**输入定理 D.7.** 离散 Huber pair $(A,A^+)$ 给出 analytic ring
$(A,A^+)^\square$。对 rational 开集，解析换底是全忠实忘却函子的正合左伴随。
交叠上局部化相容，有限 rational 覆盖上的局部化联合检测零对象。

**使用位置.** 第六章。

**不可省略的假设.** $A^+$ 不能省略；它控制有界元素和 rational domain。

**来源定位.** S26 Definition 9.1、Propositions 9.3、10.1–10.2、Lemma 10.3。
S26 Theorem 9.8 陈述范畴下降，RC26 Theorem 5.6.8 给出 light 口径的对应结果。

**证明模块位置.** 附录 Y 使用交叠相容性的反射局部化与对零对象的联合检测，
通过有限极限证明 rational Čech 下降。

## D.8 Fréchet-Fredholm/Hodge 输入

**输入定理 D.8.** 无边界紧光滑流形或紧复流形上的椭圆 Fréchet 复形满足闭值域、Fredholm
有限性和 Hodge 分解；Green operators 与 Hodge projections 在光滑 Fréchet 拓扑中连续，
给 exact/coexact/harmonic 的连续 splitting；Dolbeault 复形的 Fréchet cohomology 与
sheaf cohomology 相容。

**使用位置.** 附录 P、附录 S；第三卷第四、五章和 Hodge/Fredholm 有限性附录。

**假设.** 使用紧性、椭圆性和光滑截面的 Fréchet 拓扑。

**本书不证明.** parametrix、椭圆估计、Hodge decomposition、Dolbeault-Fredholm 定理。

**证明模块位置.** 附录 P、Z 和第三卷附录 Z、AA 证明闭值域、Fredholm 和 Hodge 输入被接受后的 liquid/analytic 类型后果。

## D.9 紧支撑推前与右伴随

**输入定理 D.9.** 对有限型仿射映射
$\operatorname{Spec}A\to\operatorname{Spec}\mathbb Z$，令
$A^\square=(A,A)^\square$。紧支撑推前是

$$
f_!:D(A^\square)\xrightarrow{j_!}D((A,A_{\mathbb Z}^+)^\square)
\longrightarrow D(\mathbb Z^\square),
$$

它满足投影公式、保持紧对象，且有右伴随 $f^!$。

**使用位置.** 第七章和第三卷 Serre duality 语言。

**来源定位.** S26 Theorems 8.1–8.2，仿射直线的边界计算见 Observation 8.12。
相对有限型情形及有限 Tor 维数的作用见 S26 Theorem 8.13。

**本书不证明.** 边界项构造、compact generation 验证和投影公式。

## D.10 与附录 T 的对应

| 附录 T 编号 | 本附录条目 | 说明 |
| --- | --- | --- |
| T-I | D.1 | solid 反射局部化 |
| T-II | D.2 | solid kernel 张量理想性 |
| T-III | D.3 | profinite 测度张量公式 |
| T-IV | D.4 | analytic ring 反射局部化 |
| T-V | D.4 | analytic kernel 张量理想性包含在 analytic ring localization 条件中 |
| T-VI | D.7 | Huber pair rational localization 与 Čech descent |
| T-VII | D.5 | $p$-liquid analytic ring |
| T-VIII | D.6 | Banach/Fréchet 凝聚化的 liquid membership，Fréchet 正合性见推论 5.11 |
| T-IX | D.8 | Fréchet Fredholm/Hodge 输入 |

## D.11 引用规则

正文以后引用本附录时，应写成：

- “由输入定理 D.1”而不是“由 Scholze 定理”。
- “由输入定理 D.3 的 profinite 假设”而不是“由 solid 张量积公式”。
- “由输入定理 D.4 的 analytic ring 条件”而不是“由解析化存在”。
- “由输入定理 D.6 得 Fréchet 项的 membership，由推论 5.11 得 Fréchet
  满射的凝聚正合性”。

这样可以强制读者看到每个结论的精确假设。
