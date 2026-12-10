# 第三章：Dolbeault resolution 与 liquid 复形

在射影直线的交集上，Čech 计算要求判断一个函数能否分解成来自两张图的截面差。
一般复流形上，可以把全纯向量丛的截面层嵌入光滑形式复形，把这种全局问题转成
$\bar\partial$ 方程。局部解方程给出层复形的正合性，单位分解使它能计算全局上同调。
若再逐项凝聚化，还须检查微分的像与商怎样保留其 Fréchet 拓扑。

## 3.1 $(0,q)$-形式与微分

设 $X$ 是复维数 $n$ 的复流形，本章取通常的 Hausdorff、第二可数公理。
令 $E\to X$ 为全纯向量丛。记
$\mathcal A_X^{0,q}(E)$ 为光滑 $E$-值 $(0,q)$-形式 sheaf。在局部全纯坐标
$z_1,\ldots,z_n$ 和 $E$ 的全纯标架中，截面唯一写成

$$
\alpha
=
\sum_{|J|=q}\alpha_J\,
d\bar z_{j_1}\wedge\cdots\wedge d\bar z_{j_q},
$$

其中 $\alpha_J$ 是光滑 $\mathbb C^r$-值函数。定义

$$
\bar\partial\alpha
=
\sum_{|J|=q}\sum_{k=1}^n
\frac{\partial\alpha_J}{\partial\bar z_k}
\,d\bar z_k\wedge d\bar z_J.
$$

全纯坐标变换和全纯标架变换与 $\bar\partial$ 相容，因此定义不依赖所选局部表示。

**命题 3.1.** 有 $\bar\partial^2=0$，故
$\mathcal A_X^{0,\bullet}(E)$ 是位于次数 $0,\ldots,n$ 的 sheaf 复形。

**证明.** 对每个系数 $\alpha_J$，$\bar\partial^2$ 中 $(k,\ell)$ 与
$(\ell,k)$ 两项的二阶偏导相同：

$$
\frac{\partial^2\alpha_J}
{\partial\bar z_k\partial\bar z_\ell}
=
\frac{\partial^2\alpha_J}
{\partial\bar z_\ell\partial\bar z_k},
$$

而外微分因子满足
$d\bar z_k\wedge d\bar z_\ell
=-d\bar z_\ell\wedge d\bar z_k$；两项相消。$k=\ell$ 时楔积为零。证毕。

次数零的 kernel 是全纯截面：

$$
\ker\bigl(
\bar\partial:\mathcal A_X^{0,0}(E)\to
\mathcal A_X^{0,1}(E)
\bigr)=\mathcal O(E),
$$

因为在全纯平凡化中，$\bar\partial s=0$ 正是每个分量满足 Cauchy--Riemann 方程。

## 3.2 局部正合从哪里来

局部正合性的解析核心是一变量 Cauchy--Green 算子。若
$D'\Subset D\subset\mathbb C$ 是圆盘且 $f\in C_c^\infty(D)$，置

$$
(Tf)(z)=
\frac{1}{2\pi i}
\int_D\frac{f(\zeta)}{\zeta-z}\,
d\zeta\wedge d\bar\zeta.
$$

**定理 3.2（Cauchy–Green 公式与估计）.** 在 $D$ 上有

$$
\frac{\partial}{\partial\bar z}Tf=f,
$$

对固定的紧支撑集 $K\Subset D$，$T$ 在支撑含于 $K$ 的光滑函数上连续，值域
$C^\infty(D')$ 使用紧集上的各阶导数半范数。

**证明。** 在环带上用 Stokes 公式，把
导数计算化成趋向一个点的圆周积分。
[附录 R.1 的证明](R_dolbeault_local_poincare_details.md#r1-一变量-cauchygreen-算子)

在多圆盘上，先把闭形式写成 $d\bar z_j\wedge\gamma+\eta$，使 $\gamma,\eta$ 中
都没有因子 $d\bar z_j$。对 $\gamma$ 的系数只在变量 $z_j$ 上作截断并积分，得到
$\beta_j$。在截断函数恒为一的小圆盘上，
$\bar\partial_j\beta_j=d\bar z_j\wedge\gamma$。因此原形式减去
$\bar\partial\beta_j$ 后仍闭，且剔除了 $d\bar z_j$ 分量。闭性于是迫使剩余系数
关于 $z_j$ 全纯。后续积分只作用在其他变量，保留这项全纯性。逐变量证明与参数
估计见[附录 R](R_dolbeault_local_poincare_details.md#r3-逐变量消元)。

**定理 3.3（带系数 Dolbeault 局部引理）.** 对 $q>0$ 和
$x\in X$，若 $\alpha\in\mathcal A_X^{0,q}(E)(U)$ 满足
$\bar\partial\alpha=0$，则存在 $x$ 的邻域 $V\subset U$ 和
$\beta\in\mathcal A_X^{0,q-1}(E)(V)$，使

$$
\bar\partial\beta=\alpha|_V.
$$

**证明。** 取 $E$ 的局部全纯标架后，附录 R 的标量证明可逐系数使用。Demailly 还给出
Bochner–Martinelli 核的证明。局部引理与次数零的核一起给出层的正合列。
[Demailly，第 I 章 §3.E，引理 (3.29)，第 28 页](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=28)

$$
0\to\mathcal O(E)
\to\mathcal A_X^{0,0}(E)
\xrightarrow{\bar\partial}\cdots
\xrightarrow{\bar\partial}
\mathcal A_X^{0,n}(E)
\to0.
$$

## 3.3 Partition of unity 产生 fine sheaf

**定义 3.4.** paracompact Hausdorff 空间 $X$ 上的 sheaf $\mathcal G$ 称为 fine，
如果对每个局部有限开覆盖 $\{U_i\}$，存在 endomorphisms
$\theta_i:\mathcal G\to\mathcal G$，满足
$\operatorname{supp}\theta_i\subset U_i$，和式 $\sum_i\theta_i$ 局部有限，且

$$
\sum_i\theta_i=\operatorname{id}_{\mathcal G}.
$$

**外部输入定理 3.5（光滑 partition of unity）.** 光滑流形上每个局部有限开覆盖都有
从属于它的光滑 partition of unity $\{\rho_i\}$。

**命题 3.6.** 每个 $\mathcal A_X^{0,q}(E)$ 都是 fine sheaf。

**证明.** 对给定覆盖取 $\{\rho_i\}$，并定义
$\theta_i(\alpha)=\rho_i\alpha$。乘以光滑函数保持 $(0,q)$ 型，
$\operatorname{supp}\theta_i\subset\operatorname{supp}\rho_i\subset U_i$；
局部有限性保证和式有定义，且

$$
\sum_i\theta_i(\alpha)
=
\left(\sum_i\rho_i\right)\alpha
=
\alpha.
$$

故满足定义 3.4。证毕。

## 3.4 Fine resolution 计算 $R\Gamma$

fine sheaf 的 acyclicity 有一个可见的 Čech 同伦。对局部有限覆盖 $\mathfrak U$，
记 $C^p(\mathfrak U,\mathcal G)$ 为交替 Čech cochains。若
$c\in C^p$、$p>0$，定义

$$
(Kc)_{i_0\cdots i_{p-1}}
=
\sum_j
\theta_j
\left(
c_{j,i_0\cdots i_{p-1}}
\big|_{U_{j,i_0\cdots i_{p-1}}}
\right),
$$

并利用 $\theta_j$ 的支撑把每项延拓到
$U_{i_0\cdots i_{p-1}}$。

**引理 3.7.** 对 $p>0$，有

$$
\delta K+K\delta=\operatorname{id}_{C^p}.
$$

因此 $\check H^p(\mathfrak U,\mathcal G)=0$。

**证明.** 展开两个交替和。删除某个 $i_a$ 后再插入 $j$ 的项，与先插入 $j$ 再删除
同一 $i_a$ 的项符号相反，逐项相消。唯一未配对的项为

$$
\sum_j\theta_j(c_{i_0\cdots i_p})
=c_{i_0\cdots i_p}.
$$

局部有限性保证所有和式合法。证毕。

使用 paracompact Hausdorff 空间上的 Čech--sheaf cohomology 比较定理这一标准外部
输入，引理 3.7 推出 fine sheaf 对 $\Gamma(X,-)$ acyclic。

**定理 3.8（Dolbeault 计算）.** 对仿紧 Hausdorff 复流形 $X$ 和全纯向量丛 $E$，有自然
quasi-isomorphism

$$
R\Gamma(X,\mathcal O(E))
\simeq
\Gamma(X,\mathcal A_X^{0,\bullet}(E)),
$$

因而

$$
H^q(X,\mathcal O(E))
\cong
H^q\bigl(
\Gamma(X,\mathcal A_X^{0,\bullet}(E)),\bar\partial
\bigr).
$$

**证明.** 定理 3.3 给出从 $\mathcal O(E)$ 到有界形式层复形的拟同构。命题 3.6
和引理 3.7 说明每一项均对 $\Gamma(X,-)$ 无环。有界无环复形计算其自身的
导出全局截面，所以 $\Gamma(X,\mathcal A_X^{0,\bullet}(E))$ 自然代表
$R\Gamma(X,\mathcal O(E))$。取上同调得到所述同构。证毕。

附录 N 保留 fine Čech 同伦、acyclic resolution 和 hypercohomology 的更完整版本；
附录 I 处理有限 Stein 覆盖与 Čech-to-derived 谱序列。

## 3.5 Worked example：实际解一个 $\bar\partial$ 方程

取圆盘 $D\subset\mathbb C$，输入
$\alpha=f(z)\,d\bar z$，其中 $f\in C_c^\infty(D)$。维数一中不存在 $(0,2)$-形式，
所以 $\bar\partial\alpha=0$。定义

$$
u(z)=
\frac{1}{2\pi i}
\int_D\frac{f(\zeta)}{\zeta-z}\,
d\zeta\wedge d\bar\zeta.
$$

把 $f$ 零延拓到 $\mathbb C$ 后，$u$ 是光滑函数，在 $D$ 内满足

$$
\bar\partial u=f(z)\,d\bar z=\alpha
$$

所以 $\alpha$ 在这个圆盘上的 Dolbeault 类为零。对只在 $D$ 内光滑的任意 $f$，
它在边缘附近可能增长到使积分不收敛。若只求 $D'\Subset D$ 上的解，可在 $D'$
附近取一、在 $D$ 内紧支撑的截断函数，再对截断后的右端使用同一公式。

## 3.6 Dolbeault 复形凝聚化后的上同调

以下取紧复流形 $X$。写 $V^q=\Gamma(X,\mathcal A_X^{0,q}(E))$，赋予光滑
$C^\infty$ 半范数定义的 Fréchet 拓扑，次数范围外置零。第二卷推论 5.6 保证
$\underline{V^q}$ 为 $p$-liquid，连续线性的 $\bar\partial_q$ 给出微分。还要计算
这个凝聚复形的边界和上同调。

设 $Z^q=\ker\bar\partial_q$、$B^q=\operatorname{im}\bar\partial_{q-1}$，两者
取子空间拓扑。$Z^q$ 总是闭的。若 $B^q$ 也闭，则下列两条短正合列的所有项
都是 Fréchet 空间，商取商拓扑：

$$
0\to Z^{q-1}\to V^{q-1}\to B^q\to0,
\qquad
0\to B^q\to Z^q\to Z^q/B^q\to0 .
$$

在一个 profinite 测试空间 $S$ 上，闭族恰是连续映射 $S\to Z^q$。对取值于
$B^q$ 的族，应用第一条满射的参数提升，得到连续原像 $S\to V^{q-1}$，所以
它是边界族。再应用第二条满射的参数提升，把闭族模边界族识别为
$\operatorname{Cont}(S,Z^q/B^q)$。两条短正合列经凝聚化后在 liquid 范畴中仍正合，
因此这也计算 liquid 上同调。
[第二卷推论 5.6、5.11](../volume-2/05_liquid_vector_spaces.md) ·
[闭值域复形的通用计算](../volume-2/P_liquid_frechet_complexes_and_closed_range.md)

**定义 3.9（liquid Dolbeault 模型）.** 固定 $0<p\le1$。对紧复流形 $X$ 和全纯
向量丛 $E$，逐项凝聚化定义 $p$-liquid 复形

$$
R\Gamma_{\mathrm{Dol},p}(X,E)
:=
\underline{\Gamma(X,\mathcal A_X^{0,\bullet}(E))}.
$$

第四章用 Hodge–Fredholm 定理验证闭像，并把商识别为带通常拓扑的有限维谐和空间。
对 $\mathcal O(-3)$，也可以用两个明确的光滑代表与积分直接算出这个闭子空间。
[闭像与凝聚上同调的算例](04_finiteness_of_coherent_cohomology.md#从-laurent-代表到凝聚上同调)

**比较边界 3.10.** 若另有一种由 analytic ring 或解析结构层定义的对象
$R\Gamma_{\mathrm{an}}(X,\mathcal O(E))$，要把它与
$R\Gamma_{\mathrm{Dol},p}(X,E)$ 识别，必须构造比较态射并证明它是等价。第四章的
Hodge 分解处理上述逐项凝聚化的模型。Clausen–Scholze 另用 nuclear/Fredholm
方法处理解析范畴中的对象。[附录 AR.2](AR_clausen_scholze_complex_geometry_core_theorem_atlas.md)

## 练习

[查看本章解答](SOLUTIONS.md#第三章)

<div data-mb-exercise="v3-3-1">

**练习 3.1.** 在局部坐标中逐项展开 $\bar\partial^2f=0$，并指出混合偏导相等与楔积
反对称各自消去哪些项。

</div>

<div data-mb-exercise="v3-3-2">

**练习 3.2.** 补全引理 3.7 在 $p=1$ 时的计算，验证
$(\delta K+K\delta)c=c$。

</div>

<div data-mb-exercise="v3-3-3">

**练习 3.3.** 解释对任意 $f\in C^\infty(D)$，为什么先截断再作 Cauchy–Green 积分
能解 $D'$ 上的方程，并说明原积分可能在哪一步失败。

</div>
