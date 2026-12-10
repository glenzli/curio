# 第十四章：站点、sheaf 与 Grothendieck topos

预层允许在每个测试对象上记录数据，却没有强迫局部数据能够唯一粘合。Grothendieck 拓扑用覆盖筛编码“哪些局部族足够”，sheaf 条件则把匹配族与全局截面之间的关系写成极限。Sheaf 化是从预层范畴到 sheaf 范畴的左正合反射，而 Grothendieck topos 抽象出由某个站点得到的全部这类范畴。本章从覆盖筛与 representable presheaf 开始，证明 sheaf 条件的几种形式，并说明 Giraud 公理怎样反向识别 topos。

预层和筛用第二章的 Yoneda 记号。层化的有限极限保持性将用引理 12.B 验证，Giraud 定理用第十三章的有效等价关系表达。

## 14.1 Grothendieck 拓扑

**定义 14.1.** 设 $\mathcal C$ 为小范畴。对象 $U$ 上的筛（sieve）是一些到 $U$ 的态射组成的集合，对任意预复合封闭。因此它既确定切片 $\mathcal C/U$ 的一个全子范畴，也确定可表预层 $yU$ 的一个子预层。给定 $f:V\to U$，拉回筛 $f^*S$ 由所有满足 $fg\in S$ 的态射 $g:W\to V$ 组成。

Grothendieck 拓扑 $J$ 给每个对象 $U$ 指定一组筛 $J(U)$，称为覆盖筛，满足以下条件。

1. 最大筛 $\mathcal C/U$ 覆盖 $U$；
2. 若 $S$ 覆盖 $U$ 且 $f:V\to U$，则拉回筛 $f^*S$ 覆盖 $V$；
3. 若 $S$ 覆盖 $U$，且 $R$ 是 $U$ 上筛，满足对每个 $f:V\to U$ 属于 $S$，$f^*R$ 覆盖 $V$，则 $R$ 覆盖 $U$。

二元组 $(\mathcal C,J)$ 称为站点（site）。

## 14.2 sheaf 条件

**定义 14.2.** 预层 $F:\mathcal C^{\operatorname{op}}\to\mathbf{Set}$ 称为 sheaf，若对每个对象 $U$ 和每个覆盖筛 $S$，限制映射

$$
F(U)\to\operatorname{Nat}(S,F)
$$

是双射。这里 $S$ 被视为 $yU$ 的子预层。

**命题 14.3.** 设所选的小态射族各自生成覆盖筛，且每个覆盖筛都包含至少一个这样的态射族。设每个所选态射族的两两拉回 $U_i\times_U U_j$ 存在。则预层 $F$ 是 sheaf，当且仅当对每个所选态射族，以下图形为 $\mathbf{Set}$ 中的等化子图。

$$
F(U)\to\prod_iF(U_i)
\rightrightarrows
\prod_{i,j}F(U_i\times_U U_j)
$$

**证明.** 取覆盖族 $\{f_i:U_i\to U\}$ 生成的筛 $S_0$。匹配族 $\alpha:S_0\to F$ 在 $f_i$ 处给出 $s_i\in F(U_i)$。每个重叠 $U_i\times_U U_j$ 到 $U$ 的两个复合相同，自然性给出

$$
s_i|_{U_i\times_U U_j}=s_j|_{U_i\times_U U_j}
$$

对所有 $i,j$ 成立。反过来，若 $(s_i)$ 满足这些等式，对 $g:V\to U$ 属于 $S_0$，选取分解 $g=f_i h$ 并赋值 $F(h)(s_i)$。两个分解给出从 $V$ 到相应拉回的态射，故重叠等式保证赋值相同。此赋值与预复合相容，构成唯一的自然变换 $S_0\to F$。由此得到 $\operatorname{Nat}(S_0,F)$ 与等化子的识别。

设每个基覆盖族都满足等化子条件。任给覆盖筛 $S$ 上的匹配族 $\alpha:S\to F$，选取含在 $S$ 中的基覆盖族，令其生成筛为 $S_0$。由等化子条件，$\alpha|_{S_0}$ 来自唯一的 $s\in F(U)$。对任意 $g:V\to U$ 属于 $S$，$F(g)(s)$ 与 $\alpha_V(g)$ 在筛 $g^*S_0$ 中的所有箭头上限制相同。由于 $g^*S_0$ 是覆盖筛，其中包含一个基覆盖族，其等化子条件的唯一性给出 $F(g)(s)=\alpha_V(g)$。因此 $s$ 粘合整个 $S$ 上的匹配族，唯一性由 $S_0$ 上的唯一性得出。$\square$

## 14.3 subcanonical 拓扑

**定义 14.4.** 若每个可表预层 $yU$ 都是 sheaf，则称拓扑 $J$ 是 subcanonical。

**例子 14.5.** 拓扑空间开集范畴上的通常开覆盖拓扑是 subcanonical。对开集 $V$，$yV(U)$ 在 $U\subseteq V$ 时是单点集，其余情形为空集。设 $U=\bigcup_iU_i$。匹配族存在当且仅当每个 $U_i\subseteq V$，等价于 $U\subseteq V$。每个存在的匹配族及其粘合都唯一，故命题 14.3 给出 sheaf 条件。

## 14.4 sheaf 化

**定义 14.6.** 预层 $F$ 称为 separated，若对每个覆盖筛 $S$，映射

$$
F(U)\to\operatorname{Nat}(S,F)
$$

是单射。也就是说，截面若局部相等，则全局相等。sheaf 条件是在 separated 的基础上再要求每个匹配族存在全局粘合。

**构造 14.7（plus 构造）.** 对预层 $F$，定义预层 $F^+$：

$$
F^+(U)=\operatorname*{colim}_{S\in (J(U),\,\supseteq)}\operatorname{Nat}(S,F).
$$

箭头从覆盖筛 $S$ 指向其覆盖细化 $T\subseteq S$，对应限制映射 $\operatorname{Nat}(S,F)\to\operatorname{Nat}(T,F)$。两张覆盖筛的交仍覆盖：若 $f\in S$，则 $f^*(S\cap T)=f^*T$ 覆盖，因而定义 14.1 的局部性公理给出 $S\cap T$ 覆盖。这使指标范畴滤过。一个元素由某个覆盖筛上的匹配族代表，两个代表等价当且仅当限制到某个共同覆盖细化后相等。

给定 $f:V\to U$，代表 $(S,\alpha)$ 限制为 $(f^*S,\alpha')$，其中 $\alpha'_W(g)=\alpha_W(fg)$。拉回筛和匹配族的限制都与复合相容，且共同覆盖细化会拉回为共同覆盖细化。于是 $F^+$ 是预层。预层间的态射 $F\to G$ 通过与匹配族后复合给出 $F^+\to G^+$，后复合保持共同细化上的等式。以最大筛上的匹配族代表截面，得到自然映射 $F\to F^+$。

**外部输入定理 14.8.** 对定义 14.1 的小站点，plus 构造把预层送到 separated 预层。若 $F$ 已 separated，则 $F^+$ 是 sheaf。对任意预层 $F$ 和 sheaf $G$，沿 $F\to F^+\to F^{++}$ 预复合，给出 $\operatorname{Nat}(F^{++},G)\cong\operatorname{Nat}(F,G)$。[Mac Lane–Moerdijk，《Sheaves in Geometry and Logic》，§III.5](https://poisson.phc.dm.unipi.it/~ciuffreda/Libri/Sheaves_in_geometry_and_logic_a_first_introduction_to_topos_theory.pdf) · [Stacks Project，定理 7.10.10 与命题 7.10.12](https://stacks.math.columbia.edu/tag/00W1)。

**例子 14.A（为何要做两次 plus）.** 取两点离散空间 $X=\{x,y\}$，并取至少有两个元素的集合 $A$。常值预层 $P_A$ 在每个开集（包括空集）上取值 $A$，所有限制映射都是恒等。

在空开集上，空筛是最细的覆盖筛。它在构造 14.7 的指标范畴中是终对象，故 $P_A^+(\varnothing)$ 是单点集。在每个非空开集 $U$ 上，单点开集生成的覆盖筛是最细的。若 $U=X$，该筛中的匹配族由两点处的值 $a_x,a_y$ 决定。它们限制到空集时必须在 $P_A(\varnothing)=A$ 中相等，故 $a_x=a_y$。单点开集上只有一个待选的值。因此第一次 plus 在每个非空开集上的值仍可识别为 $A$。

第二次计算全空间的匹配族时，两点的截面都限制到 $P_A^+(\varnothing)$ 的唯一元素，因此可以独立取值。于是

$$
P_A^{++}(\varnothing)=*,\qquad
P_A^{++}(\{x\})=P_A^{++}(\{y\})=A,\qquad
P_A^{++}(X)\cong A\times A.
$$

到两个单点开集的限制映射为投影，全空间上的单位 $P_A(X)\to P_A^{++}(X)$ 为对角映射 $a\mapsto(a,a)$。第一次 plus 修正了空覆盖上的唯一性，第二次 plus 加入了原预层缺少的粘合。

**定理 14.9（sheaf 化）.** 对任意小站点 $(\mathcal C,J)$，包含函子

$$
i:\operatorname{Sh}(\mathcal C,J)\hookrightarrow\widehat{\mathcal C}
$$

有左伴随

$$
a:\widehat{\mathcal C}\to\operatorname{Sh}(\mathcal C,J),
$$

称为 sheaf 化。可以取 $aF=F^{++}$，且 $a$ 保持有限极限。

**证明.** 定理 14.8 说明 $F^{++}$ 为 sheaf，且沿单位预复合得到对 $F,G$ 自然的伴随双射。现在给定有限图形 $(F_i)$。$\operatorname{Nat}(S,-)$ 是 Hom 函子，保持极限。对任意 $U$，由构造 14.7 及引理 12.B，

$$
\begin{aligned}
(\lim_i F_i)^+(U)
&\cong \operatorname{colim}_{S\in J(U)}\lim_i\operatorname{Nat}(S,F_i)\\
&\cong \lim_i\operatorname{colim}_{S\in J(U)}\operatorname{Nat}(S,F_i)
 =\lim_i F_i^+(U).
\end{aligned}
$$

中间的余极限都沿覆盖筛的反向包含取，指标滤过。这些同构是由图形的极限投影诱导的比较，因而与 $U$ 的限制相容。故两次 plus 保持预层的有限极限。所得极限锥的各项与顶点都属于 sheaf 范畴，由包含的全忠实性，该锥在那里仍满足极限泛性质。$\square$

## 14.5 Grothendieck topos

**定义 14.10.** Grothendieck topos 是与某个小站点的 sheaf 范畴

$$
\operatorname{Sh}(\mathcal C,J)
$$

等价的范畴。

**命题 14.11.** 每个预层范畴 $\widehat{\mathcal C}$ 是 Grothendieck topos。

**证明.** 取 $\mathcal C$ 上平凡拓扑，即只有最大筛覆盖。对最大筛，限制映射 $F(U)\to\operatorname{Nat}(yU,F)$ 由 Yoneda 引理为双射，故

$$
\operatorname{Sh}(\mathcal C,J_{\mathrm{triv}})=\widehat{\mathcal C}.
$$

$\square$

**定义 14.12.** Grothendieck topoi 之间的几何态射

$$
f:\mathcal E\to\mathcal F
$$

由一对伴随函子

$$
f^*:\mathcal F\rightleftarrows\mathcal E:f_*
$$

组成，其中 $f^*$ 左伴随于 $f_*$，并且 $f^*$ 保持有限极限。$f^*$ 称为 inverse image，$f_*$ 称为 direct image。

**例子 14.13.** sheaf 化伴随

$$
a:\widehat{\mathcal C}\rightleftarrows\operatorname{Sh}(\mathcal C,J):i
$$

给出几何态射

$$
\operatorname{Sh}(\mathcal C,J)\to\widehat{\mathcal C}
$$

的 inverse image 部分 $a$，因为定理 14.9 说明 $a$ 左正合。

**外部输入定理 14.14（Giraud 定理）.** 局部小范畴 $\mathcal E$ 等价于某个小站点上的 sheaf 范畴，当且仅当满足以下条件。

1. $\mathcal E$ 有有限极限。
2. $\mathcal E$ 有不交的小余积，且该余积在拉回下稳定。
3. 每个内部等价关系都有拉回稳定的商，且它是自身商映射的核偶。
4. 每个满态射都是某对平行态射的余等化子。
5. $\mathcal E$ 有一个小生成族。

这里余积不交指余积包含为单态射，且不同加项的拉回为始对象。拉回稳定指对任意 $V\to U$，从切片 $\mathcal E/U$ 到 $\mathcal E/V$ 的拉回函子保持所述余积或商。

本书后续用该定理作范畴判别。[Johnstone，《Topos Theory》，定理 0.45](https://pages.jh.edu/rrynasi1/NewFoundations4Math/Literature/Toposes/Johnstone1977ToposTheory.pdf#page=41)。

## 14.6 极限、反射与几何态射

**命题 14.15.** 包含函子

$$
i:\operatorname{Sh}(\mathcal C,J)\hookrightarrow\widehat{\mathcal C}
$$

创建所有小极限。也就是说，sheaf 的图形若在预层范畴中取极限，则所得预层仍是 sheaf，且它就是 sheaf 范畴中的极限。

**证明.** 设 $F_\alpha$ 是 sheaf 图形，并令 $F=\lim_\alpha iF_\alpha$ 为预层范畴中的极限。对覆盖筛 $S$，有

$$
F(U)\cong\lim_\alpha F_\alpha(U),
$$

且自然变换集合满足

$$
\operatorname{Nat}(S,F)\cong
\operatorname{Nat}\left(S,\lim_\alpha F_\alpha\right)
\cong
\lim_\alpha\operatorname{Nat}(S,F_\alpha),
$$

因为 $\operatorname{Nat}(S,-)$ 是函子范畴中的 Hom 函子，保持极限。每个 $F_\alpha$ 是 sheaf，故 $F_\alpha(U)\to\operatorname{Nat}(S,F_\alpha)$ 是双射。取极限后得到

$$
F(U)\cong\operatorname{Nat}(S,F).
$$

所以 $F$ 是 sheaf。极限锥的泛性质在预层范畴中成立，而包含函子全忠实，因此同一锥也给出 sheaf 范畴中的极限。$\square$

**命题 14.16（sheaf 化的反射泛性质）.** 对任意预层 $F$ 和 sheaf $G$，sheaf 化伴随给出自然双射

$$
\operatorname{Sh}(\mathcal C,J)(aF,G)
\cong
\widehat{\mathcal C}(F,iG).
$$

因此从 $F$ 到 sheaf 的任意态射唯一经过单位 $F\to iaF$ 分解。

**证明.** 这是定理 14.9 中伴随 $a\dashv i$ 的 Hom 形式。由于 $i$ 是全忠实，单位 $F\to iaF$ 正是把 $F$ 反射到 sheaf 子范畴的普遍箭头。$\square$

**命题 14.17.** 在固定大小层级内，把逆像函子自然同构的几何态射认作同一个普通态射，则 Grothendieck topoi 与几何态射组成范畴。

**证明.** 恒等几何态射由恒等伴随给出，其 inverse image 是恒等函子；恒等函子保持所有极限，特别保持有限极限。若

$$
f:\mathcal E\to\mathcal F,\qquad g:\mathcal F\to\mathcal G
$$

为几何态射，则复合的 inverse image 定义为

$$
(g f)^*=f^*\circ g^*:\mathcal G\to\mathcal E.
$$

它是左伴随的复合，其右伴随为 $g_*\circ f_*$。有限极限由 $g^*$ 保持后再由 $f^*$ 保持，所以 $(g f)^*$ 左正合。分别替换 $f^*$、$g^*$ 为自然同构的函子后，复合仍自然同构，故复合在同构类上良定。结合律和单位律来自函子复合。$\square$

后面研究空间值层时，空覆盖和覆盖族的重叠仍决定下降条件。截面成为空间以后，要保留重叠上的同伦及其高阶相容性。这一步在第二十一章用 Čech 图形的极限表达。

## 练习

[查看本章题解](SOLUTIONS.md#第十四章)

<div data-mb-exercise="ct-14-1">

**练习 14.1.** 对拓扑空间 $X$ 的开集范畴，写出开覆盖产生的筛。

</div>

<div data-mb-exercise="ct-14-2">

**练习 14.2.** 取两点空间 $X=\{x,y\}$，开集只有 $\varnothing,\{y\},X$。对例子 14.A 的常值预层 $P_A$，分别计算 $P_A^+$ 与 $P_A^{++}$ 在三个开集上的值。解释为何这一空间上的第二次 plus 已无新的截面需要加入。

</div>

<div data-mb-exercise="ct-14-3">

**练习 14.3.** 在 subcanonical 站点上，说明 Yoneda 嵌入如何落入 sheaf 范畴。

</div>

<div data-mb-exercise="ct-14-4">

**练习 14.4.** 证明 sheaf 范畴中的有限极限由预层有限极限创建，并指出定理 14.9 的作用。

</div>

<div data-mb-exercise="ct-14-5">

**练习 14.5.** 设 $\mathcal C$ 小，用逐点构造、命题 5.6 与命题 5.8 验证 $\widehat{\mathcal C}$ 满足定理 14.14 的五条条件。

</div>

<div data-mb-exercise="ct-14-6">

**练习 14.6.** 解释 separated 预层与 sheaf 的区别。

</div>

<div data-mb-exercise="ct-14-7">

**练习 14.7.** 用 plus 构造语言说明匹配族如何成为 $F^+(U)$ 的元素。

</div>

<div data-mb-exercise="ct-14-8">

**练习 14.8.** 证明若 $F$ 是 sheaf，则 $F$ 一定 separated。

</div>

<div data-mb-exercise="ct-14-9">

**练习 14.9.** 写出几何态射中 $f^*$ 与 $f_*$ 的伴随方向，并说明为何要求 $f^*$ 左正合。

</div>

<div data-mb-exercise="ct-14-10">

**练习 14.10.** 对平凡拓扑，说明 plus 构造不改变预层。

</div>

<div data-mb-exercise="ct-14-11">

**练习 14.11.** 证明 sheaf 范畴中的二元积由预层二元积逐点给出。

</div>

<div data-mb-exercise="ct-14-12">

**练习 14.12.** 用命题 14.16 证明：若 $F$ 已经是 sheaf，则单位 $F\to iaF$ 是同构。

</div>

<div data-mb-exercise="ct-14-13">

**练习 14.13.** 证明两个几何态射的复合仍满足 inverse image 左正合。

</div>
