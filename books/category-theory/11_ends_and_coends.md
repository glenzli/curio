# 第十一章：end、coend 与 Fubini 定理

写一个自然变换，要先给出各个对象处的分量，再对每条态射检查等式。end 把这两步写成积与等化子。coend 把箭头改向，在余积上施加由态射产生的等价关系。章末会在第八章的奇偶度数范畴上计算一个 coend，供第九章构造 Day 卷积。读到商公式时，可以先在单箭头范畴上逐项写出那条非恒等箭头施加的关系，再对照相应的等化子。

## 11.1 Dinatural 变换

**定义 11.1.** 设 $H:\mathcal C^{\operatorname{op}}\times\mathcal C\to\mathcal D$。从对象 $E\in\mathcal D$ 到 $H$ 的楔（wedge）是一族态射

$$
\omega_C:E\to H(C,C)
$$

使得对任意 $f:C\to C'$，下列两个态射相等。这是从固定对象出发的 dinatural 条件。

$$
E\xrightarrow{\omega_C}H(C,C)\xrightarrow{H(C,f)}H(C,C')
$$

和

$$
E\xrightarrow{\omega_{C'}}H(C',C')\xrightarrow{H(f,C')}H(C,C').
$$

## 11.2 end

**定义 11.2.** $H$ 的 end 是对象

$$
\int_C H(C,C)
$$

连同 dinatural 变换

$$
\pi_C:\int_C H(C,C)\to H(C,C)
$$

其对任意 dinatural 变换 $E\to H$ 是终的。

**命题 11.3.** 若 $\mathcal D$ 有相应积和等化子，则

$$
\int_C H(C,C)
$$

可由等化子计算：

$$
\int_C H(C,C)\to
\prod_C H(C,C)
\rightrightarrows
\prod_{f:C\to C'}H(C,C').
$$

两箭头分别由 $H(C,f)$ 与 $H(f,C')$ 给出。

**证明.** 一个态射 $E\to\prod_C H(C,C)$ 等价于族 $\omega_C:E\to H(C,C)$。它落入等化子当且仅当对每个 $f:C\to C'$，两条到 $H(C,C')$ 的复合相等，这正是 dinatural 条件。由等化子的泛性质得到 end 的终性。$\square$

## 11.3 coend

**定义 11.4.** $H$ 的 coend 是对象

$$
\int^C H(C,C)
$$

连同 dinatural 余变换

$$
\iota_C:H(C,C)\to\int^C H(C,C)
$$

其对任意余楔（cowedge）$H\to E$ 是始的。一族 $q_C:H(C,C)\to E$ 是余楔，若对每个 $f:C\to C'$ 都满足下列对偶的 dinatural 条件。

$$
q_C\circ H(f,C)=q_{C'}\circ H(C',f):H(C',C)\to E.
$$

**命题 11.5.** 若 $\mathcal D$ 有相应余积和余等化子，则 coend 可由余等化子计算：

$$
\coprod_{f:C\to C'}H(C',C)
\rightrightarrows
\coprod_C H(C,C)
\to
\int^C H(C,C).
$$

两箭头分别由 $H(f,C)$ 与 $H(C',f)$ 给出。

**证明.** 对命题 11.3 对偶化。$\square$

## 11.4 自然变换的 end 公式

**命题 11.6.** 设 $F,G:\mathcal C\to\mathcal D$，其中 $\mathcal C$ 为 $\mathcal U$-小范畴，$\mathcal D$ 局部 $\mathcal U$-小。则在 $\mathbf{Set}_{\mathcal U}$ 中有

$$
\operatorname{Nat}(F,G)\cong
\int_{C\in\mathcal C}\mathcal D(F C,G C).
$$

若 $\mathcal C$ 仅在 $\mathcal V$ 层小，同一公式在 $\mathbf{Set}_{\mathcal V}$ 中成立，即将右端的各个 Hom 集视为 $\mathcal V$-小集合后取 end。

**证明.** 右边的 end 是集合

$$
\prod_C\mathcal D(F C,G C)
$$

中满足对每个 $f:C\to C'$，

$$
G(f)\circ\alpha_C=\alpha_{C'}\circ F(f)
$$

的族。该条件正是自然变换条件。$\square$

## 11.5 co-Yoneda

**定理 11.7（co-Yoneda）.** 设 $\mathcal C$ 是 $\mathcal U$-小范畴。对预层 $P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}$，存在自然同构

$$
\int^{C\in\mathcal C}P(C)\times\mathcal C(-,C)\cong P.
$$

**证明.** 在对象 $A$ 处，左边为

$$
\int^C P(C)\times\mathcal C(A,C).
$$

由 coend 的余等化子描述，它是所有三元组 $(C,x,f:A\to C)$ 的集合按关系

$$
(C,P(u)(y),f)\sim(D,y,u\circ f)
$$

商掉。映射到 $P(A)$ 定义为

$$
(C,x,f)\longmapsto P(f)(x).
$$

若 $(C,P(u)(y),f)\sim(D,y,u f)$，则

$$
P(f)(P(u)(y))=P(u f)(y),
$$

因为 $P$ 反变。所以映射与 coend 关系相容。

设 $\Psi_A$ 为上述映射，$\Gamma_A:P(A)\to\int^C P(C)\times\mathcal C(A,C)$ 为

$$
a\mapsto[A,a,\operatorname{id}_A].
$$

则

$$
\Psi_A\Gamma_A(a)=P(\operatorname{id}_A)(a)=a.
$$

另一方面，对任意代表 $(C,x,f:A\to C)$，在 coend 关系中取 $u=f$、$D=C$、$y=x$，得到

$$
[C,x,f]=[A,P(f)(x),\operatorname{id}_A]=\Gamma_A(\Psi_A[C,x,f]).
$$

故 $\Gamma_A\Psi_A=\operatorname{id}$。因此 $\Psi_A$ 是双射。

若 $v:A'\to A$，左边预层的限制把 $[C,x,f]$ 送到 $[C,x,fv]$，而右边 $P(v)$ 把 $P(f)(x)$ 送到 $P(v)P(f)(x)=P(fv)(x)$。若 $\sigma:P\Rightarrow P'$，左边将代表中的 $x$ 替换为 $\sigma_C(x)$。由 $\sigma_A P(f)=P'(f)\sigma_C$，所得 $P'(f)(\sigma_C(x))$ 等于先应用 $\Psi_A$ 再应用 $\sigma_A$。这给出对 $A$ 与 $P$ 的自然性。$\square$

## 11.6 集合值 coend 的商公式与 Yoneda 技巧

**命题 11.8（集合值 coend 的商公式）.** 设 $\mathcal C$ 为小范畴，$H:\mathcal C^{\operatorname{op}}\times\mathcal C\to\mathbf{Set}$。则 coend

$$
\int^C H(C,C)
$$

可描述为集合

$$
\coprod_C H(C,C)
$$

关于下列关系生成的等价关系之商：对每个 $f:C\to C'$ 与每个 $x\in H(C',C)$，

$$
H(f,C)(x)\sim H(C',f)(x).
$$

**证明.** 命题 11.5 给出余等化子

$$
\coprod_{f:C\to C'}H(C',C)
\rightrightarrows
\coprod_C H(C,C)
\to
\int^C H(C,C).
$$

在 $\mathbf{Set}$ 中，余等化子正是把目标集合按两箭头像相等所生成的等价关系商掉。代入两箭头的定义即得。$\square$

**命题 11.9（coend 形式的 Yoneda）.** 设 $\mathcal C$ 小。对协变函子 $F:\mathcal C\to\mathbf{Set}$ 和对象 $A\in\mathcal C$，有自然同构

$$
\int^{C\in\mathcal C}\mathcal C(C,A)\times F(C)\cong F(A).
$$

对反变函子 $P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}$，有自然同构

$$
\int^{C\in\mathcal C}P(C)\times\mathcal C(A,C)\cong P(A).
$$

**证明.** 第一式与定理 11.7 对偶；也可直接把代表 $(C,f:C\to A,x\in F(C))$ 送到 $F(f)(x)$。第二式正是定理 11.7 在对象 $A$ 处的公式。$\square$

**命题 11.10（end 形式的 Yoneda）.** 设 $\mathcal C$ 小。对协变函子 $F:\mathcal C\to\mathbf{Set}$ 有自然同构

$$
\int_{C\in\mathcal C}\mathbf{Set}(\mathcal C(A,C),F(C))\cong F(A).
$$

对反变函子 $P:\mathcal C^{\operatorname{op}}\to\mathbf{Set}$ 有自然同构

$$
\int_{C\in\mathcal C}\mathbf{Set}(\mathcal C(C,A),P(C))\cong P(A).
$$

**证明.** 第一式左边由命题 11.6 识别为

$$
\operatorname{Nat}(\mathcal C(A,-),F),
$$

再由协变 Yoneda 引理同构于 $F(A)$。第二式同理，是反变 Yoneda 引理。$\square$

**例子 11.11（幺半群范畴的 coend 关系）.** 设 $M$ 为幺半群，视为一对象范畴。函子 $H:M^{\operatorname{op}}\times M\to\mathbf{Set}$ 等价于集合 $S=H(*,*)$ 上相容的左右 $M$-作用。其 coend 是 $S$ 对关系

$$
x\cdot m\sim m\cdot x
$$

生成的商集合。这里左右作用分别来自 $H$ 的两个变量；该例把 coend 理解为“把左右作用强制相等”的商。

**例子 11.12（存在性边界）.** 令 $\mathcal C$ 为无限离散小范畴，$H:\mathcal C^{\operatorname{op}}\times\mathcal C\to\mathbf{FinSet}$ 为常值于二元集 $2$ 的函子。若 end $E$ 存在，其泛性质要求 $\mathbf{FinSet}(1,E)\cong\prod_C\mathbf{FinSet}(1,2)$。右边无限，左边有限，矛盾。若 coend $Q$ 存在，其泛性质要求 $\mathbf{FinSet}(Q,2)\cong\prod_C\mathbf{FinSet}(2,2)$。右边仍无限，左边仍有限。因此这两个对象都无法在 $\mathbf{FinSet}$ 中表示相应的泛性质。

## 11.7 Fubini 定理

**定理 11.13（同类 end 与 coend 的 Fubini 公式）.** 设 $H:\mathcal C^{\operatorname{op}}\times\mathcal D^{\operatorname{op}}\times\mathcal C\times\mathcal D\to\mathcal E$。若对每个 $c,c'$，内层 end $\int_d H(c,d,c',d)$ 存在，则按 $c$ 取的外层 end 与按 $(c,d)$ 取的联合 end 同时存在，且其间有相容于所有分量的典范同构。

$$
\int_c\int_d H(c,d,c,d)
\cong
\int_{(c,d)}H(c,d,c,d).
$$

交换 $c,d$ 的角色或将所有 end 换成 coend，也有相应的公式。

**证明.** 固定测试对象 $T\in\mathcal E$。向内层 end 的态射等价于随 $d$ 楔相容的态射族 $T\to H(c,d,c',d)$。内层 end 的泛性质使它关于 $(c,c')$ 函子化，因为 $c,c'$ 的态射诱导相应 $d$-楔之间的复合。再要求对 $c$ 的楔相容，得到一族 $T\to H(c,d,c,d)$，分别对 $c$ 和 $d$ 满足定义 11.1。联合 end 的楔条件推出这两个条件，分别取积范畴中第二或第一分量为恒等态射即可。反过来，每条 $(f,g):(c,d)\to(c',d')$ 分解为 $(f,\operatorname{id}_d)$ 与 $(\operatorname{id}_{c'},g)$ 的复合。先用 $c$ 方向、再用 $d$ 方向的楔等式，并交换 $H$ 在不同变量上的作用，便得到 $(f,g)$ 的楔等式。两种泛性质因此表示同一族数据。coend 的证明是楔与余楔的对偶。$\square$

## 11.8 奇偶分次的 coend

**例子 11.14.** 取第八章例子 8.3 的离散奇偶度数范畴 $\mathcal G$，以及两族集合 $(P_i)_{i\in G}$、$(Q_j)_{j\in G}$。固定 $d\in G$，在 $\mathcal G\times\mathcal G$ 上取集合值 coend，令其对角分量为

$$
P_i\times Q_j\times \mathcal G(d,i+j).
$$

这确实给出了 coend 所需的图形。若要写出非对角值，可在 $\bigl((i',j'),(i,j)\bigr)$ 处取 $P_{i'}\times Q_{j'}\times\mathcal G(d,i+j)$，相应的积范畴也是离散的。由命题 11.8，余并中的关系全部来自恒等态射，每项只与自身识别。若 $i+j=d$，Hom 集恰有一个元素，其他情况下为空。于是

$$
\int^{i,j\in\mathcal G}P_i\times Q_j\times \mathcal G(d,i+j)
\cong \coprod_{i+j=d}P_i\times Q_j.
$$

当 $d=0$ 时，保留 $(0,0),(1,1)$ 两项。当 $d=1$ 时，保留 $(0,1),(1,0)$ 两项。两个同样的元素对若来自不同项，仍带着各自的余并标签。这个计算会成为第九章的奇偶分次张量。

同一个两对象离散范畴也给出了混合 Fubini 的边界。若在两个指标上取常值单点的图形，先取 coend 再取 end，所得集合有 $2^2=4$ 个元素。先取 end 再取 coend，则有 $2$ 个元素。定理 11.13 的两层都取同一种泛构造。

## 练习

[查看本章题解](SOLUTIONS.md#第十一章)

<div data-mb-exercise="ct-11-1">

**练习 11.1.** 展开命题 11.5 的两个余等化子箭头。

</div>

<div data-mb-exercise="ct-11-2">

**练习 11.2.** 对 $\mathcal C$ 为离散小范畴的情形，计算 end 和 coend。

</div>

<div data-mb-exercise="ct-11-3">

**练习 11.3.** 用命题 11.6 重新证明自然变换的纵向复合逐点定义。

</div>

<div data-mb-exercise="ct-11-4">

**练习 11.4.** 完成 co-Yoneda 定理中逆映射良定义的证明。

</div>

<div data-mb-exercise="ct-11-5">

**练习 11.5.** 使用 co-Yoneda 证明预层密度定理。

</div>

<div data-mb-exercise="ct-11-6">

**练习 11.6.** 证明命题 11.8 中的商关系确实给出 coend 的泛性质。

</div>

<div data-mb-exercise="ct-11-7">

**练习 11.7.** 设 $\mathcal C$ 为无限离散小范畴。计算常值二元集合图形在 $\mathbf{Set}$ 中的 end 和 coend。分别给出一个有限测试对象，说明相同的泛性质也无法在 $\mathbf{FinSet}$ 中由其他对象满足。

</div>

<div data-mb-exercise="ct-11-8">

**练习 11.8.** 用命题 11.6 和 Yoneda 引理证明命题 11.10 的反变版本。

</div>

<div data-mb-exercise="ct-11-9">

**练习 11.9.** 对协变函子 $F:\mathcal C\to\mathbf{Set}$，直接构造同构 $\int^C\mathcal C(C,A)\times F(C)\cong F(A)$ 的逆映射。

</div>

<div data-mb-exercise="ct-11-10">

**练习 11.10.** 对一对象幺半群范畴，写出命题 11.8 中两个余等化子箭头对应的左右作用。

</div>

<div data-mb-exercise="ct-11-11">

**练习 11.11.** 当 $\mathcal C,\mathcal D$ 均为有限离散范畴时，直接验证同类 coend 的 Fubini 同构。

</div>
