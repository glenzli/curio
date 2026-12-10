# 第三十六章：Tannaka duality、仿射群概形与高阶重构

乘法群的表示按整数权分解。要求张量自同构与权的加法相容，便能从权一分量读出整个群函子。经典重构将这份计算写成[第十一章](11_ends_and_coends.md)的 coend。高阶重构则从[第三十四章](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md)的 $\operatorname{QCoh}(X)$ 出发，检验哪些张量函子是几何拉回。

## 36.1 经典 Tannakian 范畴

**定义 36.1.** 设 $k$ 为域。一个 neutral Tannakian category 是本质小的刚性 $k$-线性阿贝尔对称幺半范畴 $\mathcal C$，满足 $\operatorname{End}_{\mathcal C}(\mathbb 1)=k$，并配有 faithful exact $k$-线性对称幺半函子

$$
\omega:\mathcal C\to\operatorname{Vect}_k^{fd}.
$$

称 $\omega$ 为 fiber functor。

**定义 36.2.** Fiber functor 的张量自同构群函子定义为

$$
\operatorname{Aut}^{\otimes}(\omega)(R)=
\operatorname{Aut}^{\otimes}(\omega_R)
$$

其中 $R$ 遍历交换 $k$-代数，$\omega_R(X)=R\otimes_k\omega(X)$。$\operatorname{Proj}_R$ 取有限生成投射 $R$-模。

**外部输入定理 36.3（经典 Tannaka duality）.** 若 $(\mathcal C,\omega)$ 是 neutral Tannakian category，则 $G=\operatorname{Aut}^{\otimes}(\omega)$ 是仿射群概形，并有对称幺半等价

$$
\mathcal C\simeq\operatorname{Rep}_k^{fd}(G),
$$

且 $\omega$ 对应遗忘函子。见 [Deligne–Milne，*Tannakian Categories*，Theorem 2.11](https://jmilne.org/math/articles/1982b.pdf)。

**例子 36.4.** 若 $G$ 为仿射群概形，则 $\operatorname{Rep}_k^{fd}(G)$ 连同遗忘函子到 $\operatorname{Vect}_k^{fd}$ 是 neutral Tannakian category。表示的核与余核带诱导的 $k[G]$ 余作用，张量积由 $k[G]$ 的乘法给出，线性对偶的余作用用群的逆定义。单位是平凡的一维表示。这些构造验证 36.1，原群的恢复由 36.6 给出。

## 36.2 Coend 形式的重构

**定义 36.5.** 对 36.1 的纤维函子取小骨架，于 $\operatorname{Vect}_k$ 中定义矩阵系数的余代数

$$
H_\omega=\int^{X\in\mathcal C}\omega(X)^\vee\otimes\omega(X).
$$

记矩阵系数的类为 $[\lambda,x]_X$。对 $\omega(X)$ 的基 $(x_i)$ 及对偶基 $(x_i^\vee)$，余乘法将它送到 $\sum_i[\lambda,x_i]_X\otimes[x_i^\vee,x]_X$，余单位为 $\lambda(x)$。此式通过插入与基无关的余评价定义，因而与 coend 的自然性关系相容。张量积诱导乘法 $[\lambda,x]_X[\mu,y]_Y=[\lambda\otimes\mu,x\otimes y]_{X\otimes Y}$，单位来自 $\mathbb 1$，取对偶给出 antipode。

**命题 36.6.** 若 $\mathcal C=\operatorname{Rep}_k^{fd}(G)$，则 $\mathcal O(G)$ 的 coend 公式恢复 $G$ 的坐标 Hopf algebra。

**证明.** 写 $H=k[G]$，将表示 $V$ 视为右 $H$-余模，余作用为 $\rho_V$。定义 $c_V(\lambda,v)=(\lambda\otimes\operatorname{id})\rho_V(v)$。若 $f:V\to W$ 是表示态射，则 $c_W(\mu,f(v))=c_V(\mu\circ f,v)$，故诱导 $H_\omega\to H$。

任取 $h\in H$，写 $\Delta h=\sum_i h_i\otimes k_i$，其中 $k_i$ 线性独立。比较余结合等式第三因子中的 $k_i$ 系数可知 $V=\operatorname{span}(h_i)$ 是右子余模，且 $h\in V$（对第二因子施加余单位）。置 $d(h)=[\epsilon|_V,h]_V$。若另选有限维右子余模 $V'$，两式在 $V+V'$ 中由包含的 coend 关系识别，故 $d$ 定义良好且线性。余单位律给出 $c_V(\epsilon|_V,h)=h$。反方向，$v\mapsto c_V(\lambda,v)$ 是右余模映射，其像有限维，且与 $\epsilon$ 复合为 $\lambda$。沿这个映射应用 coend 关系，得到 $d(c_V(\lambda,v))=[\lambda,v]_V$。所以两映射互逆。矩阵系数在张量积上相乘，单位、对偶与余乘法分别对应单位表示、逆元与表示作用的复合，故所得同构保 Hopf 结构。$\square$

**命题 36.7.** 刚性条件使张量自同构由其在对象上的矩阵系数控制。

**证明.** 刚性给出评价和余评价

$$
X^\vee\otimes X\to\mathbb 1,\qquad \mathbb 1\to X\otimes X^\vee.
$$

对交换 $k$-代数 $R$，一个 $R$-线性自然变换 $u$ 给出 $H_\omega\to R$，把 $[\lambda,x]_X$ 送到 $\lambda_R(u_X(x))$。反过来，有限维性使这些系数唯一给出每个 $u_X$，coend 关系给出自然性。要求 $u$ 保单位及张量积，恰好要求该映射保单位及乘法。评价与余评价的兼容让 $u_{X^\vee}$ 的转置成为 $u_X$ 的逆，故这样的张量变换自动可逆。$\square$

**乘法群的计算.** 对 $\mathbb G_m$，余作用中的 Laurent 单项式给出权分解 $V=\bigoplus_n V_n$。具体地，把 $\rho(v)$ 写成 $\sum_n v_n\otimes t^n$，比较余结合两边 $t^n$ 的系数，得 $\rho(v_n)=v_n\otimes t^n$；余单位又给 $v=\sum_n v_n$。张量自然自同构在权 $n$ 的一维对象上乘以某个 $r_n\in R^\times$，由与所有权 $n$ 向量所定义的映射相容，整块 $R\otimes_k V_n$ 上都乘以 $r_n$。张量律给 $r_{m+n}=r_mr_n$，且 $r_0=1$，所以 $r_n=r_1^n$。反过来任意 $r_1\in R^\times$ 都定义这样的变换，重构得 $\mathbb G_m(R)=R^\times$。

## 36.3 高阶 Tannaka：从 $\operatorname{QCoh}$ 重构栈

**定义 36.8.** 设 $X$ 为谱栈。准凝聚复形的范畴

$$
\operatorname{QCoh}(X)
$$

沿用 34.9 的仿射极限模型，带有张量积和稳定结构。以下在 36.10 的几何范围内使用其可表现的对称幺半结构。记 $\operatorname{Fun}^{L,\otimes}$ 为保小余极限对称幺半函子所成的范畴，上标 $\simeq$ 表示取最大子群胚，保留这些函子之间的张量自然等价及高阶同伦。

**定义 36.9.** 对 derived stack $X$ 和 connective $E_\infty$-ring $A$，有 pullback 函子

$$
x^*:\operatorname{QCoh}(X)\to\operatorname{Mod}_A
$$

对应点 $x:\operatorname{Spec}A\to X$。这给出自然映射

$$
X(A)\to
\operatorname{Fun}^{L,\otimes}(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq.
$$

**外部输入定理 36.10（一个高阶 Tannaka 版本）.** 设 $X$ 为 Noetherian 谱代数栈，且对角线拟仿射。设 $A$ 为连通 $E_\infty$-环。拉回给出等价

$$
X(A)\simeq
\operatorname{Fun}^{L,\otimes}_{cn,pc}
(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq,
$$

其中右侧只取保持连通对象及伪相干对象的函子。伪相干在此用该文的几何口径，在普通代数情形局部可由上有界的向量丛复形表示。后文的 “good” 均指这两项条件。见 [Bhatt–Halpern-Leistner，*Tannaka duality revisited*，Theorem 1.4 与 §3.2](https://arxiv.org/abs/1507.01925)。

**命题 36.11.** 若 $X=\operatorname{Spec}R$，则高阶 Tannaka 映射退化为

$$
\operatorname{Map}_{\operatorname{CAlg}}(R,A)
\simeq
\operatorname{Fun}^{L,\otimes}(\operatorname{Mod}_R,\operatorname{Mod}_A)^\simeq.
$$

**证明.** 左边是仿射点空间。一个保小余极限的强对称幺半函子把单位 $R$ 送到单位 $A$，并在单位的自同态谱上诱导 $E_\infty$-环映射 $R\to A$。谱模范畴的对称幺半泛性质给出反向构造，对这个环映射取延拓标量

$$
-\otimes_R A:\operatorname{Mod}_R\to\operatorname{Mod}_A.
$$

两构造在映射空间层面互逆。这里用 [Lurie，*Higher Algebra*，Theorem 4.8.5.16 与 Corollary 4.8.5.21](https://www.math.ias.edu/~lurie/papers/HA.pdf) 的模范畴泛性质，其中函子记录单位上的 $R$-作用。$\square$

## 36.4 Descent 与 Tannaka 重构

**命题 36.12.** 若 $X$ 有仿射覆盖 $U\to X$，且 $\operatorname{QCoh}$ 满足 Cech descent，则 $\operatorname{QCoh}(X)$ 可由 cosimplicial diagram $\operatorname{QCoh}(U_\bullet)$ 重构。

**证明.** 由 faithfully flat 或相应拓扑的 descent，

$$
\operatorname{QCoh}(X)\simeq\operatorname{Tot}\operatorname{QCoh}(U_\bullet).
$$

这里 $U_\bullet$ 是 Cech nerve。Totalization 正是把覆盖上的 quasi-coherent categories 与所有高阶相容同构粘合起来。$\square$

**推论 36.13（Tannaka 与几何下降）.** 设 $X$ 满足定理 36.10 的条件并满足 fpqc 下降。对 connective $E_\infty$-rings 的忠实平坦映射 $A\to B$，有

$$
X(A)\simeq\lim_{[n]\in\Delta} X\bigl(B^{\otimes_A(n+1)}\bigr).
$$

**证明.** 此等价是 $X$ 对测试仿射 $\operatorname{Spec}A$ 的 fpqc 覆盖所满足的下降。逐层应用定理 36.10，可把右侧解释为从 $\operatorname{QCoh}(X)$ 到各 $\operatorname{Mod}_{B^{\otimes_A(n+1)}}$ 的 $cn,pc$ 张量函子及其相容数据。Amitsur 图形中的环映射在张量函子一侧诱导标量延拓，这与 $X$ 的点的拉回相容。$\square$


## 36.5 群对象、类ifying stacks 与表示范畴

**定义 36.14.** 设 $G$ 为基域 $k$ 上的仿射平坦群概形。其分类栈（classifying stack）$BG$ 把 $k$-代数 $A$ 送到 $\operatorname{Spec}A$ 上 fpqc 局部平凡的右 $G$-torsor 群胚。对相应谱版本把群胚换成空间。平凡 torsor 给出基点 $\operatorname{Spec}k\to BG$。Torsor 的粘合见[第五十章](50_stacks_gerbes_and_nonabelian_cohomology.md)。

**外部输入定理 36.15.** 基域 $k$ 上的仿射平坦群概形 $G$ 满足

$$
\operatorname{QCoh}(BG)\simeq\operatorname{Rep}(G)
$$

作为对称幺半稳定 $\infty$-范畴。这里 $\operatorname{Rep}(G)$ 取带相干 $k[G]$ 余作用的 $k$-模复形。平凡 torsor 的点是 fpqc 覆盖，Čech 神经第 $n$ 层为 $G^n$。由 35.15 的模下降，将这些模范畴全化即可得到 $\operatorname{QCoh}(BG)$。第一层的过渡对应余作用，第二层的复合对应余结合，所有更高的相容性由全化记录。经典群概形时，标准 heart 中的可对偶对象恰是有限维表示。有限维表示有通常的对偶表示，反过来纤维函子保持可对偶对象，而次数零的可对偶 $k$-复形必有限维。

**可对偶与紧性的计算.** 取 $k=\mathbb F_2$，$G$ 为常群 $C_2$。从基点下降就是在 $k$-复形上赋予相干的 $C_2$ 作用。从作用范畴忘到 $D(k)$ 保守且逐对象保持几何实现，左伴随为沿 $C_2$ 取自由作用。由定理 35.8，所得范畴是自由作用单子 $k[C_2]\otimes_k-$ 的模范畴 $D(k[C_2])$，张量积用对角作用。

设 $g$ 生成 $C_2$，则 $k[C_2]=k[\epsilon]/(\epsilon^2)$，其中 $\epsilon=g-1$。平凡表示 $k$ 是张量单位，因而可对偶。以乘 $\epsilon$ 为微分的无限自由分解在各正次数的核与像都为 $(\epsilon)$，末端商为 $k$。对它取 $\operatorname{Hom}_{k[C_2]}(-,k)$，微分都为零，得到每个 $n\ge0$ 的 $\operatorname{Ext}^n(k,k)\cong k$。若 $k$ 是紧对象，就是有界有限投射复形的收缩子，这些高次 Ext 便应消失。因此该可对偶对象在 $\operatorname{QCoh}(BC_2)$ 中不紧。

**命题 36.16.** 对经典仿射群概形 $G,H$，若 $\operatorname{QCoh}(BG)\simeq\operatorname{QCoh}(BH)$ 是与基点拉回相容的对称幺半等价，则 $G\simeq H$。

**证明.** 沿基点忘掉余作用可检测上同调集中于零次，因此与纤维函子相容的等价识别两边的标准 heart。再取其中的可对偶对象，依 36.15 得到带纤维函子的有限维表示范畴等价。经典重构 36.3 和 36.6 于是识别 $G$ 与 $H$。$\square$

## 36.6 Tannaka 映射的形式后果

**命题 36.17（由 $\operatorname{QCoh}$ 判别栈等价）.** 设 $X,Y$ 属于定理 36.10 适用的 derived stacks，且

$$
\Phi:\operatorname{QCoh}(X)\simeq\operatorname{QCoh}(Y)
$$

是保小余极限的对称幺半等价，且它和逆函子都保持连通与伪相干对象。则 $\Phi$ 诱导点函子的等价

$$
X(A)\simeq Y(A)
$$

对所有 connective $E_\infty$-ring $A$ 成立，因而 $X\simeq Y$。

**证明.** 对每个 $A$，预合成 $\Phi$ 给出等价

$$
\operatorname{Fun}^{L,\otimes}_{\operatorname{good}}(\operatorname{QCoh}(Y),\operatorname{Mod}_A)^\simeq
\simeq
\operatorname{Fun}^{L,\otimes}_{\operatorname{good}}(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq.
$$

由定理 36.10，这两侧分别等价于 $Y(A)$ 与 $X(A)$。因此 $X$ 与 $Y$ 的 functor of points 等价。由 Yoneda 判别，$X\simeq Y$。$\square$

**命题 36.18（态射的重构）.** 在定理 36.10 的假设下，态射 $f:X\to Y$ 由对称幺半函子

$$
f^*:\operatorname{QCoh}(Y)\to\operatorname{QCoh}(X)
$$

决定。

**证明.** 对任意 $A$ 与点 $x:\operatorname{Spec}A\to X$，复合

$$
\operatorname{QCoh}(Y)\xrightarrow{f^*}\operatorname{QCoh}(X)\xrightarrow{x^*}\operatorname{Mod}_A
$$

是对应点 $f\circ x:\operatorname{Spec}A\to Y$ 的张量 pullback。由高阶 Tannaka，所有这样的张量函子确定 $Y(A)$ 中的点；随 $A$ 自然变化后，$f$ 作为 functor of points 的自然变换被 $f^*$ 确定。$\square$

**命题 36.19.** 若谱分类栈 $BG$ 满足 36.10，则基点 $\operatorname{Spec}k\to BG$ 的环路群栈由其纤维函子的张量自同构表示。

**证明.** 对每个测试环 $A$，平凡 torsor $x_A$ 的拉回是纤维函子再延拓标量到 $\operatorname{Mod}_A$。定理 36.10 在点 $x_A$ 给出环路空间的等价，把 $BG(A)$ 中 $x_A$ 的自同构送为 $x_A^*$ 的张量自同构。平凡右 torsor 的自同构由左乘唯一决定，所以前一个环路空间是 $G(A)$。这些等价随 $A$ 自然，给出所述群栈的识别。$\square$

## 36.7 从张量范畴恢复几何

乘法群的计算从一维权表示抽出张量自同构的全部信息。一般群的矩阵系数用 coend 汇集同类信息。高阶的点函子则还要识别哪些张量函子满足几何条件，这一步由 36.10 的本质像判据承担。

## 练习

[查看本章题解](SOLUTIONS.md#第三十六章)

<div data-mb-exercise="ct-36-1">

**练习 36.1.** 定义 neutral Tannakian category。

</div>

<div data-mb-exercise="ct-36-2">

**练习 36.2.** 定义 fiber functor 的张量自同构群函子。

</div>

<div data-mb-exercise="ct-36-3">

**练习 36.3.** 陈述经典 Tannaka duality。

</div>

<div data-mb-exercise="ct-36-4">

**练习 36.4.** 写出 matrix coefficient coalgebra 的 coend 公式。

</div>

<div data-mb-exercise="ct-36-5">

**练习 36.5.** 用评价与余评价解释张量自然变换为何可逆，再从整数权分解计算 $\mathbb G_m$ 的纤维函子在交换 $k$-代数 $R$ 上的张量自同构群。

</div>

<div data-mb-exercise="ct-36-6">

**练习 36.6.** 写出高阶 Tannaka 中从 $X(A)$ 到张量函子空间的自然映射，说明右侧保留怎样的态射。

</div>

<div data-mb-exercise="ct-36-7">

**练习 36.7.** 证明仿射情形 $\operatorname{Spec}R$ 的 Tannaka 公式。

</div>

<div data-mb-exercise="ct-36-8">

**练习 36.8.** 说明 $\operatorname{QCoh}$ descent 如何参与 Tannaka 重构。

</div>

<div data-mb-exercise="ct-36-9">

**练习 36.9.** 定义 classifying stack $BG$。

</div>

<div data-mb-exercise="ct-36-10">

**练习 36.10.** 说明 $\operatorname{QCoh}(BG)$ 与 $\operatorname{Rep}(G)$ 的关系。取 $k=\mathbb F_2$、$G=C_2$，计算平凡表示的 $\operatorname{Ext}^n(k,k)$，并判断它在 $\operatorname{QCoh}(BG)$ 中是否紧。

</div>

<div data-mb-exercise="ct-36-11">

**练习 36.11.** 证明带 fiber functor 的 $\operatorname{QCoh}(BG)$ 可恢复 $G$。

</div>

<div data-mb-exercise="ct-36-12">

**练习 36.12.** 证明在高阶 Tannaka 假设下，$\operatorname{QCoh}(X)\simeq\operatorname{QCoh}(Y)$ 的合适张量等价推出 $X\simeq Y$。

</div>

<div data-mb-exercise="ct-36-13">

**练习 36.13.** 说明态射 $f:X\to Y$ 如何由 $f^*:\operatorname{QCoh}(Y)\to\operatorname{QCoh}(X)$ 重构。

</div>
