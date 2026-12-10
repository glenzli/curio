# 第十八章：$\infty$-范畴中的等价、极限和伴随

第十七章的内角填充给出可复合边的复合及见证它的三角形。现先把同伦的边合并为一个态射，得到同伦范畴，再用映射空间记录合并前的资料。拉回给出一个具体检验：两条指向同一目标的边之间，所选的路径可能改变极限。随后用同样的映射空间刻画伴随并证明它保持相应的极限或余极限。

## 18.1 同伦范畴

**定义 18.1.** 设 $C$ 为 quasi-category。其同伦范畴 $hC$ 的对象是 $C_0$ 的元素。态射 $x\to y$ 由从 $x$ 到 $y$ 的边取商。所用等价关系由以下基本同伦生成。若一个 $2$-单纯形的顶点为 $x,x,y$，其 $01$ 边为 $\operatorname{id}_x$，则把其 $12$ 边和 $02$ 边视为同伦。

**定理 18.2.** 上述关系给出范畴 $hC$，复合由 $\Lambda_1^2$ 的填充定义，并且不同填充给出同一同伦类。

**证明.** 用三维内角考察复合的相容性。把四面体的四个顶点按次序编号为 $0,1,2,3$，$d_i$ 表示删去顶点 $i$ 的面。

先固定 $f:x\to y$ 和 $g:y\to z$。若两个填充给出长边 $k,k'$，在顶点 $(x,x,y,z)$ 上把两个填充分放在 $d_0,d_1$，把 $s_0f$ 放在 $d_3$。三个面在共享的边上一致，给出 $\Lambda^3_2$。补出的 $d_2$ 在顶点 $(x,x,z)$ 上，首边为 $\operatorname{id}_x$，另外两边就是 $k,k'$，所以二者同伦。

若先把 $f$ 换成基本同伦的 $f'$，仍取顶点 $(x,x,y,z)$。在 $d_3$ 给出以 $12=f$、$02=f'$ 为两边的基本同伦，在 $d_0$ 选一个复合 $gf$ 的三角形，记其长边为 $k$，在 $d_2$ 取 $s_0k$。填充 $\Lambda^3_1$ 后，$d_1$ 给出 $g$ 与 $f'$ 的复合三角形，其长边也是 $k$。若把 $g$ 换成基本同伦的 $g'$，改用顶点 $(x,y,y,z)$，在 $d_0$ 放入 $23=g$、$13=g'$ 的基本同伦，在 $d_3$ 取 $s_1f$，在 $d_1$ 放入 $g$ 与 $f$ 的复合三角形。填充 $\Lambda^3_2$ 后，$d_2$ 给出 $g'$ 与 $f$ 的复合三角形，长边仍是 $k$。因此复合与取代表元相容。

对三条可复合边 $f,g,h$，在 $d_3,d_0$ 分别选 $gf,hg$ 的复合三角形，再在 $d_1$ 选 $h(gf)$ 的复合三角形。填充 $\Lambda^3_2$ 后，$d_2$ 见证 $(hg)f$ 也由同一条 $03$ 边给出。两个单位律分别由 $s_0f,s_1f$ 得到。$\square$ [Lurie, Kerodon, §1.4.5](https://kerodon.net/tag/0049)

**定义 18.3.** 1-单纯形 $f:x\to y$ 称为等价，若它在 $hC$ 中成为同构。

**命题 18.16.** 设 $\mathcal C$ 为普通范畴。$N(\mathcal C)$ 中的边 $f:x\to y$ 是 $\infty$-范畴意义下的等价，当且仅当 $f$ 是 $\mathcal C$ 中的同构。

**证明.** 在 $N(\mathcal C)$ 中，若 $2$-单纯形的 $01$ 边为恒等态射，函子性给出 $02$ 边等于 $12$ 边。因此定义 18.1 的取商没有合并不同的态射，复合也由普通范畴的复合给出，故 $hN(\mathcal C)\cong\mathcal C$。在这个同构下，等价边的定义正是普通同构。$\square$

**命题 18.17.** 若 $C$ 是 Kan 复形，则 $hC$ 是群胚。

**证明.** 第十七章命题 17.18 已说明 Kan 复形作为 quasi-category 时每条边在同伦范畴中可逆。因此 $hC$ 的每个态射都有逆，故 $hC$ 是群胚。$\square$

## 18.2 映射空间

**定义 18.4.** 设 $C$ 为 quasi-category，$x,y\in C_0$。右映射空间 $\operatorname{Map}^R_C(x,y)$ 是如下单纯集：其 $n$-单纯形是映射

$$
\sigma:\Delta^{n+1}\to C
$$

满足 $\sigma(n+1)=y$，并且 $\sigma$ 在由顶点 $0,\dots,n$ 张成的面上等于 $x$ 的常值 $n$-单纯形。面和退化作用在前 $n+1$ 个顶点的部分，最后的 $y$ 顶点固定。

左映射空间 $\operatorname{Map}^L_C(x,y)$ 的 $n$-单纯形是满足 $\sigma(0)=x$ 且末面 $\{1,\dots,n+1\}$ 在 $y$ 处为常值的映射。面和退化作用在末面，开头的 $x$ 顶点固定。这是左右 slice 给出的两种约定。[Lurie, HTT, §1.2.2](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=45)

左右两个模型都可以自然地比较到同一个路径形式的映射空间，比较是弱等价。本书在不需要区分模型时记作

$$
\operatorname{Map}_C(x,y).
$$

这个比较通过压缩 $\Delta^n\times\Delta^1$ 的一端得到。用这个共同模型，可将第十九章的映射空间方块理解为由相干复合给出的空间中的方块。[Lurie, Kerodon, 构造 4.6.5.7 与命题 4.6.5.10](https://kerodon.net/tag/01L5)

**外部输入定理 18.5.** 若 $C$ 是 quasi-category，则 $\operatorname{Map}_C(x,y)$ 是 Kan 复形，且

$$
\pi_0\operatorname{Map}_C(x,y)\cong hC(x,y).
$$

在定义 18.4 的右模型中，点是一条 $x\to y$ 的边，路径由首边为 $\operatorname{id}_x$ 的三角形给出。取连通分支对应于定义 18.1 中的取商。

**命题 18.6.** 若 $C=N(\mathcal A)$ 是普通范畴的 nerve，则 $\operatorname{Map}^R_C(x,y)$ 是离散单纯集 $\mathcal A(x,y)$。

**证明.** 一个 $n$-单纯形 $\Delta^{n+1}\to N(\mathcal A)$ 等价于一个函子 $[n+1]\to\mathcal A$。右映射空间的条件要求末顶点送到 $y$，并要求由 $0,\dots,n$ 张成的子范畴整体送到对象 $x$ 及其恒等态射。因此该函子唯一由边 $n\to n+1$ 的像

$$
f:x\to y
$$

决定。函子性强制每条 $i\to n+1$（$0\le i\le n$）都送到 $f$，而其余非恒等边送到 $\operatorname{id}_x$。反过来，每个 $f$ 按此规则给出唯一的 $n$-单纯形。面和退化不改变 $f$，故所得模型是集合 $\mathcal A(x,y)$ 对应的离散单纯集。$\square$

**例子 18.18（同伦范畴的遗忘性）.** 沿用第 17.7 节的 $C=\operatorname{Sing}_\bullet(S^2)$ 和基点 $b$，并取 $D=\Delta^0$。因为 $S^2$ 连通且单连通，任意两点之间的路径只有一个相对端点的同伦类。所以 $hC$ 的任意两个对象间恰有一条态射，$hC\simeq hD$。

直接看右映射空间 $\operatorname{Map}^R_C(b,b)$。按定义 18.4，它的 $1$-单纯形是在 $C$ 中首边为 $\operatorname{id}_b$ 的三角形，两个端点是三角形的另两条边。若两端点也等于 $\operatorname{id}_b$，就得到基于 $\operatorname{id}_b$ 的闭路。因此第 17.7 节中三边均为常值的 $\sigma_0,\sigma_1$ 都给出闭路。

因为右映射空间是 Kan 复形，两条闭路代表同一个 $\pi_1$ 元，当且仅当有一个 $2$-单纯形，其前两个面是这两条闭路，第三个面为常值。在 $C$ 中，这就是一个奇异四面体，$d_0,d_1$ 给出被比较的三角形，$d_2,d_3$ 为常值。这里 $d_3$ 是固定为 $b$ 的面 $\{0,1,2\}$。这恰是 $C$ 中比较两个三角形所代表的 $\pi_2$ 元的条件，所以闭路类由度数区分。因此

$$
\pi_0\operatorname{Map}_C(b,b)=\{*\},
\qquad
\pi_1\bigl(\operatorname{Map}_C(b,b),\operatorname{id}_b\bigr)
\cong \pi_2(S^2,b)\cong\mathbb Z.
$$

在 $D$ 中对应的映射空间是点。$C\to D$ 在同伦范畴上给出等价，在映射空间的 $\pi_1$ 上把整个 $\mathbb Z$ 送为零。[Lurie, Kerodon, 备注 3.2.2.21](https://kerodon.net/tag/00W1) [例 4.6.1.13](https://kerodon.net/tag/01JE)

## 18.3 join、slice 与锥

**定义 18.7.** 单纯集 $X,Y$ 的 join 记为 $X\star Y$。它把 $X$ 的顶点置于 $Y$ 的顶点之前，并满足

$$
\Delta^m\star\Delta^n\cong\Delta^{m+n+1}.
$$

特别地，$K^{\triangleleft}=\Delta^0\star K$ 是入锥，左侧的锥顶有指向图形各顶点的边。$K^{\triangleright}=K\star\Delta^0$ 是余锥，其锥顶在右侧。

**定义 18.8.** 设 $C$ 是 quasi-category，$p:K\to C$ 是图形。slice quasi-category $C_{/p}$ 由泛性质刻画：

$$
\mathbf{sSet}(T,C_{/p})
\cong
\{\,T\star K\to C\mid (T\star K)|_K=p\,\}.
$$

对偶地，$C_{p/}$ 用 $K\star T$ 定义。

**命题 18.9.** 设 $P:\mathcal I\to\mathcal C$ 是普通图形，$C=N(\mathcal C)$，$p=N(P)$。则 $C_{/p}$ 是 $P$ 的普通锥范畴的 nerve。

**证明.** 普通范畴 $[n]\star\mathcal I$ 由 $[n]$、$\mathcal I$ 及每个前部对象到每个后部对象的一条态射组成。其任意可复合串先在 $[n]$，后在 $\mathcal I$，允许其中一段为空。因此它的 nerve 是 $\Delta^n\star N(\mathcal I)$。把 $\mathcal I$ 上的限制固定为 $P$，从 $[n]\star\mathcal I$ 到 $\mathcal C$ 的函子恰好是一串由 $[n]$ 索引的相容普通锥。这个对应与 $[n]$ 中的面和退化相容，故给出所述 nerve 的同构。$\square$

## 18.4 极限与余极限

**定义 18.10.** 在 $\infty$-范畴 $C$ 中，若对每个 $x\in C$，$\operatorname{Map}_C(x,t)$ 可缩，则称 $t$ 为终对象。初对象以 $\operatorname{Map}_C(t,x)$ 可缩定义。设 $K$ 为小单纯集，$p:K\to C$ 为图形。$p$ 的极限锥是锥 $\infty$-范畴 $C_{/p}$ 中的终对象，其锥尖记为

$$
\lim p\in C.
$$

余极限的余锥是 $C_{p/}$ 中的初对象。

给定锥尖 $L$ 及其锥，固定测试对象 $x\in C$。把 $x$ 到 $L$ 的态射与锥复合，得到比较

$$
\operatorname{Map}_C(x,L)\longrightarrow
\lim_{k\in K}\operatorname{Map}_C(x,p(k)).
$$

右端是以 $x$ 为锥尖的相容锥组成的空间，极限在空间 $\infty$-范畴 $\mathcal S$ 中计算。该比较对每个 $x$ 都是等价，当且仅当所给锥是极限锥。对偶地，余极限的判据是将 $\operatorname{Map}_C(L,y)$ 同 $\lim_{k\in K^{op}}\operatorname{Map}_C(p(k),y)$ 比较。[Lurie, Kerodon, §7.1.6](https://kerodon.net/tag/02KF) [空间中的极限](https://kerodon.net/tag/05QM)

**命题 18.11.** 对普通图形 $P:\mathcal I\to\mathcal C$，$N(P)$ 在 $N(\mathcal C)$ 中的极限与 $P$ 在 $\mathcal C$ 中的普通极限一致。

**证明.** 对普通图形 $P$，命题 18.9 把高阶锥范畴识别为普通锥范畴的 nerve。由命题 18.6，每个到指定锥的映射空间都是离散的，且其点集就是普通锥态射集。离散空间可缩当且仅当该集合为单点。因此此处的终对象就是普通锥范畴的终对象，恢复第三章的极限。余极限由对偶论证。$\square$

**命题 18.12.** 对象 $t\in C$ 是空图形的极限，当且仅当对所有 $x\in C$，映射空间 $\operatorname{Map}_C(x,t)$ 可缩。

**证明.** 对空图形，因 $T\star\varnothing=T$，定义 18.8 给出锥 $\infty$-范畴 $C$ 本身。取其终对象，再用定义 18.10 的映射空间条件即得。$\square$

## 18.5 普通拉回与同伦拉回

**例子 18.A.** 设普通范畴 $\mathcal C$ 有拉回。取两条指向同一对象的箭头（cospan）

$$
A\xrightarrow{f}C\xleftarrow{g}B.
$$

把它视为图形 $p:K\to N(\mathcal C)$。一个锥对象就是对象 $X$ 及态射

$$
u:X\to A,\qquad v:X\to B
$$

满足

$$
fu=gv.
$$

锥之间的态射 $X\to X'$ 是同时与 $u,v$ 相容的态射。命题 18.11 因此识别出极限对象为普通拉回 $A\times_CB$。

**同一图形在空间中的计算。** 令 $B C_2$ 为只有一个对象、其自同构群为 $C_2=\{1,s\}$ 的普通群胚。记 $X=N(B C_2)$，由命题 17.22 它是 Kan 复形。两条映射 $\Delta^0\to X$ 都选其唯一顶点 $x$。在普通单纯集范畴中，$\Delta^0\times_X\Delta^0$ 只有一点。计算 $\mathcal S$ 中的拉回时，使用路径单纯集 $P=\operatorname{Fun}(\Delta^1,X)$ 的端点映射 $P\to X\times X$。它是 Kan 纤维化，且常值路径映射 $X\to P$ 是弱同伦等价。因此所求拉回由端点固定为 $(x,x)$ 的纤维模型给出。[Lurie, Kerodon, 路径纤维化与空间中的拉回](https://kerodon.net/tag/0101) [拉回判据](https://kerodon.net/tag/03G5)

在这里，$P$ 是普通箭头群胚 $\operatorname{Fun}([1],B C_2)$ 的 nerve，因为普通 nerve 保持积并全忠实。纤维的对象是群元素 $g: x\to x$。纤维中从 $g$ 到 $g'$ 的态射是两条竖边固定为恒等态射的交换方块，只在 $g=g'$ 时存在，且此时是恒等态射。因此空间中的拉回是离散的两点 $\{1,s\}$，两个点代表两条不同的相容路径。命题 18.11 适用于在普通范畴的 nerve 内计算极限，此处改变的是计算极限的环境 $\mathcal S$。

**命题 18.B.** 若 $t$ 是 ordinary category $\mathcal C$ 的终对象，则 $t$ 也是 $N(\mathcal C)$ 的终对象。反过来，若 $t$ 是 $N(\mathcal C)$ 的终对象，则 $t$ 是 $\mathcal C$ 的终对象。

**证明.** 在 $N(\mathcal C)$ 中，终对象判别为对任意 $x$，$\operatorname{Map}_{N(\mathcal C)}(x,t)$ 可缩。普通 nerve 的映射空间与离散集合 $\mathcal C(x,t)$ 等价；离散空间可缩当且仅当它是单点。因此该条件等价于对每个 $x$，集合 $\mathcal C(x,t)$ 是单点，这正是 ordinary terminal object 的定义。$\square$

## 18.6 伴随的映射空间刻画

**定义 18.13.** $\infty$-范畴之间的函子 $F:C\to D$ 与 $G:D\to C$ 构成伴随 $F\dashv G$，若有在 $C^{op}\times D$ 上自然的映射空间等价

$$
\operatorname{Map}_D(Fx,y)\simeq\operatorname{Map}_C(x,Gy).
$$

对普通范畴的 nerve，映射空间离散，由此恢复第四章的自然双射。

**外部输入定理 18.14.** $F\dashv G$ 当且仅当存在自然变换 $\eta:\operatorname{id}_C\to GF$，使复合

$$
\operatorname{Map}_D(Fx,y)\xrightarrow{G}
\operatorname{Map}_C(GFx,Gy)\xrightarrow{-\circ\eta_x}
\operatorname{Map}_C(x,Gy)
$$

对各 $x,y$ 为等价。$\eta_x$ 对应于 $\operatorname{id}_{Fx}$，称为单位。对偶地，余单位 $\varepsilon_y:FGy\to y$ 对应于 $\operatorname{id}_{Gy}$。取 $\pi_0$ 得到同伦范畴上的伴随。[Lurie, HTT, 命题 5.2.2.8](https://people.math.harvard.edu/~lurie/papers/HTT.pdf#page=361)

**定义 18.C.** 从 $C$ 到 $D$ 的 correspondence 在本书中用函子

$$
H:C^{\operatorname{op}}\times D\to\mathcal S
$$

表示。它可看作把一对对象 $(x,y)$ 送到“从 $x$ 到 $y$ 的广义态射空间”。称 $H$ 左可表示，若存在函子 $F:C\to D$ 和自然等价

$$
H(x,y)\simeq\operatorname{Map}_D(Fx,y).
$$

称 $H$ 右可表示，若存在函子 $G:D\to C$ 和自然等价

$$
H(x,y)\simeq\operatorname{Map}_C(x,Gy).
$$

**命题 18.D.** 若 correspondence $H:C^{op}\times D\to\mathcal S$ 同时由 $F:C\to D$ 左表示、由 $G:D\to C$ 右表示，则 $F\dashv G$，其映射空间刻画为

$$
\operatorname{Map}_D(Fx,y)\simeq\operatorname{Map}_C(x,Gy).
$$

**证明.** 将左可表示性的等价取逆，再与右可表示性的等价复合，如下。

$$
\operatorname{Map}_D(Fx,y)\simeq H(x,y)\simeq\operatorname{Map}_C(x,Gy).
$$

两步都在 $C^{op}\times D$ 上自然，因此满足定义 18.13。$\square$

**例子 18.E.** 若 $C=N(\mathcal C)$、$D=N(\mathcal D)$ 来自普通范畴，则 correspondence $H$ 为集合值双函子

$$
\mathcal C^{op}\times\mathcal D\to\mathbf{Set}
$$

的离散化。左可表示和右可表示分别说

$$
H(x,y)\cong\mathcal D(Fx,y),\qquad
H(x,y)\cong\mathcal C(x,Gy).
$$

于是命题 18.D 正好恢复第四章的 Hom 自然同构定义。

**定理 18.15.** $\infty$-范畴中的左伴随保持所有存在的余极限；右伴随保持所有存在的极限。

**证明.** 设 $p:K\to C$ 的余极限为 $L$。用定义 18.13 的伴随等价和余极限的映射空间判据，对任意 $y\in D$ 得到

$$
\operatorname{Map}_D(F L,y)
\simeq
\operatorname{Map}_C(L,Gy)
\simeq
\lim_{k\in K^{\operatorname{op}}}\operatorname{Map}_C(p(k),Gy)
\simeq
\lim_{k\in K^{\operatorname{op}}}\operatorname{Map}_D(Fp(k),y).
$$

这个自然等价由 $F$ 施于原余锥诱导，故该余锥在 $D$ 中仍为余极限。右伴随的结论对偶。$\square$

## 18.7 供查阅的纤维化描述

用第十九章的 Cartesian 与 coCartesian 提升可以把一个伴随写成基在一条边上的范畴族。这里只用这一模型说明单位与余单位从哪里来。

**定义 18.F（adjunction data 的低维模型）.** 设 $p:M\to\Delta^1$ 是同时为 Cartesian fibration 和 coCartesian fibration 的内纤维。记纤维

$$
M_0=C,\qquad M_1=D.
$$

沿唯一非退化边 $0\to1$ 的 coCartesian 传输给出函子

$$
F:C\to D,
$$

沿同一边的 Cartesian 传输给出函子

$$
G:D\to C.
$$

这个同时具有两类提升的 $p$ 给出一组伴随数据（adjunction data）。对 $x\in C$、$y\in D$，两类提升都在底边 $0\to1$ 上。先沿从 $x$ 出发的 coCartesian 边取分解，得到 $\operatorname{Map}_M(x,y)\simeq\operatorname{Map}_D(Fx,y)$。改用到 $y$ 的 Cartesian 边，则得到 $\operatorname{Map}_M(x,y)\simeq\operatorname{Map}_C(x,Gy)$。两个比较使用同一个跨纤维映射空间。

**构造 18.G.** 从上述 adjunction data 可抽取单位和余单位。对 $x\in C$，取覆盖 $0\to1$ 的 coCartesian 边

$$
x\to F x.
$$

再取以 $F x$ 为终点的 Cartesian 边

$$
G F x\to F x.
$$

Cartesian 泛性质使第一条边经第二条边分解，纤维中的因子连同与原边相容的同伦组成可缩空间。这个因子给出

$$
\eta_x:x\to G F x.
$$

这给出单位 $\eta:\operatorname{id}_C\to G F$。对 $y\in D$，对偶地比较以 $G y$ 为起点的 coCartesian 边

$$
G y\to F G y
$$

与覆盖 $0\to1$、终点为 $y$ 的 Cartesian 边

$$
G y\to y
$$

得到余单位

$$
\varepsilon_y:F G y\to y.
$$

高维单纯形中的相干性给出三角恒等式的同伦版本。

**外部输入定理 18.H.** HTT 的 adjunction data、correspondence 的左右可表示性、以及映射空间自然等价三种伴随定义彼此等价。该等价需要 Cartesian/coCartesian fibration 的 horn calculus 和高阶相干三角恒等式。

**命题 18.J.** 若 $F\dashv G$ 是由 adjunction data 给出的伴随，则在同伦范畴 $hC$ 和 $hD$ 中，单位 $\eta$ 与余单位 $\varepsilon$ 满足普通三角恒等式。

**证明.** adjunction data 包含填充高维单纯形的数据，这些单纯形正是两条复合

$$
F\xrightarrow{F\eta}FGF\xrightarrow{\varepsilon F}F,
\qquad
G\xrightarrow{\eta G}GFG\xrightarrow{G\varepsilon}G
$$

与恒等变换之间的相干同伦。传到同伦范畴后，相干同伦成为自然变换的相等，因此得到普通三角恒等式。$\square$

## 18.8 供查阅的 walking adjunction

这一节使用第十五章的严格 $2$-范畴，适合与附录 E 的 scaled nerve 一起阅读。

**定义 18.I（walking adjunction）.** 普通 2-范畴中的 walking adjunction 是由两个对象 $+$、$-$，两个 1-态射

$$
f:+\to-,\qquad g:-\to+
$$

以及 2-态射

$$
\eta:\operatorname{id}_{+}\Rightarrow g f,\qquad
\varepsilon:f g\Rightarrow\operatorname{id}_{-}
$$

生成，并满足三角恒等式

$$
(\varepsilon f)\circ(f\eta)=\operatorname{id}_f,\qquad
(g\varepsilon)\circ(\eta g)=\operatorname{id}_g.
$$

其 scaled nerve 可用于描述高阶伴随，见定义 18.K 与构造 18.L。

**定义 18.K（scaled nerve 口径）.** scaled simplicial set 是单纯集 $X$ 连同一族被标记为 thin 的 $2$-单纯形，且所有退化 $2$-单纯形均 thin。严格 $2$-范畴 $\mathcal B$ 的 scaled nerve 记为

$$
N^{sc}(\mathcal B).
$$

其 $0$-单纯形为对象，$1$-单纯形为 $1$-态射。对边 $f_{01},f_{12},f_{02}$，$2$-单纯形还给出 $2$-态射 $f_{02}\Rightarrow f_{12}f_{01}$，它可逆时该 $2$-单纯形为 thin。这里采用附录 E 的约定。[附录 E](E_higher_categorical_technical_models.md)

**构造 18.L.** 令 $\operatorname{Adj}$ 为定义 18.I 的 walking adjunction $2$-范畴。此处把 $\mathcal{Cat}_\infty$ 理解为保留所有自然变换作为 $2$-态射的 $(\infty,2)$-范畴，并选择其 scaled simplicial set 模型。一个保 thin 单纯形的映射

$$
N^{sc}(\operatorname{Adj})\to \mathcal{Cat}_\infty
$$

给出两个 $\infty$-范畴 $C,D$，两个函子 $F:C\to D$、$G:D\to C$，单位与余单位

$$
\eta:\operatorname{id}_C\to GF,\qquad
\varepsilon:FG\to\operatorname{id}_D,
$$

以及三角恒等式的指定高阶相干同伦。换言之，scaled nerve 把“伴随”看成一个由生成元和关系描述的高阶相干图形。

**命题 18.M.** 普通范畴之间的伴随 $F:\mathcal C\rightleftarrows\mathcal D:G$ 诱导构造 18.L 中的 scaled nerve 映射。

**证明.** 普通伴随给出单位 $\eta$、余单位 $\varepsilon$，并满足严格三角恒等式。于是存在严格 $2$-函子

$$
\operatorname{Adj}\to\mathbf{Cat}
$$

把 $+$ 送到 $\mathcal C$，把 $-$ 送到 $\mathcal D$，把生成 $1$-态射 $f,g$ 送到 $F,G$，把生成 $2$-态射送到 $\eta,\varepsilon$。三角恒等式保证该赋值尊重 $\operatorname{Adj}$ 的关系。普通范畴的 nerve 把函子和自然变换（后者可写成 $\mathcal C\times[1]\to\mathcal D$）送到相应的高阶函子和自然变换。用这一嵌入的 scaled 模型得到所需映射。$\square$

## 练习

[查看本章题解](SOLUTIONS.md#第十八章)

<div data-mb-exercise="ct-18-1">

**练习 18.1.** 解释为什么只知道 $hC$ 不足以恢复 $\operatorname{Map}_C(x,y)$。

</div>

<div data-mb-exercise="ct-18-2">

**练习 18.2.** 对普通范畴 $\mathcal C$，计算 $hN(\mathcal C)$。

</div>

<div data-mb-exercise="ct-18-3">

**练习 18.3.** 写出终对象在 $\infty$-范畴中的映射空间刻画。

</div>

<div data-mb-exercise="ct-18-4">

**练习 18.4.** 对定理 18.15 的右伴随版本给出完整证明。

</div>

<div data-mb-exercise="ct-18-5">

**练习 18.5.** 查阅 HTT 中 adjunction between $\infty$-categories 的定义，并比较本章定义 18.13。

</div>

<div data-mb-exercise="ct-18-6">

**练习 18.6.** 用 join 的公式验证 $\Delta^0\star\Delta^1\cong\Delta^2$。

</div>

<div data-mb-exercise="ct-18-7">

**练习 18.7.** 用 slice 的泛性质描述 $C_{/x}$ 的对象。

</div>

<div data-mb-exercise="ct-18-8">

**练习 18.8.** 证明命题 18.12 的始对象对偶版本。

</div>

<div data-mb-exercise="ct-18-9">

**练习 18.9.** 沿用例子 18.A 的图形 $A\to C\leftarrow B$ 及其 nerve $p$，写出 $N(\mathcal C)_{/p}$ 中一个 $1$-单纯形对应的普通锥态射。

</div>

<div data-mb-exercise="ct-18-10">

**练习 18.10.** 证明 ordinary initial object 与 $N(\mathcal C)$ 中的始对象一致。

</div>

<div data-mb-exercise="ct-18-11">

**练习 18.11.** 写出 $\operatorname{Map}^R_C(x,y)_0$ 和 $\operatorname{Map}^R_C(x,y)_1$ 的数据。

</div>

<div data-mb-exercise="ct-18-12">

**练习 18.12.** 证明 $\operatorname{Map}^L_{N(\mathcal A)}(x,y)$ 也是离散单纯集 $\mathcal A(x,y)$。

</div>

<div data-mb-exercise="ct-18-13">

**练习 18.13.** 在普通范畴情形下，把定义 18.C 展开为集合值双函子，并说明左可表示性意味着什么。

</div>

<div data-mb-exercise="ct-18-14">

**练习 18.14.** 用命题 18.D 重新证明第四章 Hom 自然同构版本的伴随定义。

</div>

<div data-mb-exercise="ct-18-15">

**练习 18.15.** 在定义 18.F 中，说明 coCartesian 传输为什么方向为 $C\to D$，而 Cartesian 传输为什么方向为 $D\to C$。

</div>

<div data-mb-exercise="ct-18-16">

**练习 18.16.** 按构造 18.G，在普通范畴的 Grothendieck fibration 类比中写出单位 $\eta_x:x\to GFx$ 的来源。

</div>

<div data-mb-exercise="ct-18-17">

**练习 18.17.** 写出 walking adjunction 中两条三角恒等式分别作用在哪个 1-态射上。

</div>

<div data-mb-exercise="ct-18-18">

**练习 18.18.** 解释为什么命题 18.J 只推出同伦范畴中的严格三角恒等式，而不是说高阶相干数据消失。

</div>

<div data-mb-exercise="ct-18-19">

**练习 18.19.** 说明 scaled simplicial set 与 marked simplicial set 标记的数据维度有何不同。

</div>

<div data-mb-exercise="ct-18-20">

**练习 18.20.** 对普通伴随 $F\dashv G$，写出严格 $2$-函子 $\operatorname{Adj}\to\mathbf{Cat}$ 在两个对象和两个生成 $1$-态射上的取值。

</div>

<div data-mb-exercise="ct-18-21">

**练习 18.21.** 解释为什么三角恒等式是构造 18.L 中必须包含的 $2$-维关系。

</div>

<div data-mb-exercise="ct-18-22">

**练习 18.22.** 比较 definition by correspondence 与 definition by walking adjunction：二者分别强调伴随的哪一面？

</div>

<div data-mb-exercise="ct-18-23">

**练习 18.23.** 证明命题 18.16 的反向：普通同构在 nerve 中给出等价边。

</div>

<div data-mb-exercise="ct-18-24">

**练习 18.24.** 说明为什么 $hC$ 只能恢复每个映射空间的 $\pi_0$。

</div>

<div data-mb-exercise="ct-18-25">

**练习 18.25.** 若 $C$ 是 Kan 复形，解释为什么它作为 $\infty$-范畴没有非可逆 $1$-态射。

</div>
