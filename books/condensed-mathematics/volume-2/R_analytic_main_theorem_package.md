# 附录 R：Analytic 主定理包

## R.0 目标

本附录把 analytic rings、analyticization、rational localization 和 descent 收束成一个主定理包。它补足第二卷正文中最容易松散的地方：analytic structure 不是“拓扑完备化”的类比，而是一套由测度对象、局部化和下降共同控制的派生范畴结构。

本附录固定一个凝聚交换环 $A$，并在

$$
D(A)
$$

中工作。

## R.1 Pre-analytic 数据

**定义 R.1（测度数据）.** 为写出形式正交条件，取以下数据：

1. 固定层级下的一组测试对象 $\mathcal T$；
2. 对每个 $S\in\mathcal T$，一个 $A$-模对象 $\mathcal M[S]$；
3. 自然的 Dirac 态射
   $$
   \delta_S:A[\underline S]\to\mathcal M[S].
   $$

记

$$
K_S^{\mathcal M}=\operatorname{cofib}(\delta_S).
$$

作为解析环的候选，还要求定义 3.1 的协变函子和有限不交并相容性，并取
$\mathbf{ED}_\kappa$ 的小骨架作为测试族。

**定义 R.2（$\mathcal M$-局部对象）.** 对象 $C\in D(A)$ 称为 $\mathcal M$-analytic，若对所有 $S\in\mathcal T$，

$$
R\operatorname{Hom}_A(K_S^{\mathcal M},C)\simeq0.
$$

记所有 $\mathcal M$-analytic 对象构成的全子范畴为

$$
D(A,\mathcal M)\subset D(A).
$$

**命题 R.3（analytic 局部对象的稳定性）.** $D(A,\mathcal M)$ 对 shift、fiber、cofiber、小极限和 retract 封闭。

**证明.** 与 Q.2 相同，由所有 $R\operatorname{Hom}_A(K_S^{\mathcal M},-)$ 同时检测。证毕。

## R.2 Analytic ring 输入

**输入定理 R.4（analytic 反射局部化）.** 若 $(A,\mathcal M)$ 是 Scholze 意义下的 analytic ring，则包含函子

$$
i:D(A,\mathcal M)\hookrightarrow D(A)
$$

有左伴随

$$
L_{(A,\mathcal M)}:D(A)\to D(A,\mathcal M).
$$

其核由 $K_S^{\mathcal M}$ 生成。

**输入定理 R.5（analytic 核的张量理想性）.** $L_{(A,\mathcal M)}$ 的核是 $\otimes_A^L$-张量理想。

**推论 R.6（analytic 闭结构）.** $D(A,\mathcal M)$ 带有与 $D(A)$ 相容的闭对称幺半结构。

**证明.** 由 R.4–R.5 和附录 K 的幺半局部化判别得到张量。附录 L 推论 L.2
说明局部对象之间的内部 Hom 可在环境范畴计算，故得到闭结构。证毕。

## R.3 Analyticization

**定义 R.7（analyticization）.** 对 $M\in D(A)$，称

$$
M^{\mathrm{an}}=L_{(A,\mathcal M)}M
$$

为 $M$ 的 analyticization。

**命题 R.8（analyticization 泛性质）.** 若 $N\in D(A,\mathcal M)$，则自然映射

$$
R\operatorname{Hom}_{D(A,\mathcal M)}(M^{\mathrm{an}},N)
\to
R\operatorname{Hom}_{D(A)}(M,iN)
$$

为等价。

**证明.** 这是 $L_{(A,\mathcal M)}\dashv i$ 的伴随泛性质。证毕。

**定理 R.9（analytic 张量）.** 在 R.4-R.5 下，$D(A,\mathcal M)$ 的张量积由

$$
M\otimes_A^{L,\mathcal M}N
=
L_{(A,\mathcal M)}(iM\otimes_A^LiN)
$$

给出，并使 $L_{(A,\mathcal M)}$ 成为 symmetric monoidal localization。

**证明.** 由 R.5 和幺半 Bousfield localization 判别。证毕。

**命题 R.10（解析化与相对张量）.** 在 R.4–R.5 的假设下，设 $B$ 是
$D(A)$ 中的交换代数对象，$M,N\in\operatorname{Mod}_B(D(A))$。
解析化后有 $LB$-模的等价

$$
L(M\otimes_B^LN)
\simeq
LM\otimes_{LB}^{L,\mathcal M}LN
$$

其中右侧的相对张量在 $D(A,\mathcal M)$ 中计算。

**证明.** 用 bar construction 表示相对张量积。$L$ 保持余极限并由 R.9 与张量积相容，逐项局部化后得到右侧。证毕。

## R.4 Rational localization

令 $(A,A^+)$ 是离散 Huber pair，设 $X=\operatorname{Spa}(A,A^+)$。

**输入定理 R.11（Huber pair 的 analytic ring）.** $(A,A^+)$ 给出 analytic ring

$$
(A,A^+)^\square=(A,\mathcal M_{A,A^+}).
$$

**输入定理 R.12（rational localization）.** 若 $U\subset X$ 是 rational subset，则存在 analytic ring

$$
(A_U,\mathcal M_U)
$$

以及 restriction functor

$$
\rho_U^\ast:D(A,\mathcal M)\to D(A_U,\mathcal M_U)
$$

与代数 rational localization 相容。

**定理 R.13（rational Čech descent）.** 若 $X=\bigcup_{i=1}^n U_i$ 是有限
rational cover，则自然函子

$$
D(A,\mathcal M)\to
\operatorname{Tot}\bigl(D(A_{U_\bullet},\mathcal M_{U_\bullet})\bigr)
$$

为等价。

**证明.** 附录 Y 从输入 D.7 的反射局部化、交叠相容性和联合零检测推出等价。
外部定理的直接陈述见 S26 Theorem 9.8。证毕。

## R.5 Descent 的形式后果

**命题 R.14（对象粘合）.** 在 R.13 下，全局 analytic 模等价于 rational Čech nerve 上的 descent datum。

**证明.** R.13 给出全局范畴与 cosimplicial diagram 的 totalization 等价。totalization 的对象正是每个 $U_i$ 上的对象、交叠上的等价和所有高阶 cocycle 相容。证毕。

**命题 R.15（态射空间下降）.** 在 R.13 下，对 $M,N\in D(A,\mathcal M)$，有

$$
\operatorname{Map}(M,N)
\simeq
\operatorname{Tot}\operatorname{Map}(M|_{U_\bullet},N|_{U_\bullet}).
$$

**证明.** mapping space 是范畴 totalization 中的 limit。写出 totalization 的 mapping object 即得。证毕。

**命题 R.16（紧性的 rational 检测）.** 假设 $M|_{U_i}$ 都是紧对象，且从
每个 $U_i$ 到其与其他开集交叠的限制保持紧对象。则 $M$ 紧。

**证明.** 假设保证每个非空有限交叠 $U_I$ 上的 $M|_{U_I}$ 都紧，应用
附录 Y 定理 Y.6。证毕。

## R.6 Analytic 主闭包定理

**定理 R.17（Analytic 主闭包）。** 接受 R.4–R.5 的解析输入与 D.7 的几何输入后，以下结构成立：

1. analytic 局部对象；
2. analyticization 的泛性质；
3. analytic 张量积与闭结构；
4. Huber pair 给出的 analytic ring；
5. rational localization；
6. rational Čech descent；
7. 对象与态射的局部粘合，以及 R.16 的条件下对紧性的局部检测。

**证明.** R.1–R.3 给出局部对象形式，R.4–R.10 给出解析化与张量。D.7
给出几何局部化输入，R.13–R.16 推出下降及其后果。证毕。

## R.7 不能省略的假设

1. 先按定义 3.3 检验解析公理，再调用 R.4–R.5，进而使用 R.6 的闭结构。
2. rational localization 不只是普通环局部化；它必须与测度对象和 analytic 模范畴相容。
3. descent 必须在范畴层面陈述；只写对象层 sheaf 条件不足以控制 mapping space。
4. analytic tensor 不等于普通 $\otimes_A^L$，而是 ordinary tensor 后再 analyticization。

## 练习

1. 证明 R.3。
2. 写出 R.9 中单位约束下降的证明。
3. 对二开 rational cover，写出 R.14 的 descent datum。
4. 解释 R.16 的证明为何可以用有限交叠上的紧性逐项交换滤过余极限。
