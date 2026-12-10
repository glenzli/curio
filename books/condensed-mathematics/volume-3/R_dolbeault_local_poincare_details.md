# 附录 R：Dolbeault 局部正合的解析骨架

在复流形上解局部 $\bar\partial$ 方程，先用一变量的基本解处理一个微分方向，再
利用闭性控制其余分量。下面把这两步分别展开。

## R.1 一变量 Cauchy–Green 算子

设 $D\subset\mathbb C$ 是圆盘，并把 $f\in C_c^\infty(D)$ 零延拓到平面。
记 $dA$ 为平面面积测度。

**定理 R.1（Cauchy–Green 公式）.** 卷积
$Tf=(1/(\pi z))*f$ 给出光滑函数，其在 $D$ 上的表达为

$$
(Tf)(z)=\frac1{2\pi i}\int_D
\frac{f(\zeta)}{\zeta-z}\,d\zeta\wedge d\bar\zeta,
\qquad
\partial_{\bar z}Tf=f.
$$

固定紧支撑集 $K\Subset D$ 后，$T$ 对光滑函数的各阶导数半范数连续。

**证明.** 在积分中置 $\eta=z-\zeta$，便得到

$$
(Tf)(z)=\frac1\pi\int_{\mathbb C}\frac{f(z-\eta)}{\eta}\,dA(\eta).
$$

当 $z$ 在固定紧集 $L$ 上变化时，可以选择 $R$ 使全部 $z-K$ 都落在 $|\eta|<R$ 中。
核 $|\eta|^{-1}$ 在该圆盘可积，且归一化后的积分为 $2R$。所以任意实偏导都可移到
$f$ 上，相应导数在 $L$ 上的上确界由 $2R$ 乘 $f$ 的同阶导数上确界控制。
若 $f$ 光滑依赖其他变量而支撑仍在固定的 $K$ 内，同样可对其他变量求导。

在环带 $\varepsilon<|\eta|<R$ 内，
$\partial_{\bar z}(f(z-\eta)/\eta)=-\partial_{\bar\eta}(f(z-\eta)/\eta)$。
由 $d(g\,d\eta)=2i\,\partial_{\bar\eta}g\,dA$ 和 Stokes 公式，外圆上的项消失，
内圆改回逆时针方向后有

$$
\partial_{\bar z}(Tf)(z)
=\lim_{\varepsilon\to0^+}\frac{1}{2\pi i}
\int_{|\eta|=\varepsilon}\frac{f(z-\eta)}{\eta}\,d\eta
=f(z).
$$

最后一步是小圆周上 $f(z-\eta)$ 一致趋于 $f(z)$。证毕。
[Demailly，第 I 章公式 (3.2) 与推论 (3.4)](https://people.math.harvard.edu/~demarco/Math274/Demailly_ComplexAnalyticDiffGeom.pdf#page=21)

## R.2 消去一个微分方向

把光滑形式 $\alpha$ 写成 $d\bar z_j\wedge\gamma+\eta$，其中 $\gamma$ 与
$\eta$ 都不含 $d\bar z_j$。取第 $j$ 个圆盘内的截断函数 $\chi_j(z_j)$，使它
紧支撑且在内层圆盘上恒为一。令 $H_j\alpha=T_j(\chi_j\gamma)$，其中 $T_j$ 只作用
于 $z_j$，按系数积分。

**引理 R.2（第 $j$ 个分量的消元）.** 在内层圆盘上有

$$
\bar\partial_j H_j\alpha=d\bar z_j\wedge\gamma,
\qquad
\bar\partial_j=d\bar z_j\wedge\partial_{\bar z_j}.
$$

**证明.** 由 R.1，$\partial_{\bar z_j}T_j(\chi_j\gamma)=\chi_j\gamma$。若
原来的一个单项中 $d\bar z_j$ 位于第 $r$ 个位置，把它移到首位给出符号
$(-1)^{r-1}$，乘回并复原次序时再出现同一符号。证毕。

## R.3 逐变量消元

**定理 R.3（polydisc Dolbeault–Poincaré lemma，局部形式）.** 设 $q>0$，$\alpha$
是多圆盘 $P$ 上的光滑闭 $(0,q)$-形式。任取 $x\in P$，存在邻域 $V\subset P$ 与
$\beta\in\mathcal A^{0,q-1}(V)$，满足 $\bar\partial\beta=\alpha|_V$。

**证明.** 从最后一个变量开始取 $\beta_n=H_n\alpha$。引理 R.2 表明
$\alpha_1=\alpha-\bar\partial\beta_n$ 在内层圆盘上没有 $d\bar z_n$ 项。
$\alpha_1$ 仍闭，故 $\bar\partial\alpha_1$ 中含 $d\bar z_n$ 的系数全为零，
即 $\alpha_1$ 的系数关于 $z_n$ 全纯。

在其余方向重复这一步，每次只缩小当前积分变量的圆盘。截断函数只依赖该变量，
积分与已经处理的变量的 $\partial_{\bar z_k}$ 交换，因而相应的 $d\bar z_k$ 项
始终为零。处理完所有方向后，剩余的正次数形式只能为零。在最终的小多圆盘
$V$ 上取 $\beta=\sum_j\beta_j|_V$，则 $\bar\partial\beta=\alpha|_V$。证毕。

**注 R.4.** 对固定的内外层多圆盘和截断函数，上述微分、限制和积分都是连续线性的。
不同邻域可以使用不同截断函数；层正合性通过局部原像检验。

## R.4 带向量丛系数

设 $E$ 是复流形 $X$ 上的全纯向量丛。局部取全纯平凡化

$$
E|_U\simeq U\times\mathbb C^r.
$$

在该平凡化下

$$
\mathcal A^{0,q}(E)|_U\simeq
(\mathcal A^{0,q}_U)^{\oplus r},
$$

且 $\bar\partial_E$ 逐分量等于普通 $\bar\partial$。

**推论 R.5（带系数局部正合）.** 对 $q>0$，

$$
\ker\bigl(\bar\partial:\mathcal A^{0,q}(E)\to\mathcal A^{0,q+1}(E)\bigr)
=
\operatorname{im}\bigl(\bar\partial:\mathcal A^{0,q-1}(E)\to\mathcal A^{0,q}(E)\bigr)
$$

作为 sheaf 等式成立。

**证明.** sheaf 等式可在每点的足够小邻域检查。取全纯平凡化后，问题化为 $r$ 个标量情形；标量情形由定理 R.3 给出。证毕。

**推论 R.6（零次 kernel）.** 有

$$
\ker\bigl(\bar\partial:\mathcal A^{0,0}(E)\to\mathcal A^{0,1}(E)\bigr)
=
\mathcal O(E).
$$

**证明.** 在全纯平凡化中，$\bar\partial f=0$ 等价于每个分量函数满足 Cauchy-Riemann 方程。由复分析基本定理，光滑函数满足 $\bar\partial f=0$ 当且仅当全纯。证毕。

## R.5 与 liquid/analytic 语言的关系

固定开集上的光滑形式截面带有紧集导数半范数定义的 Fréchet 拓扑，且
$\bar\partial$ 连续。以上构造给出固定内外层多圆盘之间的连续局部解算子。整条
Dolbeault 复形凝聚化后的上同调，还要检查全局微分的闭值域和商映射。
[第三章](03_dolbeault_complexes_and_liquid_modules.md#36-dolbeault-复形凝聚化后的上同调)

## 练习

[题解见附录 R](../SOLUTIONS.md#附录-r)。

1. 在 $n=1,q=1$ 情形下，直接用 R.1 证明 $\bar\partial u=f\,d\bar z$ 的局部可解性。
2. 写出 $n=2,q=1$ 时 $H_1,H_2$ 对形式 $a\,d\bar z_1+b\,d\bar z_2$ 的作用，并验证引理 R.2。
3. 说明为何截断函数要在内层圆盘上恒为一。若在每一步对所有变量同时截断，哪个已得到的条件可能失效？
4. 对平凡向量丛 $E=\mathcal O^r$，把推论 R.5 写成矩阵形式。
