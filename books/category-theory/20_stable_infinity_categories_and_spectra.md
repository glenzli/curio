# 第二十章：稳定 $\infty$-范畴与谱

在阿贝尔群中，乘以 $m\ge2$ 的同态 $\mathbb Z\to\mathbb Z$ 的核为零，余核为 $\mathbb Z/m$。把它看作导出 $\infty$-范畴中的态射，纤维与余纤维相差一个移位。稳定范畴中的推出也是拉回，这给出计算这两个对象的方法。再用 t-结构从计算中读出通常的核与余核。

## 20.1 指向对象与零对象

**定义 20.1.** $\infty$-范畴 $C$ 的零对象是既终又始的对象。若 $C$ 有零对象，则称 $C$ 是 pointed。

**定义 20.2.** 在 pointed $\infty$-范畴中，若相应极限存在，则态射 $f:X\to Y$ 的纤维是拉回

$$
\operatorname{fib}(f)=X\times_Y 0,
$$

若相应余极限存在，则余纤维是推出

$$
\operatorname{cofib}(f)=0\sqcup_X Y.
$$

## 20.2 稳定性

**定义 20.3.** $\infty$-范畴 $C$ 称为稳定（stable），若：

1. $C$ 有零对象；
2. $C$ 有所有有限极限和有限余极限；
3. $C$ 中一个方块是推出，当且仅当它是拉回。

**例子 20.4.** 链复形的导出 $\infty$-范畴、谱的 $\infty$-范畴 $\mathbf{Sp}$、环谱上的模 $\infty$-范畴都是稳定 $\infty$-范畴。

**定义 20.8.** 在 pointed $\infty$-范畴中，若相应余纤维或纤维存在，则定义

$$
\Sigma X=\operatorname{cofib}(X\to0),\qquad
\Omega X=\operatorname{fib}(0\to X).
$$

它们分别称为悬挂和环路对象。

**命题 20.9.** 若 $C$ 是稳定 $\infty$-范畴，则 $\Sigma:C\to C$ 与 $\Omega:C\to C$ 互为等价。

**证明.** 对任意 $X$，按定义有推出方块

$$
\begin{matrix}
X&\longrightarrow&0\\
\downarrow&&\downarrow\\
0&\longrightarrow&\Sigma X.
\end{matrix}
$$

由于 $C$ 稳定，该方块同时是拉回方块。拉回泛性质说明 $X$ 是 $0\to\Sigma X$ 的纤维，即

$$
X\simeq\Omega\Sigma X.
$$

对偶地，定义 $\Omega X$ 的拉回方块

$$
\begin{matrix}
\Omega X&\longrightarrow&0\\
\downarrow&&\downarrow\\
0&\longrightarrow&X
\end{matrix}
$$

同时是推出方块，所以

$$
\Sigma\Omega X\simeq X.
$$

这些等价由相应泛性质自然给出，故 $\Sigma$ 与 $\Omega$ 互为逆等价。$\square$

对 $f:X\to Y$，令 $Z=\operatorname{cofib}(f)$。定义余纤维的推出同时是拉回，所以 $X\simeq Y\times_Z0$。沿 $0\to Y$ 再拉回一次，就得到

$$
\operatorname{fib}(f)\simeq(Y\times_Z0)\times_Y0
\simeq0\times_Z0=\Omega\operatorname{cofib}(f).
$$

在 $D(\mathbb Z)$ 中，把 $\mathbb Z$ 放在上同调度数 $0$，记悬挂为 $[1]$。乘以整数 $m\ge2$ 的态射的余纤维是映射锥

$$
\operatorname{Cone}(m)
=\bigl(\mathbb Z\xrightarrow{m}\mathbb Z\bigr)
\qquad\text{（度数 $-1,0$）}.
$$

投影到度数 $0$ 的商 $\mathbb Z/m$ 是拟同构，因为 $m$ 单射。这就算出 $\operatorname{cofib}(m)\simeq\mathbb Z/m[0]$ 和 $\operatorname{fib}(m)\simeq\mathbb Z/m[-1]$，后者集中在上同调度数 $1$。

**外部输入定理 20.5.** 稳定 $\infty$-范畴的同伦范畴 $hC$ 带有自然三角范畴结构。

平移函子由悬挂 $\Sigma X=\operatorname{cofib}(X\to0)$ 给出。态射 $f:X\to Y$ 产生余纤维序列

$$
X\to Y\to\operatorname{cofib}(f)\to\Sigma X.
$$

由余纤维序列产生的三角是 $hC$ 中的 distinguished triangles。[Lurie, HA, §1.1.2](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**定义 20.10.** 稳定 $\infty$-范畴之间的函子 $F:C\to D$ 称为正合（exact），若它保持零对象、有限极限和有限余极限。等价地，它保持有限拉回-推出方块和零对象。

**命题 20.11.** 正合函子保持纤维、余纤维和由它们得到的序列，并与悬挂、环路相容。

**证明.** 正合函子保持定义 20.2 中的拉回与推出，包括这些方块中的零对象。令其中的源或靶为零，即见它与悬挂及环路相容。由相继方块得到的纤维与余纤维序列也一并保留。$\square$

**命题 20.AA.** 设 $F:C\to D$ 为稳定 $\infty$-范畴之间的函子。若 $F$ 保持零对象和有限余极限，则 $F$ 正合。

**证明.** $C$ 中的拉回方块也是推出方块。$F$ 把它送到 $D$ 中的推出方块，后者也是拉回方块。$F$ 还保持终对象，因为在两边零对象都是终对象。终对象与拉回生成有限极限，故 $F$ 正合。$\square$

**推论 20.AB.** 稳定 $\infty$-范畴之间保持有限余极限的函子，只要保持零对象，就与悬挂、环路、纤维序列和余纤维序列相容。

**证明.** 由命题 20.AA，$F$ 正合。再用命题 20.11。$\square$

**例子 20.AC（同伦范畴边界）.** 从稳定 $\infty$-范畴之间的正合函子可以取同伦范畴得到三角函子。反向的提升问题需要给出映射空间上的作用和与复合相容的高阶数据。

## 20.3 谱

**定义 20.6.** 谱的 $\infty$-范畴 $\mathbf{Sp}$ 可定义为 pointed spaces 的稳定化：

$$
\mathbf{Sp}=\operatorname{Stab}(\mathcal S_*).
$$

等价地，可用序列 $(E_n)_{n\ge0}$ 连同等价 $E_n\simeq\Omega E_{n+1}$ 的 $\Omega$-谱模型描述。

**外部输入定理 20.7.** 设 $C$ 有有限极限。其稳定化 $\operatorname{Stab}(C)$ 是稳定 $\infty$-范畴。从谱对象取第 $0$ 层并忘掉基点得到 $\Omega^\infty:\operatorname{Stab}(C)\to C$。对任意稳定 $\infty$-范畴 $D$，复合 $\Omega^\infty$ 诱导等价

$$
\operatorname{Fun}^{\mathrm{ex}}(D,\operatorname{Stab}(C))
\simeq \operatorname{Fun}^{\mathrm{lex}}(D,C),
$$

其中右侧由保持有限极限的函子组成。若 $C$ 可表现，则 $\operatorname{Stab}(C)$ 也可表现。特别地，$\mathbf{Sp}$ 是稳定可表现 $\infty$-范畴。[Lurie, HA, 推论 1.4.2.23、命题 1.4.2.24 与 §1.4.4](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=147)

**定义 20.A.** 一个 sequential prespectrum 是 pointed spaces 的序列

$$
E_0,E_1,E_2,\dots
$$

连同结构映射

$$
\sigma_n:\Sigma E_n\to E_{n+1}\qquad(n\ge0).
$$

其伴随映射记为

$$
\tilde\sigma_n:E_n\to\Omega E_{n+1}.
$$

若每个 $\tilde\sigma_n$ 都是 spaces 中的等价，则称 $E$ 为 $\Omega$-谱。顺序谱模型中，稳定对象由对 prespectra 作合适局部化得到；其中 fibrant 对象可取为 $\Omega$-谱。

**例子 20.B.** 球面预谱的第 $n$ 层是 $S^n$，结构映射是标准的 $\Sigma S^n\simeq S^{n+1}$。其伴随在 $n=0$ 时是 $S^0\to\Omega S^1$。源有两个连通分支，靶的连通分支由 $\mathbb Z$ 参数化，因此这条伴随映射不是等价。球面预谱在稳定局部化中代表球面谱 $\mathbb S$。取 $\Omega$-谱模型后，第 $n$ 层可写为 $\Omega^\infty\Sigma^n\mathbb S$。球面谱是 smash product 的单位。

**定义 20.C.** 谱 $E$ 的稳定同伦群定义为

$$
\pi_k(E)=\operatorname*{colim}_{n\ge\max(0,2-k)}\pi_{k+n}(E_n),
$$

这个下界使各项都是阿贝尔群。过渡映射由伴随结构映射 $E_n\to\Omega E_{n+1}$ 及 $\pi_{k+n}(\Omega E_{n+1})\cong\pi_{k+n+1}(E_{n+1})$ 给出。若 $E$ 是 $\Omega$-谱，则这些过渡映射都是同构，于是对上述范围内的 $n$ 有

$$
\pi_k(E)\cong \pi_{k+n}(E_n).
$$

## 20.4 谱富化、映射谱与 smash product

**外部输入定理 20.D.** 每个稳定 $\infty$-范畴 $C$ 都典范地富化于谱。也就是说，对任意 $X,Y\in C$，存在映射谱

$$
\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)\in\mathbf{Sp}
$$

满足

$$
\Omega^\infty\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)
\simeq
\operatorname{Map}_C(X,Y),
$$

并且

$$
\pi_n\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)
\cong
hC(\Sigma^nX,Y)
$$

其中 $n\in\mathbb Z$。第 $j$ 层可取 $\operatorname{Map}_C(X,\Sigma^j Y)$，其环路等价来自 $\Omega\Sigma\simeq\operatorname{id}_C$。上式也说明带悬挂的三角范畴 $hC$ 已经给出这些同伦群，谱富化还指定实现这些群的映射谱及相干复合。[Lurie, HA, §1.4.2 与 §1.4.3](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=147)

**命题 20.E.** 若 $F:C\to D$ 是稳定 $\infty$-范畴之间的正合函子，则 $F$ 诱导映射谱之间的自然态射

$$
\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)\to
\operatorname{Map}^{\operatorname{Sp}}_D(FX,FY).
$$

**证明.** 正合函子保持零对象、有限极限、有限余极限，并与悬挂相容。因此它把 $C$ 中表示映射谱各层和结构映射的纤维/环路数据送到 $D$ 中相应数据。由映射谱的泛性质，得到自然的谱态射。$\square$

**外部输入定理 20.F.** $\mathbf{Sp}$ 带有闭对称幺半结构

$$
(E,F)\longmapsto E\wedge F
$$

称为 smash product，单位为 sphere spectrum $\mathbb S$。存在内部 Hom 谱 $\underline{\operatorname{Hom}}(F,G)$，满足自然等价

$$
\operatorname{Map}_{\mathbf{Sp}}(E\wedge F,G)
\simeq
\operatorname{Map}_{\mathbf{Sp}}(E,\underline{\operatorname{Hom}}(F,G)).
$$

此外，$E\wedge-$ 与 $-\wedge E$ 保持余极限和正合三角。

**定义 20.G.** 环谱是 $\mathbf{Sp}$ 的幺半 $\infty$-范畴中的 $E_1$-代数。交换环谱是 $E_\infty$-代数。若 $R$ 是环谱，则 $R$-模构成稳定 $\infty$-范畴 $\operatorname{Mod}_R$；其构造将在第二十二章用高阶代数语言描述。

## 20.5 t-结构与截断

**定义 20.12.** 稳定 $\infty$-范畴 $C$ 上的 t-结构由闭于等价的全子范畴 $C_{\ge0}$ 与 $C_{\le0}$ 组成。记 $C_{\ge n}=\Sigma^n C_{\ge0}$、$C_{\le n}=\Sigma^n C_{\le0}$，要求：

1. $\Sigma C_{\ge0}\subseteq C_{\ge0}$ 且 $\Omega C_{\le0}\subseteq C_{\le0}$。
2. 对 $A\in C_{\ge0}$ 和 $B\in C_{\le-1}$，$\operatorname{Map}_C(A,B)$ 可缩。
3. 对每个 $X\in C$，存在纤维序列 $A\to X\to B$，其中 $A\in C_{\ge0}$，$B\in C_{\le-1}$。

其心（heart）为全子范畴

$$
C^\heartsuit=C_{\ge0}\cap C_{\le0}
$$

它的映射空间是离散的。若 $A,B$ 都在心中，则对 $j>0$ 有 $\Sigma^j A\in C_{\ge1}$，由正交性得到 $\operatorname{Map}_C(\Sigma^j A,B)$ 可缩。这使 $\operatorname{Map}_C(A,B)$ 在零映射处的各高阶同伦群为零。映射空间是映射谱的无限环路空间，平移可把任意分支移到零分支，故每个分支可缩。因此可把心视为普通范畴。[Lurie, HA, §1.2.1](https://people.math.harvard.edu/~lurie/papers/HA.pdf)

**外部输入定理 20.13.** t-结构的 heart 是阿贝尔范畴，且许多经典导出范畴的标准 t-结构恢复原来的阿贝尔范畴。

**定义 20.H.** 与 t-结构相伴的截断函子记为

$$
\tau_{\ge0}:C\to C_{\ge0},\qquad
\tau_{\le0}:C\to C_{\le0}.
$$

按定义 20.12 的截断三角，$\tau_{\ge n}$ 是包含 $C_{\ge n}\hookrightarrow C$ 的右伴随，$\tau_{\le n}$ 是包含 $C_{\le n}\hookrightarrow C$ 的左伴随。确实，对相应半边上的测试对象应用映射空间函子，正交性消去三角的另一端，得到所需泛性质。对象 $X$ 的第 $n$ 个上同调对象定义为

$$
H^n(X)=\tau_{\le0}\tau_{\ge0}(\Sigma^n X)\in C^\heartsuit.
$$

这个约定给出 $H^n(\Sigma X)\simeq H^{n+1}(X)$。若使用同调次数，则第 $n$ 个同调对象是 $H^{-n}(X)$。

这里的截断取决于所选 t-结构。第二十一章的 $n$-截断对象条件则测试所有映射空间 $\operatorname{Map}_C(Y,X)$。若 $X\not\simeq0$，对任意 $r>0$，恒等态射给出 $\pi_r\operatorname{Map}_C(\Sigma^{-r}X,X)$ 中的非零元。稳定范畴本身的 $n$-截断对象因而只能是零对象。[Lurie, HA, 警告 1.2.1.9](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=39)

## 20.6 心中的正合性

**命题 20.I.** 若 $f:A\to B$ 是 heart $C^\heartsuit$ 中的态射，则其核和余核可由稳定结构及截断给出：

$$
\ker(f)=H^0(\operatorname{fib}(f)),\qquad
\operatorname{coker}(f)=H^0(\operatorname{cofib}(f)).
$$

**证明.** $C_{\le0}\to C$ 是右伴随，所以 $F=\operatorname{fib}(f)$ 仍在 $C_{\le0}$ 中，$H^0(F)\simeq \tau_{\ge0}F$。对心中对象 $K$，先用截断伴随，再用纤维的泛性质，得到

$$
\operatorname{Map}_{C^\heartsuit}(K,H^0(F))
\simeq \operatorname{Map}_C(K,F)
\simeq \operatorname{Map}_C(K,A)\times_{\operatorname{Map}_C(K,B)}*.
$$

右端的两个映射空间都是离散的，因此它给出所有复合到 $B$ 为零的 $K\to A$，即核的泛性质。对余核，用 $C_{\ge0}$ 对余极限封闭和 $\tau_{\le0}$ 的左伴随性质作对偶推导。$\square$

**外部输入定理 20.J.** 上述核、余核、coimage 和 image 在 heart 中满足阿贝尔范畴公理；特别地，canonical map $\operatorname{coim}(f)\to\operatorname{im}(f)$ 是同构。完整证明使用 t-结构正交性、截断三角和稳定范畴中的纤维-余纤维演算。

**命题 20.P.** heart $C^\heartsuit$ 是加性范畴，其有限 biproduct 由 $C$ 中的有限积/余积给出。

**证明.** 稳定 $\infty$-范畴有零对象，故 $C^\heartsuit$ 继承零对象。对心中对象 $A,B$，稳定范畴中的二元积和余积一致，记共同对象为 $A\oplus B$。作为余积，它由截断伴随性留在 $C_{\ge0}$，作为积则留在 $C_{\le0}$。映射空间的 $\pi_0$ 给出

$$
hC(K,A\oplus B)\cong hC(K,A)\times hC(K,B),
$$

以及对偶的余积泛性质。因此在 heart 中 $A\oplus B$ 同时为积和余积。加法由 biproduct 标准公式

$$
f+g=\nabla_B\circ(f\oplus g)\circ\Delta_A
$$

定义，其中 $\Delta_A:A\to A\oplus A$ 与 $\nabla_B:B\oplus B\to B$ 是对角和余对角。这与映射谱的 $\pi_0$ 上的阿贝尔群加法相同，因为各投影和包含在映射谱上诱导相应的投影和包含。因此加法也有逆元。$\square$

**推论 20.Q.** 对 heart 中态射 $f:A\to B$，下列条件等价：

1. $f$ 是 monomorphism；
2. $\ker(f)\simeq0$；
3. $H^0(\operatorname{fib}(f))\simeq0$。

对偶地，$f$ 是 epimorphism 当且仅当 $\operatorname{coker}(f)\simeq0$，也当且仅当 $H^0(\operatorname{cofib}(f))\simeq0$。

**证明.** 在任意有核的加性范畴中，$f$ 为 monomorphism 当且仅当其核为零对象：若 $f$ 为 monomorphism，则核 $k:K\to A$ 满足 $fk=0=f0$，由单性得 $k=0$，核的泛性质迫使 $K\simeq0$。反过来若核为零，且 $fu=fv$，则 $f(u-v)=0$，所以 $u-v$ 经零核唯一分解，故 $u=v$。第三个条件由命题 20.I 的核公式给出。余核陈述对偶。$\square$

**外部输入定理 20.R（cohomology 长正合列）.** 若

$$
X\to Y\to Z\to\Sigma X
$$

是带 t-结构稳定 $\infty$-范畴中的纤维-余纤维序列，则存在 heart 中的长正合列

$$
\cdots\to H^n(X)\to H^n(Y)\to H^n(Z)
\xrightarrow{\partial}
H^{n+1}(X)\to H^{n+1}(Y)\to\cdots.
$$

边界映射 $\partial$ 由三角中的连接态射 $Z\to\Sigma X$ 经截断得到。正合性指每一项处 image 等于 kernel。该定理依赖外部输入定理 20.J 中 heart 的阿贝尔性；其余构造由稳定范畴中的旋转三角和截断函子给出。

**例子 20.S.** 若 $C=D(\mathcal A)$ 是阿贝尔范畴 $\mathcal A$ 的导出 $\infty$-范畴并取标准 t-结构，则

$$
D(\mathcal A)^\heartsuit\simeq\mathcal A.
$$

对象 $X$ 的 $H^n(X)$ 就是链复形的通常第 $n$ 个上同调对象。态射 $f:A\to B$ 位于 heart 中时，$\operatorname{fib}(f)$ 与 $\operatorname{cofib}(f)$ 分别由两项复形表示，命题 20.I 恢复 $\mathcal A$ 中的通常核和余核。

在本章的整数例子中，$H^0(\operatorname{fib}(m))=0$，$H^0(\operatorname{cofib}(m))=\mathbb Z/m$，正好是通常的核与余核。纤维仍有非零的 $H^1=\mathbb Z/m$。第二十六章用这个余纤维找出反演 $m$ 时恰好被送为零的对象。

## 20.7 滤过与谱序列

**定义 20.K.** 递增滤过对象由图形 $p\mapsto F_pX$（$p\in\mathbb Z$）和到 $X$ 的相容映射组成，例如

$$
0=F_{-1}X\to F_0X\to F_1X\to\cdots\to X.
$$

其第 $p$ 个 associated graded 定义为

$$
\operatorname{gr}_pX=\operatorname{cofib}(F_{p-1}X\to F_pX).
$$

在带 t-结构的稳定 $\infty$-范畴中，滤过对象的 cohomology 由各 $\operatorname{gr}_pX$ 的 cohomology 组织成谱序列。

**外部输入定理 20.L（有限滤过对象的谱序列）.** 设 $C$ 带有 t-结构，并设 $X$ 有有限递增滤过

$$
0=F_{-1}X\to F_0X\to\cdots\to F_NX=X.
$$

则 exact couple 构造给出一个有限因而强收敛的上同调谱序列

$$
E_1^{p,q}=H^{p+q}(\operatorname{gr}_pX)
\Longrightarrow
H^{p+q}(X).
$$

对这里的递增滤过，$d_r$ 的双次数为 $(-r,r+1)$，即降低滤过次数 $r$ 并提高总上同调次数 $1$。$E_\infty$ 是 $F_\bullet X$ 在 $H^*(X)$ 上诱导的有限滤过的分次对象。下文的定理 20.U 展开此有限情形的收敛计算。[Lurie, HA, §1.2.2，改用上同调次数](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=52)

**定义 20.M.** exact couple 由一对双次数对象 $D,E$ 和三个次数固定的态射

$$
D\xrightarrow{i}D,\qquad D\xrightarrow{j}E,\qquad E\xrightarrow{k}D
$$

组成，使得三角形

$$
D\xrightarrow{j}E\xrightarrow{k}D\xrightarrow{i}D
$$

在 heart 中正合。由 exact couple 定义微分

$$
d=jk:E\to E,
$$

正合性给出 $kj=0$，从而 $d^2=0$。导出正合偶取 $D'=\operatorname{im}i$ 与 $E'=\ker d/\operatorname{im}d$。对 $i'$ 限制 $i$；对 $j'$ 将 $ix$ 送到 $[jx]$；对 $k'$ 将闭类 $[z]$ 送到 $kz$。第二个公式有定义，因为 $\ker i=\operatorname{im}k$，更换 $x$ 会使 $jx$ 相差一个 $jk$ 的像。第三个公式有定义，因为 $d z=0$ 蕴含 $kz\in\ker j=\operatorname{im}i$，而 $k$ 在 $\operatorname{im}j$ 上为零。

例如若 $j'(ix)=0$，则 $jx=jky$ 对某个 $y$ 成立，所以 $x-ky\in\ker j=\operatorname{im}i$，而 $iky=0$，故 $ix\in\operatorname{im}i'$。若 $k'[z]=0$，则 $kz=0$，写 $z=jx$ 就得到 $[z]=j'(ix)$。若 $w\in D'$ 且 $i'w=0$，写 $w=kz$；因 $w\in D'=\ker j$，有 $dz=0$，故 $w=k'[z]$。反向各包含由原偶的相邻复合为零给出。在阿贝尔范畴中，代表元计算可沿满态射拉回后取广义元素，或直接按像与商的因子分解理解。逐次作同样的像和商得到后续各页。

**构造 20.N.** 滤过对象

$$
\cdots\to F_{p-1}X\to F_pX\to F_{p+1}X\to\cdots
$$

给出余纤维三角

$$
F_{p-1}X\to F_pX\to\operatorname{gr}_pX\to\Sigma F_{p-1}X.
$$

对这些三角取上同调并按 $p$ 排列，得到 exact couple。取 $D_1^{p,q}=H^{p+q}(F_pX)$，则 $i$ 来自滤过映射，$j$ 来自到 $\operatorname{gr}_p X$ 的商映射，$k$ 是连接映射到 $H^{p+q+1}(F_{p-1}X)$。其 $E_1$ 页为

$$
E_1^{p,q}=H^{p+q}(\operatorname{gr}_pX),
$$

第一个微分 $jk$ 把滤过次数降一。第 $r$ 页的微分用 $i^{r-1}$ 提升连接映射，再取相应层商，故把滤过次数降 $r$，总次数仍升一。

**定义 20.O.** 本节的强收敛指诱导到每个 $H^n(X)$ 上的滤过穷尽、分离且完备，并且 $E_\infty^{p,n-p}$ 识别为该滤过的第 $p$ 个分次对象。有限滤过自动满足这三个滤过条件。由各分次对象恢复目标仍可能需要求解有限个扩张。例如给 $\mathbb Z/4$ 滤上子群 $2\mathbb Z/4$，给 $(\mathbb Z/2)^2$ 滤上第一因子。两者集中在度数 $0$，谱序列的两个非零项都是 $\mathbb Z/2$，且不存在非零微分，但目标分别是非分裂扩张与分裂扩张。

**定义 20.T.** 递增滤过对象 $F_\bullet X$ 称为有限滤过，若存在整数 $a\le b$，使得

$$
F_pX\simeq0\quad(p<a),\qquad
F_pX\longrightarrow X\text{ 为等价}\quad(p\ge b).
$$

此时 $X$ 只由有限多个 graded pieces $\operatorname{gr}_aX,\dots,\operatorname{gr}_bX$ 组成。

**定理 20.U（有限滤过的收敛）.** 设 $C$ 带有 t-结构，$X$ 为有限滤过对象。由构造 20.N 得到的谱序列在每个总次数上强收敛到 $H^*(X)$ 上的有限滤过；更精确地，

$$
E_\infty^{p,q}\cong
\operatorname{gr}_pH^{p+q}(X).
$$

**证明.** 所有页只可能在 $a\le p\le b$ 非零，故页数超过 $b-a$ 后，任何进出的微分都为零。对于固定的 $p,n$，可在初始正合偶中计算稳定页。经过 $r-1$ 次导出，留下的初始循环是 $k^{-1}(\operatorname{im} i^{r-1})$，已消去的边界是 $j(\ker i^{r-1})$，其中 $i$ 的源、靶沿滤过次数移动。这两个描述由 $d=jk$ 和每次将 $D$ 替换为 $\operatorname{im}i$ 逐次得到。

取 $r$ 足够大，$k$ 的目标中的 $\operatorname{im} i^{r-1}$ 来自零滤过层，故稳定循环为 $\ker k=\operatorname{im}j$。而作用到 $H^n(F_pX)$ 的边界来自那些在将来的一层变零的元素，此时就是 $\ker(H^n(F_pX)\to H^n(X))$ 的 $j$ 像。又 $\ker j$ 为 $H^n(F_{p-1}X)\to H^n(F_pX)$ 的像。于是 $E_\infty^{p,n-p}$ 为 $\operatorname{im}(H^n(F_pX)\to H^n(X))$ 除以 $\operatorname{im}(H^n(F_{p-1}X)\to H^n(X))$，正是目标的分次对象。诱导滤过有限，故得到强收敛。$\square$

**定义 20.V.** 递增滤过 $F_\bullet X$ 称为 exhaustive，若自然映射

$$
\operatorname*{colim}_pF_pX\to X
$$

是等价。称为 separated，若

$$
\lim_{m\ge0}F_{-m}X\simeq0
$$

其中极限沿逆塔 $F_0X\leftarrow F_{-1}X\leftarrow F_{-2}X\leftarrow\cdots$ 计算。称为 complete，若下列自然映射为等价：

$$
X\longrightarrow\lim_{m\ge0} X/F_{-m}X.
$$

在这个对象层面的定义下，若有关极限存在，两条件等价。逐项取纤维 $F_{-m}X$，再用极限保持纤维，就得到完成映射的纤维为 $\lim_{m\ge0}F_{-m}X$。

## 20.8 截断塔与收敛

**定义 20.W.** 带 t-结构的稳定 $\infty$-范畴称为 left complete，若下列比较函子是等价：

$$
C\longrightarrow\lim_{n\ge0} C_{\le n},\qquad
X\longmapsto(\tau_{\le n}X)_{n\ge0}.
$$

右侧的 $\infty$-范畴由相容的截断塔组成，过渡函子是 $\tau_{\le n}:C_{\le n+1}\to C_{\le n}$。左完备性要求 $X\to\lim_n\tau_{\le n}X$ 对每个 $X$ 为等价，还要求每个相容截断塔 $(X_n)$ 都由某个 $X$ 的截断给出。对偶地，right complete 指 $C^{op}$ 带对偶 t-结构时 left complete，此时 $\operatorname*{colim}_{n\ge0}\tau_{\ge -n}X\to X$ 为等价。[Lurie, HA, §1.2.1，命题 1.2.1.17 后的定义](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=45)

**外部输入定理 20.X（有界下方递增滤过的收敛）.** 设稳定 $\infty$-范畴 $C$ 有序列余极限，其 t-结构的 $C_{\le0}$ 对序列余极限封闭。设滤过 $F_\bullet X$ 穷尽，并且 $F_pX\simeq0$ 对充分小的 $p$ 成立。对每个 $p,q$，从 $E_r^{p,q}$ 出发的微分在充分大的 $r$ 上为零，后续各页形成一列满态射。其余极限 $E_\infty^{p,q}$ 同构于 $H^{p+q}(X)$ 上诱导滤过的第 $p$ 个分次对象，该滤过穷尽。这里 $E_\infty$ 取余极限，逐项最终稳定需另行检验，例如可用命题 20.Z 的局部有限性条件。[Lurie, HA, 命题 1.2.2.14，改用上同调次数](https://people.math.harvard.edu/~lurie/papers/HA.pdf#page=52)

**例子 20.Y（Postnikov 谱序列）.** 对带 t-结构且 left complete 的稳定 $\infty$-范畴，Postnikov tower

$$
\cdots\to\tau_{\le n}X\to\tau_{\le n-1}X\to\cdots
$$

的相邻层由上同调对象控制。具体地，$\operatorname{fib}(\tau_{\le n}X\to\tau_{\le n-1}X)\simeq\Sigma^n H^{-n}(X)$。若对这座塔应用一个上同调函子，截断三角给出正合偶。把谱序列的分次结果识别为这个函子在 $X$ 上的值时，还须检验该函子与塔极限的相容性以及相应的谱序列收敛条件。

**命题 20.Z.** 若滤过 $F_\bullet X$ 有界下方且 exhaustive，并且对每个总次数 $n$ 只有有限多个 $p$ 使 $H^{n}(\operatorname{gr}_pX)$ 非零，则相应谱序列在总次数 $n$ 上不存在无限进入或离开该次数的微分。

**证明.** 固定总次数 $n$。进入该次数的微分来自总次数 $n-1$，离开的微分到达总次数 $n+1$。按假设，这三个总次数上初始页的非零项分别只占有限多个滤过位置，后续页也只能在这些位置非零。$d_r$ 把滤过次数降低 $r$，故 $r$ 超过这些位置间的最大距离后，不能再有涉及总次数 $n$ 的非零微分。因此该总次数上的页稳定。$\square$

## 练习

[查看本章题解](SOLUTIONS.md#第二十章)

<div data-mb-exercise="ct-20-1">

**练习 20.1.** 证明 pointed 普通范畴中的零态射来自零对象。

</div>

<div data-mb-exercise="ct-20-2">

**练习 20.2.** 在链复形中写出映射锥，并比较余纤维。

</div>

<div data-mb-exercise="ct-20-3">

**练习 20.3.** 在 $D(\mathbb Z)$ 中取度数 $0$ 的态射 $f=2:\mathbb Z/4\to\mathbb Z/4$。用两项复形计算 $\operatorname{cofib}(f)$ 的上同调，再读出心中 $f$ 的核与余核。

</div>

<div data-mb-exercise="ct-20-4">

**练习 20.4.** 查阅谱的 sequential spectrum 模型，并写出结构映射。

</div>

<div data-mb-exercise="ct-20-5">

**练习 20.5.** 解释 heart 为阿贝尔范畴为何需要稳定性和 t-结构公理。

</div>

<div data-mb-exercise="ct-20-6">

**练习 20.6.** 用稳定性证明 $\Omega\Sigma X\simeq X$。

</div>

<div data-mb-exercise="ct-20-7">

**练习 20.7.** 设 $F:C\to D$ 是正合函子。证明 $F(\Sigma X)\simeq\Sigma F(X)$。

</div>

<div data-mb-exercise="ct-20-8">

**练习 20.8.** 写出 sequential prespectrum 的伴随结构映射 $E_n\to\Omega E_{n+1}$。

</div>

<div data-mb-exercise="ct-20-9">

**练习 20.9.** 写出球面预谱 $E_n=S^n$ 的结构映射。比较 $S^0$ 与 $\Omega S^1$ 的连通分支，判定这个预谱是否已经是 $\Omega$-谱。

</div>

<div data-mb-exercise="ct-20-10">

**练习 20.10.** 用外部输入定理 20.D 写出如何从带悬挂的 $hC$ 读取映射谱的各次同伦群，并指出谱富化还直接指定哪些数据。

</div>

<div data-mb-exercise="ct-20-11">

**练习 20.11.** 证明正合函子诱导 $hC(\Sigma^nX,Y)\to hD(\Sigma^nFX,FY)$。

</div>

<div data-mb-exercise="ct-20-12">

**练习 20.12.** 说明为什么 ring spectrum 应被看作 $\mathbf{Sp}$ 中的 $E_1$-代数。

</div>

<div data-mb-exercise="ct-20-13">

**练习 20.13.** 解释为什么 $H^0(\operatorname{fib}(f))$ 落在 heart 中。

</div>

<div data-mb-exercise="ct-20-14">

**练习 20.14.** 对 heart 中态射 $f:A\to B$，写出余核的泛性质并与 $H^0(\operatorname{cofib}(f))$ 比较。

</div>

<div data-mb-exercise="ct-20-15">

**练习 20.15.** 对两步滤过 $0\to F_0X\to X$，写出 associated graded 对象。

</div>

<div data-mb-exercise="ct-20-16">

**练习 20.16.** 在 exact couple 中证明 $d^2=0$。

</div>

<div data-mb-exercise="ct-20-17">

**练习 20.17.** 对有限滤过说明为什么每个总次数上只有有限多个 $E_1^{p,q}$ 非零。

</div>

<div data-mb-exercise="ct-20-18">

**练习 20.18.** 解释 $E_\infty$ 页为什么通常只给出目标对象的 associated graded，而不是直接给出目标对象本身。

</div>

<div data-mb-exercise="ct-20-19">

**练习 20.19.** 在任意有 biproduct 的范畴中，写出两个态射 $f,g:A\to B$ 的和 $f+g$ 的定义。

</div>

<div data-mb-exercise="ct-20-20">

**练习 20.20.** 证明加性范畴中若 $\ker(f)=0$，则 $f$ 是 monomorphism。

</div>

<div data-mb-exercise="ct-20-21">

**练习 20.21.** 对导出范畴中由短正合列 $0\to A\to B\to C\to0$ 给出的三角，写出外部输入定理 20.R 的长正合列。

</div>

<div data-mb-exercise="ct-20-22">

**练习 20.22.** 对三步滤过 $0\to F_0X\to F_1X\to X$，列出所有 $\operatorname{gr}_pX$。

</div>

<div data-mb-exercise="ct-20-23">

**练习 20.23.** 说明有限滤过为什么排除谱序列中的无限扩张问题。

</div>

<div data-mb-exercise="ct-20-24">

**练习 20.24.** 在标准 t-结构下，解释为什么复形的通常上同调对象属于 heart。

</div>

<div data-mb-exercise="ct-20-25">

**练习 20.25.** 解释 exhaustive filtration 的含义。

</div>

<div data-mb-exercise="ct-20-26">

**练习 20.26.** 比较 separated 与 complete 两个条件。

</div>

<div data-mb-exercise="ct-20-27">

**练习 20.27.** 写出 left complete t-结构的定义。

</div>

<div data-mb-exercise="ct-20-28">

**练习 20.28.** 说明为什么有限滤过自动满足完备性问题中的大多数收敛障碍。

</div>

<div data-mb-exercise="ct-20-29">

**练习 20.29.** 对 Postnikov tower，指出其 graded pieces 与 cohomology objects 的关系。

</div>

<div data-mb-exercise="ct-20-30">

**练习 20.30.** 证明命题 20.Z 中“有限多个非零项”如何排除无限微分链。

</div>

<div data-mb-exercise="ct-20-31">

**练习 20.31.** 证明稳定 $\infty$-范畴中 $\operatorname{fib}(f)\simeq\Omega\operatorname{cofib}(f)$ 的来源。

</div>

<div data-mb-exercise="ct-20-32">

**练习 20.32.** 设 $F:C\to D$ 保持零对象和有限余极限。证明 $F$ 与环路函子相容。

</div>

<div data-mb-exercise="ct-20-33">

**练习 20.33.** 解释为什么三角范畴上的 exact functor 不一定包含映射谱层面的信息。

</div>
