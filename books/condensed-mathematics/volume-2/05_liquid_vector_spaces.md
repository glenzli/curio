# 第五章：Liquid 向量空间入口

Cantor 空间上的均匀概率测度每次细分都把每块的质量对半分。总质量保持为 $1$，
但把全部质量的 $q$ 次幂相加时，$0<q<1$ 会放大细分的影响。这个算例说明在
实系数解析环中换用受控测度，具体改变了哪些连续族可以作为测度输入。随后我们
用延拓判别识别 Banach 和 Fréchet 空间的凝聚化，并通过 profinite 参数提升
研究它们的短正合列。

## 5.1 $<p$-测度对象

固定 $0<p\le1$。若 $F$ 是有限集，对
$x=(x_s)_{s\in F}\in\mathbb R^{\oplus F}$ 记

$$
\|x\|_q=\sum_{s\in F}|x_s|^q,
\qquad 0<q\le1.
$$

这里没有取 $q$ 次方根；因此三角不等式来自
$|a+b|^q\le |a|^q+|b|^q$。对
$S=\varprojlim_iS_i\in\mathbf{ProFin}_\kappa$，定义公式

$$
\mathcal M_q(S)_{\le C}
=\varprojlim_i
\{x\in\mathbb R^{\oplus S_i}\mid \|x\|_q\le C\},
$$

其中过渡映射对有限层映射的每条纤维求和。由上述三角不等式，求和不增加
$\|x\|_q$，所以给定半径的球构成逆系统。有限层的球是有限维实空间中的有界闭集。
赋予它们各自的通常拓扑，逆极限就是紧 Hausdorff 空间。对球作凝聚化，再在
凝聚集合中取滤过并

$$
\mathcal M_q[S]=\bigcup_{C>0}\underline{\mathcal M_q(S)_{\le C}},
\qquad
\mathcal M_{<p}[S]=\bigcup_{0<q<p}\mathcal M_q[S].
$$

若 $0<q<r\le1$ 且 $\|x\|_q\le C$，则各坐标满足
$|x_s|\le C^{1/q}$，故 $\|x\|_r\le C^{r/q}$。这个界与有限层无关，给出
$\mathcal M_q[S]\subseteq\mathcal M_r[S]$。
有限层上的单位坐标向量给出自然 Dirac 映射
$\underline S\to\mathcal M_{<p}[S]$。上述逆极限、滤过并及其凝聚
$\mathbb R$-模结构的完整构造是下面输入定理的一部分；公式同时固定本书的
$<p$ 约定。

**例 5.1（Cantor 空间上的均匀概率测度）.** 令 $S=\{0,1\}^{\mathbb N}$，
$S_n=\{0,1\}^n$ 为前缀长度 $n$ 的有限商。在每个 $S_n$ 上给
每个点赋权 $2^{-n}$。长度 $n+1$ 的两个延伸点的权之和等于父点的权，
所以这些有限层的向量构成相容族 $\mu$。

该商系足以检验半径上界。任何到有限离散集的连续映射都只依赖有限个坐标，
因为各纤维都是开闭集，可以用有限个柱集覆盖。在这个商系上，

$$
\|\mu_n\|_q=\sum_{s\in S_n}|2^{-n}|^q=2^{n(1-q)}.
$$

在 $q=1$ 时统一半径 $C=1$ 足够。在任意 $0<q<1$ 时，右侧随 $n$ 无界。
因此 $\mu\in\mathcal M_1[S](*)$，并且对于每个 $0<p\le1$，都有
$\mu\notin\mathcal M_{<p}[S](*)$。
每个有限商上的向量质量有限，进入 $\mathcal M_q[S](*)$ 所需的是同一个
上界控制所有有限层。证毕。

第一章的收敛列空间给出一个通过检验的无限支撑测度。令单点
$\{n\}$ 的质量为 $2^{-n}$，总质量为 $1$。保留前 $N$ 个点和一个尾块时，
尾块质量为 $2^{-N}$。这些划分已足以检验所有有限商，因为任何连续离散值函数
在 $\infty$ 附近恒定。对应的 $q$-质量为

$$
\sum_{n=1}^N2^{-nq}+2^{-Nq}\le \frac{1}{2^q-1}+1 .
$$

对每个 $0<p\le1$ 取 $q=p/2$，便得到 $\mathcal M_{<p}[S]$ 的一个单点截面。
这里每个原子仍有正质量，统一上界来自权重的衰减。

S26 Example 7.10 用 Ribe 扩张说明 $\mathcal M_1$ 的解析公理失败。
对固定 $0<p<1$ 的测度，CS26 第三讲给出另一种障碍，在相应的序列空间上有
非零的凝聚线性映射，其在所有基向量上的限制为零。例 5.1 只计算测度对象，
$\mathcal M_{<p}$ 的解析环断言见下节的外部输入。
[S26 Example 7.10](https://arxiv.org/abs/2605.03658v1) · [CS26 第三讲](https://arxiv.org/abs/2605.11731v1)

## 5.2 $p$-liquid 的定义与结构定理

**定义 5.2（CS26 Definition 2.13）.** 凝聚阿贝尔群 $V$ 称为
$p$-liquid，如果对每个 $S\in\mathbf{ProFin}_\kappa$ 及每个凝聚集合态射
$f:\underline S\to U(V)$，存在唯一凝聚阿贝尔群态射

$$
\widetilde f:\mathcal M_{<p}[S]\longrightarrow V
$$

延拓 $f$。记满子范畴为 $\mathbf{Liquid}_p$。

**外部输入定理 5.3（liquid 主定理）.** 对 $0<p\le1$：

1. $(\underline{\mathbb R},\mathcal M_{<p})$ 是 analytic ring；
2. 对凝聚 $\mathbb R$-模 $V$，定义 5.2 等价于解析模 Hom 判别
   $$
   \operatorname{Hom}_{\mathbb R}(\mathcal M_{<p}[S],V)
   \xrightarrow{\sim}V(S);
   $$
3. 每个 $p$-liquid 凝聚阿贝尔群有唯一且函子性的凝聚
   $\mathbb R$-模结构；
4. $\mathbf{Liquid}_p$ 是对所有极限、余极限、扩张和内部 Hom 封闭的阿贝尔
   子范畴。由极不连通 $S$ 得到的 $\mathcal M_{<p}[S]$ 构成自由紧投射生成族；
5. $D(\mathbf{Liquid}_p)\to D(\mathbf{CondAb})$ 全忠实，并由 cohomology
   objects 检测；liquidification 左伴随及 liquid tensor 存在。

**来源与外部边界.** Analytic ring 断言见 S26 Theorem 7.11，凝聚阿贝尔群版本
见 CS26 Theorem 3.11。SA26 Theorem 6.5 给出凝聚实向量空间版本，其证明经
Lectures VII–IX 归约到 Theorem 9.1。版本与定位见[第二卷资料源](SOURCES.md)。

派生 $p$-liquid 复形因此可精确写成满足

$$
R\underline{\operatorname{Hom}}_{\mathbb R}
(\mathcal M_{<p}[S],C)
\xrightarrow{\sim}
R\underline{\operatorname{Hom}}_{\mathbb R}
(\mathbb R[\underline S],C)
$$

的 $C\in D(\mathbf{Cond}(\mathbb R))$。

## 5.3 Banach 与 Fréchet 对象确实 liquid

**定义 5.4.** 一个 $p$-Banach 空间是配备 $p$-范数
$\|\cdot\|:E\to\mathbb R_{\ge0}$ 的实向量空间 $E$。该函数满足正定性、
三角不等式及

$$
\|\lambda x\|=|\lambda|^p\|x\|.
$$

要求 $E$ 关于度量 $d(x,y)=\|x-y\|$ 完备，并取这个度量诱导的拓扑。
普通 Banach 范数的 $p$ 次方给出任意 $0<p\le1$ 的 $p$-Banach 结构，
保持原来的拓扑。

**外部输入定理 5.5（经典空间的 liquid 判别）.** 每个 $p$-Banach 空间 $E$
的关联凝聚模

$$
\underline E(S)=\operatorname{Cont}(S,E)
$$

是 $p$-liquid。任意 $p$-liquid 对象的逆极限仍 $p$-liquid；因此任意
complete locally $p$-convex 实拓扑向量空间的关联凝聚模都是 $p$-liquid。

**来源与边界.** CS26 Theorem 2.14 给出 quasiseparated 对象的 $q$-convex
判别，Lemma 2.16 控制 $p$-Banach 空间的紧子集；其后的推论给出逆极限结论。
该定理判断的是对象是否 liquid，不声称拓扑短正合列都会变成 liquid 短正合列。

**推论 5.6（Fréchet 空间）.** 每个实 Fréchet 空间 $E$ 的关联凝聚模对所有
$0<p\le1$ 都是 $p$-liquid。

**证明.** 取定义 Fréchet 拓扑的递增可数半范数族 $(r_n)$，令 $E_n$ 为
$E/\ker r_n$ 对 $r_n$ 的 Banach 完备化。因为 $r_n\le r_{n+1}$，
$E_{n+1}\to E_n$ 是压缩映射。给定相容族 $(x_n)$，选 $v_n\in E$ 使其在 $E_n$
中的像与 $x_n$ 的距离小于 $2^{-n}$。固定 $m$，当 $n\ge m$ 时，$v_n$ 的像在
$E_m$ 中也同样逼近 $x_m$。所以 $(v_n)$ 对每个 $r_m$ 都 Cauchy。
完备性给出同时实现各 $x_m$ 的极限，Hausdorff 性保证其唯一。
这些半范数同时定义逆极限上的拓扑，因此有拓扑向量空间同构

$$
E\cong\varprojlim_n E_n.
$$

每个普通 Banach 空间 $E_n$ 对固定 $p$ 都是 $p$-Banach；由输入定理 5.5，
$\underline E_n$ $p$-liquid。凝聚化按定义逐测试对象保持该逆极限，故
$\underline E\cong\varprojlim_n\underline E_n$ 也 $p$-liquid。证毕。

## 5.4 本书的 realization 记号

**定义 5.7.** 令 $\mathbf{TVS}^{\mathrm{liq}}_p$ 为满足以下条件的 Hausdorff 实
拓扑向量空间及连续线性映射的范畴：对象 $E$ 是
$\kappa$-紧生成的，且 $\underline E$ 是 $p$-liquid。定义

$$
\mathcal L_p:\mathbf{TVS}^{\mathrm{liq}}_p\longrightarrow\mathbf{Liquid}_p,
\qquad
\mathcal L_p(E):=\underline E.
$$

第一卷[定理 3.16](../volume-1/03_condensed_sets.md)给出 $\kappa$-紧生成对象上
凝聚化的全忠实性。Banach 和 Fréchet 空间的闭集可由收敛序列检验，而
$\mathbb N\cup\{\infty\}$ 是 $\kappa$-小的紧测试空间，所以这些度量空间
都是 $\kappa$-紧生成的。结合推论 5.6，它们属于 $\mathcal L_p$ 的定义域。

## 5.5 Exactness 的局部提升边界

本节通过第一卷第五章的站点比较，把凝聚对象计算在
$\mathbf{ProFin}_\kappa$ 的有限联合满射站点上。第一卷附录 A.3 保证每个
$\kappa$-小 compact Hausdorff 对象有同层级的 extremally disconnected（因而
profinite）满射覆盖。因此下面只量化 profinite 测试对象，等价于在原
$\mathbf{CHaus}_\kappa$ 站点检查 sheaf epimorphism；这一步不能脱离站点比较直接
假设。

**定义 5.8.** 连续满射线性映射 $q:E\twoheadrightarrow F$ 称为
$\kappa$-凝聚有效的，如果对每个 $S\in\mathbf{ProFin}_\kappa$ 和连续映射
$f:S\to F$，存在有限联合满射覆盖 $\{S_i\to S\}$，使每个
$f|_{S_i}$ 都有连续提升 $S_i\to E$。

**命题 5.9（cokernel 的精确判别）.** 设

$$
0\longrightarrow E'\xrightarrow{i}E\xrightarrow{q}E''\longrightarrow0
$$

是底层实向量空间正合的连续线性映射列，$i$ 把 $E'$ 同胚到
$\ker q$。则凝聚列

$$
0\longrightarrow\underline E'\longrightarrow\underline E
\longrightarrow\underline E''\longrightarrow0
$$

正合，当且仅当 $q$ 是 $\kappa$-凝聚有效的。若 $q$ 有连续（不必线性）截面，
则该条件成立。

**证明.** 凝聚化逐对象保持 kernel，所以左端和中间正合由
$E'\cong\ker q$ 给出。Sheaf 范畴中 $\underline q$ 为 epimorphism，当且仅当
每个测试对象上的截面在某个覆盖后可提升；由本节开头的站点比较，可只在
$\mathbf{ProFin}_\kappa$ 上检查，这正是定义 5.8。若有连续截面
$s:E''\to E$，则 $s\circ f$ 给出不需覆盖的全局提升。证毕。

**命题 5.10（开满射的 profinite 提升）.** 设 $q:E\twoheadrightarrow F$ 是
连续、开且满的线性映射，$E$ 与 $F$ 都是 Hausdorff 拓扑向量空间，$E$
有给出其拓扑的完备平移不变度量 $d$。对任意 profinite 空间 $S$ 和连续映射
$f:S\to F$，存在连续映射 $h:S\to E$，使 $q\circ h=f$。

**证明.** 令 $V_n=\{v:d(v,0)<2^{-n}\}$（$n\ge1$），并设 $V_0=E$。
每个 $q(V_n)$ 是零点的开邻域。由于 $q$ 连续，对任意零点邻域 $W\subset F$，
充分大的 $n$ 满足 $q(V_n)\subset W$。

令 $r_0=f$。若已构造连续 $r_n:S\to q(V_n)$，则对每个 $s\in S$ 选
$v_s\in V_n$ 满足 $q(v_s)=r_n(s)$。集合
$r_n^{-1}(r_n(s)+q(V_{n+1}))$ 构成 $S$ 的开覆盖。从每点取包含在
某个覆盖项中的开闭邻域，再由紧性取有限子覆盖。这些开闭集的交与补形成
有限开闭分划，细化原覆盖。对包含在第 $s$ 个
开集中的分划块，令 $h_n$ 取常值 $v_s$。于是 $h_n:S\to E$ 连续，而
$r_{n+1}=r_n-q\circ h_n$ 取值于 $q(V_{n+1})$。

对 $n\ge1$，每个 $h_n$ 的取值都距零小于 $2^{-n}$。平移不变性给出
部分和的一致 Cauchy 估计，故 $\sum_{n\ge0}h_n$ 在 $E$ 中一致收敛为
连续 $h$。由 $r_n\to0$ 和 $q$ 的连续性，$q\circ h=f$。证毕。

**推论 5.11（Fréchet 短正合列）.** 两个 Fréchet 空间之间的连续满射线性
映射具有命题 5.10 的 profinite 提升性质。因此，底层向量空间正合的 Fréchet
短正合列经凝聚化后，在 $\mathbf{Liquid}_p$ 中仍然正合。

**证明.** Fréchet 开映射定理保证满射开。短正合列的单射 $i$ 给出
到闭核的连续线性双射，由同一定理是同胚。于是命题 5.10 和 5.9 适用。
定理 5.3、推论 5.6 给出 liquid 范畴中的正合性。证毕。

## 5.6 Solid、analytic、liquid 的接口

| 层次 | 底环与测度 | 局部对象 | 不能混同的操作 |
| --- | --- | --- | --- |
| solid | $(\mathbb Z,\mathbb Z^\square)$ | solid 阿贝尔群/复形 | ordinary completion |
| analytic | 一般 $(A,\mathcal M)$ | $D(A,\mathcal M)$ | 任意 cone localization |
| $p$-liquid | $(\underline{\mathbb R},\mathcal M_{<p})$ | $\mathbf{Liquid}_p$ | Banach completion 或 $\mathcal M_p$ |

**命题 5.12（从 solid 到实数的换底障碍）.** 通常的
$\underline{\mathbb Z}\to\underline{\mathbb R}$ 不延拓为
$\mathbb Z^\square\to(\underline{\mathbb R},\mathcal M_{<p})$ 的解析环态射。

**证明.** 按第三章 §3.5 的态射定义，若有这样的解析环态射，则每个
$\mathcal M_{<p}[S]$ 忘却到凝聚阿贝尔群后都是 solid。取单点 $S=*$，得到
$\mathcal M_{<p}[*]\cong\underline{\mathbb R}$。然而 S26 Corollary 6.1(iii)
给出 $L^\square\underline{\mathbb R}\simeq0$。若 $\underline{\mathbb R}$
是 solid，反射在该对象上为恒等，和 $\underline{\mathbb R}\ne0$ 矛盾。证毕。

## 5.7 Liquid 实现与正合性的分离

**例 5.13（闭值域条件的作用）.** 取实 Hilbert 空间 $E=\ell^2(\mathbb N)$，
在次数 $0,1$ 放置两项复形 $E\xrightarrow{T}E$，其中 $(Tx)_n=x_n/n$。
每个有限支撑向量都在 $\operatorname{im}T$ 中，所以像稠密。
向量 $y=(1/n)_{n\ge1}$ 属于 $E$，其唯一可能的原像是常值序列 $(1,1,\ldots)$，
故 $y$ 不在像中。拓扑余核的 Hausdorff 化于是为零。

两项凝聚化都由定理 5.5 得到 $p$-liquid 对象。liquid 子范畴对凝聚余核封闭，
而单点取值正合，所以凝聚化复形的 $H^1$ 在单点上是
$E/\operatorname{im}T$，其中 $y$ 给出非零类。这个计算说明对闭像的要求用于构造
可与凝聚上同调比较的 Hausdorff Fréchet 商。

$p$-liquid 性要求从 Dirac 映射到 $\underline E$ 的态射唯一延拓到
$\mathcal M_{<p}[S]$；外部输入保证 Banach 与 Fréchet 空间的凝聚化满足这一点。
命题 5.9 把短正合列的 cokernel 识别归约到 profinite 测试上的局部提升。对
Fréchet 短正合列，开映射与完备性进一步给出每个 profinite 测试上的全局提升。
附录 P 把它用于闭值域复形。卷三用两个留数积分识别射影直线上 $\bar\partial$ 的
闭像，随后对边界和上同调商应用本章的提升判据。
[闭值域的计算](../volume-3/04_finiteness_of_coherent_cohomology.md#从-laurent-代表到凝聚上同调)

第六章转向离散 Huber pair 的 rational localization。

## 练习

[查看本章解答](SOLUTIONS.md#第五章)

<div data-mb-exercise="v2-5-1">

**练习 5.1.** 对有限 $S$ 写出 $\mathcal M_q(S)_{\le C}$ 并验证 Dirac 向量
属于其中某个球。

</div>

<div data-mb-exercise="v2-5-2">

**练习 5.2.** 写出定义 5.2 与 analytic 模 Hom 判别之间的伴随变换。

</div>

<div data-mb-exercise="v2-5-3">

**练习 5.3.** 证明有连续截面的满射满足定义 5.8。

</div>

<div data-mb-exercise="v2-5-4">

**练习 5.4.** 对闭值域 Fréchet 复形，指出闭值域如何使上同调比较所需的两张
满射满足命题 5.9 的有效性判据。

</div>

<div data-mb-exercise="v2-5-5">

**练习 5.5.** 用解析环态射的条件解释，为什么
$\underline{\mathbb Z}\to\underline{\mathbb R}$ 给不出命题 5.12 中的换底。

</div>

<div data-mb-exercise="v2-5-6">

**练习 5.6.** 在例 5.1 中，令每个长度 $n$ 的柱集在下一层分给两个子柱
的权分别为父权的 $\theta$ 和 $1-\theta$，其中 $0\le\theta\le1$，初始
权为 $1$。求有限层的 $q$-质量，并判断 $0<q<1$ 时何时有统一上界。

</div>
