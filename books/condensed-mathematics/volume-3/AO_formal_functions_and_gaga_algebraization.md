# 附录 AO：形式函数、形式 GAGA 与代数化

## AO.0 目标

附录 AI 给出 projective GAGA 的 graded module 证明骨架。本附录补充另一条标准路线：形式函数定理、Grothendieck existence 和解析形式邻域的同一性。

本附录的功能是把 GAGA 中的“代数化”拆成明确的三个输入：形式函数、形式相干层代数化、解析-形式比较。

## AO.1 形式完备化

设 $A$ 是 Noetherian 环，$I\subset A$ 为理想，$X\to\operatorname{Spec}A$ 为 proper morphism。记

$$
A_n=A/I^{n+1},\qquad X_n=X\times_A A_n.
$$

对 $X$ 上 coherent sheaf $\mathcal F$，记

$$
\mathcal F_n=\mathcal F\otimes_A A_n.
$$

形式完备化为

$$
\widehat X=\varprojlim X_n,\qquad
\widehat{\mathcal F}=\{\mathcal F_n\}_{n\ge0}.
$$

**定义 AO.1.** $\operatorname{Coh}(\widehat X)$ 的对象是相容系统

$$
\{\mathcal G_n\in\operatorname{Coh}(X_n)\}_{n\ge0}
$$

以及同构

$$
\mathcal G_{n+1}\otimes_{A_{n+1}}A_n\cong\mathcal G_n.
$$

## AO.2 形式函数定理

**输入定理 AO.2（theorem on formal functions）.** 若 $f:X\to\operatorname{Spec}A$ proper，$\mathcal F$ coherent，则对每个 $q$ 有自然同构

$$
\widehat{R^qf_\ast\mathcal F}
\cong
\varprojlim_n H^q(X_n,\mathcal F_n),
$$

其中左侧是 $I$-adic completion。

**推论 AO.3（cohomology 比较的完备形式）.** 对有限 $A$-模 $M=R^qf_\ast\mathcal F$，
所有

$$
H^q(X_n,\mathcal F_n)
$$

的相容系统决定 $M$ 的完备化。若 $I\subseteq\operatorname{Jac}(A)$，则
$M\hookrightarrow\widehat M$。若 $A$ 已 $I$-进完备，则 $M\cong\widehat M$。

**证明.** AO.2 识别 $\widehat M$ 与形式层上同调的逆极限。第一种附加条件下，
Krull 交定理给 $\bigcap_n I^{n+1}M=0$。由 Noetherian 环上有限模的完备化公式，
$\widehat M\cong M\otimes_A\widehat A$，得到第二种情形。仅假设 $A$ 分离不足以保证
单射。例如 $A=\mathbb C[t]$、$I=(t)$、$M=A/(t-1)$ 时，$A$ 分离而 $IM=M$，故
$\widehat M=0$。[Krull 交定理](https://stacks.math.columbia.edu/tag/00IP) ·
[有限模完备化](https://stacks.math.columbia.edu/tag/00MA) 证毕。

## AO.3 Grothendieck existence

**输入定理 AO.4（Grothendieck existence theorem）.** 若 $f:X\to\operatorname{Spec}A$ proper，$A$ Noetherian 且 $I$-adically complete，则完备化函子

$$
\operatorname{Coh}(X)\to\operatorname{Coh}(\widehat X)
$$

是范畴等价。

**命题 AO.5（full faithfulness 的形式证明）.** 在 AO.4 的假设下，对 coherent sheaves $\mathcal F,\mathcal G$，自然映射

$$
\operatorname{Hom}_X(\mathcal F,\mathcal G)
\to
\varprojlim_n\operatorname{Hom}_{X_n}(\mathcal F_n,\mathcal G_n)
$$

为同构。

**证明.** 相容系统之间的态射是一族逐层相容的 $\mathcal F_n\to\mathcal G_n$，
所以右侧按定义就是形式范畴中的 Hom。由 AO.4 的全忠实性得到所述同构。证毕。

普通 Hom 可用 $H^0(X,\mathcal Hom_X(\mathcal F,\mathcal G))$ 计算。若试图直接
用 AO.2，还须核对层 Hom 是否与限制到 $X_n$ 相容。例如取 $X=\operatorname{Spec}\mathbb C[[t]]$，
$\mathcal F$ 对应 $A/(t)$，$\mathcal G$ 对应 $A=\mathbb C[[t]]$。在 $X$ 上 Hom 为零，
但每一级的 Hom 为 $(t^n)\subset A_n$，因而逐级比较并非同构。

**命题 AO.6（essential surjectivity 的形式内容）.** 给定相容系统 $\{\mathcal G_n\}\in\operatorname{Coh}(\widehat X)$，AO.4 给唯一的 $\mathcal G\in\operatorname{Coh}(X)$，使

$$
\mathcal G\otimes_A A_n\cong\mathcal G_n
$$

对所有 $n$ 成立。

**证明.** 这正是 AO.4 的本质满性。唯一性来自 full faithfulness。证毕。

## AO.4 解析形式邻域与 GAGA

设 $X$ 是 $\mathbb C$ 上 proper scheme，$X^{an}$ 为其解析化。对闭子空间 $Z\subset X$，记 $\widehat X_Z$ 与 $\widehat{X^{an}}_{Z^{an}}$ 为形式邻域。

**输入定理 AO.7（解析-代数形式邻域比较）.** 对 proper $\mathbb C$-scheme $X$ 和 coherent algebraic sheaf $\mathcal F$，自然映射

$$
\widehat{\mathcal F}_Z
\to
\widehat{(\mathcal F^{an})}_{Z^{an}}
$$

由解析化与限制和张量的相容性，这一比较可逐层进行。每个加厚层都是 $X$ 的 proper
闭子概形，使用该层的 proper GAGA 作为输入，代数与解析的相干 Hom 和上同调比较
都是同构。若 $Z=X$，这些逐层比较就是整个空间的比较。

**输入定理 AO.8（解析相干层的形式代数化）.** 对射影 $X/\mathbb C$，沿整个闭子空间
$Z=X$ 取形式系统。对每个解析相干层 $\mathcal G$，存在代数相干层 $\mathcal F$，其
解析化在这一系统上与 $\mathcal G$ 对应。由 AO.7，给定这样的识别后，代数化对象在
唯一相容同构的意义下确定。

AO.8 可由 Serre twisting 与解析有限生成证明，也可由 Chow 型代数化和 Grothendieck existence 证明。

**定理 AO.9（GAGA 的形式代数化路线）.** 对射影 $X/\mathbb C$，接受 AO.2、AO.4、AO.7、AO.8 中适用于整个 $X$ 的比较后，解析化函子

$$
\operatorname{Coh}(X)\to\operatorname{Coh}(X^{an})
$$

是等价。

**证明.** 在 AO.7 和 AO.8 中取 $Z=X$，此时定义理想为零，每一级截面与态射的比较
都是整个空间的比较。AO.7 给已代数化对象之间的 Hom 比较，AO.8 给任一解析相干层的
代数化。这两项输入合起来给出等价。证毕。

若只在真闭子空间 $Z$ 附近完成比较，仍需证明解析层及其态射可由该形式数据恢复。
例如仅在一点取形式邻域时，支撑在另一点的层在该邻域中为零。AO.4 是完备基底上
相干层的代数化定理，直接应用它只得到所述形式系统的代数侧。

## AO.5 Properness 的使用点

GAGA 的形式路线在四个位置使用 properness：

1. $R^qf_\ast\mathcal F$ 有限生成；
2. theorem on formal functions 成立；
3. Grothendieck existence 成立；
4. 解析全局截面不在无穷远产生额外函数。

附录 Q 的 $\mathbb A^1$ 反例说明第四点不能省略。

## 练习

1. 对 $A=\mathbb C[[t]]$、$I=(t)$，写出 $A_n$ 和形式系统的相容条件。
2. 设 $A$ Noetherian，$M$ 有限生成。证明自然映射 $M\otimes_A\widehat A\to\varprojlim_n M/I^{n+1}M$ 为同构，可用 Artin–Rees 引理推出的有限模完备化正合性。
3. 解释 AO.5 中为什么可把 Hom 写为 $H^0\mathcal Hom$。
4. 比较附录 AI 的 graded module 路线与本附录的形式 GAGA 路线。
