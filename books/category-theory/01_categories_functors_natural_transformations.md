# 第一章：范畴、函子与自然变换

两个群同态可以接起来，偏序关系也可以沿着 $x\leq y\leq z$ 传递。范畴的公理把这两种复合写成同一形式。随后我们看函子怎样保存复合，以及自然变换怎样让两个函子在同一条态射上相容。从仅有一条非恒等态射的范畴出发，就能把这两层结构画成一个交换方块。

大小问题从一开始便纳入记号。本文采用附录 A 的默认轮廓：对象与总态射在 $\mathcal V$ 层小，每个 Hom 在 $\mathcal U$ 层小；未经额外说明，“小范畴”特指 $\mathcal U$-小范畴。这个区分将在函子范畴和 Yoneda 嵌入中变得不可省略。

## 1.1 范畴的定义

**定义 1.1.** 一个范畴（category）$\mathcal C$ 由以下数据组成：

1. 一个 $\mathcal V$-小对象集 $\operatorname{Ob}(\mathcal C)$。
2. 对任意对象 $X,Y\in\operatorname{Ob}(\mathcal C)$，一个 $\mathcal U$-小集合
   $$
   \mathcal C(X,Y),
   $$
   其元素称为从 $X$ 到 $Y$ 的态射。
3. 对任意 $X,Y,Z\in\operatorname{Ob}(\mathcal C)$，一个复合映射
   $$
   \mathcal C(Y,Z)\times\mathcal C(X,Y)\longrightarrow\mathcal C(X,Z),
   \qquad (g,f)\longmapsto g\circ f.
   $$
4. 对任意对象 $X$，一个恒等态射
   $$
   \operatorname{id}_X\in\mathcal C(X,X).
   $$

这些数据满足以下公理：

- 结合律：若 $f:X\to Y$，$g:Y\to Z$，$h:Z\to W$，则
  $$
  h\circ(g\circ f)=(h\circ g)\circ f.
  $$
- 单位律：若 $f:X\to Y$，则
  $$
  f\circ\operatorname{id}_X=f,\qquad
  \operatorname{id}_Y\circ f=f.
  $$

**约定 1.2.** 若 $f\in\mathcal C(X,Y)$，写作 $f:X\to Y$。定义 1.1 给出的是本书默认的“$\mathcal V$-小且局部 $\mathcal U$-小”范畴。若对象集和总态射集也为 $\mathcal U$-小，才称 $\mathcal C$ 为 $\mathcal U$-小范畴。改变这一大小轮廓时必须重新声明。

**例子 1.3.** 集合范畴 $\mathbf{Set}_{\mathcal U}$ 的对象是 $\mathcal U$-小集合，态射是函数，复合是函数复合，恒等态射是恒等函数。函数复合满足结合律，恒等函数满足单位律，因此这确实是范畴。

**例子 1.4.** 群范畴 $\mathbf{Grp}$ 的对象是底层集合
$\mathcal U$-小的群，态射是群同态。所有这类群的编码组成
$\mathcal V$-小集合，而两个固定群之间的群同态集为 $\mathcal U$-小。若
$f:G\to H$ 与 $g:H\to K$ 是群同态，则 $g\circ f:G\to K$ 仍是群同态，因为

$$
(g\circ f)(xy)=g(f(xy))=g(f(x)f(y))=g(f(x))g(f(y)).
$$

恒等函数是群同态，所以 $\mathbf{Grp}$ 是范畴。

**例子 1.5.** 任意偏序集 $(P,\leq)$ 给出一个范畴 $\mathcal P$。对象是 $P$ 的元素。若 $x\leq y$，则 $\mathcal P(x,y)$ 有唯一元素，否则 $\mathcal P(x,y)=\varnothing$。复合由传递性 $x\leq y\leq z\Rightarrow x\leq z$ 给出，恒等态射由自反性 $x\leq x$ 给出。在每对对象之间至多有一条态射的范畴称为薄范畴（thin category）。也可由预序得到薄范畴，此时允许两个不同对象在两个方向上各有一条态射，因而彼此同构。

本书用 $[1]$ 表示由两点偏序 $0<1$ 得到的范畴，记唯一的非恒等态射为 $s:0\to1$。它会用于计算自然变换和预层。

**例子 1.6.** 任意幺半群 $(M,\cdot,e)$ 给出一个只有一个对象 $*$ 的范畴 $\mathcal C_M$，令

$$
\mathcal C_M(*,*)=M,
$$

复合由 $M$ 的乘法给出，恒等态射为 $e$。结合律和单位律正是幺半群公理。反过来，任意只有一个对象的范畴给出一个幺半群。

## 1.2 反范畴

**定义 1.7.** 给定范畴 $\mathcal C$，其反范畴（opposite category）$\mathcal C^{\operatorname{op}}$ 定义如下：

- $\operatorname{Ob}(\mathcal C^{\operatorname{op}})=\operatorname{Ob}(\mathcal C)$。
- 对任意对象 $X,Y$，
  $$
  \mathcal C^{\operatorname{op}}(X,Y)=\mathcal C(Y,X).
  $$
- 若 $f:X\to Y$ 与 $g:Y\to Z$ 是 $\mathcal C^{\operatorname{op}}$ 中的态射，则它们在 $\mathcal C$ 中分别是 $f:Y\to X$ 与 $g:Z\to Y$，定义
  $$
  g\circ_{\operatorname{op}} f=f\circ_{\mathcal C}g.
  $$
- 恒等态射与 $\mathcal C$ 中相同。

**命题 1.8.** $\mathcal C^{\operatorname{op}}$ 是范畴，且

$$
(\mathcal C^{\operatorname{op}})^{\operatorname{op}}=\mathcal C
$$

作为范畴严格相等，若我们按上述数据定义反范畴。

**证明.** 只需验证结合律和单位律。设在 $\mathcal C^{\operatorname{op}}$ 中有

$$
X\xrightarrow{f}Y\xrightarrow{g}Z\xrightarrow{h}W.
$$

这些态射在 $\mathcal C$ 中分别是

$$
Y\xrightarrow{f}X,\qquad Z\xrightarrow{g}Y,\qquad W\xrightarrow{h}Z.
$$

于是

$$
h\circ_{\operatorname{op}}(g\circ_{\operatorname{op}}f)
=(g\circ_{\operatorname{op}}f)\circ_{\mathcal C}h
=(f\circ_{\mathcal C}g)\circ_{\mathcal C}h,
$$

而

$$
(h\circ_{\operatorname{op}}g)\circ_{\operatorname{op}}f
=f\circ_{\mathcal C}(g\circ_{\mathcal C}h).
$$

二者由 $\mathcal C$ 中复合的结合律相等。单位律同理由 $\mathcal C$ 中的单位律得到。再次取反会把 Hom 的方向改回，复合次序也改回，因此得到原范畴。$\square$

## 1.3 函子

**定义 1.9.** 设 $\mathcal C,\mathcal D$ 为范畴。一个函子（functor）

$$
F:\mathcal C\to\mathcal D
$$

由以下数据组成：

1. 对每个对象 $X\in\mathcal C$，给出对象 $F(X)\in\mathcal D$。
2. 对每个态射 $f:X\to Y$，给出态射
   $$
   F(f):F(X)\to F(Y).
   $$

这些数据满足：

- $F(\operatorname{id}_X)=\operatorname{id}_{F(X)}$。
- 若 $X\xrightarrow{f}Y\xrightarrow{g}Z$，则
  $$
  F(g\circ f)=F(g)\circ F(f).
  $$

**定义 1.10.** 从 $\mathcal C$ 到 $\mathcal D$ 的反变函子（contravariant functor）是函子

$$
\mathcal C^{\operatorname{op}}\to\mathcal D.
$$

等价地，它把态射 $f:X\to Y$ 送到 $F(f):F(Y)\to F(X)$，并满足反向的复合公式

$$
F(g\circ f)=F(f)\circ F(g).
$$

**例子 1.11.** 忘却函子

$$
U:\mathbf{Grp}\to\mathbf{Set}_{\mathcal U}
$$

把群送到底层集合，把群同态送到底层函数。它保持恒等态射和复合，因此是函子。

**例子 1.12.** 对固定范畴 $\mathcal C$ 和对象 $A\in\mathcal C$，若 $\mathcal C$ 局部小，则

$$
\mathcal C(A,-):\mathcal C\to\mathbf{Set}_{\mathcal U}
$$

是协变函子：对象 $X$ 被送到集合 $\mathcal C(A,X)$；态射 $f:X\to Y$ 给出函数

$$
\mathcal C(A,f):\mathcal C(A,X)\to\mathcal C(A,Y),
\qquad u\mapsto f\circ u.
$$

恒等态射和复合保持性分别来自范畴的单位律和结合律。

**例子 1.13.** 同样，对固定对象 $A$，

$$
\mathcal C(-,A):\mathcal C^{\operatorname{op}}\to\mathbf{Set}_{\mathcal U}
$$

是反变函子。态射 $f:X\to Y$ 在原范畴中给出函数

$$
\mathcal C(Y,A)\to\mathcal C(X,A),
\qquad v\mapsto v\circ f.
$$

## 1.4 自然变换

**定义 1.14.** 设 $F,G:\mathcal C\to\mathcal D$ 是函子。一个自然变换（natural transformation）

$$
\alpha:F\Rightarrow G
$$

是对每个对象 $X\in\mathcal C$ 给出态射

$$
\alpha_X:F(X)\to G(X)
$$

使得对每个态射 $f:X\to Y$，下列等式在 $\mathcal D$ 中成立：

$$
G(f)\circ\alpha_X=\alpha_Y\circ F(f).
$$

这称为自然性条件。等价地，下图交换：

$$
\begin{matrix}
F(X)&\xrightarrow{F(f)}&F(Y)\\
\downarrow{\alpha_X}&&\downarrow{\alpha_Y}\\
G(X)&\xrightarrow{G(f)}&G(Y).
\end{matrix}
$$

若 $F,G:\mathcal C^{\operatorname{op}}\to\mathcal D$ 是反变函子，同一个定义必须在 $\mathcal C^{\operatorname{op}}$ 中读取。因而对原范畴中的 $f:X\to Y$，分量类型和自然性等式是

$$
F(f):F(Y)\to F(X),\qquad G(f):G(Y)\to G(X),
$$

$$
G(f)\circ\alpha_Y=\alpha_X\circ F(f).
$$

协变式 $G(f)\alpha_X=\alpha_YF(f)$ 与反变式不能互换；每次写自然性方块前应先检查 $f$ 在源范畴中的方向。

在 $[1]$ 上，集合值函子 $F$ 只需给出两个集合和一个函数 $F(s):F(0)\to F(1)$。对两个这样的函子 $F,G$，自然变换就是两个函数 $\alpha_0,\alpha_1$，满足上图在 $f=s$ 处的交换条件。若函子从 $[1]^{\operatorname{op}}$ 出发，唯一需要检查的相容式是 $G(s)\alpha_1=\alpha_0 F(s)$。这正是第二章计算单箭头预层时用到的条件。

**例子 1.15.** 固定 $\mathcal U$-小域 $k$，设
$\mathbf{Vect}_k$ 为底层集合 $\mathcal U$-小的 $k$-向量空间范畴。双对偶给出函子

$$
(-)^{**}:\mathbf{Vect}_k\to\mathbf{Vect}_k.
$$

对每个向量空间 $V$，定义

$$
\eta_V:V\to V^{**},\qquad
\eta_V(v)(\lambda)=\lambda(v)
$$

其中 $\lambda\in V^*$。若 $f:V\to W$ 是线性映射，则自然性要求

$$
f^{**}\circ\eta_V=\eta_W\circ f.
$$

对 $v\in V$ 和 $\mu\in W^*$ 计算：

$$
\bigl(f^{**}(\eta_V(v))\bigr)(\mu)=\eta_V(v)(\mu\circ f)=\mu(f(v)),
$$

而

$$
\eta_W(f(v))(\mu)=\mu(f(v)).
$$

两者相等，因此 $\eta:\operatorname{id}\Rightarrow(-)^{**}$ 是自然变换。

**定义 1.16.** 若 $\alpha:F\Rightarrow G$ 与 $\beta:G\Rightarrow H$ 是自然变换，则其纵向复合（vertical composition）$\beta\alpha:F\Rightarrow H$ 定义为

$$
(\beta\alpha)_X=\beta_X\circ\alpha_X.
$$

**命题 1.17.** 纵向复合后的族 $\beta\alpha$ 是自然变换。

**证明.** 对任意 $f:X\to Y$，由 $\alpha$ 的自然性有

$$
G(f)\circ\alpha_X=\alpha_Y\circ F(f),
$$

由 $\beta$ 的自然性有

$$
H(f)\circ\beta_X=\beta_Y\circ G(f).
$$

于是

$$
H(f)\circ(\beta_X\circ\alpha_X)
=(H(f)\circ\beta_X)\circ\alpha_X
=(\beta_Y\circ G(f))\circ\alpha_X
=\beta_Y\circ(G(f)\circ\alpha_X)
=\beta_Y\circ(\alpha_Y\circ F(f))
=(\beta_Y\circ\alpha_Y)\circ F(f).
$$

这正是 $\beta\alpha$ 的自然性。$\square$

**定义 1.18.** 若 $F,G:\mathcal C\to\mathcal D$ 是函子，所有自然变换 $F\Rightarrow G$ 的集合记为

$$
\operatorname{Nat}(F,G).
$$

若 $\mathcal C$ 为 $\mathcal U$-小且 $\mathcal D$ 局部 $\mathcal U$-小，则命题 A.6 保证 $\operatorname{Nat}(F,G)$ 为 $\mathcal U$-小，函子和自然变换组成函子范畴

$$
\operatorname{Fun}(\mathcal C,\mathcal D).
$$

其对象是函子 $\mathcal C\to\mathcal D$，态射是自然变换，复合为纵向复合。

若 $\mathcal C$ 仅在 $\mathcal V$ 层小，则 $\operatorname{Nat}(F,G)$ 一般只保证为 $\mathcal V$-小；此时 $\operatorname{Fun}(\mathcal C,\mathcal D)$ 只能自动视为局部 $\mathcal V$-小。符号 $\operatorname{Nat}$ 本身不隐藏这一层级变化。

## 1.5 同构、忠实、完全与本质满

态射 $f:X\to Y$ 若可左消去，即 $fu=fv$ 蕴含 $u=v$，称为单态射（monomorphism）。若可右消去，即 $uf=vf$ 蕴含 $u=v$，称为满态射（epimorphism）。两种消去律都对所有具有相应源和靶的平行态射 $u,v$ 量化。

**定义 1.19.** 范畴 $\mathcal C$ 中的态射 $f:X\to Y$ 称为同构，若存在态射 $g:Y\to X$ 使得

$$
g\circ f=\operatorname{id}_X,\qquad
f\circ g=\operatorname{id}_Y.
$$

此时 $g$ 称为 $f$ 的逆，记作 $f^{-1}$。

**命题 1.20.** 同构的逆唯一。

**证明.** 设 $g,h:Y\to X$ 都是 $f:X\to Y$ 的逆。则

$$
g=g\circ\operatorname{id}_Y
=g\circ(f\circ h)
=(g\circ f)\circ h
=\operatorname{id}_X\circ h
=h.
$$

所以逆唯一。$\square$

**定义 1.21.** 设 $F:\mathcal C\to\mathcal D$ 为函子。

- $F$ 称为忠实（faithful），若对任意 $X,Y\in\mathcal C$，函数
  $$
  F_{X,Y}:\mathcal C(X,Y)\to\mathcal D(FX,FY)
  $$
  是单射。
- $F$ 称为完全（full），若每个 $F_{X,Y}$ 是满射。
- $F$ 称为完全忠实（fully faithful），若每个 $F_{X,Y}$ 是双射。
- $F$ 称为本质满（essentially surjective），若对任意 $D\in\mathcal D$，存在 $C\in\mathcal C$ 和同构 $F(C)\cong D$。

子范畴由所选对象和它们之间所选的态射组成，要求包含这些对象的恒等态射并对复合封闭。若在所选对象之间保留环境范畴中的全部态射，则称为全子范畴（full subcategory），此时包含函子完全忠实。$F$ 的本质像是由与某个 $F(C)$ 同构的对象组成的全子范畴。

**例子 1.22.** 包含函子

$$
\mathbf{Ab}\hookrightarrow\mathbf{Grp}
$$

是完全忠实的，因为在两个固定的阿贝尔群之间，它在群同态集合上是恒等映射。非阿贝尔群不在该函子的本质像中。

## 1.6 范畴等价

**定义 1.23.** 函子 $F:\mathcal C\to\mathcal D$ 称为范畴等价（equivalence of categories），若 $F$ 完全忠实且本质满。两个范畴 $\mathcal C,\mathcal D$ 称为等价，若存在一个范畴等价 $F:\mathcal C\to\mathcal D$。

此定义把“同一个数学结构的不同呈现”拆成两个可检查条件：完全忠实说明 $F$ 不改变任意两个对象之间的态射集合；本质满说明 $\mathcal D$ 中每个对象都与某个 $F(C)$ 同构。

**定理 1.24（等价的拟逆判别）.** 设 $F:\mathcal C\to\mathcal D$。考虑以下条件：

1. $F$ 完全忠实且本质满；
2. 存在函子 $G:\mathcal D\to\mathcal C$ 以及自然同构
   $$
   \varepsilon:FG\xRightarrow{\cong}\operatorname{id}_{\mathcal D},
   \qquad
   \eta:\operatorname{id}_{\mathcal C}\xRightarrow{\cong}GF.
   $$

条件 2 总推出条件 1，不需要选择公理。反过来，在附录 A 的默认大小口径和 $\mathcal V$-小选择公理下，条件 1 推出条件 2。因此两种范畴等价的表述在本书的元理论中等价。

**证明.** 先设条件 1 成立。对 $\mathcal V$-小集合 $\operatorname{Ob}(\mathcal D)$ 使用选择：为每个 $D\in\mathcal D$ 选择对象 $G(D)\in\mathcal C$ 和同构

$$
\varepsilon_D:F(GD)\xrightarrow{\cong}D.
$$

对态射 $u:D\to D'$，完全忠实性给出唯一态射

$$
G(u):G(D)\to G(D')
$$

使得

$$
F(G(u))=\varepsilon_{D'}^{-1}\circ u\circ\varepsilon_D.
$$

由定义，

$$
F(G(\operatorname{id}_D))
=\varepsilon_D^{-1}\varepsilon_D
=\operatorname{id}_{F(GD)};
$$

$F$ 忠实，故 $G(\operatorname{id}_D)=\operatorname{id}_{G(D)}$。若 $D\xrightarrow{u}D'\xrightarrow{v}D''$，则

$$
\begin{aligned}
F(G(v)G(u))
&=\varepsilon_{D''}^{-1}v\varepsilon_{D'}
  \varepsilon_{D'}^{-1}u\varepsilon_D\\
&=\varepsilon_{D''}^{-1}vu\varepsilon_D
=F(G(vu)).
\end{aligned}
$$

再次由忠实性，$G(v)G(u)=G(vu)$，所以 $G$ 是函子。定义等式重排为

$$
u\varepsilon_D=\varepsilon_{D'}F(G(u)),
$$

这正是 $\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}$ 的自然性。

对 $C\in\mathcal C$，完全性给出唯一态射

$$
\eta_C:C\to GF C,\qquad
F(\eta_C)=\varepsilon_{FC}^{-1}.
$$

同理存在 $\xi_C:GF C\to C$ 满足 $F(\xi_C)=\varepsilon_{FC}$。于是

$$
F(\xi_C\eta_C)=\operatorname{id}_{FC},
\qquad
F(\eta_C\xi_C)=\operatorname{id}_{FGFC}.
$$

$F$ 忠实，故 $\xi_C\eta_C=\operatorname{id}_C$ 且
$\eta_C\xi_C=\operatorname{id}_{GFC}$；所以 $\eta_C$ 可逆。若
$f:C\to C'$，则

$$
\begin{aligned}
F(GF(f)\eta_C)
&=F(GF(f))\varepsilon_{FC}^{-1}\\
&=\varepsilon_{FC'}^{-1}F(f)\varepsilon_{FC}\varepsilon_{FC}^{-1}\\
&=\varepsilon_{FC'}^{-1}F(f)
=F(\eta_{C'}f).
\end{aligned}
$$

由 $F$ 忠实，$GF(f)\eta_C=\eta_{C'}f$。故
$\eta:\operatorname{id}_{\mathcal C}\Rightarrow GF$ 是自然同构，条件 1 推出条件 2。

现在设条件 2 成立。对每个 $D\in\mathcal D$，同构
$\varepsilon_D:F(GD)\to D$ 说明 $F$ 本质满。若
$f,g:X\rightrightarrows Y$ 且 $F(f)=F(g)$，则由 $\eta$ 的自然性，

$$
\eta_Yf=GF(f)\eta_X=GF(g)\eta_X=\eta_Yg.
$$

消去可逆的 $\eta_Y$ 得 $f=g$，所以 $F$ 忠实。

还需证明完全性。先证 $G$ 忠实：若
$a,b:D\rightrightarrows D'$ 且 $G(a)=G(b)$，则由 $\varepsilon$ 的自然性，

$$
a\varepsilon_D=\varepsilon_{D'}FG(a)
=\varepsilon_{D'}FG(b)=b\varepsilon_D.
$$

消去可逆的 $\varepsilon_D$ 得 $a=b$。给定
$h:FX\to FY$，定义

$$
f=\eta_Y^{-1}\circ G(h)\circ\eta_X:X\to Y.
$$

$\eta$ 对 $f$ 的自然性给出

$$
GF(f)\eta_X=\eta_Yf=G(h)\eta_X.
$$

消去 $\eta_X$ 后有 $G(F(f))=G(h)$；由 $G$ 忠实，
$F(f)=h$。所以 $F$ 完全，条件 2 推出条件 1。$\square$

**注 1.25.** 选择只用于从条件 1 构造 $G$ 的对象值与同构 $\varepsilon_D$。从拟逆数据验证完全忠实和本质满不使用选择。

证明中按 $F(\eta_C)=\varepsilon_{FC}^{-1}$ 构造的 $\eta$ 与 $\varepsilon$ 满足第四章定理 4.4 的三角恒等式。第一式由该构造直接得到。对第二式，把 $u=\varepsilon_D$ 代入 $F(G(u))$ 的公式，得到 $F(G(\varepsilon_D))=\varepsilon_{FGD}$，它与 $F(\eta_{GD})$ 互逆，因而由 $F$ 的忠实性得到 $G(\varepsilon_D)\eta_{GD}=\operatorname{id}_{GD}$。这说明普通范畴中的等价可以组织成伴随等价。第四章命题 4.8 给出伴随结构相容的唯一性，第十五章讨论一般双范畴情形。

## 1.7 骨架与边界例子

**定义 1.26.** 范畴 $\mathcal C$ 的一个骨架（skeleton）是全子范畴 $\mathcal S\subseteq\mathcal C$，使得：

1. $\mathcal C$ 中每个对象都同构于 $\mathcal S$ 中某个对象；
2. $\mathcal S$ 中任意两个不同对象在 $\mathcal C$ 中不同构。

**命题 1.27.** 若 $\mathcal S$ 是 $\mathcal C$ 的骨架，则包含函子

$$
I:\mathcal S\hookrightarrow\mathcal C
$$

是范畴等价。

**证明.** 因为 $\mathcal S$ 是全子范畴，任意 $A,B\in\mathcal S$ 上的 Hom 映射

$$
\mathcal S(A,B)\to\mathcal C(IA,IB)
$$

是恒等双射，所以 $I$ 完全忠实。又由骨架定义，任意 $C\in\mathcal C$ 都同构于某个 $I(S)$，故 $I$ 本质满。因此 $I$ 是范畴等价。$\square$

**例子 1.28.** 有限集范畴 $\mathbf{FinSet}$ 的一个骨架由集合

$$
\{0,\dots,n-1\},\qquad n\ge 0
$$

组成。每个有限集同构于唯一基数的标准有限集。因此该骨架等价于 $\mathbf{FinSet}$，但通常不严格等于 $\mathbf{FinSet}$。

**例子 1.29（边界条件）.** 忠实、完全和本质满三个条件中的任一个都不能由另外两个推出。以下用 $BG$ 表示把群 $G$ 视为幺半群后所得的单对象范畴。

1. 包含 $\mathbf{Ab}\hookrightarrow\mathbf{Grp}$ 完全忠实但非本质满。
2. 从单对象群范畴 $BG$ 到终范畴 $*$ 的唯一函子完全且本质满。若 $G$ 非平凡，则它在唯一的 Hom 集上把全部元素送到同一个恒等态射，故不忠实。
3. 从离散单对象范畴 $*$ 到单对象群范畴 $BG$ 的唯一函子本质满且忠实。若 $G$ 非平凡，则它不完全，因为
   $$
   *(*,*)=\{\operatorname{id}\}\to BG(*,*)=G
   $$
   不是满射。

这些例子说明范畴等价必须同时控制对象和 Hom 集：只控制对象不够，只控制态射也不够。

**命题 1.30.** 若 $F:\mathcal C\to\mathcal D$ 是范畴等价，则 $F$ 反映同构：若 $F(f)$ 是 $\mathcal D$ 中同构，则 $f$ 是 $\mathcal C$ 中同构。

**证明.** 设 $f:X\to Y$ 且 $F(f)$ 有逆 $u:FY\to FX$。由于 $F$ 完全，存在 $g:Y\to X$ 使 $F(g)=u$。于是

$$
F(gf)=F(g)F(f)=uF(f)=\operatorname{id}_{FX}=F(\operatorname{id}_X),
$$

由 $F$ 忠实得 $gf=\operatorname{id}_X$。同理

$$
F(fg)=F(f)u=\operatorname{id}_{FY}=F(\operatorname{id}_Y),
$$

故 $fg=\operatorname{id}_Y$。所以 $f$ 是同构。$\square$

例子 1.12、1.13 中的 Hom 函子让测试对象映入 $A$，或让 $A$ 映到测试对象。第二章用自然变换比较这些函子，并由此写出对象的泛性质。

## 练习

[查看本章题解](SOLUTIONS.md#第一章)

<div data-mb-exercise="ct-1-1">

**练习 1.1.** 验证环和环同态构成范畴。明确说明你采用的环是否要求有单位，以及环同态是否保持单位。

</div>

<div data-mb-exercise="ct-1-2">

**练习 1.2.** 设 $M$ 为幺半群。证明由 $M$ 构成的单对象范畴 $\mathcal C_M$ 中的同构态射正好是 $M$ 中的可逆元素。

</div>

<div data-mb-exercise="ct-1-3">

**练习 1.3.** 设 $(P,\leq)$ 是偏序集。证明其对应薄范畴中的两个对象同构当且仅当它们在偏序集中相等。

</div>

<div data-mb-exercise="ct-1-4">

**练习 1.4.** 对固定对象 $A\in\mathcal C$，详细验证 $\mathcal C(A,-)$ 是函子。

</div>

<div data-mb-exercise="ct-1-5">

**练习 1.5.** 设 $F,G,H:\mathcal C\to\mathcal D$，$\alpha:F\Rightarrow G$，$\beta:G\Rightarrow H$。验证纵向复合满足结合律，并说明恒等自然变换是什么。

</div>

<div data-mb-exercise="ct-1-6">

**练习 1.6.** 给出一个完全忠实但非本质满的函子。

</div>

<div data-mb-exercise="ct-1-7">

**练习 1.7.** 证明若 $F:\mathcal C\to\mathcal D$ 与 $G:\mathcal D\to\mathcal E$ 都完全忠实，则 $GF$ 完全忠实。

</div>

<div data-mb-exercise="ct-1-8">

**练习 1.8.** 构造一个范畴等价但不是范畴同构的例子，并指出它为什么不可能是严格同构。

</div>

<div data-mb-exercise="ct-1-9">

**练习 1.9.** 证明任意范畴若存在骨架，则该骨架在等价意义下唯一。

</div>

<div data-mb-exercise="ct-1-10">

**练习 1.10.** 证明完全忠实函子反映同构。

</div>

<div data-mb-exercise="ct-1-11">

**练习 1.11.** 给出一个本质满但不忠实的函子。

</div>

<div data-mb-exercise="ct-1-12">

**练习 1.12.** 设 $G$ 为非平凡群。把单对象群范畴 $BG$ 与终范畴 $*$ 比较，说明唯一函子 $BG\to *$ 是否完全、忠实、本质满。

</div>
