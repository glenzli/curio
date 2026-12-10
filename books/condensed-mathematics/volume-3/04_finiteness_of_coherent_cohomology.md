# 第四章：相干上同调为何变成有限维

射影直线上 $\mathcal O(-3)$ 的解析 Čech 复形由无限维函数空间构成。§4.5 的
计算会说明，为何消去 Laurent 级数的两端后只剩两个系数。对于一般紧复流形和
全纯向量丛，有限性来自 Hodge–Fredholm 定理给出的有限维谐和代表。对相干层，则
由有限局部自由分解传播有限性，或直接应用 Grauert 定理。

## 4.1 Čech 计算不自动给有限性

若 $\mathfrak U=\{U_i\}$ 是有限 Stein 覆盖，所有非空有限交仍 Stein，则 Cartan B
给出

$$
R\Gamma(X,\mathcal F)
\simeq
C^\bullet(\mathfrak U,\mathcal F)
$$

对相干层 $\mathcal F$ 成立。这里先由 Cartan B 消去交集上的高阶上同调，再用
Čech 比较得到上式。即使 $U=\Delta$ 是圆盘，

$$
\mathcal O(\Delta)
=
\left\{
\sum_{m\ge0}a_mz^m:
\text{幂级数在 }\Delta\text{ 收敛}
\right\}
$$

也包含无限多个线性无关单项式，而且它已经是单图 Čech 复形的零次上同调。
要证明一般紧复空间的有限性，须再使用以下分析或几何输入。
[附录 V 的 Cartan B 与 Čech 比较](V_stein_cartan_and_coherent_sheaf_tools.md)

## 4.2 Hodge--Fredholm 压缩机制

设

$$
\cdots\to H^{q-1}\xrightarrow{d_{q-1}}H^q
\xrightarrow{d_q}H^{q+1}\to\cdots
$$

是 Hilbert 复形，$d_q$ 为闭稠定算子且 $d_qd_{q-1}=0$。定义

$$
\Delta_q=d_{q-1}d_{q-1}^*+d_q^*d_q,
\qquad
\mathcal H^q=\ker\Delta_q.
$$

由 adjoint 定义，对 $x$ 在 $\Delta_q$ 的定义域中有

$$
\langle\Delta_qx,x\rangle
=
\|d_qx\|^2+\|d_{q-1}^*x\|^2,
$$

故 $\mathcal H^q=\ker d_q\cap\ker d_{q-1}^*$。

**外部输入定理 4.1（椭圆 Hodge--Fredholm）.** 对紧 Hermitian 复流形 $X$ 和配备
Hermitian 度量的全纯向量丛 $E$，Dolbeault Laplacian
$\Delta_{\bar\partial,q}:W^{s+2}\to W^s$ 是 Fredholm 算子，其中 $W^s$ 表示
$E$ 值 $(0,q)$-形式的 Sobolev 空间，$s$ 为非负整数。在 $H^q=W^0=L^2$ 中，用
闭的 Dolbeault 算子及其 Hilbert 伴随，有正交分解

$$
H^q
=
\operatorname{im}\bar\partial_{q-1}
\oplus
\mathcal H^{0,q}(X,E)
\oplus
\operatorname{im}\bar\partial_q^*.
$$

两个像闭，且 $\mathcal H^{0,q}(X,E)$ 有限维；harmonic Sobolev 向量由椭圆正则性
自动光滑。令 $P_q$ 为谐和投影，Green 算子 $G_q$ 是 $\Delta_q$ 在谐和正交补上的逆，
在谐和部分取零。它把光滑形式连续送到光滑形式，并满足 $\Delta_qG_q=1-P_q$。
[Demailly，第 VI 章 §2，Sobolev 分解 (2.7)–(2.8)，第 290 页](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=290) ·
[第 VI 章定理 (7.1)，光滑 Dolbeault 分解，第 309 页](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=309)

**命题 4.2.** 在输入定理 4.1 下，自然映射

$$
\mathcal H^{0,q}(X,E)
\longrightarrow
H^q\bigl(\Gamma(X,\mathcal A_X^{0,\bullet}(E)),\bar\partial\bigr)
$$

是同构。

**证明.** 若 harmonic 形式 $h$ 是边界 $h=\bar\partial a$，则
$h$ 同时属于正交直和中的 harmonic 分量和
$\operatorname{im}\bar\partial$ 分量，故 $h=0$，所以映射单射。

反之，取光滑闭形式 $x$。用 $\Delta_qG_q=1-P_q$ 作分解

$$
x=P_qx+\bar\partial_{q-1}\bar\partial_{q-1}^*G_qx
       +\bar\partial_q^*\bar\partial_q G_qx .
$$

末项与 $\ker\bar\partial_q$ 正交，因为
$\langle y,\bar\partial_q^*b\rangle=\langle\bar\partial_qy,b\rangle=0$
对 $y\in\ker\bar\partial_q$ 成立。前两项和 $x$ 都闭，故末项为零。此时
$x-P_qx=\bar\partial_{q-1}a$ 的原像 $a=\bar\partial_{q-1}^*G_qx$ 是光滑形式。
因此每个类都有光滑谐和代表。证毕。

第三章的 Dolbeault 计算与上述 harmonic 代表定理合在一起，给出向量丛情形：

**推论 4.3.** 若 $X$ 紧且 $E$ 为全纯向量丛，则
$H^q(X,\mathcal O(E))$ 有限维。

**证明.** 第三章定理 3.8 把 sheaf cohomology 识别为 Dolbeault cohomology；命题 4.2
再把后者识别为输入定理 4.1 中的有限维 harmonic space。证毕。

## 4.3 有限 resolution 如何传播有限性

设相干层 $\mathcal F$ 有全局有限局部自由 resolution

$$
E^{-m}\to\cdots\to E^0\to\mathcal F\to0.
$$

将 $E^\bullet$ 放在次数 $[-m,0]$，则
$E^\bullet\simeq\mathcal F$。

**定理 4.4.** 若每个 $H^q(X,E^p)$ 有限维，则每个
$H^k(X,\mathcal F)$ 有限维。

**证明.** 使用有界 hypercohomology 谱序列

$$
E_1^{p,q}=H^q(X,E^p)
\Longrightarrow
\mathbb H^{p+q}(X,E^\bullet)
=
H^{p+q}(X,\mathcal F).
$$

$E^\bullet$ 有界，所以固定总次数只涉及有限个 $p$，也就只涉及有限项。
$E_1^{p,q}$ 按假设有限维。每个后续页满足

$$
E_{r+1}^{p,q}
=
\ker(d_r:E_r^{p,q}\to E_r^{p+r,q-r+1})
/
\operatorname{im}(d_r:E_r^{p-r,q+r-1}\to E_r^{p,q}),
$$

故仍为有限维子商。收敛给 $H^k(X,\mathcal F)$ 一个有限过滤，其分级片为相应
$E_\infty^{p,k-p}$；有限个有限维分级片的扩张仍有限维。证毕。

长度一时，这个机制就是短正合列

$$
0\to E^{-1}\to E^0\to\mathcal F\to0
$$

的长正合上同调列：$H^q(\mathcal F)$ 是两个有限维 kernel/cokernel 的扩张。附录 M
给出一般有限过滤和 two-out-of-three 版本，附录 X 保留上式的完整超上同调展开。

全局 resolution 是额外假设，不能由第二章的局部 resolution 自动推出。因此一般结论
仍须使用下面的深层输入。

**外部输入定理 4.5（Cartan--Serre--Grauert 有限性）.** 若 $X$ 是紧复空间，
$\mathcal F$ 是相干解析层，则每个 $H^q(X,\mathcal F)$ 是有限维复向量空间，且仅
有限多个 $q$ 非零。

取 $f:X\to *$，Grauert 直接像定理给出逐度有限性。紧性使 $X$ 有有限的复维数，
相干上同调在 $q>\dim X$ 时消失。
[附录 AC](AC_grauert_direct_image_and_finiteness.md) ·
[Demailly，第 IX 章推论 (4.15)(a)，第 428 页](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=428)
对复流形上有全局有限向量丛 resolution 的 $\mathcal F$，定理 4.4 与推论 4.3 已经给出
书内化约；输入定理 4.5 覆盖没有这种全局 resolution 的一般情形。

Clausen--Scholze 的相对输入另有范畴层面的结论。按其复解析空间的定义，
无边界 proper 映射 $f:X\to Y$ 的推前 $f_*:C_X\to C_Y$ 保持伪相干复形子范畴
$D_{\mathrm{pc}}$。取 $Y=*$，伪相干性给出各次上同调有限维。若还要得出
perfect 性或取 Euler 特征数，须另证只在有限多个次数有上同调。讲义在紧复流形上
处理向量丛时，用有限上同调维数控制这一点。
[CS26 定理 12.18](https://arxiv.org/pdf/2605.11731v1#page=119) ·
[讲次 XIV 开头](https://arxiv.org/html/2605.11731v1#S14)

## 4.4 有限同调等价于点上的 perfect 复形

记 $D(\mathbb C)$ 为复向量空间导出范畴。

**命题 4.6.** 复向量空间复形 $C^\bullet$ 是 perfect，当且仅当全部上同调有限维且
只有有限多个次数非零。对任意 $C^\bullet$，在 $D(\mathbb C)$ 中有非典范同构

$$
C^\bullet
\simeq
\bigoplus_q H^q(C^\bullet)[-q].
$$

**证明.** 记 $Z^q=\ker d^q$、$B^q=\operatorname{im}d^{q-1}$。向量空间短正合列可
分裂，选择

$$
Z^q=B^q\oplus H_q,
\qquad
C^q=Z^q\oplus L^q,
$$

其中 $H_q\cong H^q(C^\bullet)$。微分限制
$d^q:L^q\to B^{q+1}$ 是同构：它按定义满射到 $B^{q+1}$，kernel 为
$L^q\cap Z^q=0$。因此 $C^\bullet$ 分解为零微分复形
$\bigoplus_qH_q[-q]$ 与若干两项同构复形
$L^q\xrightarrow{\sim}B^{q+1}$ 的直和。每个次数只涉及相邻的两项同构复形，即使
$C^\bullet$ 无界，各两项复形的收缩也仍可逐度相加。去掉可缩直和便得到所述同构。
若非零的 $H_q$ 有限个且各自有限维，右侧给出 perfect 模型。反过来，有界有限维
复形的上同调是有限维子商，非零次数也有界。证毕。

**推论 4.7（凝聚形式后果）.** 在输入定理 4.1 的条件下，
$R\Gamma_{\mathrm{Dol},p}(X,E)$ 的第 $q$ 次上同调为 $\underline{\mathcal H^{0,q}(X,E)}$，
且该复形是 perfect liquid 对象。谐和空间取通常的有限维拓扑。对一般
相干层 $\mathcal F$，设有保单位的精确实现
$\iota:\operatorname{Perf}(\mathbb C)\to D_{\mathrm{an}}(*)$，以及比较同构
$\iota(R\Gamma(X,\mathcal F))\simeq R\Gamma_{\mathrm{an}}(X,\mathcal F)$。
则输入定理 4.5 同样推出该解析对象 perfect。

**证明.** 由命题 4.2 的分解，光滑形式构成的复形中，边界恰为
$\ker\bar\partial_q\cap\ker P_q$，是 Fréchet 空间的闭子空间。$P_q$ 给出上同调的
拓扑同构 $Z^q/B^q\simeq\mathcal H^{0,q}(X,E)$，其逆由连续的谐和形式嵌入诱导。
第三章的 Fréchet 参数提升识别逐项凝聚化后的上同调。谐和形式给出从零微分复形
到 Dolbeault 复形的拟同构，故后者是有限个有限自由 $\underline{\mathbb C}$-模的
移位之和。对一般相干层，输入定理 4.5 与命题 4.6 给出由有限个 $\mathbb C[-q]$
组成的经典模型。在所假设的比较中这些移位对应解析单位对象的移位，结论同样成立。
证毕。

## 4.5 Worked example：$\mathbb P^1$ 上的 $\mathcal O(d)$

在解析射影直线上取 $U_0\cong\mathbb C_z$、
$U_\infty\cong\mathbb C_w$，交集为 $\mathbb C^\times$，且 $w=z^{-1}$。
$\mathcal O(d)$ 的转移函数为 $e_\infty=z^de_0$。Cartan B 说明该 Stein 覆盖的 Čech
复形计算上同调：

$$
C^0=\mathcal O(\mathbb C)\oplus\mathcal O(\mathbb C),
\qquad
C^1=\mathcal O(\mathbb C^\times),
$$

$$
\delta(f_0,f_\infty)
=
z^df_\infty(z^{-1})-f_0(z).
$$

任意 $g=\sum_{k\in\mathbb Z}c_kz^k$ 全纯于 $\mathbb C^\times$ 时，其非负幂部分
是 $z$ 的整函数，负幂部分是 $w=z^{-1}$ 的整函数。在两张图上取

$$
f_0(z)=-\sum_{k\ge0}c_kz^k,\qquad
f_\infty(w)=\sum_{k\le\min(-1,d)}c_kw^{d-k}.
$$

第二条先取负幂部分在 $w$ 中的尾和，再乘 $w^d$。截去 $k>d$ 的项确保 $d-k\ge0$，
所以乘法在 $w=0$ 也给整函数。于是 $g-\delta(f_0,f_\infty)$ 只剩

$$
z^{d+1},z^{d+2},\ldots,z^{-1}
$$

这些幂。当 $d\ge-1$ 时区间为空；当 $d\le-2$ 时有 $-d-1$ 项。因此

$$
h^1(\mathbb P^1,\mathcal O(d))
=
\begin{cases}
0,&d\ge-1,\\
-d-1,&d\le-2.
\end{cases}
$$

核条件为 $f_0(z)=z^df_\infty(z^{-1})$。左侧只有 $k\ge0$ 的幂，右侧只有
$k\le d$ 的幂，Laurent 级数唯一性迫使两边只含 $0\le k\le d$ 的项。若
$d\ge0$，这些幂都能给出全局截面。若 $d<0$，没有可用的幂。故

$$
h^0(\mathbb P^1,\mathcal O(d))
=
\begin{cases}
d+1,&d\ge0,\\
0,&d<0.
\end{cases}
$$

序章的 $d=-3$ 给出 $H^0=0$ 和以 $[z^{-2}],[z^{-1}]$ 为基的二维 $H^1$。
它的 Euler 特征数是 $-2$。一般 $d$ 时也可直接读出

$$
\chi(\mathbb P^1,\mathcal O(d))=d+1.
$$

Cartan B 在这里负责识别 Čech 与层上同调，有限维数则来自恰好留下的 Laurent 幂。

### 从 Laurent 代表到凝聚上同调

令 $L=\mathcal O(-3)$，写 $V^q=\Gamma(X,\mathcal A_X^{0,q}(L))$，其中
$X=\mathbb P^1$。上面的计算给出 $H^0(X,L)=0$，以及 $H^1(X,L)$ 的基
$[c_2],[c_1]$，其中 $c_k=z^{-k}e_0$（$k=1,2$）。下面先为它们写出光滑形式，
再判定 $V^0\xrightarrow{\bar\partial}V^1$ 的像是否闭。

取光滑径向函数 $\rho_0$，在 $|z|\le1$ 时等于 $1$，在 $|z|\ge2$ 时等于 $0$，
并令 $\rho_\infty=1-\rho_0$。分别在 $U_0$ 和 $U_\infty$ 上取

$$
b_0=-\rho_\infty c_k,\qquad b_\infty=\rho_0 c_k.
$$

在无穷远的标架中 $c_k=w^{k-3}e_\infty$。因第一式在 $z=0$ 附近为零，第二式
在 $w=0$ 附近为零，这两个局部式中的极点都由截断消去。在交集上，
$b_\infty-b_0=c_k$。由于 $c_k$ 全纯，$\bar\partial b_0$ 与 $\bar\partial b_\infty$
相等，粘成全局形式 $\alpha_k$。在复维一，Dolbeault 短正合列是
$0\to\mathcal O(L)\to\mathcal A_X^{0,0}(L)\xrightarrow{\bar\partial}
\mathcal A_X^{0,1}(L)\to0$。其连接态射用两个局部原像之差
$b_\infty-b_0$ 代表 $H^1$ 的类。这与本章的 Čech 微分一致，故
$[\alpha_k]\mapsto[c_k]$。

为判定哪些形式在 $\bar\partial$ 的像里，取
$\beta_j=z^j dz\otimes e_0^\vee$，其中 $j=0,1$。
由 $e_0^\vee=w^3e_\infty^\vee$、$dz=-w^{-2}dw$，得到
$\beta_j=-w^{1-j}dw\otimes e_\infty^\vee$，在无穷远也全纯。对 $\eta\in V^1$ 定义

$$
T_j(\eta)=\frac{1}{2\pi i}\int_X\beta_j\wedge\eta .
$$

式中收缩 $L^\vee$ 和 $L$ 两个系数。固定的光滑形式与紧性使 $T_j$ 由一个
$C^0$ 半范数控制，所以 $T_j$ 连续。若 $\eta=\bar\partial b$，则
$\beta_j\wedge\eta=-d(\beta_j b)$，由 Stokes 公式有 $T_j(\eta)=0$。对 $\alpha_k$，
被积式支撑在环带 $1\le |z|\le2$，在那里等于 $-d(\rho_0z^{j-k}dz)$。外边界上
$\rho_0=0$，内边界取顺时针方向。把内边界改用通常的逆时针方向来写，得到

$$
T_j(\alpha_k)
=\frac{1}{2\pi i}\oint_{|z|=1} z^{j-k}\,dz
=\delta_{j,k-1}.
$$

因此 $(T_1,T_0)$ 把 $[\alpha_2],[\alpha_1]$ 送到标准基。由上面的 Čech 计算，
这两个类已经张成全部经典上同调。于是

$$
B^1=\operatorname{im}\bar\partial
=\ker T_0\cap\ker T_1
$$

是闭子空间，且所得商 $V^1/B^1$ 与通常拓扑的 $\mathbb C^2$ 同胚。其逆由连续
线性映射 $(u,v)\mapsto u\alpha_2+v\alpha_1$ 诱导。

复维一时 $V^2=0$，每个 $V^1$ 中的形式都是闭形式。固定 profinite 参数空间
$S$，给定连续族 $\eta:S\to V^1$。置
$u=T_1\circ\eta$、$v=T_0\circ\eta$，则
$\eta-u\alpha_2-v\alpha_1:S\to B^1$ 是连续族。对 $V^0\twoheadrightarrow B^1$
应用卷二的 Fréchet 提升，得到这个余项的连续原像。故 $\eta$ 的上同调类由
$(u,v):S\to\mathbb C^2$ 唯一确定，而且任意连续的 $(u,v)$ 都由
$u\alpha_2+v\alpha_1$ 实现。这是第三章两条满射判据在这个例子中给出的具体计算。
[第二卷的 Fréchet 提升](../volume-2/05_liquid_vector_spaces.md#55-exactness-的局部提升边界)

这两条光滑代表给出

$$
\underline{\mathbb C^2}[-1]
\xrightarrow{\ \sim\ }
R\Gamma_{\mathrm{Dol},p}(X,L)
\qquad(0<p\le1).
$$

这里的右侧是逐项凝聚模型，和解析结构层的导出截面作比较时见
[第三章的比较边界 3.10](03_dolbeault_complexes_and_liquid_modules.md#36-dolbeault-复形凝聚化后的上同调)。
其中零次上同调仍为零，高次形式在复维一时为零。第五章接着用同两个光滑代表
[核对积分与留数的归一化](05_serre_duality.md#积分与留数的归一化)。

## 4.6 有限维性为对偶准备了什么

上式给出的两条基向量已在第四章的经典 Čech、Dolbeault 和逐项凝聚模型中对应。
下一章用全纯对偶截面重算同一积分，并把积分类的矩阵与留数矩阵对齐。

## 练习

[查看本章解答](SOLUTIONS.md#第四章)

<div data-mb-exercise="v3-4-1">

**练习 4.1.** 在命题 4.2 的满射证明中，详细验证
$\operatorname{im}\bar\partial_q^*\perp\ker\bar\partial_q$，并说明闭值域为何允许从
Hodge 分解得到
$\ker\bar\partial_q=\operatorname{im}\bar\partial_{q-1}\oplus\mathcal H^{0,q}$。

</div>

<div data-mb-exercise="v3-4-2">

**练习 4.2.** 对长度一 resolution 写出完整长正合列，并直接证明定理 4.4 的该特例。

</div>

<div data-mb-exercise="v3-4-3">

**练习 4.3.** 取 $d=-3$，令 $g(z)=e^z+e^{1/z}$。计算 $g$ 在 Čech 余核中的类，
并写出两个整函数 $f_0,f_\infty$，使 $g-\delta(f_0,f_\infty)$ 只含该类的两个基单项式。

</div>

<div data-mb-exercise="v3-4-4">

**练习 4.4.** 将 $\rho_0$ 换成另一满足同样端点条件的光滑截断。
写出新旧两个 $\alpha_k$ 的差，并证明它们给出同一个 Dolbeault 上同调类。

</div>
