# 第八章：正合性检测与第一层 Ext

要检验 $A\xrightarrow f B\xrightarrow g C$ 在 $B$ 处正合，可以对每个极不连通
测试空间比较 $\ker g$ 与 $\operatorname{im}f$ 的取值。相应的自由对象同时提供
投射分解。把 $\operatorname{Hom}(-,B)$ 作用于这样的分解，就能说明为什么卷首两种
实数拓扑之间的映射产生一个单点取值看不见的扩张类。

## 8.1 正合性的 ED 检测

设

$$
A\xrightarrow{f}B\xrightarrow{g}C
$$

是 $\mathbf{CondAb}$ 中的复形，即 $g\circ f=0$。

**定理 8.1.** 上述复形在 $\mathbf{CondAb}$ 中正合，当且仅当对每个极不连通紧 Hausdorff 空间 $E$，阿贝尔群复形

$$
A(E)\xrightarrow{f_E}B(E)\xrightarrow{g_E}C(E)
$$

正合。

**证明.** 若原复形正合，则由定理 6.11，取值函子 $(-)(E)$ 正合，因此在每个 $E$ 上得到正合复形。

反过来，设每个极不连通 $E$ 上取值后正合。令

$$
K=\ker(g),\qquad I=\operatorname{im}(f)
$$

这里 $I=\ker(B\to\operatorname{coker}(f))$ 是层范畴中的像。由于 $g\circ f=0$，有单态

$$
I\hookrightarrow K.
$$

要证明正合，只需证明商 sheaf

$$
Q=K/I
$$

为零。对任意极不连通 $E$，取值保持 $A\twoheadrightarrow I$ 的满射性和
$I\hookrightarrow B$ 的单射性，所以 $I(E)=\operatorname{im}(f_E)$。取值还保持核，
所以 $K(E)=\ker(g_E)$。由取值后复形正合得

$$
I(E)=K(E),
$$

对 $0\to I\to K\to Q\to0$ 取值仍正合，故 $Q(E)=0$。现在取任意
$S\in\mathbf{CHaus}$ 和 $q\in Q(S)$。由定理 6.9，存在极不连通覆盖 $p:E\to S$。限制后

$$
p^*q\in Q(E)=0.
$$

由于 $Q$ 是 sheaf，且 $p:E\to S$ 是覆盖，若截面在覆盖上为零，则截面本身为零。因此 $q=0$。故 $Q=0$，从而 $I=K$，复形正合。证毕。

**注 8.2.** 检查正合性时只需让 $E$ 遍历选定的极不连通骨架，因为沿同构取值保持正合性。

## 8.2 Hom 与取值

第七章已经证明：

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)\cong A(S).
$$

当 $S=E$ 极不连通时，左边的源是投射对象。因此对任意短正合列

$$
0\to A'\to A\to A''\to 0
$$

应用

$$
\operatorname{Hom}(\mathbb Z[\underline E],-)
$$

仍正合。这与定理 6.11 是同一事实的两种表达。

## 8.3 Ext 的定义

因为 $\mathbf{CondAb}$ 有足够多的投射对象，可以用第一变量的投射分解计算 Ext。

**定义 8.3.** 对 $A,B\in\mathbf{CondAb}$，取 $A$ 的投射分解

$$
\cdots\to P_2\to P_1\to P_0\to A\to 0.
$$

将其代入复形

$$
0\to
\operatorname{Hom}(P_0,B)
\to
\operatorname{Hom}(P_1,B)
\to
\operatorname{Hom}(P_2,B)
\to\cdots
$$

把 $\operatorname{Hom}(P_n,B)$ 放在上同调次数 $n\geq0$，微分将
$\phi:P_n\to B$ 送到 $\phi\circ d_{n+1}$。连续施行两次得到零，因为
$d_{n+1}d_{n+2}=0$。定义

$$
\operatorname{Ext}^n_{\mathbf{CondAb}}(A,B)
=
H^n(\operatorname{Hom}(P_\bullet,B)).
$$

由于 $P_0\to A$ 是 $d_1$ 的余核，零次上同调就是 $\operatorname{Hom}(A,B)$。
由[附录 I 的比较定理](I_horseshoe_and_derived_functor_formalism.md#i1-投射分解的比较定理)，
第一变量上的映射可提升到分解，提升的链同伦类唯一。特别地，将 $\operatorname{id}_A$
沿两种分解分别向两边提升。两个复合都与恒等链同伦，所以预合成给出的上同调映射互逆。
一般的 $A'\to A$ 同样通过预合成给出 $\operatorname{Ext}^n(A,B)\to\operatorname{Ext}^n(A',B)$，
而 $B\to B'$ 则通过后合成给出 $\operatorname{Ext}^n(A,B)\to\operatorname{Ext}^n(A,B')$。

**例 8.4.** 若 $E$ 极不连通，则

$$
\operatorname{Ext}^n_{\mathbf{CondAb}}(\mathbb Z[\underline E],B)=0
\qquad n>0.
$$

**证明.** $\mathbb Z[\underline E]$ 是投射对象，因此可取长度为零的投射分解。高阶同调为零。证毕。

## 8.4 第一类计算：自由对象

设

$$
P=\bigoplus_\alpha \mathbb Z[\underline {E_\alpha}],
$$

其中每个 $E_\alpha$ 极不连通。则 $P$ 投射，并且

$$
\operatorname{Hom}(P,B)
\cong
\prod_\alpha B(E_\alpha).
$$

因此对这类对象，Hom 计算完全化为取值计算。

**命题 8.5.** 若

$$
0\to K\to P\to A\to 0
$$

是短正合列，且 $P$ 投射，则对任意 $B$ 有长正合列开头：

$$
0\longrightarrow
\operatorname{Hom}(A,B)
\longrightarrow
\operatorname{Hom}(P,B)
\longrightarrow
\operatorname{Hom}(K,B)
\longrightarrow
\operatorname{Ext}^1(A,B)
\longrightarrow 0.
$$

**证明.** 对短正合列应用[第一变量的 Ext 长正合列](I_horseshoe_and_derived_functor_formalism.md#i3-长正合列)
（定理 I.7）。由于 $P$ 投射，$\operatorname{Ext}^1(P,B)=0$。因此 $\operatorname{Ext}^1(A,B)$
具体等于 $\operatorname{Hom}(K,B)$ 对能延拓到 $P$ 的态射取商。证毕。

这给出计算 $\operatorname{Ext}^1$ 的标准方法：先找一个投射表示 $P\to A$，再研究核 $K$。

## 8.5 与普通阿贝尔群的差异

从单点取值会忘掉较大测试空间上的截面。若 Ext 的第一变量来自离散群，
有限开闭分解仍足以恢复所有态射。

**命题 8.6（离散源的 Ext）.** 给普通阿贝尔群 $M$ 赋离散拓扑。对每个
$B\in\mathbf{CondAb}$ 和 $n\geq0$，有自然同构

$$
\operatorname{Ext}^n_{\mathbf{CondAb}}(\underline M,B)
\cong
\operatorname{Ext}^n_{\mathbf{Ab}}(M,B(*)).
$$

**证明.** 态射 $\underline M\to B$ 在单点上的取值是群同态 $u:M\to B(*)$。
给定 $u$，对任意连续 $a:S\to M$，取它的有限开闭纤维分解
$S=\coprod_m a^{-1}(m)$。在每个非空纤维上拉回 $u(m)$，用
$B(S)\cong\prod_m B(a^{-1}(m))$ 拼出 $a$ 的像。该构造与参数拉回相容。
对两个截面作共同开闭细分，可以逐块检验加法性。任何原来的态射也必须在每一块
按这个公式取值，因此 $\operatorname{Hom}_{\mathbf{CondAb}}(\underline M,B)
\cong\operatorname{Hom}_{\mathbf{Ab}}(M,B(*))$。

离散群的凝聚化函子 $M\mapsto\underline M$ 是正合的。核按逐点计算。若
$M\to N$ 满射，则对任意连续 $a:S\to N$，给有限像中的每个值选取一个原像，
在其开闭纤维上取常值，得到连续提升。又由上述 Hom 公式及单点取值的正合性，
普通投射群 $P$ 的 $\underline P$ 是凝聚投射。故普通投射分解凝聚化后仍是
投射分解，逐项应用 Hom 公式并取上同调即得结论。证毕。

**例 8.7（非离散源的 Ext）.** 令 $J=\underline{\mathbb R_{\mathrm{disc}}}$，
$T=\underline{\mathbb R}$，取例 4.9A 的短正合列

$$
0\longrightarrow J\xrightarrow{\underline j}T\longrightarrow Q\longrightarrow0.
$$

若该列分裂，则 $\underline j$ 有左逆 $r:T\to J$。由于 $\underline j(*)$ 是恒等，
$r(*)$ 也只能是恒等。对序章中的收敛列参数 $S$ 和截面 $a(n)=1/n$、
$a(\infty)=0$，沿每个点 $*\to S$ 的自然性迫使 $r_S(a)$ 等于 $a$ 这条
底层函数。它到离散实数不连续，矛盾。由附录 I 定理 I.6，
$\operatorname{id}_Q$ 在连接同态下给出
$\operatorname{Ext}_{\mathbf{CondAb}}^1(Q,J)$ 的非零元素，因为它无法提升成
$Q\to T$。另一方面，单点取值正合且 $\underline j(*)$ 双射，故 $Q(*)=0$，
从而 $\operatorname{Ext}_{\mathbf{Ab}}^1(Q(*),J(*))=0$。

附录 G 给出第一卷所需的基本 Ext 和 Tor 计算。Scholze 讲义中的更深 Ext 计算需要 solid 结构和派生 Hom 分析，放入第二卷。

## 8.6 从检测到导出函子

极不连通测试值上的正合性等价于 $\mathbf{CondAb}$ 中的正合性，而表示公式
$\operatorname{Hom}(\mathbb Z[\underline E],B)=B(E)$ 同时解释了这一判别为何由
投射生成元控制。选择这些生成元构成的投射分解后，$\operatorname{Ext}^n(A,B)$
成为可定义且与选择无关的导出函子。附录 G 处理第一批计算；要进一步研究乘法与
Tor，还需先在 sheaf 范畴中建立正确的张量积，这正是下一章的问题。

## 练习

[查看本章解答](SOLUTIONS.md#第八章)

<div data-mb-exercise="v1-8-1">

**练习 8.1.** 补全定理 8.1 中“若截面在覆盖上为零，则截面为零”的 sheaf 论证。

</div>

<div data-mb-exercise="v1-8-2">

**练习 8.2.** 设 $E$ 极不连通。证明

$$
\operatorname{Ext}^n_{\mathbf{CondAb}}(\mathbb Z[\underline E],B)=0
$$

对 $n>0$ 成立。

</div>

<div data-mb-exercise="v1-8-3">

**练习 8.3.** 设 $P=\bigoplus_\alpha \mathbb Z[\underline {E_\alpha}]$。证明

$$
\operatorname{Hom}(P,B)\cong \prod_\alpha B(E_\alpha).
$$

</div>

<div data-mb-exercise="v1-8-4">

**练习 8.4.** 设 $M,N$ 是离散阿贝尔群。用命题 8.6 比较两类 Ext，并在例 8.7
中说明为何取单点值会丢失一个非零扩张类。

</div>
