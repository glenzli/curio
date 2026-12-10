# 附录 AM：Hörmander 基本估计与闭值域步骤

## AM.0 目标

附录 AH 把 Hörmander $L^2$ estimate 作为输入。本附录补充该输入的内部结构：Bochner-Kodaira 型恒等式给基本估计，基本估计经闭值域定理给 $\bar\partial$ 方程解。

本附录仍把 Kähler 恒等式、椭圆正则性和边界正则化作为分析输入；书内证明的是从基本估计到解算子的泛函分析部分。

## AM.1 加权 Hilbert 复形

设 $X$ 是 complete Kähler 流形，$\varphi\in C^\infty(X,\mathbb R)$。定义加权内积

$$
\langle \alpha,\beta\rangle_\varphi
=\int_X \langle\alpha,\beta\rangle e^{-\varphi}dV.
$$

记

$$
L^2_{0,q}(X,\varphi)
$$

为 $(0,q)$-形式的 Hilbert 空间。令

$$
T_q=\bar\partial:L^2_{0,q}(X,\varphi)\to L^2_{0,q+1}(X,\varphi)
$$

取 maximal closed extension，令 $T_q^\ast$ 为 Hilbert 空间伴随。

**定义 AM.1.** 加权 $\bar\partial$-Laplacian 为

$$
\Box_{\varphi,q}=T_{q-1}T_{q-1}^\ast+T_q^\ast T_q.
$$

## AM.2 Bochner-Kodaira 基本估计

**输入定理 AM.2（Bochner-Kodaira-Nakano 恒等式）.** 通过 $K_X\otimes K_X^\vee\cong\mathcal O_X$，
将紧支光滑 $(0,q)$-形式 $u$ 等距识别为 $K_X^\vee$ 值的 $(n,q)$-形式 $v$。
在 $K_X^\vee$ 上取诱导度量并乘上 $e^{-\varphi}$，记 $D'$ 为相应 Chern 联络的
$(1,0)$ 部分，记 $\Theta(K_X^\vee)$ 为乘权前的曲率。则

$$
\|T_qu\|_\varphi^2+\|T_{q-1}^\ast u\|_\varphi^2
=
\|(D')^*v\|_\varphi^2+
\langle [i\Theta(K_X^\vee)+i\partial\bar\partial\varphi,\Lambda]v,v\rangle_\varphi.
$$

若

$$
i\Theta(K_X^\vee)+i\partial\bar\partial\varphi\ge c\omega,\qquad c>0,
$$

则对 $q>0$，对角化曲率后，交换子在 $(n,q)$-型基元上的特征值是 $q$ 个对应曲率特征值之和，故

$$
\langle [i\Theta(K_X^\vee)+i\partial\bar\partial\varphi,\Lambda]v,v\rangle_\varphi
\ge cq\|u\|_\varphi^2.
$$

在欧氏多圆盘或 $\mathbb C^n$ 上使用平直度量时，$\Theta(K_X^\vee)=0$。
[Demailly，Bochner–Kodaira–Nakano 曲率项](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/hodge-ams.pdf#page=80)

**推论 AM.3（基本估计）.** 在 AM.2 的正性假设下，对 $q>0$ 和紧支光滑 $u$ 有

$$
\|u\|_\varphi^2
\le
\frac1{cq}\left(\|T_qu\|_\varphi^2+\|T_{q-1}^\ast u\|_\varphi^2\right).
$$

若 $X$ complete，则该估计延拓到

$$
u\in\operatorname{Dom}(T_q)\cap\operatorname{Dom}(T_{q-1}^\ast).
$$

**证明.** 第一式由 AM.2 直接推出。complete 条件允许用 Friedrichs mollifier 与 cutoff exhaustion 逼近图范数中的元素；估计在极限下保持。逼近定理属于 complete Kähler 分析输入。证毕。

## AM.3 闭值域与解方程

以下命题是 Hilbert 复形的纯泛函分析步骤。

**命题 AM.4（闭值域判别）.** 设 $T:H_0\to H_1$ 是 closed densely defined operator。若存在 $C>0$，使

$$
\|v\|_{H_1}\le C\|T^\ast v\|_{H_0}
$$

对所有

$$
v\in\operatorname{Dom}(T^\ast)\cap(\ker T^\ast)^\perp
$$

成立，则 $\operatorname{im}T$ 闭，并且

$$
\operatorname{im}T=(\ker T^\ast)^\perp.
$$

在复形 $H_0\xrightarrow{T}H_1\xrightarrow{S}H_2$ 中，若
$\ker S\subset\overline{\operatorname{im}T}$，则又有 $\operatorname{im}T=\ker S$。

**证明.** 依下一个命题 AM.5 的 Hahn–Banach 论证，$(\ker T^\ast)^\perp$
的每个元素都在 $\operatorname{im}T$ 中。反包含由伴随等式给出，因此像为闭子空间。
若 $ST=0$，像包含于 $\ker S$，再用所给反包含即得最后一个等式。证毕。

**命题 AM.5（Hahn-Banach 解算子）.** 设 $T:H_0\to H_1$ closed densely defined。若对所有 $v\in\operatorname{Dom}(T^\ast)\cap(\ker T^\ast)^\perp$ 有

$$
\|v\|\le C\|T^\ast v\|,
$$

则对每个 $f\in(\ker T^\ast)^\perp$，存在 $u\in H_0$ 满足

$$
Tu=f,\qquad \|u\|\le C\|f\|.
$$

**证明.** 采用内积对第一变量线性的约定，在 $\operatorname{im}T^\ast$ 上定义共轭线性泛函

$$
\lambda(T^\ast v)=\langle f,v\rangle.
$$

若 $T^\ast v=0$，则 $v\in\ker T^\ast$，而 $f\perp\ker T^\ast$，所以定义无关。
将任意 $v\in\operatorname{Dom}(T^\ast)$ 投影到 $(\ker T^\ast)^\perp$，记为 $v_0$。
它仍在定义域内，因为减去的分量属于 $\ker T^\ast$。投影不改变 $T^\ast v$ 或
$\langle f,v\rangle$，因而估计给

$$
|\lambda(T^\ast v)|\le \|f\|\|v_0\|\le C\|f\|\|T^\ast v\|.
$$

对 $\lambda$ 的共轭应用 Hahn–Banach，再用 Riesz 表示，得到 $u\in H_0$ 且
$\|u\|\le C\|f\|$，满足

$$
\langle u,T^\ast v\rangle=\langle f,v\rangle
$$

对所有 $v\in\operatorname{Dom}(T^\ast)$ 成立。由伴随定义，$u\in\operatorname{Dom}(T^{\ast\ast})$
且 $T^{\ast\ast}u=f$。$T$ 稠密定义且闭，所以 $T^{\ast\ast}=T$。证毕。

## AM.4 Hörmander 解定理的闭合

**定理 AM.6（基本估计推出 $\bar\partial$ 解）.** 若 AM.3 对 $q$-次形式成立，且

$$
f\in L^2_{0,q}(X,\varphi),\qquad \bar\partial f=0,\qquad q>0,
$$

则存在

$$
u\in L^2_{0,q-1}(X,\varphi)
$$

满足

$$
\bar\partial u=f,\qquad
\|u\|_\varphi^2\le\frac1{cq}\|f\|_\varphi^2.
$$

**证明.** 在复形

$$
L^2_{0,q-1}\xrightarrow{T_{q-1}}L^2_{0,q}\xrightarrow{T_q}L^2_{0,q+1}
$$

中，把 $T_{q-1}$ 的靶改为闭 Hilbert 子空间 $Z^q=\ker T_q$。其伴随就是原伴随
$T_{q-1}^*$ 在 $Z^q$ 上的限制。基本估计对

$$
v\in\operatorname{Dom}(T_q)\cap\operatorname{Dom}(T_{q-1}^\ast)\cap\ker T_q
$$

化为

$$
\|v\|\le(cq)^{-1/2}\|T_{q-1}^\ast v\|.
$$

因此这个限制后的伴随核为零。任意 $f\in Z^q$ 都满足 AM.5 所需的正交性，
由 AM.5 得 $T_{q-1}u=f$ 和所述范数估计。证毕。

## AM.5 从 complete 情形到 Stein 域

**输入定理 AM.7（complete Kähler 化与 exhaustion）.** Stein 流形 $X$ 上存在 complete Kähler metric 与严格 plurisubharmonic exhaustion；对相对紧强 pseudoconvex 子域，可用边界正则化获得同类估计，并令子域递增到 $X$。

**推论 AM.8（Stein 上 Hörmander 消没的分析核心）.** 在 AM.7 下选取满足 AM.2
曲率下界的权，并设 $q>0$。每个 $\bar\partial$-闭的加权 $L^2$ $(0,q)$-形式
在该加权空间中有 $L^2$ 原像。若右端光滑，则最小范数原像也光滑。

**证明.** 对完备度量应用 AM.6。从任一原像减去它到 $\ker T_{q-1}$ 的正交投影，
得到最小范数原像 $u$。因 $\operatorname{im}T_{q-2}\subseteq\ker T_{q-1}$，
$T_{q-2}^*u=0$（$q=1$ 时这一项为零）。因此
$\Box_{\varphi,q-1}u=T_{q-1}^*f$ 在分布意义下成立。
右端光滑时，由椭圆正则性得 $u$ 光滑。证毕。

## 练习

1. 设 $T$ 是稠密定义的 Hilbert 空间算子。证明 $\overline{\operatorname{im}T}=(\ker T^\ast)^\perp$。
2. 在 AM.5 中检查 $\lambda$ 的定义无关性。
3. 说明 complete 条件在 AM.3 的图范数逼近中起什么作用。
4. 对 $X=\mathbb C$，取平直 Kähler 形式 $\omega=i\,dz\wedge d\bar z$ 和权 $\varphi=|z|^2$。写出 $q=1$ 时基本估计的正性项。
