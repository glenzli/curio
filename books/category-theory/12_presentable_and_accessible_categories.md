# 第十二章：可表现范畴与可达范畴

给定集合 $S$，它的有限子集可以逐步增大，最后取并集恢复 $S$。有限集合到这个并集的映射已在某个有限阶段出现，两条映射是否相等也能在一个有限阶段检验。本章把这两项性质分别推广为由小族对象生成和 $\kappa$-紧性，并用它们证明预层范畴的局部有限可表现性。小性沿用附录 A 的约定。

## 12.1 正则基数与滤过性

**定义 12.1.** 本章的正则基数均为 $\mathcal U$-小的无限基数。这样的基数 $\kappa$ 称为正则，若任意少于 $\kappa$ 个小于 $\kappa$ 的基数之和仍小于 $\kappa$。

**定义 12.2.** 小范畴 $\mathcal J$ 称为 $\kappa$-滤过，若每个来自态射数严格小于 $\kappa$ 的范畴 $\mathcal I$ 的图形 $\mathcal I\to\mathcal J$ 都有余锥。取 $\mathcal I=\varnothing$ 得出 $\mathcal J$ 非空。$\omega$-滤过通常称为滤过。

**例子 12.3.** 若非空偏序集中的任意两个元素有共同上界，则每个有限图形都有余锥。因此这样的偏序集作为范畴是滤过的。例如有限子集偏序集 $\operatorname{Fin}(S)$ 以并集为有限族的上界，以空集保证非空。

## 12.2 紧对象

**定义 12.4.** 设 $\mathcal C$ 有 $\kappa$-滤过余极限。对象 $A\in\mathcal C$ 称为 $\kappa$-紧或 $\kappa$-presentable，若 Hom 函子

$$
\mathcal C(A,-):\mathcal C\to\mathbf{Set}
$$

保持 $\kappa$-滤过余极限。

**例子 12.5.** 集合 $A$ 在 $\mathbf{Set}$ 中是 $\kappa$-紧对象，当且仅当 $|A|<\kappa$。特别地，$\omega$-紧对象恰为有限集合。

**证明.** 设 $|A|<\kappa$，且 $X:\mathcal J\to\mathbf{Set}$ 是 $\kappa$-滤过图形。需证明自然映射

$$
\operatorname{colim}_{j\in\mathcal J}\mathbf{Set}(A,X_j)
\to
\mathbf{Set}\left(A,\operatorname{colim}_{j\in\mathcal J}X_j\right)
$$

是双射。

先证满射。给定函数

$$
f:A\to\operatorname{colim}_{j}X_j,
$$

对每个 $a\in A$，选择指标 $j_a$ 和元素 $x_a\in X_{j_a}$ 表示 $f(a)$。由于 $A$ 的元素数小于 $\kappa$，而 $\mathcal J$ 是 $\kappa$-滤过，存在对象 $j$ 和态射 $j_a\to j$ 同时支配所有 $j_a$。令 $y_a\in X_j$ 为 $x_a$ 的像，得到函数 $g:A\to X_j$。它在余极限中诱导 $f$，故满射。

再证单射。设 $g:A\to X_j$ 与 $h:A\to X_k$ 在 $\operatorname{colim}_jX_j$ 中诱导同一函数。对每个 $a\in A$，元素 $g(a)$ 与 $h(a)$ 由生成集合余极限等价关系的有限折线连接。该折线的指标图形有余锥，故有态射 $u_a:j\to\ell_a$、$v_a:k\to\ell_a$，使 $X(u_a)g(a)=X(v_a)h(a)$。将所有 $j\xrightarrow{u_a}\ell_a\xleftarrow{v_a}k$ 作为同一图形，其中两个端点在图形中各只出现一次。这个形状的态射数小于 $\kappa$，所以它有一个余锥到 $\ell$。余锥在两个端点处给出同一对 $j\to\ell$、$k\to\ell$，因此 $g$ 和 $h$ 的像在 $X_\ell$ 中逐元素相同。

反过来，设 $|A|\geq\kappa$。$A$ 的基数小于 $\kappa$ 的子集按包含构成 $\kappa$-滤过偏序集，因为少于 $\kappa$ 个这样的子集的并仍有基数小于 $\kappa$。这些子集的余极限为 $A$，而 $\operatorname{id}_A$ 不经其中任何一个包含映射分解。所以 $\mathbf{Set}(A,-)$ 不保持该余极限。$\square$

**引理 12.B.** 集合范畴中的滤过余极限与有限极限交换。

**证明.** 先看有限积。在各余极限中取出的有限个分量可以移到同一个阶段，给出比较映射的满射性。若两组有限分量在各自的余极限中相等，由例子 12.5 中的公共阶段判据，所有等式可以在同一阶段成立，给出单射性。空积的比较是同构，因为滤过范畴非空且任意两对象有公共后继。再看一对自然变换 $f,g:X\Rightarrow Y$ 的等化子。若 $x\in X_j$ 所代表的元素在余极限中满足 $f(x)=g(x)$，这一等式在某个后继阶段成立，因此该元素可在那里由等化子中的元素表示。若两个等化子代表在 $\operatorname{colim}X$ 中相等，它们在同一后继阶段已相等，并且都仍属于该阶段的等化子。故比较映射也是双射。由定理 3.8，有限极限可以由有限积和等化子构造。$\square$

## 12.3 可达范畴

**定义 12.6.** 范畴 $\mathcal C$ 称为 $\kappa$-可达，若：

1. $\mathcal C$ 有 $\kappa$-滤过余极限；
2. 存在一个小的 $\kappa$-紧对象全子范畴 $\mathcal C_\kappa$；
3. 每个对象都是 $\mathcal C_\kappa$ 中对象的 $\kappa$-滤过余极限。

若对某个正则基数 $\kappa$ 成立，则称 $\mathcal C$ 可达。

**定义 12.7.** 范畴 $\mathcal C$ 称为局部 $\kappa$-可表现，若它是 $\kappa$-可达且有所有小余极限。称局部可表现，若对某个 $\kappa$ 局部 $\kappa$-可表现。

**例子 12.8.** $\mathbf{Set}$ 是局部 $\omega$-可表现范畴。取有限集合的小骨架作生成族。例子 12.5 给出 $\omega$-紧性，下例给出滤过生成。任意小范畴上的预层范畴将在命题 12.13 中用同样的两个条件处理。

**例子 12.18（集合由有限子集恢复）.** 每个集合 $S$ 都是包含图形 $T\mapsto T$ 的余极限

$$
S\cong\operatorname{colim}_{T\in\operatorname{Fin}(S)}T.
$$

一个从这些有限子集到 $Y$ 的相容映射族，在每个元素的单点子集上给出一个值，因而确定函数 $S\to Y$。相容性保证这个函数在各 $T$ 上恢复给定映射。相反，任意函数 $S\to Y$ 都给出这样的相容族。例子 12.3 已说明指标范畴滤过。

## 12.4 小生成与 Ind 完备化

**定义 12.9.** 对小范畴 $\mathcal A$，$\operatorname{Ind}_\kappa(\mathcal A)$ 是 $\widehat{\mathcal A}$ 中的全子范畴。其对象是与某个由可表预层组成的 $\kappa$-滤过图形的余极限同构的预层，余极限在 $\widehat{\mathcal A}$ 中计算。

**外部输入定理 12.10.** 范畴 $\mathcal C$ 是 $\kappa$-可达，当且仅当它等价于某个小范畴 $\mathcal A$ 的 $\operatorname{Ind}_\kappa(\mathcal A)$。从 $\mathcal C$ 出发，可以取 $\mathcal A$ 为其 $\kappa$-紧对象的小骨架。

局部可表现范畴恰为小范畴的预层范畴的全反射子范畴，要求其包含函子保持某个正则基数的滤过余极限，且在范畴等价意义下理解。分别见 Adámek–Rosický《Locally Presentable and Accessible Categories》命题 2.26 与定理 1.46。

## 12.5 可达函子

**定义 12.11.** 可达范畴之间的函子称为可达函子，若它保持某个正则基数 $\kappa$ 的 $\kappa$-滤过余极限。

**命题 12.12.** 局部可表现范畴之间的左伴随 $F:\mathcal C\to\mathcal D$ 是可达函子。

**证明.** 定理 4.7 表明 $F$ 保持所有小余极限，特别是保持 $\omega$-滤过余极限。两端范畴本身可达，所以 $F$ 满足定义 12.11。$\square$

## 12.6 预层范畴与伴随函子定理

**命题 12.13.** 若 $\mathcal C$ 是小范畴，则预层范畴

$$
\widehat{\mathcal C}=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set})
$$

是局部 $\omega$-可表现范畴。可表预层构成小生成族。取可表预层的有限余极限，便得到一族足以经滤过余极限构造所有预层的 $\omega$-紧对象。

**证明.** 余极限在预层范畴中逐点计算，因此 $\widehat{\mathcal C}$ 有所有小余极限。由第五章预层密度定理，对任意预层 $P$ 有典范同构

$$
P\cong\operatorname*{colim}_{(C,x)\in\int_{\mathcal C}P}yC.
$$

其中 $\int_{\mathcal C}P$ 是 $P$ 的元素范畴。由于 $\mathcal C$ 小且 $P(C)$ 为集合，该元素范畴小。可表预层 $yC$ 对逐点滤过余极限紧：由 Yoneda，

$$
\widehat{\mathcal C}(yC,\operatorname{colim}_jP_j)
\cong
(\operatorname{colim}_jP_j)(C)
\cong
\operatorname{colim}_jP_j(C)
\cong
\operatorname{colim}_j\widehat{\mathcal C}(yC,P_j).
$$

从一个余极限出发的 Hom 集是相应 Hom 集的极限，故由引理 12.B，可表预层的有限余极限仍是 $\omega$-紧对象。此类对象只有小集合多个同构类，因为可以用有限个可表预层及其有限个箭头呈示，而 $\mathcal C$ 小。

最后把密度公式中的小余极限写为有限呈示的滤过余极限。记 $J=\int_{\mathcal C}P$，记图形中对象 $j=(C,x)$ 对应的可表预层为 $D_j=yC$。令 $(O,M)$ 遍历 $J$ 中有限的对象集 $O$ 和有限的箭头集 $M$，要求 $M$ 中每个箭头的端点属于 $O$。对每一对 $(O,M)$ 取余等化子

$$
Q_{O,M}=
\operatorname{coeq}\left(
\coprod_{m:i\to j\ \in M} D_i
\rightrightarrows
\coprod_{i\in O}D_i
\right).
$$

两个箭头在 $m:i\to j$ 的分量上分别为到第 $i$ 个加项的包含，以及沿 $D(m)$ 到第 $j$ 个加项的复合。$(O,M)$ 按逐项包含为滤过偏序集，并集给出有限族的上界，包含关系给出相应的 $Q_{O,M}$ 之间的态射。与所有 $Q_{O,M}$ 相容的映射族，恰是一族从全部 $D_i$ 出发且沿 $J$ 的每条箭头相容的映射：每个对象和每条箭头都进入某个有限呈示。因此 $\operatorname{colim}_{(O,M)}Q_{O,M}\cong P$。这些 $Q_{O,M}$ 都是可表预层的有限余极限，故 $\widehat{\mathcal C}$ 局部 $\omega$-可表现。$\square$

**定义 12.14.** 局部可表现范畴 $\mathcal C$ 的一个小全子范畴 $\mathcal G$ 称为强生成子，若态射 $f:X\to Y$ 是同构当且仅当对所有 $G\in\mathcal G$，

$$
\mathcal C(G,f):\mathcal C(G,X)\to\mathcal C(G,Y)
$$

是双射。

**命题 12.15.** 若 $\mathcal C$ 局部 $\kappa$-可表现，则其 $\kappa$-紧对象的小骨架构成强生成子。

**证明.** 先说明小骨架存在。把任意 $\kappa$-紧对象 $A$ 写成定义 12.6 中小全子范畴内对象的 $\kappa$-滤过余极限。由紧性，$\operatorname{id}_A$ 经某个结构映射 $G_i\to A$ 分解，因此 $A$ 是 $G_i$ 的收缩（retract）。同一对象上同一个幂等态射的两个分裂彼此同构：若 $s r=s'r'$，且 $rs=\operatorname{id}$、$r's'=\operatorname{id}$，则 $r's$ 和 $rs'$ 互逆。由于生成对象只有小集合多个，每个对象的自同态集也小，这些收缩只有小集合多个同构类。

设 $\mathcal G$ 为该小骨架，并假设 $\mathcal C(G,f)$ 对所有 $G\in\mathcal G$ 都是双射。任取 $Z\in\mathcal C$。由局部 $\kappa$-可表现性，可写

$$
Z\cong\operatorname*{colim}_{i\in I}G_i,
$$

其中 $I$ 为小的 $\kappa$-滤过范畴且 $G_i\in\mathcal G$。Hom 函子把第一变量中的余极限变为极限，故

$$
\mathcal C(Z,f)\cong
\lim_{i\in I^{op}}\mathcal C(G_i,f)
$$

也是双射。取 $Z=Y$，满射性给出 $s:Y\to X$ 使 $fs=\operatorname{id}_Y$。取 $Z=X$，由 $f(sf)=f=f\operatorname{id}_X$ 和单射性得 $sf=\operatorname{id}_X$。因此 $f$ 是同构。反向由函子保持同构得出。$\square$

**外部输入定理 12.16（局部可表现范畴的伴随函子定理）.** 设 $\mathcal C,\mathcal D$ 为局部可表现范畴。函子

$$
F:\mathcal C\to\mathcal D
$$

有右伴随，当且仅当 $F$ 保持所有小余极限。函子 $G:\mathcal D\to\mathcal C$ 有左伴随，当且仅当 $G$ 保持所有小极限并且是可达函子。

两条判别的假设有所区别。对于第一条，保持所有小余极限已经包含定义 12.11 所要求的保持滤过余极限。来源见 Riehl《Category Theory in Context》定理 4.6.17 和 Adámek–Rosický 定理 1.66。高阶版本见第 23 章。

## 12.7 生成检测与基数边界

**命题 12.17（紧生成对象检测自然同构）.** 设 $\mathcal C$ 局部 $\kappa$-可表现，$\mathcal G$ 为 $\kappa$-紧对象的小骨架。设 $\mathcal D$ 有 $\kappa$-滤过余极限，且函子

$$
F,G:\mathcal C\to\mathcal D
$$

保持 $\kappa$-滤过余极限。若自然变换 $\eta:F\Rightarrow G$ 在所有 $A\in\mathcal G$ 上的分量 $\eta_A$ 都是同构，则 $\eta$ 是自然同构。

**证明.** 任取 $X\in\mathcal C$。由局部 $\kappa$-可表现性，$X$ 可写为 $\mathcal G$ 中对象的 $\kappa$-滤过余极限：

$$
X\cong\operatorname{colim}_{i\in\mathcal J}A_i.
$$

因 $F,G$ 保持该类余极限，

$$
F X\cong\operatorname{colim}_i F A_i,\qquad
G X\cong\operatorname{colim}_i G A_i.
$$

分量 $\eta_X$ 与由 $\eta_{A_i}$ 诱导的余极限态射相同。每个 $\eta_{A_i}$ 是同构，故其余极限仍是同构。于是所有分量均为同构。$\square$

**例子 12.A（一个生成元与无限多条关系）.** 设 $k$ 为域，$R=k[x_1,x_2,\ldots]$。记 $I_n=(x_1,\ldots,x_n)$，$I=\bigcup_n I_n$。$R$-模 $M=R/I$ 由 $1+I$ 生成。商映射组成滤过图形 $R/I_1\to R/I_2\to\cdots$，其余极限为 $M$。事实上，从各 $R/I_n$ 到任意模的相容映射，等价于一个从 $R$ 出发且消去全部 $I_n$ 的映射，也就是从 $M$ 出发的映射。

考察 $\operatorname{Hom}_R(M,-)$ 是否保持它，得到比较映射

$$
\operatorname{colim}_n\operatorname{Hom}_R(M,R/I_n)
\longrightarrow \operatorname{Hom}_R(M,M).
$$

比较映射的像不包含 $\operatorname{id}_M$。若它经某个 $R/I_n$ 提升，则 $1+I$ 的像在 $R/I_n$ 中非零，因为它再经过商映射会得到 $1+I$。另一方面，$x_{n+1}$ 在 $M$ 中作用为零，但在整环 $R/I_n\cong k[x_{n+1},x_{n+2},\ldots]$ 中乘以 $x_{n+1}$ 不会消去非零元素。这与提升是 $R$-线性矛盾。故这个循环模不是 $\omega$-紧对象。

**例子 12.19（紧性依赖基数）.** 可表现性依赖所选正则基数。一个可数无限集合不是 $\omega$-紧对象，因为它不是有限集合；但它是 $\omega_1$-紧对象，因为其基数小于 $\omega_1$，由例子 12.5 得到 $\omega_1$-紧性。

第二十三章用映射空间替代 Hom 集来定义高阶紧性。沿这条路线阅读时，可以先记住本章的两个独立问题，即给定对象是否足够紧，以及这类对象能否滤过生成整个范畴。

## 练习

[查看本章题解](SOLUTIONS.md#第十二章)

<div data-mb-exercise="ct-12-1">

**练习 12.1.** 证明有限集合是 $\mathbf{Set}$ 中的 $\omega$-紧对象。

</div>

<div data-mb-exercise="ct-12-2">

**练习 12.2.** 证明任意无限集合都不是 $\omega$-紧对象。

</div>

<div data-mb-exercise="ct-12-3">

**练习 12.3.** 证明预层范畴 $\widehat{\mathcal C}$ 由可表预层经小余极限生成。

</div>

<div data-mb-exercise="ct-12-4">

**练习 12.4.** 设 $n\ge 1$，证明循环群 $C_n=\langle x\mid x^n=1\rangle$ 在 $\mathbf{Grp}$ 中是 $\omega$-紧对象。提示：群的滤过余极限可以在底层集合上逐公共阶段定义乘法与取逆。

</div>

<div data-mb-exercise="ct-12-5">

**练习 12.5.** 比较“生成族”和“紧生成”两个概念的差别。

</div>

<div data-mb-exercise="ct-12-6">

**练习 12.6.** 证明预层范畴中的函子 $\widehat{\mathcal C}(yC,-)$ 保持滤过余极限。

</div>

<div data-mb-exercise="ct-12-7">

**练习 12.7.** 用预层密度定理说明为什么可表预层构成生成族。

</div>

<div data-mb-exercise="ct-12-8">

**练习 12.8.** 解释强生成子与“检测同构”的关系。

</div>

<div data-mb-exercise="ct-12-9">

**练习 12.9.** 设 $\mathcal C,\mathcal D$ 局部可表现。解释为什么保所有小余极限的函子 $F:\mathcal C\to\mathcal D$ 自动可达，再分别写出定理 12.16 中存在右伴随与存在左伴随的判别条件。

</div>

<div data-mb-exercise="ct-12-10">

**练习 12.10.** 证明 $\operatorname{Fin}(S)$ 对任意集合 $S$ 都是滤过范畴。

</div>

<div data-mb-exercise="ct-12-11">

**练习 12.11.** 在命题 12.17 中，说明为什么 $\eta_X$ 可识别为同构族 $\eta_{A_i}$ 的余极限。

</div>

<div data-mb-exercise="ct-12-12">

**练习 12.12.** 给出一个对象相对于某个 $\kappa$ 紧、但相对于较小正则基数不紧的例子。

</div>
