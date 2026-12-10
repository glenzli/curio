# 附录 I：Horseshoe 引理与导出函子形式

## I.0 目标

第一卷第八章和第十一章使用投射分解、Ext、Tor、长正合列和维数平移。本附录把这些同调代数事实写成书内证明。环境是有足够多投射对象的阿贝尔范畴 $\mathcal A$。应用时可取

$$
\mathcal A=\mathbf{CondAb}
$$

或

$$
\mathcal A=\mathbf{CondMod}_R.
$$

## I.1 投射分解的比较定理

**定义 I.1.** 对象 $P\in\mathcal A$ 称为投射，如果函子

$$
\operatorname{Hom}_{\mathcal A}(P,-)
$$

保持满射。

**命题 I.2（提升链映射）.** 设 $P_\bullet\to A$ 是投射分解，$Q_\bullet\to B$ 是任意分解，并给定态射 $f:A\to B$。则存在链映射

$$
\tilde f:P_\bullet\to Q_\bullet
$$

提升 $f$。任意两个提升链同伦。

**证明.** 把增广分别写成 $P_0\to P_{-1}=A$ 和 $Q_0\to Q_{-1}=B$。
在次数 $0$，用 $P_0$ 的投射性沿满射 $Q_0\to B$ 提升 $P_0\to A\xrightarrow f B$。
假设已构造至次数 $n-1$。链条件和 $d_{P,n-1}d_{P,n}=0$ 保证
$\tilde f_{n-1}d_{P,n}$ 落在 $Z_{n-1}(Q)=\ker d_{Q,n-1}$。
增广分解正合，所以 $Q_n\to Z_{n-1}(Q)$ 满射，投射性给出 $\tilde f_n$。

若 $\tilde f,\tilde f'$ 是两个提升，记其差为 $u=\tilde f-\tilde f'$。
取 $h_{-1}=0$，归纳构造 $h_n:P_n\to Q_{n+1}$ 使

$$
u_n=d_{Q,n+1}h_n+h_{n-1}d_{P,n}.
$$

$u_0$ 在增广下为零，故可沿 $Q_1\to Z_0(Q)$ 提升为 $h_0$。
若已构造至前一步，则
$d_{Q,n}(u_n-h_{n-1}d_{P,n})=0$，因为 $u$ 是链映射且已满足前一步同伦等式。
由 $Q_{n+1}\twoheadrightarrow Z_n(Q)$ 和 $P_n$ 投射性给出 $h_n$。证毕。

**推论 I.3.** 将加性函子作用于投射分解所计算的导出群，与所选投射分解无关。

**证明.** 命题 I.2 给出互相提升恒等映射的链映射，其复合与恒等链同伦。
加性函子保持链同伦等式。对应到反变 Hom 时链复形变为上链复形，所得仍为同伦等价，
故按上同调或同调取值给出自然同构。证毕。

## I.2 Horseshoe 引理

**定理 I.4（Horseshoe lemma）.** 设

$$
0\to A'\xrightarrow u A\xrightarrow v A''\to0
$$

是 $\mathcal A$ 中短正合列。给定 $A'$ 和 $A''$ 的投射分解

$$
P'_\bullet\to A',
\qquad
P''_\bullet\to A'',
$$

则存在 $A$ 的投射分解 $P_\bullet\to A$，并且可取

$$
P_n=P'_n\oplus P''_n.
$$

这些分解组成逐次分裂的短正合链复形列

$$
0\to P'_\bullet\to P_\bullet\to P''_\bullet\to0.
$$

**证明.** 记两端的增广为 $\varepsilon'_0:P'_0\to A'$、
$\varepsilon''_0:P''_0\to A''$。由 $P''_0$ 投射，沿 $v$ 取提升
$s_0:P''_0\to A$。令 $\varepsilon_0=(u\varepsilon'_0,s_0)$，得到行正合的交换图

$$
\begin{array}{ccccccccc}
0&\to&P'_0&\to&P'_0\oplus P''_0&\to&P''_0&\to&0\\
&&\downarrow\varepsilon'_0&&\downarrow\varepsilon_0&&\downarrow\varepsilon''_0\\
0&\to&A'&\xrightarrow{u}&A&\xrightarrow{v}&A''&\to&0 .
\end{array}
$$

两侧竖直箭头满射。蛇引理同时给出 $\operatorname{coker}\varepsilon_0=0$ 和三个核的短正合列

$$
0\to K'\to K\to K''\to0.
$$

对这条列重复构造，并将 $P'_1\oplus P''_1$ 满射到 $K$ 后嵌入 $P_0$，
得到第一阶微分。归纳中，竖直箭头经相容的核包含复合而成，行的包含与投影
因此成为链映射。每次所得的短正合列在该次数都是标准直和分裂列。

给定原短正合列之间的态射，可以在每次构造中先提升两端的映射，再提升中间。
对中项的右直和因子，先取右端的提升，所得与所需映射的差落入目标当前短正合列的左项。
用右直和因子的投射性将该差沿目标左端满射提升，即可修正中间的映射。
归纳得到分解短正合列之间的链映射。证毕。

## I.3 长正合列

**引理 I.5（短正合复形给长正合同调列）.** 若

$$
0\to C'^\bullet\to C^\bullet\to C''^\bullet\to0
$$

是阿贝尔范畴中复形的短正合列，则存在自然长正合列

$$
\cdots\to H^n(C')\to H^n(C)\to H^n(C'')
\xrightarrow{\delta}
H^{n+1}(C')\to\cdots.
$$

**证明.** 记 $Z^n$ 为循环子对象、$B^n$ 为边界子对象。对复形列在次数
$n,n+1$ 的两个短正合行及竖直微分使用蛇引理，得到

$$
0\to Z^n(C')\to Z^n(C)\to Z^n(C'')
\xrightarrow{\partial} C'^{n+1}/B^{n+1}(C')
\to C^{n+1}/B^{n+1}(C).
$$

沿拉回 $C^n\times_{C''^n} Z^n(C'')\twoheadrightarrow Z^n(C'')$，
$\partial$ 由先取提升再取微分给出。由于两次微分为零，它落在
$H^{n+1}(C')$ 中。若循环来自 $d(C''^{n-1})$，可沿
$C^{n-1}\twoheadrightarrow C''^{n-1}$ 拉回其原像，再以此原像的微分作提升。
此时下一次微分为零，故 $\partial$ 杀掉 $B^n(C'')$，得到 $\delta$。
蛇引理给出在 $H^n(C'')$ 和 $H^{n+1}(C')$ 处的正合性。
在 $H^n(C)$ 处，若循环的像是边界，同样先提升边界的一个原像，
从原循环减去这个提升的微分，所余循环就来自 $C'$。这些提升可沿满射作拉回，
因此论证在任意阿贝尔范畴成立。蛇引理的自然性给出 $\delta$ 的自然性。证毕。

**定理 I.6（Ext 长正合列）.** 对短正合列

$$
0\to B'\to B\to B''\to0
$$

和任意 $A$，有长正合列

$$
0\to\operatorname{Hom}(A,B')\to\operatorname{Hom}(A,B)
\to\operatorname{Hom}(A,B'')
\to\operatorname{Ext}^1(A,B')\to\cdots.
$$

**证明.** 取 $A$ 的投射分解 $P_\bullet\to A$。由于每个 $P_n$ 投射，逐项应用 $\operatorname{Hom}(P_n,-)$ 得到短正合复形

$$
0\to\operatorname{Hom}(P_\bullet,B')
\to\operatorname{Hom}(P_\bullet,B)
\to\operatorname{Hom}(P_\bullet,B'')\to0.
$$

由引理 I.5 取同调，得到长正合列。证毕。

**定理 I.7（第一变量短正合列的 Ext 长正合列）.** 对短正合列

$$
0\to A'\to A\to A''\to0
$$

和任意 $B$，有长正合列

$$
0\to\operatorname{Hom}(A'',B)\to\operatorname{Hom}(A,B)
\to\operatorname{Hom}(A',B)
\to\operatorname{Ext}^1(A'',B)\to\cdots.
$$

**证明.** 用定理 I.4 取三者相容的投射分解，得到短正合链复形

$$
0\to P'_\bullet\to P_\bullet\to P''_\bullet\to0.
$$

此列逐次分裂。应用加性反变函子 $\operatorname{Hom}(-,B)$ 后仍得到短正合上链复形

$$
0\to\operatorname{Hom}(P''_\bullet,B)
\to\operatorname{Hom}(P_\bullet,B)
\to\operatorname{Hom}(P'_\bullet,B)\to0.
$$

由引理 I.5 得长正合列。证毕。

## I.4 维数平移

**命题 I.8（dimension shifting）.** 若

$$
0\to K\to P\to A\to0
$$

短正合且 $P$ 投射，则对 $n\ge1$，

$$
\operatorname{Ext}^{n+1}(A,B)
\cong
\operatorname{Ext}^n(K,B).
$$

**证明.** 对短正合列应用定理 I.7。由于 $P$ 投射，

$$
\operatorname{Ext}^m(P,B)=0
$$

对 $m>0$。长正合列中相邻项消失，留下自然同构

$$
\operatorname{Ext}^n(K,B)\cong\operatorname{Ext}^{n+1}(A,B).
$$

证毕。

## I.5 Tor 长正合列

设 $\mathcal A$ 还是带右正合双函子 $\otimes$ 的阿贝尔范畴，并且可用投射分解定义左导出函子 $\operatorname{Tor}_i$。

**定理 I.9.** 对短正合列

$$
0\to A'\to A\to A''\to0
$$

和任意 $N$，有自然长正合列

$$
\cdots\to
\operatorname{Tor}_1(A'',N)
\to A'\otimes N
\to A\otimes N
\to A''\otimes N
\to0.
$$

**证明.** 用 horseshoe lemma 取相容投射分解

$$
0\to P'_\bullet\to P_\bullet\to P''_\bullet\to0.
$$

每个次数中的序列是包含和投影构成的分裂列。加性函子 $-\otimes N$ 保持有限直和，
所以张量后仍得到短正合链复形列。引理 I.5 的同调次数版本给出长正合 Tor 列。
零次同调由右正合性计算为普通张量。对原短正合列之间的态射，用定理 I.4 构造
分解的比较映射，并用命题 I.2 核对各项同调上的映射不依赖提升。于是连接同态自然。
证毕。

## I.6 对正文的回填

1. 第八章 Ext 定义的分解独立性由推论 I.3 给出。
2. 第八章命题 8.5 是定理 I.7 和投射对象 Ext 消失的特例。
3. 附录 G 的长正合列和维数平移由定理 I.6-I.8 给出。
4. 第十一章 Tor 长正合列由定理 I.9 给出。

## 练习

**练习 I.1.** 在命题 I.2 中写出链同伦构造的次数 $0$ 和次数 $1$ 步。

**练习 I.2.** 证明 horseshoe lemma 中 kernel 的短正合列来自 snake lemma。

**练习 I.3.** 设 $P_1\to P_0\to A\to0$ 是投射分解的开头，记
$K_1=\ker(P_0\to A)$、$K_2=\ker(P_1\to K_1)$。用命题 I.8 把
$\operatorname{Ext}^2(A,B)$ 写成两个普通 Hom 群之间的余核。再考虑 $P_1\to P_0$
是单射的情形。

**练习 I.4.** 写出定理 I.9 的投射复形列在次数 $n$ 的分裂，解释为什么张量后
仍逐次正合。再举一个未分裂列逐项张量后不正合的例子。
