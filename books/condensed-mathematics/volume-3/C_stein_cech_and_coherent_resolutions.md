# 附录 C：Stein、Cech 与相干分解

## C.0 目标

第三卷主体多次使用“局部到整体”的证明路线。本附录补充经典复几何中的三种基本工具：Stein 开集、Cech 复形和相干层的局部分解，并说明它们如何进入 condensed/analytic 表述。

Stein/Cartan 工具的更细版本，包括紧集附近有限全局生成、Stein acyclic 覆盖和短正合列全局截面正合性，见附录 V。相干层有限局部自由分解的正则局部环证明链见附录 W。

Cartan A/B 本身的证明模块，包括 Oka coherence、Cousin 消没和 jet lifting 的依赖关系，见附录 AB。

## C.1 Stein 开集

**定义 C.1.** Stein 空间要求全纯凸、全纯函数分点，并且各点附近可用有限个全局
全纯函数给出局部嵌入。[附录 V，定义 V.1](V_stein_cartan_and_coherent_sheaf_tools.md)

**输入定理 C.2（Cartan 定理 B）.** 若 $U$ 是 Stein 空间，$\mathcal F$ 是相干解析层，则

$$
H^i(U,\mathcal F)=0,\qquad i>0.
$$

**输入定理 C.3（Cartan 定理 A）.** 若 $U$ 是 Stein 空间，$\mathcal F$ 是相干解析层，则 $\mathcal F$ 由全局截面生成。

**使用说明.** 第三卷不重证 Cartan A/B；它们是复几何中的基础输入。condensed/analytic 方法需要把这些定理产生的函数空间放入 liquid/analytic 范畴。

## C.2 Cech 复形

设 $\mathfrak U=\{U_i\}_{i\in I}$ 是 $X$ 的开覆盖。记

$$
U_{i_0\cdots i_p}=U_{i_0}\cap\cdots\cap U_{i_p}.
$$

对 sheaf $\mathcal F$，Cech $p$-cochains 为

$$
C^p(\mathfrak U,\mathcal F)=
\prod_{i_0<\cdots<i_p}\mathcal F(U_{i_0\cdots i_p}).
$$

微分定义为

$$
(dc)_{i_0\cdots i_{p+1}}
=
\sum_{k=0}^{p+1}(-1)^k
c_{i_0\cdots\widehat{i_k}\cdots i_{p+1}}
|_{U_{i_0\cdots i_{p+1}}}.
$$

**命题 C.4.** $d^2=0$。

**证明.** 固定 $a<b$。先删去 $i_a$ 时，$i_b$ 在余下序列中的位置变成 $b-1$，
因而两次删去的总符号是 $(-1)^{a+b-1}$。先删去 $i_b$ 时，$i_a$ 仍在位置 $a$，
总符号为 $(-1)^{a+b}$。两个截面限制到同一交集后相消。证毕。

## C.3 Acyclic 覆盖

**定义 C.5.** 开覆盖 $\mathfrak U$ 对 $\mathcal F$ 称为 acyclic，如果所有有限交 $U_{i_0\cdots i_p}$ 上都有

$$
H^q(U_{i_0\cdots i_p},\mathcal F)=0,\qquad q>0.
$$

**命题 C.6.** 若有限覆盖 $\mathfrak U$ 对 $\mathcal F$ acyclic，则 Cech 复形计算 sheaf cohomology：

$$
H^n(C^\bullet(\mathfrak U,\mathcal F))
\cong
H^n(X,\mathcal F).
$$

**证明.** 附录 I 定理 I.2 给出有限覆盖情形的 Cech-to-derived spectral sequence

$$
E_1^{p,q}=
\prod_{i_0<\cdots<i_p}H^q(U_{i_0\cdots i_p},\mathcal F)
\Rightarrow
H^{p+q}(X,\mathcal F).
$$

acyclic 条件使 $q>0$ 行消失。$q=0$ 行正是 Cech 复形 $C^\bullet(\mathfrak U,\mathcal F)$，而 $d_1$ 是 Cech 微分。于是

$$
E_2^{p,0}=H^p(C^\bullet(\mathfrak U,\mathcal F)),
\qquad
E_2^{p,q}=0\ (q>0).
$$

第一象限中没有非零高阶微分能离开或进入唯一非零行，故 $E_2=E_\infty$。总次数 $n$ 的过滤只有一个非零分级片，因此

$$
H^n(C^\bullet(\mathfrak U,\mathcal F))
\cong
H^n(X,\mathcal F).
$$

证毕。

## C.4 Stein 覆盖的作用

**命题 C.8（Stein Leray 覆盖）.** 对紧复流形 $X$，可取有限开覆盖
$\mathfrak U=\{U_i\}$，使每个有限交

$$
U_{i_0\cdots i_p}
$$

是 Stein，因而对每个相干解析层 $\mathcal F$ 有

$$
H^q(U_{i_0\cdots i_p},\mathcal F)=0,\qquad q>0.
$$

**证明.** 用局部坐标多圆盘覆盖 $X$，由紧性取有限子覆盖。两个 Stein 开集
$U,V\subset X$ 的交等于 $(U\times V)\cap\Delta_X$，其中 $\Delta_X$ 因
Hausdorff 性为闭解析对角线。附录 V 的乘积与闭解析子空间性质说明两开集的交仍
Stein，由归纳得到所有有限交。再用 Cartan B 与命题 C.6。证毕。

condensed/analytic 版本中，每个

$$
\mathcal F(U_{i_0\cdots i_p})
$$

不仅是向量空间，还带有自然拓扑或 liquid 结构。

**警告 C.9.** Cech 复形能计算 $R\Gamma(X,\mathcal F)$，但不自动证明 $H^i(X,\mathcal F)$ 有限维。即使 $U$ 是 Stein，$\mathcal O(U)$ 也可能是无限维复向量空间；单位圆盘就是基本例子。有限性需要 Grauert、Fredholm-Hodge 或 Clausen-Scholze 的有限性输入；形式传播机制见附录 M。

## C.5 相干层的局部分解

相干层局部有有限表示

$$
\mathcal O_U^m\to\mathcal O_U^n\to\mathcal F|_U\to0.
$$

要通过短正合列沿自由层推广性质，还需控制上述表示开头的核。

**命题 C.10.** 设相干层的性质 $P$ 在同构下不变，对短正合列满足二推三，且
$P(\mathcal O_U)$ 成立。若 $\mathcal F$ 在 $U$ 上有有限自由分解

$$
0\to E^{-m}\to\cdots\to E^0\to\mathcal F\to0,
$$

则 $P(\mathcal F)$ 成立。

**证明.** 由 $0\to\mathcal O_U\xrightarrow{\mathrm{id}}\mathcal O_U\to0\to0$
得 $P(0)$。逐次用分裂短正合列
$0\to\mathcal O_U^{r-1}\to\mathcal O_U^r\to\mathcal O_U\to0$，
得 $P$ 对任意有限秩自由层成立。记 $K_0=\mathcal F$、$K_{m+1}=0$，并在
$1\le j\le m$ 时令 $K_j=\operatorname{im}(E^{-j}\to E^{-j+1})$。
分解的正合性给出 $0\to K_{j+1}\to E^{-j}\to K_j\to0$。从 $j=m$ 逐步
降到 $0$，反复用二推三得 $P(K_0)$。证毕。

## C.6 教材级证明边界

本附录用 Cartan A/B 及相干性输入处理 Stein 覆盖。对一般相干层，有限自由分解的
存在性需要另查所在空间的正则性和分解范围。
[附录 W 的局部结论](W_regular_local_rings_and_coherent_resolutions.md)

## 练习

[题解见附录 C](../SOLUTIONS.md#附录-c)。

**练习 C.1.** 直接验证 Cech 微分满足 $d^2=0$。

**练习 C.2.** 说明为什么每个非空有限交都是 Stein 的开覆盖对相干解析层是无环覆盖。

**练习 C.3.** 设 $0\to\mathcal O_U^m\to\mathcal O_U^n\to\mathcal F\to0$
正合。在命题 C.10 的假设下，逐次说明如何得到 $P(\mathcal F)$。
