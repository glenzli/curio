# 附录 S：射影空间上线丛上同调的单项式计算

## S.0 目标

附录 H 完整计算了 $\mathbb P^1$ 上 $\mathcal O(d)$ 的 Čech 上同调。本附录把计算推广到 $\mathbb P^n$，得到基础 Bott 公式：

$$
H^q(\mathbb P^n,\mathcal O(d))
$$

只在 $q=0$ 或 $q=n$ 可能非零。证明在 $n\ge1$ 的代数射影空间上使用标准仿射覆盖和 Laurent 单项式分解。
$n=0$ 时射影空间是一个点，所有 $\mathcal O(d)$ 都有一维零次上同调，其余上同调为零。

## S.1 标准覆盖与 Čech 复形

令

$$
\mathbb P^n=\operatorname{Proj}\mathbb C[X_0,\ldots,X_n].
$$

设

$$
U_i=\{X_i\ne0\}.
$$

对非空子集 $I\subset\{0,\ldots,n\}$，记

$$
U_I=\bigcap_{i\in I}U_i.
$$

则

$$
\Gamma(U_I,\mathcal O(d))
=
\mathbb C[X_0,\ldots,X_n,X_i^{-1}\ (i\in I)]_d,
$$

即总次数为 $d$ 的齐次 Laurent 多项式，其中只允许对 $I$ 中变量取负指数。

Čech $p$-cochains 为

$$
\check C^p(\mathfrak U,\mathcal O(d))
=
\prod_{|I|=p+1}\Gamma(U_I,\mathcal O(d)).
$$

若 $|I|=p+1$，每个 $U_I$ 是仿射概形 $\mathbb A^{n-p}_\mathbb C\times\mathbb G_m^p$。
仿射概形上的拟相干层高阶上同调消失，因此此 Čech 复形计算代数层上同调。
解析标准覆盖的交是 Stein，其全纯截面一般可含无穷 Laurent 级数。解析和代数上同调的
比较见[第六章](06_gaga.md#65-mathbb-p1-上的-čech-解析化比较)。
[仿射上同调消失，Stacks Lemma 30.2.2](https://stacks.math.columbia.edu/tag/01XB) ·
[Čech 比较，Stacks Lemma 30.2.6](https://stacks.math.columbia.edu/tag/01XD)

## S.2 单项式分解

对整数向量

$$
a=(a_0,\ldots,a_n)\in\mathbb Z^{n+1},
\qquad
|a|=\sum_i a_i=d,
$$

记

$$
X^a=X_0^{a_0}\cdots X_n^{a_n}.
$$

定义负指标集合

$$
N(a)=\{i\mid a_i<0\}.
$$

单项式 $X^a$ 出现在 $\Gamma(U_I,\mathcal O(d))$ 中，当且仅当

$$
N(a)\subset I.
$$

因此 Čech 复形按单项式直和分解：

$$
\check C^\bullet(\mathfrak U,\mathcal O(d))
=
\bigoplus_{|a|=d} C_a^\bullet,
$$

其中

$$
C_a^p=
\bigoplus_{\substack{|I|=p+1\\N(a)\subset I}}\mathbb C\cdot e_I.
$$

微分为交错限制：

$$
(\delta c)_I=\sum_{r=0}^{p+1}(-1)^r c_{I\setminus\{i_r\}},
\qquad I=\{i_0<\cdots<i_{p+1}\},
$$

不存在的项记为零。

**引理 S.1.** $C_a^\bullet$ 的同调如下：

1. 若 $N(a)=\varnothing$，则 $H^0(C_a^\bullet)\cong\mathbb C$，其余同调为零。
2. 若 $N(a)=\{0,\ldots,n\}$，则 $H^n(C_a^\bullet)\cong\mathbb C$，其余同调为零。
3. 若 $N(a)$ 是非空真子集，则 $C_a^\bullet$ acyclic。

**证明.** 先设 $N(a)$ 是非空真子集，并选 $j\notin N(a)$。记
$\epsilon(I,j)=\#\{i\in I:i<j\}$。上链微分向 $I$ 添加一个顶点，添加 $k$ 的
符号为 $(-1)^{\epsilon(I,k)}$。定义降一次的同伦

$$
h(e_I)=
\begin{cases}
(-1)^{\epsilon(I,j)}e_{I\setminus\{j\}},&j\in I,\\
0,&j\notin I.
\end{cases}
$$

因为 $j\notin N(a)$，删去它之后仍包含所需的全部负指标。若 $j\notin I$，
$h\delta(e_I)$ 只保留添加 $j$ 的一项，两个符号相同，结果为 $e_I$。
若 $j\in I$，$\delta h(e_I)$ 中重新加入 $j$ 的项为 $e_I$。任何其它可添加
的顶点 $k$ 对应两项，分别先删 $j$ 再加 $k$ 和反过来。若 $k<j$，加入 $k$
会改变删去 $j$ 的位置；若 $j<k$，删去 $j$ 会改变加入 $k$ 的位置。两种情形
的符号均相反，所以

$$
\delta h+h\delta=\operatorname{id}.
$$

故该上链复形上同调为零。

若 $N(a)=\varnothing$，添加次数 $-1$ 的 $e_\varnothing$，其微分是各个单点基
向量之和。同一删顶点算子收缩增广复形。因此原复形只有 $H^0\cong\mathbb C$，
由这条增广映射的像生成。

若 $N(a)$ 是全顶点集，则只有 $I=\{0,\ldots,n\}$ 贡献，位于次数 $n$，微分前后都为零，所以 $H^n\cong\mathbb C$。证毕。

## S.3 Bott 公式的基础情形

**定理 S.2.** 对任意整数 $d$，

$$
H^q(\mathbb P^n,\mathcal O(d))=
\begin{cases}
\mathbb C[X_0,\ldots,X_n]_d,& q=0,\ d\ge0,\\
\mathbb C[X_0,\ldots,X_n]_{-d-n-1}^{\vee},& q=n,\ d\le -n-1,\\
0,& \text{其他情形}.
\end{cases}
$$

**证明.** 由 S.1，cohomology 是所有 $C_a^\bullet$ 同调的直和。

若 $N(a)=\varnothing$，则所有 $a_i\ge0$，并且 $\sum a_i=d$。这种 $a$ 存在当且仅当 $d\ge0$。它们给出次数 $d$ 的齐次多项式基，因此

$$
H^0(\mathbb P^n,\mathcal O(d))
\cong
\mathbb C[X_0,\ldots,X_n]_d.
$$

若 $N(a)=\{0,\ldots,n\}$，则所有 $a_i<0$。令

$$
b_i=-a_i-1\ge0.
$$

则

$$
\sum_i b_i=-\sum_i a_i-(n+1)=-d-n-1.
$$

这种 $a$ 存在当且仅当 $-d-n-1\ge0$，即 $d\le -n-1$。单项式 $X^a$ 与次数 $-d-n-1$ 的普通单项式 $X^b$ 一一对应。选择 Čech 上的 residue pairing 后，该空间自然识别为

$$
\mathbb C[X_0,\ldots,X_n]_{-d-n-1}^{\vee}.
$$

非空真负指标集合的贡献由引理 S.1 消失，因此中间上同调全为零。证毕。

**推论 S.3.** 对 $0<q<n$，

$$
H^q(\mathbb P^n,\mathcal O(d))=0
$$

对所有 $d\in\mathbb Z$ 成立。

**证明.** 定理 S.2 已给出 $\mathcal O(d)$ 的非零上同调只可能位于
$q=0$ 或 $q=n$；因此所有严格中间次数均消失。证毕。

**推论 S.4.** 当 $n=1$ 时，

$$
\dim H^0(\mathbb P^1,\mathcal O(d))=\max(d+1,0),
$$

且

$$
\dim H^1(\mathbb P^1,\mathcal O(d))=\max(-d-1,0).
$$

这与附录 H 的计算一致。

**证明.** 在定理 S.2 中取 $n=1$。当 $d\ge0$ 时，$H^0$ 的维数是一次
齐次坐标环中次数 $d$ 的单项式数，即 $d+1$；当 $d<0$ 时为零。顶次
上同调公式给出 $d\le-2$ 时维数为 $-d-1$，而 $d\ge-1$ 时为零。合并
两段即得两个最大值公式。证毕。

## S.4 Serre 对偶的单项式配对

$\mathbb P^n$ 的 canonical bundle 为

$$
\omega_{\mathbb P^n}\simeq\mathcal O(-n-1).
$$

因此 Serre duality 对 $\mathcal O(d)$ 给出

$$
H^q(\mathbb P^n,\mathcal O(d))^\vee
\cong
H^{n-q}(\mathbb P^n,\mathcal O(-d-n-1)).
$$

定理 S.2 中 $q=0$ 与 $q=n$ 的两个公式正互相匹配：次数 $d$ 的多项式与次数

$$
-(-d-n-1)-n-1=d
$$

的多项式对偶。

在 Čech 表示中，配对由 Laurent 单项式的 residue 给出：只有指数向量满足

$$
a_i+b_i=-1\qquad(0\le i\le n)
$$

时配对非零。这正是 $X^aX^b=(X_0\cdots X_n)^{-1}$ 的系数抽取。

## S.5 Euler characteristic

由定理 S.2，

$$
\chi(\mathbb P^n,\mathcal O(d))
=
\sum_q(-1)^q\dim H^q(\mathbb P^n,\mathcal O(d)).
$$

对 $d\ge0$，

$$
\chi=\binom{n+d}{n}.
$$

对 $d\le -n-1$，

$$
\chi=(-1)^n\binom{-d-1}{n}.
$$

这两个表达式是同一个多项式

$$
\binom{d+n}{n}
=
\frac{(d+1)(d+2)\cdots(d+n)}{n!}
$$

在整数上的取值，其中负整数处按多项式解释。中间区间 $-n\le d\le -1$ 中 cohomology 全部为零，该多项式也为零。

这给出 Hirzebruch-Riemann-Roch 在 $\mathbb P^n$ 线丛情形下的一个可计算检验。

## 练习

[题解见附录 S](../SOLUTIONS.md#附录-s)。

1. 对 $\mathbb P^2$，列出 $\mathcal O(-3)$ 的 $H^2$ 的一个 Čech 单项式基。
2. 设 $n\ge1$，用引理 S.1 的锥同伦证明 $N(a)=\{0\}$ 时 $C_a^\bullet$ acyclic。
3. 计算 $\chi(\mathbb P^3,\mathcal O(d))$，并验证它等于 $\binom{d+3}{3}$。
4. 写出 $\mathbb P^2$ 上 $\mathcal O(1)$ 与 $\mathcal O(-4)$ 的 Serre 对偶单项式配对。
