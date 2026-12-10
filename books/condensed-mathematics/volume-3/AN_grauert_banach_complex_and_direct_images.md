# 附录 AN：Grauert 定理的 Banach 复形证明模块

## AN.0 目标

附录 AC 把 Grauert 直接像定理作为输入，并证明它推出紧复空间相干上同调有限性。
本附录说明局部 Banach 复形与有限秩自由模型的关系，并给出可在有限模型上核查的
半连续性和换基条件。

Grauert 定理本身仍是输入；本附录证明输入定理的形式后果，并把证明义务拆成可检查模块。

## AN.1 Privileged covering 与 Banach 截面

设

$$
f:X\to Y
$$

为 proper holomorphic map，$\mathcal F$ 为 $X$ 上相干解析层。为讨论经典纤维
上同调，另设 $\mathcal F$ 在 $Y$ 上平坦。固定 $y_0\in Y$。

**证明模块 AN.1（privileged covering）。** Grauert 的局部分析从 $y_0$ 的
小 Stein 邻域 $V$ 和其上有限多个局部坐标图出发，选择适用于相干层的
privileged covering。构造中用紧包含的多圆柱上的 Banach 范数控制限制映射。

若只给一个各交集对 $\mathcal F$ 无高阶上同调的 Stein 覆盖，可以按附录 I
计算 Čech 上同调。将截面换成范数模型、证明比较以及取得有限秩自由模型是
另外的分析步骤。见
[Grauert 原文](https://www.numdam.org/item/?id=PMIHES_1960__5__5_0) 和
[Kiehl--Verdier 直接像证明的讲解](https://www.numdam.org/item/AST_1974__16__49_0/)。

## AN.2 有限 Banach 复形的相干上同调

本节证明 Grauert 证明中的代数部分。

设 $A=\mathcal O_Y(V)$。考虑有界复形

$$
E^\bullet:\quad
0\to E^0\xrightarrow{d^0}E^1\xrightarrow{d^1}\cdots\xrightarrow{d^{m-1}}E^m\to0,
$$

其中每个 $E^i$ 是有限自由 $A$-模。

**命题 AN.2（有限自由复形的上同调有限 presentation）.** 设 $E^\bullet$
由一个有限秩自由 $\mathcal O_V$-模复形给出。则其上同调层

$$
\mathcal H^i(E^\bullet)=\ker d^i/\operatorname{im}d^{i-1}
$$

是相干解析层。

**证明.** $\mathcal O_V$ 相干，有限秩自由解析层属于相干层范畴。该范畴对核、
像与余核封闭，因此 $\ker d^i$、$\operatorname{im}d^{i-1}$ 及其商都相干。证毕。

**输入 AN.3（用于半连续的有限模型）。** 以下使用一个有界有限秩自由
$\mathcal O_V$-模复形 $E^\bullet$，其在 $V$ 上表示 $Rf_*\mathcal F$，并假设
每个 $E^\bullet_y=E^\bullet\otimes_{\mathcal O_V}\mathbb C(y)$ 计算
$R\Gamma(X_y,\mathcal F|_{X_y})$。构造并验证这两项比较是相对相干上同调的输入。
一般 Grauert 直接像相干性可直接使用 AC.1。

**定理 AN.4（局部相干直接像模型）.** 在 AN.3 的比较假设下，

$$
R^qf_\ast\mathcal F|_V
$$

由有限 presentation 的解析层给出，因而相干。

**证明.** 由 AN.3，$R^qf_\ast\mathcal F|_V\simeq\mathcal H^q(E^\bullet)$。
用命题 AN.2 即得相干性。证毕。

## AN.3 半连续性与 base change

设 $E^\bullet$ 是有限自由 $A$-复形。对 $y\in V$，记

$$
E^\bullet_y=E^\bullet\otimes_A\mathbb C(y).
$$

**命题 AN.5（有限复形维数上半连续）.** 函数

$$
y\mapsto \dim_{\mathbb C}H^q(E^\bullet_y)
$$

上半连续。

**证明.** 在局部平凡化中，微分 $d^i_y$ 是矩阵，其元素为全纯函数在 $y$ 的取值。矩阵秩函数下半连续，因为某个 $r\times r$ minor 非零是开条件。于是

$$
\dim H^q(E_y^\bullet)=
\dim E^q_y-\operatorname{rank}d_y^q-\operatorname{rank}d_y^{q-1}
$$

是上半连续函数。证毕。

**命题 AN.6（换基的充分条件）。** 设 $E^\bullet$ 是有限自由 $A$-模复形。
若 $\operatorname{coker}(d^q:E^q\to E^{q+1})$ 在 $A$ 上平坦，则自然映射

$$
H^q(E^\bullet)\otimes_A\mathbb C(y)
\to
H^q(E^\bullet_y)
$$

对每个 $y$ 为同构。此条件也可在各点的局部环上检验。

**证明.** 对复形 $E^\bullet$ 截断，取短正合列

$$
0\to Z^q\to E^q\to B^{q+1}\to0
$$

和

$$
0\to B^{q+1}\to E^{q+1}\to\operatorname{coker}d^q\to0.
$$

第二列两项尾端平坦，所以 $B^{q+1}$ 平坦。张量 $\mathbb C(y)$ 后，这列依旧
正合，且第一列也依旧正合。因此 $Z^q\otimes_A\mathbb C(y)$ 正是纤维
微分的核。纤维中上一道微分的像等于从 $B^q\otimes_A\mathbb C(y)$ 映入该核的
像，因为 $E^{q-1}\to B^q$ 为满射。由张量的右正合性取商，即得
$H^q(E^\bullet)\otimes_A\mathbb C(y)$。证毕。

**例 AN.6.1（局部自由的上同调仍可能换基失败）。** 设 $A=\mathbb C\{t\}$，
取次数 $0,1$ 的复形 $A\xrightarrow{t} A$。上同调 $H^0$ 是零模，因而
自由。张量 $k=A/(t)$ 后微分为零，纤维的 $H^0$ 为 $k$。换基比较在
次数零就是 $0\to k$，上一级余核 $A/(t)$ 的非平坦性允许该差异。

## AN.4 到紧空间有限性的闭合

**推论 AN.7（Grauert 到点）.** 若 $Y=\{*\}$，则 AN.4 给

$$
H^q(X,\mathcal F)
$$

有限维。

**证明.** 点上的 $A=\mathbb C$。有限 presentation 的 $\mathbb C$-模就是有限维向量空间。AN.4 的局部模型在唯一点处给 $R^qf_\ast\mathcal F=H^q(X,\mathcal F)$。证毕。

## AN.5 凝聚/analytic 语言中的记录方式

在第三卷正文中使用 Grauert 时，应记录四项数据：

1. proper map $f:X\to Y$；
2. 相干层 $\mathcal F$ 或 bounded coherent complex；
3. 所用的局部复形，以及它与 $Rf_*\mathcal F$ 和纤维上同调的比较。
4. 由 finite presentation 得到的 $R^qf_\ast\mathcal F$ 相干性。

在 Clausen--Scholze 的范畴中，无边界 proper 推前保持伪相干复形，见 CS26 定理
12.18。若还要保持 perfect 复形，需核对额外条件，例如该讲义引理 14.8 的紧复
流形情形。

## 练习

1. 对两项有限秩自由 $\mathcal O_V$-模复形 $E^0\to E^1$，说明怎样得到 $H^0$ 与 $H^1$ 的局部有限表示。
2. 证明矩阵秩函数下半连续。
3. 在 AN.6 中找出 Tor 项出现的位置。
4. 说明只知道一个 Čech 复形由有限多个 Banach 模组成，为什么还需 AN.3
中的有限秩模型和比较才能应用 AN.4--AN.5。
