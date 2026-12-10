# 第四十一章：范畴逻辑、依赖类型论与 Univalence

给定函数 $f:X\to Y$ 和谓词 $U\subseteq X$，可以问 $y$ 的纤维中是否有满足 $U$ 的元素，也可以保留每一个满足 $U$ 的元素。第一种操作是存在量化，第二种是依赖和。区分这两种操作后，再用拉回解释替换，用路径对象解释恒等类型。检验替换时可沿另一个函数拉回整个问题，比较先量化再拉回和先拉回再量化所得到的数据。

## 41.1 子对象纤维化与谓词

**定义 41.1.** 设 $\mathcal C$ 有有限极限。对象 $X$ 上的子对象偏序 $\operatorname{Sub}_{\mathcal C}(X)$ 是所有单态 $U\hookrightarrow X$ 的同构类，按因子化排序。

**定义 41.2.** 子对象赋值

$$
\operatorname{Sub}_{\mathcal C}:\mathcal C^{op}\to\mathbf{Pos}
$$

把 $f:X\to Y$ 送到 pullback 函子 $f^*:\operatorname{Sub}(Y)\to\operatorname{Sub}(X)$。它称为 $\mathcal C$ 的谓词纤维化。这里取足够大的宇宙，使这些子对象偏序是 $\mathbf{Pos}$ 中的对象。

**命题 41.3.** 若 $\mathcal C$ 有有限极限，则 $\operatorname{Sub}_{\mathcal C}$ 是反变函子。

**证明.** 恒等态射的 pullback 同构于原单态，所以 $(\operatorname{id}_X)^*=\operatorname{id}_{\operatorname{Sub}(X)}$。若 $X\xrightarrow fY\xrightarrow gZ$，则沿 $gf$ 拉回子对象 $U\hookrightarrow Z$ 得到的方块与先沿 $g$ 再沿 $f$ 拉回得到的迭代 pullback 由 pullback 的粘合性质同构。因此 $(gf)^*=f^*g^*$。在子对象同构类上这给出严格函子性。$\square$

**定义 41.4.** 沿用定义 13.10 的 regular category。态射的正则上满与单态射分解中，单态射部分称为像。

**命题 41.5.** 在 regular category 中，任意 $f:X\to Y$ 的拉回函子

$$
f^*:\operatorname{Sub}(Y)\to\operatorname{Sub}(X)
$$

有左伴随 $\exists_f$，把 $U\hookrightarrow X$ 送到复合 $U\to Y$ 的像。若 $u:X'\to X$、$v:Y'\to Y$ 将 $f':X'\to Y'$ 与 $f$ 连成拉回方块，则有 Beck–Chevalley 等式 $v^*\exists_f=\exists_{f'}u^*$。

**证明.** 像是使 $U\to Y$ 经过它的最小子对象。事实上，若 $U\to Y$ 经单态射 $V\hookrightarrow Y$ 因子化，则 $U\to V$ 也等化由像分解中的正则上满所余等化的平行态射对，所以 $U\to V$ 经像因子化。由拉回的泛性质，$U\to Y$ 经 $V$ 因子化当且仅当 $U\le f^*V$，即 $\exists_f(U)\le V\Longleftrightarrow U\le f^*V$。像分解在拉回下稳定，所以把 $U\to Y$ 沿 $v$ 拉回所得的像，既是 $v^*\exists_f(U)$，又是 $\exists_{f'}(u^*U)$。$\square$

取 $X=\{a,b,c\}$、$Y=\{0,1\}$，令 $f(a)=f(b)=0$、$f(c)=1$。当 $U=\{a,b\}$ 时，$\exists_f(U)=\{0\}$。一般在 $\mathbf{Set}$ 中，$y\in\exists_f(U)$ 等价于 $f^{-1}(y)\cap U$ 非空。

## 41.2 Cartesian closed 语义与直觉命题逻辑

**定义 41.6.** 沿用定义 9.6 的 Cartesian closed category，其指数对象由 $-\times A\dashv(-)^A$ 刻画。

**定义 41.7.** 本节用到的 Heyting 结构是：$\mathcal C$ 有有限极限，每个 $\operatorname{Sub}(X)$ 是 Heyting algebra，而且拉回保持 Heyting algebra 的运算。若还要解释任意重索引的全称量词，则另需拉回在子对象偏序上的右伴随与 Beck–Chevalley 条件。

**命题 41.8.** 在定义 41.7 的 Heyting 结构中，$X$ 上谓词的合取由 pullback 给出，蕴含 $P\Rightarrow Q$ 由 $(-)\wedge P$ 的右伴随给出，满足

$$
R\le(P\Rightarrow Q)\quad\Longleftrightarrow\quad R\wedge P\le Q
$$

其中 $P,Q,R$ 都是 $X$ 的子对象。

**证明.** 子对象偏序中的 meet 由两个单态 $P,Q\hookrightarrow X$ 在 $X$ 上的 pullback 给出。Heyting implication 按定义是 $(-)\wedge P$ 的右伴随，因此满足所列自然双条件。$\square$

在 $\mathbf{Set}$ 中，$\forall_f(U)=\{y\in Y\mid f^{-1}(y)\subseteq U\}$，因为 $f^*V\subseteq U$ 恰好要求 $V$ 中每个点的整个纤维都落在 $U$ 中。若 $f^{-1}(y)=\varnothing$，则 $y\in\forall_f(U)$。

**外部输入定理 41.9.** Elementary topos 是 Barr-exact，每个 slice $\mathcal E/X$ 是 Cartesian closed，且每个 $\operatorname{Sub}_{\mathcal E}(X)$ 是 Heyting algebra。[McLarty，《Elementary Categories, Elementary Toposes》，第 16 章的像分解与引理 16.17–16.18，定理 17.2、17.5，练习 17.12 后的讨论](https://pages.jh.edu/rrynasi1/NewFoundations4Math/Literature/Textbooks/McLarty1992ElementaryCategoriesElementaryToposes.pdf)。

## 41.3 局部 Cartesian closed 范畴与依赖类型

**定义 41.10.** 范畴 $\mathcal C$ 称为 locally Cartesian closed category，若 $\mathcal C$ 有有限极限，且每个 slice $\mathcal C/X$ 都是 Cartesian closed。

**定义 41.11.** 给定 $f:X\to Y$，替换函子为 pullback

$$
f^*:\mathcal C/Y\to\mathcal C/X.
$$

其左伴随若存在，记作 $\Sigma_f$；其右伴随若存在，记作 $\Pi_f$。在类型论语义中，$\Sigma_f$ 解释依赖和类型，$\Pi_f$ 解释依赖函数类型。

**命题 41.12.** 对任意有 pullback 的范畴，$f^*:\mathcal C/Y\to\mathcal C/X$ 有左伴随 $\Sigma_f$，其中 $\Sigma_f(U\to X)$ 为复合 $U\to X\xrightarrow fY$。

**证明.** 对 $p:U\to X$ 与 $q:V\to Y$，slice 中态射 $\Sigma_f(p)\to q$ 是交换三角

$$
U\to V\to Y
$$

且复合等于 $fp$。另一方面，态射 $p\to f^*q$ 是从 $U$ 到 pullback $X\times_YV$ 的态射，使到 $X$ 的分量为 $p$。由 pullback 泛性质，这等价于给出 $U\to V$ 且 $q(U\to V)=fp$。于是

$$
\operatorname{Hom}_{\mathcal C/Y}(\Sigma_f p,q)\cong
\operatorname{Hom}_{\mathcal C/X}(p,f^*q),
$$

自然于 $p,q$。$\square$

沿用第 41.1 节的 $f$ 与 $U$，$\Sigma_f(U\hookrightarrow X)$ 在 $0$ 上的纤维是 $\{a,b\}$，在 $1$ 上的纤维为空。对一般 regular category，$\exists_f(U)$ 是 $\Sigma_f(U\hookrightarrow X)$ 的像。这里 $0$ 上的两个见证给出同一个真值。

**命题 41.13.** 若 $\mathcal C$ locally Cartesian closed，则每个 $f^*$ 有右伴随 $\Pi_f$。

**证明.** 给定 $p:P\to X$，在 $\mathcal C/Y$ 中把 $P$ 和 $X$ 分别视为经 $fp$ 与 $f$ 映到 $Y$ 的对象。后合成 $p$ 诱导 slice 指数对象之间的箭头 $p^X:P^X\to X^X$。令

$$
\Pi_f(P)=P^X\times_{X^X}1_{\mathcal C/Y},
$$

其中 $1_{\mathcal C/Y}\to X^X$ 对应 $\operatorname{id}_X$。从 $Z\to Y$ 到该拉回的态射恰好是从 $Z\times_YX$ 到 $P$ 的 $Y$ 上态射，并且与 $p$ 复合等于 $Z\times_YX\to X$。这就是 $\mathcal C/X$ 中从 $f^*Z$ 到 $P$ 的态射。该双射随 $Z$ 与 $p$ 自然，故 $f^*\dashv\Pi_f$。$\square$

## 41.4 Comprehension categories

**定义 41.14.** 一个 comprehension category 由 fibration $p:\mathcal T\to\mathcal C$ 和函子

$$
\chi:\mathcal T\to\mathcal C^{\to}
$$

组成，满足 $\operatorname{cod}\chi=p$，且 $\chi$ 把 Cartesian 态射送到拉回方块。对象 $\Gamma\in\mathcal C$ 解释上下文，纤维 $\mathcal T_\Gamma$ 的对象解释 $\Gamma$ 中的类型，$\chi(A):\Gamma.A\to\Gamma$ 解释上下文扩张。

**定义 41.15.** 给定 $A\in\mathcal T_\Gamma$，$A$ 的项是 $\mathcal C$ 中 section

$$
s:\Gamma\to\Gamma.A
$$

满足 $\chi(A)s=\operatorname{id}_\Gamma$。

**命题 41.16.** comprehension category 中替换沿 $f:\Delta\to\Gamma$ 由 Cartesian lift 给出，并与上下文扩张的 pullback 相容。

**证明.** Fibration 的 Cartesian lift 给出 $f^*A\in\mathcal T_\Delta$ 和 Cartesian 态射 $f^*A\to A$。Comprehension 函子 $\chi$ 按定义把该 Cartesian 态射送到 pullback 方块

$$
\begin{array}{ccc}
\Delta.f^*A&\to&\Gamma.A\\
\downarrow&&\downarrow\\
\Delta&\xrightarrow f&\Gamma .
\end{array}
$$

给定项 $s:\Gamma\to\Gamma.A$，由拉回的泛性质，$f$ 与 $sf$ 诱导唯一的截面 $s[f]:\Delta\to\Delta.f^*A$。对 $g:\Theta\to\Delta$，复合 Cartesian lift 给出 $(fg)^*A\cong g^*f^*A$ 的典范同构，两种方式替换所得的截面也在此同构下对应。若要逐字解释替换的判断等式，还须选取使恒等和复合严格保持的重索引数据。$\square$

## 41.5 恒等类型与路径对象

**定义 41.17.** 设底范畴有有限极限，配有 weak factorization system $(\mathcal L,\mathcal R)$，以 $\mathcal R$ 中的态射作显示映射。显示映射 $p:E\to B$ 的路径对象来自相对对角线的因子化

$$
E\xrightarrow{r}\operatorname{Id}_p(E)\xrightarrow{q}E\times_BE
$$

其中 $r\in\mathcal L$、$q\in\mathcal R$。反身性由 $r$ 给出。给定动机 $d:D\to\operatorname{Id}_p(E)$ 属于 $\mathcal R$，以及满足 $ds=r$ 的 $s:E\to D$，提升性质给出 $J:\operatorname{Id}_p(E)\to D$，满足 $dJ=\operatorname{id}$ 与 $Jr=s$。后一个等式是消去子的计算规则。

**外部输入定理 41.18.** 有限极限范畴上的 weak factorization system，配合各 slice 中对右类态射函子性地选取的、沿基变换稳定的路径对象，给出内涵 Martin-Löf 恒等类型的一种模型。应用到具体的严格语法时还须说明所用的相容性数据，特别是消去子在替换下如何选取。[Awodey–Warren，定理 3.1 与第 4 节](https://www.contrib.andrew.cmu.edu/~awodey/preprints/homotopy.pdf)。

**命题 41.19.** 在 groupoid 范畴语义中，对象的恒等类型由同构集给出。

**证明.** 取箭头群胚 $G^{[1]}$，对象是 $G$ 中的箭头，态射是交换方块。函子 $G\to G^{[1]}$ 把 $x$ 送到 $\operatorname{id}_x$。两个恒等箭头间的方块由一条边唯一决定，每条箭头 $u:x\to y$ 也都通过 $(\operatorname{id}_x,u)$ 与 $\operatorname{id}_x$ 同构，故该函子是等价。端点函子 $G^{[1]}\to G\times G$ 是等构纤维化，因为 $u$ 可沿端点的同构 $(a:x\to x',b:y\to y')$ 提升到 $bua^{-1}:x'\to y'$。端点固定时，纤维是以 $\operatorname{Iso}_G(x,y)$ 为对象集的离散群胚，给出所求恒等类型。$\square$

## 41.6 Univalence 与 $\infty$-topos 语义

**定义 41.20.** 在同伦语义中，universe 是一个 fibration $p:\mathcal U_\bullet\to\mathcal U$，其拉回分类一类小类型。它称为 univalent，若对任意 $A,B:\Gamma\to\mathcal U$，由沿路径运输得到的典范映射

$$
\operatorname{idtoequiv}:\operatorname{Id}_{\mathcal U}(A,B)\longrightarrow\operatorname{Equiv}_\Gamma(A,B)
$$

是等价。

**外部输入定理 41.21.** 设 $\kappa$ 为强不可达基数。Kan 单纯集模型有分类逐维纤维基数小于 $\kappa$ 的 Kan fibrations 的 univalent universe。在 $\infty$-topos 中，对所有充分大的正则基数 $\lambda$，相对 $\lambda$-紧态射有对象分类器。该表示把到分类对象的映射空间识别为这些态射及其等价组成的空间，因而给出 univalence。[Kapulkin–Lumsdaine，第 2.1 节与定理 3.4.1](https://ems.press/content/serial-article-files/32555)，[Lurie，《Higher Topos Theory》，定义 6.1.6.1 与定理 6.1.6.8](https://www.math.ias.edu/~lurie/papers/HTT.pdf)。

**命题 41.22.** Univalence 把类型等价转化为 identity path，因而允许沿该 path 作依赖运输。

**证明.** 设 $e:A\simeq B$ 为同一 universe 中两个类型的等价。Univalence 给出等价

$$
\operatorname{Id}_{\mathcal U}(A,B)\simeq \operatorname{Equiv}(A,B),
$$

故 $e$ 对应一个路径 $p:A=B$。类型论的消去规则允许沿该 identity path 运输任意依赖于 universe 元素的构造，因此依赖于 $A$ 的结构可沿 $p$ 运输到依赖于 $B$ 的结构。这是 propositional/path equality 下的运输，并不把 $A$ 与 $B$ 变成 judgmentally 相同的语法表达式。$\square$

## 41.7 几何逻辑与逆像函子

**定义 41.23.** 几何公式从原子公式（包括等式）出发，用有限合取、小族析取和存在量词生成。空合取是 $\top$，空析取是 $\bot$。几何理论的公理是有限上下文中的相继式 $\varphi\vdash_{\vec x}\psi$，其中 $\varphi,\psi$ 都是几何公式。

**命题 41.24.** 几何态射 $f:\mathcal E\to\mathcal F$ 的逆像函子 $f^*$ 保持几何逻辑的解释。

**证明.** $f^*$ 保持有限极限，因而保持上下文积、等式所用的等化子、有限合取和替换所用的拉回。它保持单态射，又作为左伴随保持余等化子，故保持正则上满与单态射分解给出的像。存在量词取投影下的像，小族析取取各子对象之余积映到上下文的像。对公式构造归纳，得到解释的子对象相容。相继式断言一个子对象经过另一个子对象因子化，$f^*$ 也保持该因子化。$\square$

## 41.8 上下文、纤维与恒等类型

第 44 章用几何相继式指定语法范畴中的覆盖。第 45 章把关系复合写成合取后对中间变量存在量化，此时命题 41.5 的像与拉回相容性直接进入计算。

## 练习

[查看本章题解](SOLUTIONS.md#第四十一章)

<div data-mb-exercise="ct-41-1">

**练习 41.1.** 定义子对象偏序 $\operatorname{Sub}_{\mathcal C}(X)$。

</div>

<div data-mb-exercise="ct-41-2">

**练习 41.2.** 证明子对象赋值关于态射反变。

</div>

<div data-mb-exercise="ct-41-3">

**练习 41.3.** 定义 regular category。

</div>

<div data-mb-exercise="ct-41-4">

**练习 41.4.** 令 $\pi:\{0,1\}\times\{a,b\}\to\{0,1\}$ 为投影，取子对象 $S=\{(0,a),(0,b),(1,b)\}$。求 $\exists_\pi(S)$、$\forall_\pi(S)$，以及 $\Sigma_\pi(S\hookrightarrow\{0,1\}\times\{a,b\})$ 在 $0$ 和 $1$ 上的纤维大小。

</div>

<div data-mb-exercise="ct-41-5">

**练习 41.5.** 定义 Cartesian closed category。

</div>

<div data-mb-exercise="ct-41-6">

**练习 41.6.** 说明 Heyting implication 的伴随刻画。

</div>

<div data-mb-exercise="ct-41-7">

**练习 41.7.** 定义 locally Cartesian closed category。

</div>

<div data-mb-exercise="ct-41-8">

**练习 41.8.** 证明 $\Sigma_f\dashv f^*$。

</div>

<div data-mb-exercise="ct-41-9">

**练习 41.9.** 解释 $\Pi_f$ 如何对应依赖函数类型。

</div>

<div data-mb-exercise="ct-41-10">

**练习 41.10.** 定义 comprehension category。

</div>

<div data-mb-exercise="ct-41-11">

**练习 41.11.** 说明项为何是上下文扩张的 section。

</div>

<div data-mb-exercise="ct-41-12">

**练习 41.12.** 用 groupoid 解释恒等类型。

</div>

<div data-mb-exercise="ct-41-13">

**练习 41.13.** 定义 univalent universe。

</div>

<div data-mb-exercise="ct-41-14">

**练习 41.14.** 证明几何态射逆像保持几何逻辑解释。

</div>
