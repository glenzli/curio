# 第四章：解析化与 Bousfield localization

第三章给出了解析化的存在性。对同一个极不连通空间 $S$，自由凝聚模
$A[\underline S]$ 进入解析范畴后应变成哪个对象？用这个问题可以同时看出伴随的
泛性质、局部化核的生成元，以及解析张量为什么带有一次解析化。
对每条 Dirac 映射取余纤维，就可以把原来的延拓问题写成映到局部对象时的消失条件。

## 4.1 局部对象与零化对象

固定解析环 $(A,\mathcal M)$。沿用命题 3.7 的 $K_S^{\mathcal M}$。
由定理 3.5(3)，有以下局部性判别。

**定义 4.1.** 称 $C\in D(A,\mathcal M)\subset D(A)$ 为 $\mathcal M$-局部对象。
等价地，对每个极不连通 $S$，有
$R\operatorname{Hom}_A(K_S^{\mathcal M},C)\simeq 0$。换用内部导出 Hom 也给出
同一类对象。

**定义 4.2.** 对象 $N\in D(A)$ 称为 $\mathcal M$-零化对象，如果对所有 $\mathcal M$-局部对象 $C$，

$$
R\operatorname{Hom}_A(N,C)\simeq0.
$$

两个定义分别约束箭头的两端。局部对象 $C$ 位于第二变量，
用每个 Dirac 余纤维测试。零化对象 $N$ 位于第一变量，
用所有已知局部对象测试。这两类对象在下面分别由 $LC\simeq C$ 和 $LN\simeq0$ 识别。

## 4.2 解析化函子

**解析化 4.3.** 写 $L=L_{(A,\mathcal M)}$。由定理 3.5(4)，$L$ 是
$D(A,\mathcal M)\hookrightarrow D(A)$ 的左伴随。它在稳定范畴之间保持有限
余极限，因此正合。

**泛性质 4.4.** 对任意 $C\in D(A)$ 和任意解析对象 $N\in D(A,\mathcal M)$，有自然同构

$$
R\operatorname{Hom}_A(L_{(A,\mathcal M)}C,N)
\simeq
R\operatorname{Hom}_A(C,N).
$$

**证明.** 记单位为 $\eta_C:C\to LC$。对任意整数 $n$，$N[n]$ 仍局部。
伴随给出沿 $\eta_C$ 预合成的双射
$\operatorname{Hom}_{D(A)}(LC,N[n])\cong\operatorname{Hom}_{D(A)}(C,N[n])$。
这些双射正是比较映射在所有 $H^n$ 上的值，故全局导出 Hom 映射是拟同构。证毕。

## 4.3 Bousfield localization 表述

**命题 4.5.** 若解析化函子存在，则对任意 $C$，cofiber

$$
\operatorname{cofib}(C\to L_{(A,\mathcal M)}C)
$$

是 $\mathcal M$-零化对象。

**证明.** 记单位态射的余纤维为 $Q$。对任意局部对象 $N$，取
$R\operatorname{Hom}_A(-,N)$，得到以 $R\operatorname{Hom}_A(Q,N)$ 为纤维的
序列。泛性质 4.4 识别后两项，故纤维为零。证毕。

**命题 4.6（自由凝聚模的解析化）.** 对每个极不连通 $S$，Dirac 映射诱导
自然同构

$$
L A[\underline S]\simeq\mathcal M[S].
$$

**证明.** 取零化对象 $P$，在泛性质 4.4 中令 $N=LP$，可得
$R\operatorname{Hom}_A(LP,LP)\simeq0$。恒等态射为零，故 $LP\simeq0$。
反过来，若 $LP\simeq0$，同一泛性质说明 $P$ 为零化对象。由定义 4.1，
$K_S^{\mathcal M}$ 为零化对象，所以 $L$ 倒置 Dirac 映射。定理 3.5(1)、(3)
给出 $\mathcal M[S]\in D(A,\mathcal M)$，故 $L\mathcal M[S]\simeq\mathcal M[S]$。
证毕。

## 4.4 解析张量积

若 $A$ 交换，则 $D(A)$ 有派生张量积 $\otimes_A^L$。

**解析张量积 4.7.** 由定理 3.5(5)，$A$ 交换时，$D(A,\mathcal M)$ 的派生张量为

$$
C\otimes_{(A,\mathcal M)}^L D
=
L_{(A,\mathcal M)}(C\otimes_A^L D)
$$

其中 $C,D$ 在右边先视为 $D(A)$ 中的对象。核为张量理想是公式的结构输入。
与心脏张量的比较另用警告 3.6 的集中性条件。

环境张量的单位是自由模 $A[\underline *]=A$，解析张量的单位则为其解析化
$L A\simeq\mathcal M[*]$。

例如取极不连通的 $S,T$。自由 $A$-模的张量代表两组生成元上的双线性映射，
所以 $A[\underline S]$ 与 $A[\underline T]$ 的普通张量是
$A[\underline{S\times T}]$。这两个自由模投射且平坦，普通张量已计算派生张量。
用命题 4.6 和解析化的幺半性，得到

$$
\mathcal M[S]\otimes_{(A,\mathcal M)}^L\mathcal M[T]
\simeq L_{(A,\mathcal M)} A[\underline{S\times T}].
$$

右边使用的是自由凝聚模的解析化。它在 $S\times T$ 为极不连通对象时由
命题 4.6 集中在零次。一般用极不连通对象分解后计算，零次集中性正是警告 3.6
要检查的内容。[第一卷的平坦性与派生张量](../volume-1/11_derived_tensor_and_tor.md)

## 4.5 与 solidification 的比较

例 3.9 在 $(A,\mathcal M)=(\mathbb Z,\mathbb Z^\square)$ 时将局部范畴识别为
$D_\square(\mathbb Z)$，所以解析化函子是 $L^\square$，公式 4.7 恢复定义 2.1。

**例 4.8（底环相同的解析换底）.** 取 $A=\underline{\mathbb Z}$。先选
$\mathcal M[S]=A[\underline S]$，以恒等态射为 Dirac 的线性延拓。
公理 3.3 于是自动成立，所有 $A$-模都是解析模。再选
$\mathcal N[S]=\mathbb Z^\square[S]$。底环恒等映射给出
$(A,\mathcal M)\to(A,\mathcal N)$ 的解析环态射，因为每个 $\mathcal N[S]$
限制到源都是解析模。

普通标量扩张沿 $A\to A$ 是恒等，解析换底则依 Proposition 7.7 在这一步后
施加目标解析化，所以它是 $L^\square$。例如取第一章的收敛列空间
$S=\mathbb N\cup\{\infty\}$，自由凝聚群 $\mathbb Z[\underline S]$ 被送到
$\mathbb Z^\square[S]$。例 1.11 已在单点上区分了这两个对象。
[Scholze 原讲义，Proposition 7.7](https://arxiv.org/abs/2605.03658v1)

## 4.6 杀掉 Dirac 与测度的差

附录 X 通过同时倒置 Dirac 映射的所有整数移位来构造稳定局部化。它的局部对象
正是定义 4.1 的对象，核为这些余纤维生成的局部化子范畴。下一章将把底环换成
$\underline{\mathbb R}$，用具体测度计算说明测试映射随之发生的变化。

## 练习

[查看本章解答](SOLUTIONS.md#第四章)

<div data-mb-exercise="v2-4-1">

**练习 4.1.** 证明命题 4.5。

</div>

<div data-mb-exercise="v2-4-2">

**练习 4.2.** 在 solid 例子中写出 $K_S^{\mathcal M}$。

</div>

<div data-mb-exercise="v2-4-3">

**练习 4.3.** 用例 2.10 说明普通派生张量可能离开解析子范畴，再解释
张量理想条件在公式 4.7 的哪一步起作用。

</div>

<div data-mb-exercise="v2-4-4">

**练习 4.4.** 比较 Bousfield localization 与阿贝尔范畴中的反射子范畴。

</div>
