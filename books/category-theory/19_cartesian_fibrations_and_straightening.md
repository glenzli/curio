# 第十九章：Cartesian fibration 与 straightening

给定 $Y\to t$，沿 $s\to t$ 拉回，得到 $Y\times_t s\to s$。如果把所有指向 $s$ 或 $t$ 的态射看成不同纤维里的对象，拉回就把对象从目标纤维送回源纤维。本章先把这一过程写成总范畴中的唯一分解条件，再通过 Grothendieck 构造比较“逐纤维给出限制函子”和“给出带 Cartesian 提升的总范畴”。最后用截面解释如何同时选择各个纤维中的相容对象。

## 19.1 Cartesian 边

**定义 19.1.** 设 $p:X\to S$ 是 quasi-category 之间的内纤维化（inner fibration），即对第十七章的内角包含有右提升性质。边 $e:x\to y$ 称为 $p$-Cartesian，若对任意 $z\in X$，后复合 $e$ 及应用 $p$ 给出的比较映射

$$
\operatorname{Map}_X(z,x)\to\operatorname{Map}_X(z,y)
\times_{\operatorname{Map}_S(pz,py)}
\operatorname{Map}_S(pz,px)
$$

是等价，这里的纤维积在 $\mathcal S$ 中计算。附录 E 给出等价的末角提升条件，其中待提升单纯形的末边指定为 $e$。[Lurie, Kerodon, 命题 5.1.2.1](https://kerodon.net/tag/01TL)

比较右侧的一个点给出总空间中的边 $z\to y$、底空间中的边 $pz\to px$，以及两条从 $pz$ 到 $py$ 的复合之间的相容同伦。等价条件说，这份资料经 $e$ 分解的选择空间可缩。它把第十八章的拉回判据用在映射空间方块上。

**定义 19.2.** 内纤维化 $p:X\to S$ 称为 Cartesian fibration，若对每条边 $\alpha:s\to t$ 和每个 $y\in X_t$，存在 $p$-Cartesian 边 $x\to y$ 覆盖 $\alpha$。

coCartesian fibration 对偶定义。

## 19.2 普通范畴中的类比

**例子 19.5.** 普通 Grothendieck fibration $p:E\to B$ 的 nerve 给出 Cartesian fibration

$$
N(E)\to N(B).
$$

任意普通函子的 nerve 都是内纤维。总范畴内角的唯一填充在底范畴中也填充给定内角，因此其像是指定底单纯形。由命题 18.6，这里的映射空间是离散的，定义 19.1 就是普通 Grothendieck Cartesian 态射的唯一分解性质。普通 Cartesian 提升的存在性由此传给 nerve。

例如在有拉回的普通范畴 $\mathcal A$ 中，考虑取陪域的投影 $\operatorname{Fun}([1],\mathcal A)\to\mathcal A$。纤维 $\mathcal A_{/t}$ 的对象是 $y:Y\to t$。对 $\alpha:s\to t$，$y$ 的 Cartesian 提升是 $Y\times_t s\to Y$ 与 $\alpha$ 组成的方块。具体地，若 $z:Z\to r$、$\beta:r\to s$，且 $u:Z\to Y$ 满足 $y u=\alpha\beta z$，拉回泛性质给出唯一的 $Z\to Y\times_t s$，两个分量分别为 $u$ 和 $\beta z$。这正是覆盖 $\beta$ 的唯一分解。

## 19.3 普通 Grothendieck construction

**定义 19.A.** 设 $F:B^{\operatorname{op}}\to\mathbf{Cat}$ 是函子。其 Grothendieck construction 记为

$$
\int_BF.
$$

对象是对 $(b,x)$，其中 $b\in B$ 且 $x\in F(b)$。从 $(b,x)$ 到 $(c,y)$ 的态射是对

$$
(\alpha:b\to c,\ \varphi:x\to F(\alpha)(y)),
$$

其中 $\varphi$ 是 $F(b)$ 中的态射。复合定义如下：若

$$
(b,x)\xrightarrow{(\alpha,\varphi)}(c,y)
\xrightarrow{(\beta,\psi)}(d,z),
$$

则复合为

$$
(\beta\alpha,\ F(\alpha)(\psi)\circ\varphi).
$$

**命题 19.B.** 投影

$$
\pi:\int_BF\to B,\qquad (b,x)\mapsto b
$$

是普通 Grothendieck fibration。

**证明.** 先验证 $\int_BF$ 是范畴。恒等态射为

$$
(\operatorname{id}_b,\operatorname{id}_x):(b,x)\to(b,x).
$$

复合的结合律来自 $B$ 中复合的结合律、$F$ 的函子性以及各纤维范畴 $F(b)$ 中复合的结合律。

现在给定 $\alpha:b\to c$ 和对象 $(c,y)$，考虑态射

$$
(\alpha,\operatorname{id}_{F(\alpha)y}):(b,F(\alpha)y)\to(c,y).
$$

它覆盖 $\alpha$。设有态射

$$
(\gamma,\theta):(a,z)\to(c,y)
$$

并给定分解 $\gamma=\alpha\beta$，其中 $\beta:a\to b$。由于 $F$ 反变，

$$
F(\gamma)y=F(\beta)F(\alpha)y.
$$

于是 $\theta:z\to F(\gamma)y$ 也可看作

$$
\theta:z\to F(\beta)(F(\alpha)y),
$$

从而给出唯一态射

$$
(\beta,\theta):(a,z)\to(b,F(\alpha)y)
$$

覆盖 $\beta$。按复合公式，它与 $(\alpha,\operatorname{id})$ 的复合正是 $(\gamma,\theta)$。唯一性由 Grothendieck construction 中态射的第二分量被该等式强制确定。故该态射 Cartesian，且每个 $\alpha$ 和 $(c,y)$ 都有 Cartesian lift。$\square$

一个已有的态射 $(\alpha,\varphi):(b,x)\to(c,y)$ 是 Cartesian 当且仅当 $\varphi:x\to F(\alpha)y$ 是同构。若 $\varphi$ 可逆，先经过竖直同构 $(\operatorname{id}_b,\varphi)$，再经过上述标准提升，仍有唯一分解。反过来，若 $(\alpha,\varphi)$ 是 Cartesian，则标准提升可经过它分解，给出 $\psi:F(\alpha)y\to x$ 满足 $\varphi\psi=\operatorname{id}_{F(\alpha)y}$。把 $(\alpha,\varphi)$ 自身当作待分解的态射，$\psi\varphi$ 与 $\operatorname{id}_x$ 都给出分解。唯一性迫使 $\psi\varphi=\operatorname{id}_x$。

**命题 19.12.** 在普通 Grothendieck construction $\int_BF$ 中，覆盖 $\operatorname{id}_b$ 的态射

$$
(b,x)\to(b,y)
$$

正是纤维范畴 $F(b)$ 中的态射 $x\to y$。

**证明.** 按定义 19.A，一个态射由

$$
(\alpha:b\to c,\ \varphi:x\to F(\alpha)(y))
$$

给出。若它覆盖 $\operatorname{id}_b$，则 $c=b$ 且 $\alpha=\operatorname{id}_b$。由函子性 $F(\operatorname{id}_b)=\operatorname{id}_{F(b)}$，所以第二分量就是 $F(b)$ 中的态射

$$
\varphi:x\to y.
$$

反向任意 $\varphi:x\to y$ 给出 $(\operatorname{id}_b,\varphi)$。$\square$

## 19.4 传输函子与 straightening

**例子 19.C（基为 $[1]$ 的低维 straightening）.** 令 $B=[1]$，即有唯一非恒等箭头 $0\to1$ 的范畴。给定反变函子

$$
F:[1]^{\operatorname{op}}\to\mathbf{Cat},
$$

等价于给出两个范畴

$$
\mathcal A=F(0),\qquad \mathcal B=F(1)
$$

和一个函子

$$
u=F(0\to1):\mathcal B\to\mathcal A.
$$

Grothendieck construction $\int_{[1]}F$ 的对象为 $(0,a)$ 与 $(1,b)$，其中 $a\in\mathcal A$，$b\in\mathcal B$。同一纤维内的态射就是 $\mathcal A$ 或 $\mathcal B$ 中的态射；跨纤维态射只能从 $0$ 到 $1$：

$$
(0,a)\to(1,b)
$$

由 $\mathcal A$ 中的态射

$$
a\to u(b)
$$

给出。覆盖 $0\to1$ 的 Cartesian lift 以 $b\in\mathcal B$ 为终点时是

$$
(0,u b)\xrightarrow{(0\to1,\operatorname{id}_{u b})}(1,b).
$$

这一式子也给出可直接检验的反例。取 $\mathcal B$ 为单对象终范畴，$\mathcal A$ 为只有一个对象 $a$、自态射幺半群为 $M=\{1,e\}$ 的范畴，其中 $e^2=e\ne1$。记总范畴的两个对象为 $x=(0,a)$ 与 $y=(1,b)$，其从 $x$ 到 $y$ 的两个态射记为 $c_1,c_e$。二者均覆盖 $\alpha:0\to1$，且 $c_r\circ m=c_{rm}$ 对 $r,m\in M$ 成立。标准提升为 $c_1$。

取 nerve 得到 $p:X=N(\int_{[1]}F)\to\Delta^1$。对 $c_e$ 使用定义 19.1，取测试对象 $z=x$。由命题 18.6，相关映射空间都是离散的。底空间中的 $\operatorname{Map}_{\Delta^1}(0,0)$ 与 $\operatorname{Map}_{\Delta^1}(0,1)$ 都是单点，因此待检验的映射化为

$$
M\longrightarrow\{c_1,c_e\},\qquad
1\longmapsto c_e,\quad e\longmapsto c_e.
$$

因而 $c_1$ 无法经 $c_e$ 分解，$c_e$ 自身则有两种分解。末角口径检验的是同一方程：给 $\Lambda^2_2$ 的三个顶点赋值 $x,x,y$，分别把 $12$、$02$ 边赋值为 $c_e,c_1$，底三角形为顶点 $0,0,1$ 的 $s_0\alpha$。填充须给出 $01$ 边 $m$，使 $c_e\circ m=c_1$，上式说明这样的边不存在。若把 $02$ 边改成 $c_e$，则可分别用 $1$ 和 $e$ 填充。第 17.7 节的内角给定两条短边以求复合，这里的末角先给定复合以及末边，再要求解出首边。[Lurie, Kerodon, §5.1](https://kerodon.net/tag/01T1)

**定义 19.D.** 设 $p:X\to S$ 是 Cartesian fibration，$\alpha:s\to t$ 是 $S$ 中边。对 $y\in X_t$ 选择覆盖 $\alpha$ 的 Cartesian 边

$$
\alpha^*y\to y.
$$

该提升连同其源对象的选择空间可缩，并诱导传输函子

$$
\alpha^*:X_t\to X_s.
$$

比较两个提升时，在定义 19.1 中分别取另一个提升的源为测试对象，并在底映射空间上取 $\operatorname{id}_s$ 处的同伦纤维。内纤维化使该同伦纤维计算纤维内的映射空间。每次分解给出一个从一个提升的源到另一个提升的源的纤维态射，连同相容三角形的选择空间可缩。两个纤维态射的复合与恒等态射解的是同一个分解问题，因此它们互为等价。[Lurie, Kerodon, §4.6.1](https://kerodon.net/tag/01J4)

传输函子称为沿 $\alpha$ 的限制。对纤维中的边 $y\to y'$，将 $\alpha^*y\to y$ 再复合到 $y'$，然后经 $y'$ 的 Cartesian 提升分解，得到 $\alpha^*y\to\alpha^*y'$。下面的 straightening 定理把这些分解及其高阶相容性组织为反变函子。

**命题 19.E.** 设底范畴中的一个 $2$-单纯形给出 $\alpha:s\to t$、$\beta:t\to u$ 及长边 $\gamma:s\to u$。则存在自然等价

$$
\gamma^*\simeq\alpha^*\beta^*.
$$

**证明.** 对 $z\in X_u$，取 Cartesian lift

$$
\beta^*z\to z
$$

覆盖 $\beta$，再取

$$
\alpha^*\beta^*z\to\beta^*z
$$

覆盖 $\alpha$。内纤维化公理允许在指定底三角形上填充这两条边，所得长边覆盖 $\gamma$。映射空间的两个拉回方块粘合仍为拉回，故长边也 Cartesian。$\gamma^*z\to z$ 是该底边的另一提升，两者由 Cartesian 泛性质给出自然等价。$\square$

**例子 19.F（基为 $[2]$ 的相干性）.** 若

$$
F:[2]^{op}\to\mathbf{Cat}
$$

给出三个范畴 $\mathcal C_0,\mathcal C_1,\mathcal C_2$ 和限制函子

$$
u_{01}:\mathcal C_1\to\mathcal C_0,\qquad
u_{12}:\mathcal C_2\to\mathcal C_1,\qquad
u_{02}:\mathcal C_2\to\mathcal C_0,
$$

则函子性给出

$$
u_{02}=u_{01}u_{12}.
$$

在 $\infty$-范畴情形中，该等式被提升为指定等价和更高相干。命题 19.E 是这种相干性在一条 $2$-单纯形上的表现。

**外部输入定理 19.7（straightening/unstraightening）.** 对任意小 $\infty$-范畴 $S$，记 $\mathcal{Cat}_\infty$ 为同一宇宙中的小 $\infty$-范畴构成的 $\infty$-范畴。存在 $\infty$-范畴等价

$$
\operatorname{Fun}(S^{\operatorname{op}},\mathcal{Cat}_\infty)
\simeq
\operatorname{CartFib}(S),
$$

其中右边的对象是 $S$ 上具有小纤维的 Cartesian fibrations，态射是保持 Cartesian 边的 $S$-函子。对偶地，

$$
\operatorname{Fun}(S,\mathcal{Cat}_\infty)
\simeq
\operatorname{coCartFib}_{/S}.
$$

两个等价中的大小约定相同。[Lurie, HTT, 定理 3.2.0.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

**注 19.8.** 在普通范畴中，伪函子 $B^{\operatorname{op}}\to\mathbf{Cat}$ 与 Grothendieck fibrations over $B$ 等价。定理 19.7 是其 $\infty$-范畴版本。

**外部输入定理 19.I.** 在 straightening/unstraightening 等价下，$S$ 上 Cartesian fibrations 之间保持 Cartesian edges 的函子对应自然变换

$$
F\to G
$$

其中 $F,G:S^{op}\to\mathcal{Cat}_\infty$ 是对应的 straightened functors。

## 19.5 Cartesian sections 与极限

**定义 19.G.** 设 $p:X\to S$ 是 Cartesian fibration。一个 section 是满足 $p\sigma=\operatorname{id}_S$ 的函子

$$
\sigma:S\to X.
$$

若 $\sigma$ 把 $S$ 中每条边送到 $p$-Cartesian 边，则称 $\sigma$ 为 Cartesian section。所有 Cartesian sections 组成的 $\infty$-范畴记为

$$
\operatorname{Sect}^{Cart}_S(X).
$$

**外部输入定理 19.H.** 若 $p:X\to S$ 在 straightening 下对应函子

$$
F:S^{op}\to\mathcal{Cat}_\infty,
$$

则存在自然等价

$$
\operatorname{Sect}^{Cart}_S(X)\simeq\lim_{s\in S^{op}}F(s).
$$

在 straightening 等价下，Cartesian 截面是从恒定为终范畴的图形到 $F$ 的自然变换。更一般地，取任意测试范畴 $A$，从 $A$ 到截面范畴的函子对应于从常值图形 $A$ 到 $F$ 的相干锥。这个对应对 $A$ 自然，给出所写的极限泛性质。

## 19.6 基为点与常值族

**命题 19.11（基为点）.** 映射 $p:X\to\Delta^0$ 是 Cartesian fibration，当且仅当 $X$ 是 quasi-category。此时每个对象上方的退化边给出所需的 Cartesian lift。

**证明.** 到 $\Delta^0$ 的映射是内纤维化，当且仅当 $X$ 的内角都能填充。又在点基上，定义 19.1 的比较化为 $\operatorname{Map}_X(z,x)\to\operatorname{Map}_X(z,y)$。若它对所有 $z$ 为等价，取连通分支便可在 $hX$ 中用普通 Yoneda 判别 $x\to y$ 是同构。反过来，用一条等价边后复合是空间的等价，因为用拟逆后复合给出同伦逆。每个 $y$ 的恒等边因此给出所需提升。$\square$

**例子 19.13（常值普通族）.** 若 $F:B^{op}\to\mathbf{Cat}$ 为常值函子，取值为范畴 $\mathcal A$ 且所有限制函子为恒等，则 $\int_BF$ 同构于 $B\times\mathcal A$。投影到 $B$ 的 Cartesian lift 沿 $\alpha:b\to c$、以 $(c,a)$ 为终点时为

$$
(b,a)\xrightarrow{(\alpha,\operatorname{id}_a)}(c,a).
$$

一般截面对应函子 $H:B\to\mathcal A$，在基边 $\alpha$ 上取提升 $(\alpha,H(\alpha))$。由定义 19.1 的离散版本，这条边 Cartesian 当且仅当 $H(\alpha)$ 是同构。因此 Cartesian 截面对应把 $B$ 的态射都送为同构的函子。

取第十八章的群胚 $B=\mathcal A=BC_2$。函子对应 $C_2\to C_2$ 的群同态，只有恒等同态和把所有元素送到 $1$ 的同态。两个同态之间的自然变换由使它们共轭的群元素给出。因为 $C_2$ 交换，这两个对象之间没有自然变换，每个对象的自同构群都是 $C_2$。所以截面范畴为 $BC_2\amalg BC_2$。底图形虽然常值，截面仍可沿底边携带非平凡的自同构。

## 19.7 供查阅的点态 Kan 延拓

**定义 19.9.** 给定 $K:C\to D$ 和 $F:C\to E$，沿 $K$ 的左 Kan 延拓由 $\bar F:D\to E$ 及自然变换 $\eta:F\to\bar F K$ 给出。对每个 $G:D\to E$，预复合 $K$ 后再与 $\eta$ 复合，须诱导等价

$$
\operatorname{Map}_{\operatorname{Fun}(D,E)}(\bar F,G)
\longrightarrow
\operatorname{Map}_{\operatorname{Fun}(C,E)}(F,GK).
$$

若每个 $F$ 都有左 Kan 延拓，延拓给出预复合 $K^*$ 的左伴随。下面的定理给出点态计算。

**外部输入定理 19.10.** 对 $d\in D$，令 $K/d=C\times_D D_{/d}$，其中 $D_{/d}\to D$ 取到达 $d$ 的态射的源。若每个 $d$ 所对应的图形 $K/d\to C\xrightarrow{F}E$ 都有余极限，则左 Kan 延拓存在，且

$$
(\operatorname{Lan}_K F)(d)\simeq
\operatorname{colim}_{K/d}\bigl(F\circ(K/d\to C)\bigr).
$$

特别地，这个存在性条件对小 $C,D$ 和有所有小余极限的 $E$ 成立。右 Kan 延拓取对偶的切片与极限。[Lurie, HTT, §4.3.2–§4.3.3](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=301)

## 19.8 供查阅的带标记模型

在做模型结构的替换时，要让提升中选出的 Cartesian 边随总空间一起传递。带标记的单纯集把这些边作为附加数据。

**定义 19.3.** marked simplicial set 是二元组 $(X,E)$，其中 $X$ 是单纯集，$E\subseteq X_1$ 包含所有退化边。若 $C$ 是 quasi-category，则 $C^\natural$ 表示标记所有等价边，$C^\sharp$ 表示标记所有边，$C^\flat$ 表示只标记退化边。

**外部输入定理 19.4.** 对固定 quasi-category $S$，带标记单纯集的切片 $\mathbf{sSet}^{+}_{/S^\sharp}$ 上存在 Cartesian 模型结构。其纤维对象是 Cartesian fibrations $p:X\to S$，标记边恰为 $p$-Cartesian 边。记相对于 $p$ 的这个标记为 $X^\natural_p$。[Lurie, HTT, 命题 3.1.3.7 与命题 3.1.4.1](https://people.math.harvard.edu/~lurie/papers/HTT.pdf)

**外部输入定理 19.6.** 对普通 Grothendieck fibration $p:E\to B$，在 $N(E)$ 中标记所有普通 $p$-Cartesian 态射所对应的边。由例子 19.5 和外部输入定理 19.4，

$$
N(E)^\natural_{N(p)}\to N(B)^\sharp
$$

是 Cartesian 模型结构中的纤维对象。

## 练习

[查看本章题解](SOLUTIONS.md#第十九章)

<div data-mb-exercise="ct-19-1">

**练习 19.1.** 回顾普通 Grothendieck fibration 的 Cartesian lift 定义。

</div>

<div data-mb-exercise="ct-19-2">

**练习 19.2.** 解释为什么 coCartesian fibration 对应协变函子 $S\to\mathcal{Cat}_\infty$。

</div>

<div data-mb-exercise="ct-19-3">

**练习 19.3.** 对普通函子 $F:B^{\operatorname{op}}\to\mathbf{Cat}$，写出其 Grothendieck construction 的对象和态射。

</div>

<div data-mb-exercise="ct-19-4">

**练习 19.4.** 比较第六章的 Kan 延拓点态公式和外部输入定理 19.10。

</div>

<div data-mb-exercise="ct-19-5">

**练习 19.5.** 查阅 HTT 中 Cartesian fibration 的 horn lifting 定义，并与映射空间定义比较。

</div>

<div data-mb-exercise="ct-19-6">

**练习 19.6.** 比较 $C^\natural$、$C^\sharp$ 与 $C^\flat$。

</div>

<div data-mb-exercise="ct-19-7">

**练习 19.7.** 说明 marked simplicial sets 为什么适合记录 Cartesian edges。

</div>

<div data-mb-exercise="ct-19-8">

**练习 19.8.** 在普通 Grothendieck fibration 中解释 Cartesian arrow 的唯一分解性质如何对应映射空间同伦拉回条件。

</div>

<div data-mb-exercise="ct-19-9">

**练习 19.9.** 验证定义 19.A 中的恒等态射确实是复合单位。

</div>

<div data-mb-exercise="ct-19-10">

**练习 19.10.** 在命题 19.B 中，若 $B=[1]$ 且 $F(0)=\mathcal A,F(1)=\mathcal B,F(0\to1)=u:\mathcal B\to\mathcal A$，写出 $\int_BF$ 的对象、纤维和跨纤维态射。

</div>

<div data-mb-exercise="ct-19-11">

**练习 19.11.** 在例子 19.C 中证明 $(0,u b)\to(1,b)$ 满足普通 Cartesian arrow 的唯一分解性质。

</div>

<div data-mb-exercise="ct-19-12">

**练习 19.12.** 对 Cartesian fibration $p:X\to S$，解释为什么 $\alpha^*y$ 只在等价意义下唯一。

</div>

<div data-mb-exercise="ct-19-13">

**练习 19.13.** 在普通 Grothendieck fibration 中证明 Cartesian arrows 的复合仍 Cartesian。

</div>

<div data-mb-exercise="ct-19-14">

**练习 19.14.** 对 $F:[2]^{op}\to\mathbf{Cat}$，写出 $u_{02}=u_{01}u_{12}$ 对对象 $x\in\mathcal C_2$ 的含义。

</div>

<div data-mb-exercise="ct-19-15">

**练习 19.15.** 若 $S=[1]$，用定义 19.G 描述 Cartesian section 的数据。

</div>

<div data-mb-exercise="ct-19-16">

**练习 19.16.** 用外部输入定理 19.H 解释 descent data 为什么可看成某个 Cartesian fibration 的 Cartesian sections。

</div>

<div data-mb-exercise="ct-19-17">

**练习 19.17.** 证明命题 19.12 的反向：纤维范畴中的态射给出覆盖恒等态射的 Grothendieck construction 态射。

</div>

<div data-mb-exercise="ct-19-18">

**练习 19.18.** 对常值函子 $F:B^{op}\to\mathbf{Cat}$，构造 $\int_BF\cong B\times\mathcal A$ 的对象和态射映射。

</div>

<div data-mb-exercise="ct-19-19">

**练习 19.19.** 当 $S=\Delta^0$ 时，用定理 19.H 解释 Cartesian sections 与总空间本身的关系。

</div>
