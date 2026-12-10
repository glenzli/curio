# 第四十三章：Condensed sets、Solid modules 与解析范畴

一点上的值记录拓扑对象的点集，怎样让层同时记录收敛？在[第十四章](14_sites_sheaves_and_topoi.md)的站点框架下，把一个收敛列也用作测试对象，就可以区分具有相同点集的两种拓扑。给测试对象取自由阿贝尔群，再选择一组需要反演的映射，便得到另一层结构：solid 完备性。

前三节只用覆盖、商映射和 Yoneda 引理。导出 solidification 与解析环还用到[第二十七章](27_dg_categories_enhancements_and_derived_morita_theory.md)的导出范畴和[第二十三章](23_presentable_infinity_categories_and_localizations.md)的反射性局部化。

## 43.1 用有限满覆盖规定下降

**定义 43.1.** 固定一个不可数强极限基数 $\kappa$。记 $\operatorname{ProFin}$ 为基数小于 $\kappa$ 的 profinite sets 与连续映射组成的范畴，在更大的小性层级内取层。给定有限族连续映射 $\{S_i\to S\}_{i\in I}$，若诱导的 $\coprod_iS_i\to S$ 为满射，则称其为覆盖族。

**定义 43.2.** Condensed set 是站点 $\operatorname{ProFin}$ 上的 set-valued sheaf。其范畴记为

$$
\operatorname{Cond}(\mathbf{Set})=\operatorname{Shv}(\operatorname{ProFin}).
$$

Condensed abelian group 是 abelian group-valued sheaf，范畴记为 $\operatorname{Cond}(\mathbf{Ab})$。

**外部输入定理 43.3.** 在上述小性层级内，$\operatorname{Cond}(\mathbf{Set})$ 是 Grothendieck topos，其阿贝尔群对象范畴 $\operatorname{Cond}(\mathbf{Ab})$ 是 Grothendieck 阿贝尔范畴。前一项是[第十四章](14_sites_sheaves_and_topoi.md)的小站点例子，后一项也可由定理 43.10 的投射生成族和 AB5 得出。见 [Clausen–Scholze，《Lectures on Condensed Mathematics》，Definition 2.1 与 Theorem 2.2](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)。

## 43.2 离散对象的全忠实嵌入

**定义 43.4.** 对集合 $A$，定义 condensed set $\underline A$ 为

$$
\underline A(S)=\operatorname{Map}_{\operatorname{cts}}(S,A_{\operatorname{disc}})
$$

其中 $A_{\operatorname{disc}}$ 赋予离散拓扑。

**命题 43.5.** 函子 $A\mapsto\underline A$ 给出 $\mathbf{Set}$ 到 $\operatorname{Cond}(\mathbf{Set})$ 的全忠实嵌入。

**证明.** 有限满覆盖的合并 $\coprod_i S_i\to S$ 是紧空间到 Hausdorff 空间的连续满射，因而是商映射。在交叠处相容的连续映射 $S_i\to A_{\operatorname{disc}}$ 唯一粘合为连续映射 $S\to A_{\operatorname{disc}}$。

若 $\eta:\underline A\to\underline B$ 在点 $*$ 上给出 $\phi:A\to B$，对每个 $s:*\to S$ 用自然性便得 $\eta_S(g)(s)=\phi(g(s))$。因此 $\eta_S(g)=\phi\circ g$，反过来这个公式对每个 $\phi$ 都定义自然变换。故

$$
\operatorname{Hom}_{\operatorname{Cond}}(\underline A,\underline B)\cong\operatorname{Hom}_{\mathbf{Set}}(A,B).
$$

$\square$

## 43.3 用收敛列区分两种拓扑

**定义 43.6.** 对拓扑空间 $T$，其凝聚化 condensed set 定义为

$$
\underline T(S)=\operatorname{Map}_{\operatorname{cts}}(S,T)
$$

命题 43.5 的商映射论证也适用于任意拓扑目标 $T$，故 $\underline T$ 是层。

**外部输入定理 43.7.** 在拓扑由基数小于 $\kappa$ 的紧 Hausdorff 测试对象生成的空间上，$T\mapsto\underline T$ 全忠实。这里的生成条件指 $T$ 的拓扑是所有从这些紧空间到 $T$ 的连续映射所决定的终拓扑。每个这样的小紧空间都是一个小 profinite set 的连续满射商。对所有拓扑空间，凝聚化都保持有限极限，因为每个 $\operatorname{Map}_{\operatorname{cts}}(S,-)$ 保持极限。见 [Clausen–Scholze，《Lectures on Condensed Mathematics》，Propositions 1.7 与 2.3](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)。

**命题 43.8.** 若 $T$ 为离散空间，则定义 43.6 与定义 43.4 一致。

**证明.** 两种定义在每个 profinite test $S$ 上都是从 $S$ 到同一个离散空间的连续映射集合。限制映射也同为预合成。$\square$

令 $S=\{0\}\cup\{1/n:n\ge1\}\subset\mathbb R$ 带子空间拓扑，$S_{\mathrm d}$ 表示同一集合的离散拓扑。$S$ 是 profinite set，可用把每个有限截断之外的尾部并到 $0$ 的有限商取逆极限。恒等集合映射 $S_{\mathrm d}\to S$ 连续，诱导 $\underline{S_{\mathrm d}}\to\underline S$，在 $*$ 上为双射。在测试对象 $S$ 上，$\operatorname{id}_S\in\underline S(S)$ 没有原像，因为若同一映射取值在 $S_{\mathrm d}$，则开集 $\{0\}$ 的原像 $\{0\}\subset S$ 应为开集。这一项评价检测的正是 $1/n\to0$ 所要求的连续性。

## 43.4 自由对象表示测试值

**定义 43.9.** 自由凝聚阿贝尔群 $\mathbb Z[X]$ 由对遗忘函子的左伴随定义。特别地，若 $S$ 是 profinite set，由这一伴随和 Yoneda 得到

$$
\operatorname{Hom}_{\operatorname{Cond}(\mathbf{Ab})}(\mathbb Z[S],M)\cong M(S).
$$

左侧线性地表示右侧的测试值。

**外部输入定理 43.10.** 由 extremally disconnected profinite sets $S$ 产生的自由对象 $\mathbb Z[S]$ 给出紧投射生成族。因而 $\operatorname{Cond}(\mathbf{Ab})$ 有足够投射对象。见 [Clausen–Scholze，《Lectures on Condensed Mathematics》，Theorem 2.2 与 Propositions 2.5、2.8](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)。

这里的拓扑输入是这些 $S$ 在紧 Hausdorff 空间的满射下有提升性质，而且每个小 profinite set 都由这样的 $S$ 覆盖。限制到它们后，层条件化为把有限不交并送到有限积。阿贝尔群中的有限积也是有限直和，故在这一表示下余极限可逐对象计算。由定义 43.9，$\operatorname{Hom}(\mathbb Z[S],-)$ 即在 $S$ 上取值，因而保持余极限，并在所有这类 $S$ 上共同检测同构。

**命题 43.11.** $\operatorname{Cond}(\mathbf{Ab})$ 中 filtered colimits exact。

**证明.** 由定理 43.3，$\operatorname{Cond}(\mathbf{Ab})$ 是 Grothendieck abelian category。Grothendieck abelian category 的公理包含 AB5，即 filtered colimits exact。$\square$

## 43.5 从自由测试对象到 solid 完备性

**外部输入定理 43.12（Solidification）.** 设 profinite set $S=\lim_i S_i$ 写成有限离散集的逆极限，令 $\mathbb Z[S]^{\mathrm{solid}}=\lim_i\mathbb Z[S_i]$。凝聚阿贝尔群 $M$ 是 solid，若对每个 $S$，预合成 $\mathbb Z[S]\to\mathbb Z[S]^{\mathrm{solid}}$ 诱导双射

$$
\operatorname{Hom}_{\operatorname{Cond}(\mathbf{Ab})}(\mathbb Z[S]^{\mathrm{solid}},M)\cong M(S).
$$

由定义 43.9，这等价于测试族上的正交性。若 $S$ 有限，可取常值逆图形，因而测试映射是恒等。这些局部对象构成反射性对称幺半局部化 $(-)^{\mathrm{solid}}:\operatorname{Cond}(\mathbf{Ab})\to\operatorname{Solid}$ 的目标，反射诱导张量积

$$
M\otimes^{\mathrm{solid}} N=(M\otimes N)^{\mathrm{solid}}.
$$

见 [Clausen–Scholze，《Lectures on Condensed Mathematics》，Definition 5.1、Theorems 5.8 与 6.2](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)。

对 §43.3 的收敛列 $S$，取有限商 $S_m=\{0,1,1/2,\ldots,1/m\}$，把尾部并到 $0$。在 $\mathbb Z\lbrack S_m\rbrack(\ast)$ 中选基

$$
[0],\qquad e_n=[1/n]-[0]\quad (1\le n\le m).
$$

从第 $m+1$ 层到第 $m$ 层的映射保持 $[0]$ 与前 $m$ 个 $e_n$，并把 $e_{m+1}$ 送到零。层的极限逐对象计算，故

$$
\mathbb Z[S]^{\mathrm{solid}}(\ast)\cong \mathbb Z\times\prod_{n\ge1}\mathbb Z.
$$

任意整数序列都给出一族相容的有限截断，其中第一项是总质量，其余各项是孤立点 $1/n$ 的质量。

**定义 43.13.** 设 $A$ 为 solid commutative algebra。Solid $A$-module 是 $\operatorname{Solid}$ 中的 $A$-module。其范畴记作

$$
\operatorname{Mod}^{\mathrm{solid}}_A.
$$

**命题 43.14.** 若 $M,N$ 为 solid abelian groups，则 $M\otimes^{\mathrm{solid}} N$ 仍为 solid。

**证明.** 定理 43.12 中的反射落在 $\operatorname{Solid}$，因而反射后的张量积满足上面的扩张条件。$\square$

## 43.6 派生局部化保留的结构

**定义 43.15.** $D_{\mathrm{solid}}(A)$ 记作 solid $A$-模的导出 $\infty$-范畴。其与导出凝聚模的关系由下一条的稳定局部化给出。

**外部输入定理 43.16.** $D_{\mathrm{solid}}(\mathbb Z)$ 是 $D(\operatorname{Cond}(\mathbf{Ab}))$ 的可达反射性对称幺半局部化。对象属于其本质像，当且仅当各同调群都是 solid。对这里的交换代数对象取模，所得范畴稳定可表现，且相对张量积分别保持小余极限。稳定反射见 [Clausen–Scholze，《Lectures on Condensed Mathematics》，Theorem 5.8(ii) 与 Theorem 6.2(ii)](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)，取模用[第二十二章](22_higher_algebra_and_infinity_operads.md)的可表现幺半框架。

**推论 43.17.** 稳定 solidification 保持小余极限。

**证明.** 定理 43.16 给出的稳定反射伴随为
$$
L_{\mathrm{solid}}:D(\operatorname{Cond}(\mathbf{Ab}))
\rightleftarrows D_{\mathrm{solid}}(\mathbb Z):i.
$$
向任意 solid 对象 $M$ 取映射空间，$\operatorname{Map}(L_{\mathrm{solid}}(\operatorname{colim}_j C_j),M)$ 由伴随和余极限的泛性质识别为 $\lim_j\operatorname{Map}(L_{\mathrm{solid}}C_j,M)$。这正是 $\operatorname{colim}_j L_{\mathrm{solid}}C_j$ 所表示的函子。$\square$

## 43.7 把测试族换成解析环的数据

**定义 43.18.** 本章采用经典解析环的口径。给定凝聚环 $A$，一个测度理论 $\mathcal M$ 是从 extremally disconnected profinite sets 到凝聚 $A$-模的函子，把有限不交并送到直和，并带有从自由模出发的自然映射

$$
A[S]\longrightarrow\mathcal M[S],
$$

其中 $\mathcal M[S]$ 是普通模，视作导出范畴中集中在零次的对象。对象 $C\in D(A)$ 称为 $\mathcal M$-complete，若对每个这样的 $S$，自然映射

$$
\operatorname{RHom}_A(\mathcal M[S],C)
\longrightarrow
\operatorname{RHom}_A(A[S],C)
$$

在凝聚阿贝尔群的导出范畴中为等价。这里 $\operatorname{RHom}$ 是内部导出 Hom。若每个形如 $\cdots\to C_1\to C_0\to 0$ 的复形都完备，其中每个 $C_i$ 是若干 $\mathcal M[S]$ 的直和，则称 $(A,\mathcal M)$ 为解析环。见 [Clausen–Scholze，《Lectures on Condensed Mathematics》，Definitions 7.1、7.4](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)。

例如，取 $A=\mathbb Z$ 和 $\mathcal M[S]=\mathbb Z[S]^{\mathrm{solid}}$，得到解析环 $\mathbb Z_\square$。此时测试映射正是 §43.5 中的自由对象到 solid 自由对象的映射。见 [同书 Examples 7.3(i) 与 Proposition 7.5 之后的例子](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)。

**外部输入定理 43.19.** 解析环的完备复形组成 $D(A)$ 的稳定可表现反射子范畴。一个复形完备当且仅当各同调模完备。若 $A$ 交换，解析张量积由导出张量积后再完备化给出。若 $f:(A,\mathcal M)\to(B,\mathcal N)$ 是解析环态射，即底层凝聚环态射且每个 $\mathcal N[S]$ 视为 $A$-模时均完备，则解析换底由 $-\otimes_A^{\mathbf L}B$ 后再对 $\mathcal N$ 完备化给出。见 [Clausen–Scholze，《Lectures on Condensed Mathematics》，Propositions 7.5、7.7](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf)。

**命题 43.20.** 若 $T$ 是拓扑环 $R$ 上的拓扑模，环与模的运算联合连续，则 $\underline T$ 是凝聚环 $\underline R$ 上的模。

**证明.** 对任意测试对象 $S$，映射 $S\to R\times T$ 的连续性按分量判定。因此 $R\times T\to T$ 的连续作用给出层态射 $\underline R\times\underline T\to\underline T$。环律与模律逐点检验，故凝聚化保留这份模结构。$\square$

拓扑的测试值由连续映射给出，线性测试值由自由对象表示，完备性则由所选测试映射的正交条件给出。关于这些映射如何产生不同的张量积和模范畴，可继续读本仓《凝聚数学讲义》。[卷二 Solid、Analytic 与 Liquid 结构](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/condensed-mathematics/volume-2/README.md) · [第四章解析化与 Bousfield 局部化](https://github.com/glenzli/stochastic-parrot-lectures/blob/main/books/condensed-mathematics/volume-2/04_analyticization_and_bousfield_localization.md)

## 练习

[查看本章题解](SOLUTIONS.md#第四十三章)

<div data-mb-exercise="ct-43-1">

**练习 43.1.** 定义 $\operatorname{ProFin}$ 站点的覆盖族。

</div>

<div data-mb-exercise="ct-43-2">

**练习 43.2.** 定义 condensed set 和 condensed abelian group。

</div>

<div data-mb-exercise="ct-43-3">

**练习 43.3.** 证明离散集合给出 condensed set。

</div>

<div data-mb-exercise="ct-43-4">

**练习 43.4.** 证明离散嵌入 $\mathbf{Set}\to\operatorname{Cond}(\mathbf{Set})$ 全忠实。

</div>

<div data-mb-exercise="ct-43-5">

**练习 43.5.** 定义拓扑空间 $T$ 的凝聚化 $\underline T$。

</div>

<div data-mb-exercise="ct-43-6">

**练习 43.6.** 证明离散拓扑空间的凝聚化与离散集合嵌入一致。

</div>

<div data-mb-exercise="ct-43-7">

**练习 43.7.** 定义自由 condensed abelian group。

</div>

<div data-mb-exercise="ct-43-8">

**练习 43.8.** 说明 $\operatorname{Cond}(\mathbf{Ab})$ 为 Grothendieck abelian category 的后果。

</div>

<div data-mb-exercise="ct-43-9">

**练习 43.9.** 定义 solidification。对 §43.3 的收敛列 $S$，用有限截断的过渡映射计算 $\mathbb Z[S]^{\mathrm{solid}}(\ast)$。

</div>

<div data-mb-exercise="ct-43-10">

**练习 43.10.** 定义 solid tensor product。

</div>

<div data-mb-exercise="ct-43-11">

**练习 43.11.** 证明 solid tensor product 的值仍为 solid。

</div>

<div data-mb-exercise="ct-43-12">

**练习 43.12.** 定义 solid $A$-module。

</div>

<div data-mb-exercise="ct-43-13">

**练习 43.13.** 说明导出 solidification 为什么保持小余极限。

</div>

<div data-mb-exercise="ct-43-14">

**练习 43.14.** 令 $S=\{0\}\cup\{1/n:n\ge1\}$ 带通常拓扑，$S_{\mathrm d}$ 为其离散版本。证明 $\underline{S_{\mathrm d}}\to\underline S$ 在点 $*$ 上为双射，却在测试对象 $S$ 上不是满射。用这个例子说明只对点取值会漏掉哪项连续性条件。

</div>
