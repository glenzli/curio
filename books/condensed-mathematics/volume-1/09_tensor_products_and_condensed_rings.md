# 第九章：张量积与凝聚环

在两点空间 $S=\{0,1\}$ 上，取 $e_0,e_1:S\to\mathbb Z$ 为两个单点的指示函数。
双加性映射 $(u,v)\mapsto u(0)v(1)$ 把逐点张量中的 $e_0\otimes e_1$ 送到 $1$，
所以这个张量非零。沿任一单点限制时，其中一个因子为零，于是所得张量也为零。
由第四章的局部零判据，层化会消掉这个元素。用层化后的张量表示双加性映射，
就能定义凝聚环的乘法与单位。

## 9.1 Sheaf 范畴中的张量积

设 $A,B\in\mathbf{CondAb}$。先在预层层面定义

$$
P_{A,B}(S)=A(S)\otimes_{\mathbb Z}B(S),
\qquad S\in\mathbf{CHaus}.
$$

这给出阿贝尔群值预层

$$
P_{A,B}:\mathbf{CHaus}^{\operatorname{op}}\to\mathbf{Ab}.
$$

它一般不一定是 sheaf。因此需要 sheafification。

**定义 9.1.** 凝聚阿贝尔群 $A$ 与 $B$ 的张量积定义为

$$
A\otimes B=a(P_{A,B}),
$$

其中 $a$ 是阿贝尔群值 sheafification。

**注 9.2.** 这个定义与一般 sheaf of abelian groups 的张量积一致。张量积不是简单逐点张量；逐点张量后还要 sheafification。

## 9.2 泛性质

**定义 9.3.** 设 $A,B,C\in\mathbf{CondAb}$。一个双加性态射

$$
A\times B\to C
$$

是指对每个 $S$ 给出双加性映射

$$
A(S)\times B(S)\to C(S),
$$

并且这些映射关于 $S$ 自然。这里 $A\times B$ 取底层凝聚集合的乘积，双加性是对每个因子分别加性的要求。记这些态射的集合为 $\operatorname{Bilin}(A,B;C)$。

**命题 9.4.** 张量积 $A\otimes B$ 表示双加性态射。即有自然双射

$$
\operatorname{Hom}_{\mathbf{CondAb}}(A\otimes B,C)
\cong
\operatorname{Bilin}(A,B;C).
$$

**证明.** 由 sheafification 的泛性质，

$$
\operatorname{Hom}_{\mathbf{CondAb}}(a(P_{A,B}),C)
\cong
\operatorname{Hom}_{\operatorname{PSh}(\mathbf{CHaus};\mathbf{Ab})}(P_{A,B},C).
$$

右侧逐点使用普通阿贝尔群张量积泛性质，等价于给出自然的双加性映射

$$
A(S)\times B(S)\to C(S)
$$

对所有 $S$ 成立。证毕。

## 9.3 单位对象

**定义 9.5.** 记 $\mathbb Z$ 为离散拓扑阿贝尔群，$\underline{\mathbb Z}$ 为对应凝聚阿贝尔群。

**命题 9.6.** $\underline{\mathbb Z}$ 是 $\mathbf{CondAb}$ 中张量积的单位对象：

$$
\underline{\mathbb Z}\otimes A\simeq A.
$$

**证明.** 命题 9.4 把到 $C$ 的态射识别为自然双加性映射族 $b_S$。令
$u_S(a)=b_S(1,a)$，其中 $1$ 是常值函数，便得到层态射 $u:A\to C$。
给定这样的 $u$，整数值函数 $n\in\underline{\mathbb Z}(S)$ 有有限开闭纤维分解
$S=\coprod_k S_k$，其中 $S_k=n^{-1}(k)$ 只取非空纤维。在每个 $S_k$ 上
令 $b_S(n,a)|_{S_k}=k\,u_S(a)|_{S_k}$，再用层条件粘合。这是自然双加性映射，
因为限制拉回相应分解，而检查两个整数值函数的加法时可以取共同开闭细分。
任何原来的 $b_S$ 在 $S_k$ 上都必须取这个值，所以两种构造互逆。由 Yoneda
得到左单位同构，交换两个因子得到右单位同构。证毕。

**注 9.7.** 对应于 $u=\operatorname{id}_A$ 的单位映射在局部把 $n\otimes a$
送到 $na$。逆映射把 $a$ 送到由 $1\otimes a$ 表示的层截面。

## 9.4 对称幺半结构

**定理 9.8.** $\mathbf{CondAb}$ 配备张量积 $\otimes$ 和单位对象 $\underline{\mathbb Z}$，成为对称幺半范畴。

**证明.** 交换因子给出交换约束。对三个因子，任意自然三加性映射
$A(S)\times B(S)\times C(S)\to D(S)$ 先在 $A,B$ 中逐对象线性延拓。
$A\otimes B$ 的截面可局部由逐对象张量表示。给定第三个输入，将线性延拓值在
覆盖上粘合，就得到对 $(A\otimes B),C$ 的自然双加性映射。不同局部表示在
交叠的一个细化上相等，所以在 $D$ 中可唯一粘合。加法和限制也可在共同细化上
检验。反向沿纯张量映射限制。故 $(A\otimes B)\otimes C$ 表示自然三加性映射族。
先线性延拓 $B,C$，同样得到 $A\otimes(B\otimes C)$ 的表示式。于是存在
唯一的结合约束，把 $(a\otimes b)\otimes c$ 送到 $a\otimes(b\otimes c)$。

这个论证同样适用于更多因子。任何给定括号次序的张量积到一个层的态射，由其在
各测试对象的纯张量上的值唯一决定。五边形的两条复合都保持元素次序，六边形的
两条复合给出同一个置换。单位三角的两条复合在 $a\otimes n\otimes b$ 上分别按
$na\otimes b$ 和 $a\otimes nb$ 计算。在 $n$ 的每个开闭纤维上，这两个截面
因普通整数双线性而相等，再由层的分离性得到全局相等。故全部相容性条件成立。证毕。

## 9.5 凝聚环

**定义 9.9.** 凝聚环（condensed ring）是 $\mathbf{CondAb}$ 中的交换环对象。也就是说，它是凝聚阿贝尔群 $R$，配备乘法和单位

$$
\mu:R\otimes R\to R,
\qquad
\eta:\underline{\mathbb Z}\to R,
$$

满足结合律、交换律和单位律。

等价地，凝聚环可以理解为 $\mathbf{CHaus}$ 上的环值 sheaf：

$$
R:\mathbf{CHaus}^{\operatorname{op}}\to\mathbf{Ring}
$$

其底层阿贝尔群值函子是凝聚阿贝尔群。具体地，$\mu$ 等价于自然的逐对象双加性乘法，
$\eta$ 由单点的单位元决定。沿单点映射拉回，得到每个测试对象上的单位。
结合律和交换律在纯张量上就是普通环公理，因此两个描述互相给出。

**注 9.10.** 这里 $\mathbf{Ring}$ 默认指交换含幺环范畴。若需要非交换环，应另作说明。

## 9.6 拓扑环给出的凝聚环

**定义 9.11.** 设 $R$ 是拓扑环。定义

$$
\underline R(S)=\operatorname{Cont}(S,R),
\qquad S\in\mathbf{CHaus}.
$$

点态加法、乘法和单位使 $\underline R(S)$ 成为环。

**命题 9.12.** 若 $R$ 是拓扑环，则 $\underline R$ 是凝聚环。

**证明.** 第三章已证明底层集合值函子是 sheaf，第四章已说明拓扑阿贝尔群给出凝聚阿贝尔群。由于 $R$ 的乘法

$$
R\times R\to R
$$

和单位映射 $*\to R$ 连续，它们逐点给出自然的乘法和单位。环公理在每个 $S$ 上逐点成立。因此 $\underline R$ 是凝聚环。证毕。

**例 9.13.** 离散交换环 $R$ 给出凝聚环 $\underline R$。对紧 Hausdorff 空间 $S$，

$$
\underline R(S)=\operatorname{Cont}(S,R_{\operatorname{disc}})
$$

是局部常值 $R$-值函数环。

## 9.7 张量积与自由对象

若 $S\in\mathbf{CHaus}$，自由凝聚阿贝尔群 $\mathbb Z[\underline S]$ 满足

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)\cong A(S).
$$

张量积与自由对象有如下关系。

对凝聚环 $R$，定义

$$
R[\underline S]=R\otimes \mathbb Z[\underline S].
$$

它将成为自由 $R$-模。

## 9.8 粘合后的乘法

逐点张量经 sheafification 后表示凝聚双线性态射，因而给出真正的
$A\otimes B$；$\underline{\mathbb Z}$ 由相同泛性质成为单位。凝聚环随之成为
$\mathbf{CondAb}$ 中的交换环对象，拓扑环的连续运算则产生基本例子。最后的公式
$R[\underline S]=R\otimes\mathbb Z[\underline S]$ 已经预示了模论：下一章将证明
它表示 $S$ 上取值，并在 $S$ 极不连通时成为投射 $R$-模。

## 练习

[查看本章解答](SOLUTIONS.md#第九章)

<div data-mb-exercise="v1-9-1">

**练习 9.1.** 证明命题 9.4 中的自然双射确实与态射复合相容。

</div>

<div data-mb-exercise="v1-9-2">

**练习 9.2.** 设 $R$ 是离散环，$S$ 是有限离散空间。证明

$$
\underline R(S)\cong R^S.
$$

</div>

<div data-mb-exercise="v1-9-3">

**练习 9.3.** 写出凝聚环定义中的结合律和单位律交换图。

</div>

<div data-mb-exercise="v1-9-4">

**练习 9.4.** 取 $A=B=\underline{\mathbb Z}$、$S$ 为 $m$ 点离散空间，
计算逐点张量到所有单点张量之积的限制映射及其核。哪些 $m$ 已足以使分离性失败？

</div>
