# 第五十一章：范畴 Galois 理论、Descent 与有效下降

[第五十章](50_stacks_gerbes_and_nonabelian_cohomology.md)在一个已知的栈中粘合对象及同构。这里反过来，先给一个映射 $p:E\to B$，判断切片 $\mathcal C_{/B}$ 能否由 $\mathcal C_{/E}$ 和同纤维的过渡数据恢复。仍以[第二十一章](21_higher_topos_theory.md)的三点到两点为例，先写出对象和态射怎样下降，再把这份过渡数据识别为[第七章](07_monads_and_algebras.md)中的单子代数。

## 51.1 Descent datum

**定义 51.1.** 设 $p:E\to B$ 为有 pullback 的范畴 $\mathcal C$ 中态射。对象 $X\to E$ 的 descent datum 是同构

$$
\theta:\pi_1^*X\xrightarrow{\sim}\pi_2^*X
$$

定义在 $E\times_BE$ 上。沿对角线拉回须得到恒等；沿三重纤维积的投影 $\pi_{ij}$ 拉回须满足 $\pi_{23}^*\theta\circ\pi_{12}^*\theta=\pi_{13}^*\theta$。

**定义 51.2.** 下降范畴 $\operatorname{Desc}(p)$ 的对象为带下降数据的 $E$ 上对象。态射 $u:(X,\theta_X)\to(Y,\theta_Y)$ 是 $E$ 上的态射，并满足 $\pi_2^*u\circ\theta_X=\theta_Y\circ\pi_1^*u$。

**命题 51.3.** 拉回 $p^*:\mathcal C_{/B}\to\mathcal C_{/E}$ 诱导比较函子

$$
\operatorname{cmp}_p:\mathcal C_{/B}\longrightarrow\operatorname{Desc}(p).
$$

**证明.** 给定 $Y\to B$，拉回得 $p^*Y=E\times_BY\to E$。在 $E\times_BE$ 上，两种拉回都典范同构于 $E\times_BE\times_BY$，它们之间的同构给出下降数据。对角条件与三重交相容性都由拉回的泛性质给出。$B$ 上的态射拉回后与这些典范同构相容。$\square$

## 51.2 有效下降

**定义 51.4.** 态射 $p:E\to B$ 称为有效下降态射（effective descent morphism），若 $\operatorname{cmp}_p$ 是范畴等价。本质满性说每份下降数据来自全局对象；完全忠实性说全局态射可由相容的局部态射唯一恢复。

**集合中的计算.** 对满射 $p:E\to B$，把 $X\to E$ 写成族 $(X_e)_{e\in E}$。下降同构在 $(e,e')$ 上给出 $\theta_{e,e'}:X_e\to X_{e'}$，但只在 $p(e)=p(e')$ 时给出。对每个 $b\in B$，令

$$
Y_b=\left(\coprod_{p(e)=b}X_e\right)\big/\!\sim,\qquad
x\in X_e\ \sim\ \theta_{e,e'}(x)\in X_{e'}.
$$

由恒等、逆和复合条件，这些对应本身构成等价关系。每个 $X_e\to Y_{p(e)}$ 都是双射：可把任一代表沿过渡送到 $X_e$，而从 $X_e$ 再回到 $X_e$ 的过渡为恒等。相容的态射逐纤维给出商上的函数；反过来商上的函数也唯一给出相容的局部态射。于是 $\coprod_bY_b\to B$ 重建了原下降数据。

对前述 $p:\{a,b,c\}\to\{0,1\}$，取 $X_a=\{x,y\}$、$X_b=\{u,v\}$、$X_c=\{w\}$，令 $\theta_{a,b}$ 将 $x,y$ 分别送到 $v,u$。商给出 $Y_0=\{\{x,v\},\{y,u\}\}$ 与 $Y_1=\{\{w\}\}$。删掉 $c$ 后，局部数据失去纤维 $Y_1$。取 $B$ 上仅在 $1$ 处有一个元素的对象，从空对象到它的态射拉回后成为同构，在 $B$ 上却不是同构。同样的构造适用于任一非满射所遗漏的点，故集合上的有效下降态射恰是满射。

**命题 51.5.** 若 $p$ 为 isomorphism，则 $p$ 是 effective descent morphism。

**证明.** 若 $p$ 为同构，则 $E\times_BE\cong E$，对角条件迫使下降同构为恒等。故遗忘函子 $\operatorname{Desc}(p)\to\mathcal C_{/E}$ 是等价，而拉回 $p^*$ 也是等价。这两者识别 $\operatorname{cmp}_p$ 为等价。$\square$

**外部输入定理 51.6.** 在 Barr 正合范畴中，有效下降态射恰是正则上满。特别地，Grothendieck topos 中的有效下降态射恰是上满。见 [Janelidze–Sobral，*Descent for regular epimorphisms in Barr exact Goursat categories*，Theorem 1.3(a)–(b)](https://www.mat.uc.pt/preprints/ps/p0903.pdf) 与 [Janelidze–Sobral–Tholen，*Beyond Barr exactness: effective descent morphisms*](https://www.cambridge.org/core/books/categorical-foundations/beyond-barr-exactness-effective-descent-morphisms/22CC0E73C38004AF64190CDE67739B31)。

**证明要点.** 设 $p$ 是正则上满。对全局对象 $X,Y$，相容的局部态射 $p^*X\to p^*Y$ 投影到 $Y$ 后等化了 $p^*X\to X$ 的核偶。这个投影是正则上满，故局部态射唯一经 $X$ 因子化。因子化在 $B$ 上的相容性可在该上满之后检验。这给出完全忠实性，只用到正则性。

为证明本质满性，设 $q:X\to E$ 带下降数据。在 $X$ 上定义内部关系，其广义元素为 $(x,\theta_{q(x),e'}(x))$，其中 $p(e')=p(q(x))$。由第二分量的 $q$ 值可恢复 $e'$，故这确实由单态 $E\times_B X\hookrightarrow X\times X$ 给出。下降律使它成为等价关系。Barr 正合性给出商 $r:X\to Y$，并把这个关系识别为 $r$ 的核偶。$pq$ 经 $Y$ 因子化。

典范映射 $h=(q,r):X\to E\times_B Y$ 是单态，因为具有同一 $r$ 值及同一 $q$ 值的两个元素只可能由恒等过渡相连。正则上满 $E\times_B X\to E\times_B Y$ 经它分解，第一步把 $(e',x)$ 送到 $\theta_{q(x),e'}(x)$。故 $h$ 是同构，且与从 $Y$ 拉回的过渡相容。这给出所需的全局对象。反过来，若下降比较是等价，则 $p^*$ 保守，因为遗忘下降数据的函子保守。将 $p$ 分解为正则上满后接单态 $m$，有 $p^*m$ 是同构，因而 $m$ 是同构。$\square$

## 51.3 单子性判别

**命题 51.7.** 设 $\mathcal C$ 有 pullback。后复合函子

$$
\Sigma_p:\mathcal C_{/E}\to\mathcal C_{/B}
$$

左伴随于 $p^*$，相应 descent monad 是

$$
T=p^*\Sigma_p
$$

在 $\mathcal C_{/E}$ 上的单子。其 Eilenberg--Moore 范畴典范等价于 $\operatorname{Desc}(p)$；因此 $p$ 是 effective descent morphism 当且仅当右伴随 $p^*$ 是 monadic。

**证明.** 写 $q:X\to E$。在切片中，$TX=E\times_B X$，其中到 $E$ 的映射取第一个分量。单子单位为 $x\mapsto(q(x),x)$，乘法忘掉中间的 $E$ 坐标。一个代数的作用记为 $a(e',x)$，表示把 $x$ 送到 $e'$ 上的纤维。这些式子也可以对任意测试对象的广义元素使用，因而适用于一般 $\mathcal C$。单位律与乘法律分别写作

$$
a(q(x),x)=x,\qquad a(e'',a(e',x))=a(e'',x).
$$

取 $\theta_{e,e'}(x)=a(e',x)$。两条代数律给出对角和复合条件，也说明反向过渡给出逆。反过来用 $\theta_{q(x),e'}$ 定义作用即满足两条代数律。代数态射与这些作用的交换，恰好是定义 51.2 的相容性。由此识别 $\operatorname{Alg}_T(\mathcal C_{/E})$ 与 $\operatorname{Desc}(p)$，伴随的比较函子也正对应 $\operatorname{cmp}_p$。$\square$

## 51.4 Galois 结构

**定义 51.8.** 一个范畴 Galois 结构是资料

$$
\Gamma=(\mathcal C,\mathcal X,I,H,\eta,\varepsilon,\mathcal E,\mathcal F),
$$

其中 $I\dashv H$ 是伴随

$$
I:\mathcal C\rightleftarrows\mathcal X:H
$$

而 $\mathcal E\subseteq\operatorname{Mor}(\mathcal C)$、$\mathcal F\subseteq\operatorname{Mor}(\mathcal X)$ 是包含同构、对复合和 pullback 封闭的 extension 类，并满足 $I(\mathcal E)\subseteq\mathcal F$、$H(\mathcal F)\subseteq\mathcal E$。还要求所需 pullback 存在。记 $\mathcal C^{\mathcal E}_{/B}$ 为 $\mathcal C_{/B}$ 中由属于 $\mathcal E$ 的对象组成的全子范畴，对 $\mathcal X$ 同样记号。诱导的伴随 $I^B\dashv H^B$ 中，左伴随 $I^B$ 把 $p$ 送到 $I(p)$，右伴随 $H^B$ 把 $Q\to IB$ 送到 $B\times_{HIB}HQ\to B$。若对每个 $B$，$H^B$ 都完全忠实，则称该结构 admissible。

扩张 $q:B'\to B$ 称为单子扩张（monadic extension），若拉回 $q^*:\mathcal C^{\mathcal E}_{/B}\to\mathcal C^{\mathcal E}_{/B'}$ 具有单子性。这里检验扩张切片上的比较函子。若 $\mathcal E$ 包含所有态射，就回到命题 51.7 的有效下降。

**定义 51.9.** Extension $p:E\to B$ 称为 trivial covering，若单位自然性方块

$$
\begin{array}{c}
E\xrightarrow{\eta_E}HIE\\
\downarrow p\qquad\downarrow HIp\\
B\xrightarrow{\eta_B}HIB
\end{array}
$$

是 pullback。称 $p$ 为 covering，若存在单子扩张 $q:B'\to B$，使 $q^*p$ 为 trivial covering。此时也称 $q$ 分裂 $p$。

**命题 51.10.** 在 admissible Galois 结构中，trivial coverings 在沿 $\mathcal E$ 中态射的 pullback 下稳定。

**证明.** 设 $h:B'\to B$ 属于 $\mathcal E$。按定义 51.9，平凡覆盖在 $B$ 上同构于某个 $B\times_{HIB}HQ\to B$，其中 $Q\to IB$ 属于 $\mathcal F$。由于 $H$ 保持拉回且单位自然，沿 $h$ 拉回后所得对象可写为

$$
B'\times_{HIB'}H(IB'\times_{IB}Q).
$$

$IB'\times_{IB}Q\to IB'$ 仍是扩张。上述对象属于扩张切片右伴随的本质像。Admissibility 使该右伴随全忠实，故原伴随的单位在其本质像上是同构。按 51.9 的单位方块判别，拉回后的覆盖仍平凡。$\square$

## 51.5 正规扩张与 Galois groupoid

**定义 51.11.** 扩张 $p:E\to B$ 称为 normal，若 $p$ 是单子扩张且 $p^*p$ 是 trivial covering，即 $p$ 被自身分裂。

**定义 51.12.** 在 admissible Galois 结构中，normal extension $p:E\to B$ 的 Galois groupoid 由 kernel pair

$$
E\times_BE\rightrightarrows E
$$

逐项施加 $I$ 得到。此时核偶的两个投影都是平凡覆盖，$I$ 保持沿它们形成的复合拉回。这可由 51.10 证明中的拉回计算和 $I^BH^B\cong\operatorname{id}$ 得到，故反射后的复合仍定义在可复合箭头的纤维积上。

**外部输入定理 51.13（范畴 Galois 基本定理）.** 设 $\Gamma$ 是 admissible Galois 结构，$p:E\to B$ 是单子扩张。被 $p$ 分裂的覆盖所成范畴，等价于 Galois 预群胚 $\operatorname{Gal}_\Gamma(p)$ 上的内部离散纤维化范畴，纤维化的分量须属于 $\mathcal F$。该预群胚是把 $I$ 施加到 $p$ 的核偶群胚图形所得，保留复合对的对象及其投影；一般情形下，该对象未必仍是纤维积。若 $p$ 是正规扩张，得到定义 51.12 的内部群胚，等价也可写成该群胚的内部作用，作用对象到基对象的态射须属于 $\mathcal F$。见 [Duckerts-Antoine–Everaert，*A classification theorem for normal extensions*，引言与 §2](https://arxiv.org/abs/1604.02604)。

定理里的单子性先恢复扩张切片上的全局对象与态射。将比较等价限制到拉回后平凡的对象，再由 $I^E\dashv H^E$ 识别平凡扩张的下降数据，便得到内部离散纤维化的描述。

## 51.6 经典例子

**命题 51.14.** 设 $L/K$ 为有限 Galois 扩张，$G=\operatorname{Gal}(L/K)$。带有关于 $K\to L$ 的下降数据的 $L$-向量空间，等价于带半线性 $G$-作用的 $L$-向量空间。标量延拓给出 $K$-向量空间到该范畴的等价。

**证明.** 对有限 Galois 扩张，

$$
L\otimes_KL\cong\prod_{\sigma\in G}L,\qquad
a\otimes b\longmapsto (a\sigma(b))_{\sigma\in G}.
$$

在 $\sigma$ 分量上，两条结构映射分别通过恒等映射与 $\sigma$。按定义 51.1 的方差，先取 $v\mapsto1\otimes v$，再用该分量上的下降同构之逆，得到 $\rho_\sigma(av)=\sigma(a)\rho_\sigma(v)$。三重张量积的 $(\sigma,\tau)$ 分量通过 $a\otimes b\otimes c\mapsto a\sigma(b)\sigma\tau(c)$ 把 cocycle 条件写为 $\rho_\sigma\rho_\tau=\rho_{\sigma\tau}$。所得对应也识别相容态射。最后，$K\to L$ 忠实平坦，命题 35.16 给出 $K$-向量空间与带下降数据的 $L$-向量空间之间的等价，其底层函子是标量延拓。$\square$

以 $\mathbb C/\mathbb R$ 为例，设 $c:V\to V$ 是共轭半线性对合，$V^c$ 是其不动实向量空间。对任意 $v\in V$，令

$$
u=\frac{v+c(v)}2,\qquad w=\frac{v-c(v)}{2i}.
$$

由于 $c(iw)=-ic(w)$，直接代入得 $c(u)=u$、$c(w)=w$，且 $v=u+iw$。若 $u+iw=0$，施加 $c$ 再相减得 $w=0$，继而 $u=0$。因此 $V=V^c\oplus iV^c$ 作为实向量空间，典范映射 $\mathbb C\otimes_{\mathbb R}V^c\to V$ 是带半线性作用的同构。与 $c$ 相容的复线性映射也由其在 $V^c$ 上的实线性限制唯一确定。

**命题 51.15.** Effective descent morphism 在同构替换下不变：若 $e:E'\xrightarrow{\sim}E$ 为 $\mathcal C_{/B}$ 中同构，则 $p:E\to B$ effective descent 当且仅当 $pe:E'\to B$ effective descent。

**证明.** 同构 $e$ 诱导 slice 范畴等价

$$
e^*:\mathcal C_{/E}\simeq\mathcal C_{/E'}
$$

并且由 pullback 与同构的相容性诱导 descent categories 的等价

$$
\operatorname{Desc}(p)\simeq\operatorname{Desc}(pe).
$$

在这些等价下，两个比较函子 $\operatorname{cmp}_p$ 与 $\operatorname{cmp}_{pe}$ 相互对应。因此其中一个为等价当且仅当另一个为等价。$\square$

有限满射的过渡只标记同一纤维内的点；有限 Galois 扩张的过渡还记录标量自同构，所以恢复的是半线性作用。两种计算都先明确重叠处的对象和两个拉回的方向，再检查复合条件及相容态射。

## 练习

[查看本章题解](SOLUTIONS.md#第五十一章)

<div data-mb-exercise="ct-51-1">

**练习 51.1.** 定义 descent datum。

</div>

<div data-mb-exercise="ct-51-2">

**练习 51.2.** 定义 descent category。

</div>

<div data-mb-exercise="ct-51-3">

**练习 51.3.** 构造由拉回 $p^*$ 诱导的下降比较函子 $\operatorname{cmp}_p:\mathcal C_{/B}\to\operatorname{Desc}(p)$。

</div>

<div data-mb-exercise="ct-51-4">

**练习 51.4.** 定义 effective descent morphism。

</div>

<div data-mb-exercise="ct-51-5">

**练习 51.5.** 证明同构是 effective descent morphism。

</div>

<div data-mb-exercise="ct-51-6">

**练习 51.6.** 陈述 topos 中 epimorphism 的有效下降性质。

</div>

<div data-mb-exercise="ct-51-7">

**练习 51.7.** 写出切片间的伴随 $\Sigma_p\dashv p^*$。说明 $p^*\Sigma_p$ 的一个代数作用怎样给出可逆的过渡，并用它判别有效下降。

</div>

<div data-mb-exercise="ct-51-8">

**练习 51.8.** 定义范畴 Galois 结构。

</div>

<div data-mb-exercise="ct-51-9">

**练习 51.9.** 定义 trivial covering 和 covering。

</div>

<div data-mb-exercise="ct-51-10">

**练习 51.10.** 证明 trivial covering 在 pullback 下稳定。

</div>

<div data-mb-exercise="ct-51-11">

**练习 51.11.** 定义 normal extension。

</div>

<div data-mb-exercise="ct-51-12">

**练习 51.12.** 定义 Galois groupoid。

</div>

<div data-mb-exercise="ct-51-13">

**练习 51.13.** 陈述范畴 Galois 基本定理，并说明其中 monadicity 的作用。

</div>

<div data-mb-exercise="ct-51-14">

**练习 51.14.** 解释有限 Galois 扩张中下降数据与半线性群作用的对应。对 $\mathbb C/\mathbb R$，直接证明复向量空间可由半线性共轭对合的不动子空间恢复。

</div>

<div data-mb-exercise="ct-51-15">

**练习 51.15.** 证明 effective descent morphism 在覆盖对象同构替换下不变。

</div>
