# 范畴论答案手册

本文件给出 `books/category-theory/` 当前版本全部练习的参考答案。答案以“检查定义、写出泛性质、标明自然性变量”为原则；对需要大型外部理论的题目，给出标准结论和应核对的来源。

## 序章

[返回章末练习](00_preface_and_scope.md#练习)

<div data-mb-solution="ct-0-1-answer" data-mb-for="ct-0-1">

**答案 0.1.** 每个集合都可以作为离散范畴的对象集。若这些离散范畴能收进一个集合，它们的对象集也会组成一个包含所有集合的集合，与集合论的分离公理矛盾。固定 $\mathcal U\in\mathcal V$ 后，可用 $\mathcal U$ 中的范畴编码构造 $\mathcal V$-小范畴 $\mathbf{Cat}_{\mathcal U}$，见命题 A.5。

</div>

<div data-mb-solution="ct-0-2-answer" data-mb-for="ct-0-2">

**答案 0.2.** 取两个集合 $A,B$ 为输入，取集合 $P$ 及投影 $p_A:P\to A$、$p_B:P\to B$ 为输出。候选泛性质为对每个测试集合 $X$，有双射
$$
\mathbf{Set}_{\mathcal U}(X,P)\longrightarrow
\mathbf{Set}_{\mathcal U}(X,A)\times\mathbf{Set}_{\mathcal U}(X,B),
\qquad f\longmapsto(p_Af,p_Bf).
$$
给定 $X'\to X$，两侧都沿这个映射预复合，所以自然性发生在反变变量 $X$ 上。

</div>

<div data-mb-solution="ct-0-3-answer" data-mb-for="ct-0-3">

**答案 0.3.** 范畴同构要求两向函子的复合严格等于恒等函子。范畴等价要求这两个复合分别与恒等函子自然同构。取范畴 $\mathcal D$ 有对象 $a,b$，任意有序对象对之间恰有一条态射，复合由唯一性确定。唯一函子 $\mathcal D\to *$ 完全忠实且本质满，因而是等价。范畴同构会给出对象集的双射，两个对象与一个对象之间没有这样的双射。

</div>

<div data-mb-solution="ct-0-4-answer" data-mb-for="ct-0-4">

**答案 0.4.** 若 $1$ 与 $1'$ 都终，则有唯一态射 $1\to1'$ 与 $1'\to1$。两个复合都是相应终对象的自态射，因唯一性而等于其恒等态射。在上一题的 $\mathcal D$ 中，$a$ 与 $b$ 都是终对象。

</div>

<div data-mb-solution="ct-0-5-answer" data-mb-for="ct-0-5">

**答案 0.5.** 设 $F:\mathcal C\to\mathcal D$ 完全忠实且本质满。构造拟逆时，对每个 $D\in\mathcal D$ 选取 $G(D)$ 和同构 $\varepsilon_D:F(GD)\cong D$。若另一套选择给出 $G'$ 与 $\varepsilon'$, 完全忠实性给出唯一同构 $\theta_D:GD\to G'D$，满足 $\varepsilon'_D F(\theta_D)=\varepsilon_D$。由 $\varepsilon,\varepsilon'$ 的自然性，两条待比较的自然性复合在 $F$ 下相等，忠实性遂给出 $\theta$ 的自然性。

</div>

## 第一章

[返回章末练习](01_categories_functors_natural_transformations.md#练习)

<div data-mb-solution="ct-1-1-answer" data-mb-for="ct-1-1">

**答案 1.1.** 若采用含幺环和保持单位的环同态，恒等函数保持加法、乘法和单位；两个保持单位的环同态复合仍保持这些结构。函数复合的结合律和单位律给出范畴公理。

</div>

<div data-mb-solution="ct-1-2-answer" data-mb-for="ct-1-2">

**答案 1.2.** 单对象范畴中态射复合就是幺半群乘法。态射 $m$ 同构当且仅当存在 $n$ 使 $nm=e=mn$，即 $m$ 是幺半群中的可逆元素。

</div>

<div data-mb-solution="ct-1-3-answer" data-mb-for="ct-1-3">

**答案 1.3.** 薄范畴中 $x\cong y$ 意味着 $x\le y$ 且 $y\le x$；偏序的反对称性给出 $x=y$。反过来 $x=y$ 时恒等态射给出同构。

</div>

<div data-mb-solution="ct-1-4-answer" data-mb-for="ct-1-4">

**答案 1.4.** 对 $f:X\to Y$ 定义 $\mathcal C(A,f)(u)=fu$。恒等性来自 $\operatorname{id}_X u=u$；复合性来自 $(gf)u=g(fu)$。

</div>

<div data-mb-solution="ct-1-5-answer" data-mb-for="ct-1-5">

**答案 1.5.** 恒等自然变换为 $(\operatorname{id}_F)_X=\operatorname{id}_{F X}$。纵向复合结合律逐点化为 $\mathcal D$ 中态射复合结合律。

</div>

<div data-mb-solution="ct-1-6-answer" data-mb-for="ct-1-6">

**答案 1.6.** 包含函子 $\mathbf{Ab}\hookrightarrow\mathbf{Grp}$ 完全忠实但非本质满，因为非阿贝尔群不与阿贝尔群同构。

</div>

<div data-mb-solution="ct-1-7-answer" data-mb-for="ct-1-7">

**答案 1.7.** 对任意 $X,Y$，Hom 映射
$$
\mathcal C(X,Y)\to\mathcal E(GFX,GFY)
$$
是两个双射的复合，故为双射。

</div>

<div data-mb-solution="ct-1-8-answer" data-mb-for="ct-1-8">

**答案 1.8.** 令 $\mathcal C$ 为有两个同构对象 $a,b$ 的连通群胚，且任意 Hom 集单点；令 $\mathcal D=*$。唯一函子 $\mathcal C\to\mathcal D$ 完全忠实且本质满，是等价；但对象数不同，不可能是严格同构。

</div>

<div data-mb-solution="ct-1-9-answer" data-mb-for="ct-1-9">

**答案 1.9.** 若 $\mathcal S,\mathcal T$ 都是 $\mathcal C$ 的骨架，则包含函子 $\mathcal S\hookrightarrow\mathcal C$ 与 $\mathcal T\hookrightarrow\mathcal C$ 都是等价。对每个 $S\in\mathcal S$，存在唯一到同构的 $T\in\mathcal T$ 与其同构；骨架条件使该 $T$ 唯一。选择这些同构并用全子范畴的 Hom 集识别得到等价 $\mathcal S\simeq\mathcal T$。

</div>

<div data-mb-solution="ct-1-10-answer" data-mb-for="ct-1-10">

**答案 1.10.** 若 $F$ 完全忠实且 $F(f)$ 有逆 $u$，由完全性取 $g$ 使 $F(g)=u$。则
$$
F(gf)=uF(f)=\operatorname{id},\qquad F(fg)=F(f)u=\operatorname{id}.
$$
由忠实性得 $gf=\operatorname{id}$、$fg=\operatorname{id}$，故 $f$ 是同构。

</div>

<div data-mb-solution="ct-1-11-answer" data-mb-for="ct-1-11">

**答案 1.11.** 唯一函子 $BG\to *$ 对非平凡群 $G$ 本质满，但不忠实，因为 Hom 映射 $G\to\{*\}$ 不是单射。

</div>

<div data-mb-solution="ct-1-12-answer" data-mb-for="ct-1-12">

**答案 1.12.** 唯一函子 $BG\to *$ 本质满且完全，因为 $G\to\{*\}$ 为满射；当 $G$ 非平凡时不忠实，因为该 Hom 映射不是单射。因此它不是范畴等价。

</div>

## 第二章

[返回章末练习](02_universal_properties_and_yoneda.md#练习)

<div data-mb-solution="ct-2-1-answer" data-mb-for="ct-2-1">

**答案 2.1.** 在 $\mathcal C^{\operatorname{op}}$ 中，始对象变为终对象。由终对象唯一性，始对象在唯一同构意义下唯一。

</div>

<div data-mb-solution="ct-2-2-answer" data-mb-for="ct-2-2">

**答案 2.2.** 在 $\mathbf{Set}_{\mathcal U}$ 中，$A\times B$ 带投影 $p_A,p_B$，对任意 $X$ 有自然双射
$$
\mathbf{Set}(X,A\times B)\cong\mathbf{Set}(X,A)\times\mathbf{Set}(X,B).
$$
它表示函子 $X\mapsto\mathbf{Set}(X,A)\times\mathbf{Set}(X,B)$。

</div>

<div data-mb-solution="ct-2-3-answer" data-mb-for="ct-2-3">

**答案 2.3.** 记单对象范畴的态射幺半群为 $M$，写 $mn=m\circ n$。预层 $P$ 在该对象的值是集合 $X$。定义 $x\cdot m=P(m)(x)$，则 $(x\cdot m)\cdot n=P(n)P(m)(x)=P(mn)(x)$，且 $x\cdot1=x$，所以得到右 $M$-作用。反过来用右作用定义 $P(m)$，这两个等式正是反变函子的公理。自然变换的唯一分量恰是保持右作用的函数。

</div>

<div data-mb-solution="ct-2-4-answer" data-mb-for="ct-2-4">

**答案 2.4.** 对 $a\in F(A)$ 定义 $\alpha^a_X(f:A\to X)=F(f)(a)$。自然性由 $F(gf)=F(g)F(f)$。任意自然变换由 $\alpha_A(\operatorname{id}_A)$ 唯一决定。

</div>

<div data-mb-solution="ct-2-5-answer" data-mb-for="ct-2-5">

**答案 2.5.** 若 $y(f):yA\to yB$ 是同构，则其逆为某个 $y(g)$，因为 $y$ 完全忠实。于是 $y(gf)=\operatorname{id}_{yA}$ 且 $y(fg)=\operatorname{id}_{yB}$；忠实性给出 $gf=\operatorname{id}_A$、$fg=\operatorname{id}_B$。

</div>

<div data-mb-solution="ct-2-6-answer" data-mb-for="ct-2-6">

**答案 2.6.** 设给定表示 $\theta_A:\mathcal C(A,-)\cong F$ 和 $\theta_B:\mathcal C(B,-)\cong F$。记泛元素为 $u_A=\theta_A(\operatorname{id}_A)$、$u_B=\theta_B(\operatorname{id}_B)$。由 $u_A$ 的泛性，有唯一 $f:A\to B$ 使 $F(f)u_A=u_B$。同理有唯一 $g:B\to A$ 使 $F(g)u_B=u_A$。于是 $gf$ 与 $\operatorname{id}_A$ 都把 $u_A$ 送到 $u_A$，由唯一性相等。同理 $fg=\operatorname{id}_B$。这是与给定表示相容的唯一同构。

</div>

<div data-mb-solution="ct-2-7-answer" data-mb-for="ct-2-7">

**答案 2.7.** 恒等函子由单点集 $1$ 表示，因为
$$
\mathbf{Set}(1,X)\cong X
$$
自然成立。泛元素是 $1$ 中唯一元素在 $\operatorname{id}_{\mathbf{Set}}(1)=1$ 中的元素。

</div>

<div data-mb-solution="ct-2-8-answer" data-mb-for="ct-2-8">

**答案 2.8.** 若常值双点函子由 $A$ 表示，则
$$
\mathbf{Set}(A,\varnothing)\cong 2.
$$
这迫使 $A=\varnothing$ 不成立时左边为空；若 $A=\varnothing$，左边为单点集，也不等于双点集。故不可表。

</div>

<div data-mb-solution="ct-2-9-answer" data-mb-for="ct-2-9">

**答案 2.9.** 自然变换 $\alpha:P\Rightarrow Q$ 在每个 $X$ 上的函数可分别限制到两个不交分支，得到自然变换
$\alpha^A:yA\Rightarrow Q$ 与 $\alpha^B:yB\Rightarrow Q$。反过来，一对这样的自然变换在两个分支上逐段定义唯一的
$\alpha_X:P(X)\to Q(X)$，两个分支的自然性给出 $\alpha$ 的自然性。因此
$$
\operatorname{Nat}(P,Q)
\cong\operatorname{Nat}(yA,Q)\times\operatorname{Nat}(yB,Q)
\cong Q(A)\times Q(B).
$$

</div>

<div data-mb-solution="ct-2-10-answer" data-mb-for="ct-2-10">

**答案 2.10.** 对偶函子类型为
$$
(-)^*:(\mathbf{Vect}^{\mathrm{fd}}_k)^{\operatorname{op}}
\to\mathbf{Vect}^{\mathrm{fd}}_k,
$$
而 $\operatorname{id}$ 与 $(-)^{**}$ 都是
$\mathbf{Vect}^{\mathrm{fd}}_k\to\mathbf{Vect}^{\mathrm{fd}}_k$。因此
$\operatorname{id}\Rightarrow(-)^*$ 的源范畴不匹配，不能写成自然变换。评价映射
$\iota_V(v)(\lambda)=\lambda(v)$ 满足
$f^{**}\iota_V=\iota_Wf$，故给出
$\operatorname{id}\Rightarrow(-)^{**}$；在有限维情形它逐分量可逆。

</div>

## 第三章

[返回章末练习](03_limits_and_colimits.md#练习)

<div data-mb-solution="ct-3-1-answer" data-mb-for="ct-3-1">

**答案 3.1.** 图形为 $A\xrightarrow{f}C\xleftarrow{g}B$。拉回 $P$ 带 $p_A:P\to A,p_B:P\to B$，满足 $fp_A=gp_B$；任意 $X$ 上相容二元组唯一分解经 $P$。

</div>

<div data-mb-solution="ct-3-2-answer" data-mb-for="ct-3-2">

**答案 3.2.** 集合 $P=\{(a,b)\mid f(a)=g(b)\}$ 带投影。相容映射 $x\mapsto a_x,b_x$ 唯一给出 $x\mapsto(a_x,b_x)$。

</div>

<div data-mb-solution="ct-3-3-answer" data-mb-for="ct-3-3">

**答案 3.3.** 余等化子为 $q:B\to Q$，满足 $qf=qg$；任意 $h:B\to X$ 若 $hf=hg$，存在唯一 $\bar h:Q\to X$ 使 $\bar hq=h$。

</div>

<div data-mb-solution="ct-3-4-answer" data-mb-for="ct-3-4">

**答案 3.4.** 对小图形 $D:\mathcal J\to\mathcal C$，令
$$
P=\prod_jD(j),\qquad Q=\prod_{\alpha:j\to k}D(k).
$$
两箭头 $P\rightrightarrows Q$ 由 $D(\alpha)p_j$ 与 $p_k$ 给出。其等化子即极限。

</div>

<div data-mb-solution="ct-3-5-answer" data-mb-for="ct-3-5">

**答案 3.5.** 极限逐点由第三章命题 3.12。余极限逐点同理，因自然变换到逐点余极限的自然性逐对象验证，且目标范畴 $\mathbf{Set}$ 余极限逐点存在。

</div>

<div data-mb-solution="ct-3-6-answer" data-mb-for="ct-3-6">

**答案 3.6.** 若 $Q=\operatorname{colim}D$，结构映射为 $\iota_j:Dj\to Q$，则
$$
\mathcal C(Q,X)\to\lim_{j\in\mathcal J^{op}}\mathcal C(Dj,X)
$$
把 $h:Q\to X$ 送到族 $h\iota_j$。相容性来自余锥条件。反向地，相容族 $h_j:Dj\to X$ 是到 $X$ 的余锥，由余极限泛性质唯一给出 $h:Q\to X$。对 $X$ 的自然性由后复合保持。

</div>

<div data-mb-solution="ct-3-7-answer" data-mb-for="ct-3-7">

**答案 3.7.** 若 $L\dashv U$，单位 $\eta_j:j\to ULj$ 给出 $j/U$ 中对象 $(Lj,\eta_j)$。任意 $(i,\alpha:j\to Ui)$ 对应唯一 $\bar\alpha:Lj\to i$，满足 $U\bar\alpha\,\eta_j=\alpha$，故 $(Lj,\eta_j)$ 为始对象。

</div>

<div data-mb-solution="ct-3-8-answer" data-mb-for="ct-3-8">

**答案 3.8.** 对偏序包含 $A\hookrightarrow P$，$p/U$ 是由所有 $a\in A$ 且 $p\le a$ 组成的偏序。因此包含共尾当且仅当每个集合
$$
A_{\ge p}=\{a\in A\mid p\le a\}
$$
非空且其可比性无向图连通。若这些 $A_{\ge p}$ 还都是滤过的，则连通性自动成立。

</div>

<div data-mb-solution="ct-3-9-answer" data-mb-for="ct-3-9">

**答案 3.9.** 设 $t$ 为终对象。$D(t)$ 带余锥 $D(j)\xrightarrow{D(!)}D(t)$。任意余锥 $\lambda_j:Dj\to X$ 中，$\lambda_t:D(t)\to X$ 唯一决定全体分量，因为 $\lambda_j=\lambda_tD(j\to t)$。故 $D(t)$ 为余极限。

</div>

<div data-mb-solution="ct-3-10-answer" data-mb-for="ct-3-10">

**答案 3.10.** 满射：任意代表 $(p,x)$，取 $a\in A$ 且 $p\le a$，则 $(p,x)$ 与 $(a,D(p\le a)x)$ 等价。单射：若 $a,b\in A$ 的元素在 $\operatorname{colim}_P D$ 中相等，滤过性给出 $p\ge a,b$ 使二者在 $D(p)$ 中相等；再取 $c\in A$ 且 $p\le c$，则二者已在 $\operatorname{colim}_A D$ 中相等。

</div>

<div data-mb-solution="ct-3-11-answer" data-mb-for="ct-3-11">

**答案 3.11.** 令 $R=\{(f(a),g(a))\mid a\in A\}$。包含 $R$ 的等价关系的交仍是包含 $R$ 的等价关系，因此存在最小等价关系 $\sim$。商映射 $q:B\to B/{\sim}$ 满足 $qf=qg$。若 $r:B\to Q$ 满足 $rf=rg$，则关系核
$$
b\equiv b'\quad\Longleftrightarrow\quad r(b)=r(b')
$$
是包含 $R$ 的等价关系，故 $\sim$ 包含于 $\equiv$，于是 $r$ 唯一分解经 $q$。

</div>

<div data-mb-solution="ct-3-12-answer" data-mb-for="ct-3-12">

**答案 3.12.** 对小图形 $D:\mathcal J\to\mathbf{Ring}$，将所给底层集合极限沿其典范同构识别为相容族集合 $L$。逐坐标定义加法、取负、乘法、$0$ 和 $1$。结构映射保持这些运算，所以相容族对它们封闭，环公理逐坐标成立。投影保持上述运算，且投影联合区分元素，故这些运算是唯一能使投影成为环同态的选择。任意环锥的底层函数经 $L$ 唯一分解。其复合每个投影都保持环运算，所以分解函数也保持环运算，得到提升的极限锥。空图形的极限是单元素零环，此处采用允许 $1=0$ 的含幺环约定。

</div>

<div data-mb-solution="ct-3-13-answer" data-mb-for="ct-3-13">

**答案 3.13.** 非空集合范畴有终对象 $1$，有限积由通常的笛卡尔积给出，空积为 $1$。考虑把 $*$ 分别送到 $0$ 和 $1$ 的两函数 $\{*\}\rightrightarrows\{0,1\}$。任一非空集合 $E$ 到 $\{*\}$ 的函数与这两函数复合后分别取常值 $0,1$，故连等化这两条态射的锥都不存在。

</div>

## 第四章

[返回章末练习](04_adjoint_functors.md#练习)

<div data-mb-solution="ct-4-1-answer" data-mb-for="ct-4-1">

**答案 4.1.** 给集合映射 $S\to U(A)$，由自由阿贝尔群泛性质唯一延拓为群同态 $\mathbb Z[S]\to A$。自然双射为
$$
\mathbf{Ab}(\mathbb Z[S],A)\cong\mathbf{Set}(S,U A).
$$

</div>

<div data-mb-solution="ct-4-2-answer" data-mb-for="ct-4-2">

**答案 4.2.** 右伴随为 $(-)^A$。双射
$$
\mathbf{Set}(A\times X,Y)\cong\mathbf{Set}(X,Y^A)
$$
由 currying 给出，$f(a,x)$ 对应 $x\mapsto(a\mapsto f(a,x))$。

</div>

<div data-mb-solution="ct-4-3-answer" data-mb-for="ct-4-3">

**答案 4.3.** 若 $G$ 右伴随，且 $1_{\mathcal D}$ 为终对象，则
$$
\mathcal C(X,G1)\cong\mathcal D(FX,1)
$$
为单点集，所以 $G1$ 终。

</div>

<div data-mb-solution="ct-4-4-answer" data-mb-for="ct-4-4">

**答案 4.4.** 对任意 $X,Y\in\mathcal C$，将 $F$ 的 Hom 映射 $\mathcal C(X,Y)\to\mathcal D(FX,FY)$ 与伴随双射复合。定理 4.4 的转置公式和 $\eta$ 的自然性给出 $f\mapsto GF(f)\eta_X=\eta_Yf$。因此 $F$ 完全忠实当且仅当 $\mathcal C(X,\eta_Y)$ 对所有 $X,Y$ 都为双射。固定 $Y$，由 Yoneda 引理，后者等价于 $\eta_Y$ 为同构。反向也可直接把 $h:FX\to FY$ 送到 $\eta_Y^{-1}G(h)\eta_X$，这是 Hom 映射的逆。

</div>

<div data-mb-solution="ct-4-5-answer" data-mb-for="ct-4-5">

**答案 4.5.** 对图形 $D$ 的极限 $L$ 和任意 $X$：
$$
\mathcal C(X,G L)\cong\mathcal D(FX,L)
\cong\lim_j\mathcal D(FX,Dj)
\cong\lim_j\mathcal C(X,G Dj).
$$
由表示性，$G L$ 是 $GD$ 的极限。

</div>

<div data-mb-solution="ct-4-6-answer" data-mb-for="ct-4-6">

**答案 4.6.** 固定 $X,Y\in\mathcal D$。将 $G$ 的 Hom 映射 $f\mapsto G(f)$ 与逆伴随双射复合，得到 $\mathcal D(X,Y)\to\mathcal D(FGX,Y)$。由定理 4.4 和余单位自然性，它把 $f$ 送到 $\varepsilon_YFG(f)=f\varepsilon_X$。因此 $G$ 完全忠实当且仅当沿每个 $\varepsilon_X$ 预复合对所有 $Y$ 都给出双射，协变 Yoneda 判定这恰好等价于每个 $\varepsilon_X$ 可逆。

</div>

<div data-mb-solution="ct-4-7-answer" data-mb-for="ct-4-7">

**答案 4.7.** 若环境余极限 $C$ 已在 $\mathcal A$ 中，则对任意 $A\in\mathcal A$，
$$
\mathcal A(C,A)\cong\mathcal C(IC,IA)
\cong\lim_j\mathcal C(IDj,IA)
\cong\lim_j\mathcal A(Dj,A).
$$
所以 $C$ 满足 $\mathcal A$ 中余极限的表示性。

</div>

<div data-mb-solution="ct-4-8-answer" data-mb-for="ct-4-8">

**答案 4.8.** 设 $k(x)=2$、$k(y)=3$。逆转置是 $\varepsilon_M\circ F(k)$，逐字母应用 $k$ 后在 $M$ 中求和。空字送到 $0$，字 $[y,x,y]$ 送到 $3+2+3=8$。$FUM$ 中的字 $[2,3]$ 与 $[5]$ 不同，余单位都将它们送到 $5$，故余单位分量 $\varepsilon_M$ 不是同构。由命题 4.9，$U$ 非完全忠实。

</div>

<div data-mb-solution="ct-4-9-answer" data-mb-for="ct-4-9">

**答案 4.9.** $G_{\operatorname{ab}}=G/[G,G]$。任意群同态 $G\to A$ 到阿贝尔群 $A$ 都杀死交换子子群 $[G,G]$，故唯一分解为群同态 $G_{\operatorname{ab}}\to A$。这给出
$$
\mathbf{Ab}(G_{\operatorname{ab}},A)\cong\mathbf{Grp}(G,IA),
$$
所以 $\mathbf{Ab}$ 是 $\mathbf{Grp}$ 的反射子范畴。

</div>

<div data-mb-solution="ct-4-10-answer" data-mb-for="ct-4-10">

**答案 4.10.** 余反射子范畴指包含 $I:\mathcal A\hookrightarrow\mathcal C$ 有右伴随 $R$。若 $C=\lim ID$ 在环境范畴中存在，则
$$
\mathcal A(A,RC)\cong\mathcal C(IA,C)
\cong\lim_j\mathcal C(IA,IDj)
\cong\lim_j\mathcal A(A,Dj),
$$
故 $RC$ 是 $\mathcal A$ 中的极限。

</div>

<div data-mb-solution="ct-4-11-answer" data-mb-for="ct-4-11">

**答案 4.11.** 在偏序范畴中 Hom 集至多单点。伴随双射
$$
Q(fp,q)\cong P(p,gq)
$$
等价于左侧非空当且仅当右侧非空，即 $f(p)\le q$ 当且仅当 $p\le g(q)$。

</div>

<div data-mb-solution="ct-4-12-answer" data-mb-for="ct-4-12">

**答案 4.12.** 若 $\mathcal C$ 有终对象 $1$，唯一函子 $!:\mathcal C\to *$ 的右伴随把 $*$ 送到 $1$，因为
$$
*(!X,*)\cong\{*\}\cong\mathcal C(X,1).
$$
若 $\mathcal C$ 有始对象 $0$，同理把 $*$ 送到 $0$ 给出左伴随，因为
$$
\mathcal C(0,X)\cong\{*\}\cong *(*,!X).
$$

</div>

<div data-mb-solution="ct-4-13-answer" data-mb-for="ct-4-13">

**答案 4.13.** 笛卡尔闭范畴中指数对象 $Y^A$ 按定义满足自然同构
$$
\mathcal C(A\times X,Y)\cong\mathcal C(X,Y^A).
$$
这正是函子 $A\times -$ 左伴随于 $(-)^A$ 的 Hom 双射。

</div>

<div data-mb-solution="ct-4-14-answer" data-mb-for="ct-4-14">

**答案 4.14.** 忘却函子 $U:\mathbf{Grp}\to\mathbf{Set}$ 是右伴随，但不保持余积。两个平凡群在 $\mathbf{Grp}$ 中的余积仍为平凡群，其底层集合为单点；而两个单点集在 $\mathbf{Set}$ 中的余积有两个元素。因此 $U$ 不保持该余积。

</div>

## 第五章

[返回章末练习](05_representables_density_generators.md#练习)

<div data-mb-solution="ct-5-1-answer" data-mb-for="ct-5-1">

**答案 5.1.** 投影函子 $\int_{\mathcal C}P\to\mathcal C$ 送 $(C,x)$ 到 $C$，送态射 $f:(C,x)\to(D,y)$ 到 $f:C\to D$。

</div>

<div data-mb-solution="ct-5-2-answer" data-mb-for="ct-5-2">

**答案 5.2.** $yA(C)=\mathcal C(C,A)$，故元素范畴对象为 $(C,u:C\to A)$，态射为使三角形交换的 $C\to D$；这正是 slice 范畴 $\mathcal C/A$。

</div>

<div data-mb-solution="ct-5-3-answer" data-mb-for="ct-5-3">

**答案 5.3.** 非恒等箭头恰为 $(0,a)\to(1,u)$ 与 $(0,b)\to(1,v)$。两支分别以 $(1,u)$ 与 $(1,v)$ 为终对象，所以密度图的余极限为 $y(1)\amalg y(1)$。两个副本在对象 $1$ 处产生 $u,v$，在对象 $0$ 处产生 $a,b$。逐副本限制给出 $u\mapsto a$ 与 $v\mapsto b$。

</div>

<div data-mb-solution="ct-5-4-answer" data-mb-for="ct-5-4">

**答案 5.4.** 若 $f,g:X\rightrightarrows Y$ 不同，取 $x\in X$ 使 $f(x)\ne g(x)$。单点集 $1\to X$ 选出 $x$，于是 $f\circ x\ne g\circ x$。

</div>

<div data-mb-solution="ct-5-5-answer" data-mb-for="ct-5-5">

**答案 5.5.** 群同态 $\mathbb Z\to G$ 等价于选择 $G$ 的一个元素。若 $f,g:G\rightrightarrows H$ 不同，取 $x$ 使 $f(x)\ne g(x)$，对应 $\mathbb Z\to G$ 检测二者不同。

</div>

<div data-mb-solution="ct-5-6-answer" data-mb-for="ct-5-6">

**答案 5.6.** 单对象族 $\{G\}$ 生成意味着任意不同 $f,g:X\rightrightarrows Y$ 可被某个 $u:G\to X$ 区分，即 $\mathcal C(G,f)\ne\mathcal C(G,g)$。这正是 Hom 函子 $\mathcal C(G,-)$ 在 Hom 集上映射为单射，也就是忠实。

</div>

<div data-mb-solution="ct-5-7-answer" data-mb-for="ct-5-7">

**答案 5.7.** $\mathbf{Ab}(\mathbb Z,A)\cong A$，所以 $\mathbb Z$ 检测不同群同态，因而是生成元。若 $e:B\to C$ 是满同态且 $f:\mathbb Z\to C$，则 $f(1)=c$ 可提升为某个 $b\in B$，由 $1\mapsto b$ 唯一确定 $\tilde f:\mathbb Z\to B$，且 $e\tilde f=f$。故 $\mathbb Z$ 投射。

</div>

<div data-mb-solution="ct-5-8-answer" data-mb-for="ct-5-8">

**答案 5.8.** 当 $\mathcal C=*$ 时，预层就是集合 $S$，元素范畴是离散集合 $S$，每个元素对应一个可表预层即单点集。密度公式变成
$$
S\cong\coprod_{s\in S}1.
$$

</div>

## 第六章

[返回章末练习](06_kan_extensions.md#练习)

<div data-mb-solution="ct-6-1-answer" data-mb-for="ct-6-1">

**答案 6.1.** 若 $u:(c,\alpha)\to(c',\alpha')$、$v:(c',\alpha')\to(c'',\alpha'')$，则 $\alpha''K(vu)=\alpha'K(u)=\alpha$。恒等态射满足 $\alpha K(\operatorname{id})=\alpha$。

</div>

<div data-mb-solution="ct-6-2-answer" data-mb-for="ct-6-2">

**答案 6.2.** $\operatorname{Lan}_iF(c)$ 由所有 $a\in\mathcal A$ 及箭头 $a\to c$ 上的 $F(a)$ 的余极限给出，是把 $F$ 从子范畴按所有进入 $c$ 的方式自由延拓。

</div>

<div data-mb-solution="ct-6-3-answer" data-mb-for="ct-6-3">

**答案 6.3.** 对 $K=\operatorname{id}$，逗号范畴 $\operatorname{id}/c$ 有终对象 $(c,\operatorname{id})$，故左 Kan 延拓点态为 $F(c)$；右 Kan 延拓同理。

</div>

<div data-mb-solution="ct-6-4-answer" data-mb-for="ct-6-4">

**答案 6.4.** $\sigma$ 在 $0$ 处恒等，在 $1$ 处把 $u,v$ 都送到 $u$。$Q(s)\sigma_1$ 和 $\sigma_0P(s)$ 都把 $u,v$ 送到 $a$，故 $\sigma$ 自然。$y/Q$ 的两个分支分别为 $(0,a)\to(1,u)$、$(0,b)\to(1,v)$。逐支在终对象求值，得 $L(Q)=\{r_u,t_u,r_v,t_v\}$。在 $L(P)=\{[r],t_u,t_v,p_b,q_b\}$ 上，$L(\sigma)$ 把 $[r]$ 送到 $r_u$，把 $t_u,t_v$ 都送到 $t_u$，把 $p_b,q_b$ 都送到 $r_v$。最后两个元素先送到 $(0,b)$ 的副本，再经 $F(s)$ 在该分支与 $r_v$ 识别。

</div>

<div data-mb-solution="ct-6-5-answer" data-mb-for="ct-6-5">

**答案 6.5.** $y/P\to y/P$ 把每个 $y(c)\to P$ 与 $\sigma$ 后复合。因此它固定 $(0,a),(0,b)$，交换 $(1,u),(1,v)$，也交换从 $(0,a)$ 出发的两条非恒等箭头。点态余极限中的类 $[c,z,h]$ 被送到 $[c,\sigma_c(z),h]$。在例子 6.15 的密度同构下，这在 $0$ 处固定 $a,b$，在 $1$ 处交换 $u,v$。

</div>

<div data-mb-solution="ct-6-6-answer" data-mb-for="ct-6-6">

**答案 6.6.** 对恒等 $v=\operatorname{id}_d$，$R(v)$ 与 $\operatorname{id}_{R(d)}$ 在所有投影下都等于同一投影。对 $d\xrightarrow{v}d'\xrightarrow{w}d''$，$R(w)R(v)$ 与 $R(wv)$ 在任意投影 $p_{(c,\beta:d''\to Kc)}$ 下都等于 $p_{(c,\beta wv)}$，故相等。

</div>

<div data-mb-solution="ct-6-7-answer" data-mb-for="ct-6-7">

**答案 6.7.** 若 $(c',\beta:Kc\to Kc')$ 是 $Kc/K$ 的对象，完全忠实性给出唯一 $u:c\to c'$ 使 $K(u)=\beta$。这正是从 $(c,\operatorname{id})$ 到 $(c',\beta)$ 的唯一态射，因此 $(c,\operatorname{id})$ 为始对象。

</div>

<div data-mb-solution="ct-6-8-answer" data-mb-for="ct-6-8">

**答案 6.8.** 若 $H:\mathcal E\to\mathcal E'$ 保持所有 $d/K$ 形状极限，则
$$
H((\operatorname{Ran}_K F)(d))
\cong H\left(\lim_{d/K}F\right)
\cong \lim_{d/K}HF
\cong(\operatorname{Ran}_K HF)(d),
$$
且这些同构对 $d$ 自然。

</div>

<div data-mb-solution="ct-6-9-answer" data-mb-for="ct-6-9">

**答案 6.9.** 当 $K:\mathcal C\to *$ 时，唯一对象 $*/K$ 与 $K/*$ 都同构于 $\mathcal C$。故
$$
\operatorname{Lan}_KF(*)\cong\operatorname{colim}_{\mathcal C}F,\qquad
\operatorname{Ran}_KF(*)\cong\lim_{\mathcal C}F.
$$

</div>

<div data-mb-solution="ct-6-10-answer" data-mb-for="ct-6-10">

**答案 6.10.** 给定缩小图形的余锥 $\mu_i:F\pi V(i)\to X$。对 $b\in K/d$，选取 $\beta:b\to V(i)$，令 $\lambda_b=\mu_iF(\pi(\beta))$。若 $u:i\to i'$ 给出 $V(u)\beta=\beta'$，余锥等式 $\mu_{i'}F(\pi V(u))=\mu_i$ 说明这两个选择给出同一个 $\lambda_b$。共尾性保证 $b/V$ 非空且以有限折线连通，故该式与选择无关。若 $v:b'\to b$，可在 $b'$ 处使用 $\beta v$，得到 $\lambda_{b'}=\lambda_bF(\pi(v))$。限制到 $V(i)$ 时使用 $\beta=\operatorname{id}_{V(i)}$ 可恢复 $\mu_i$。若原来已有 $K/d$ 上的余锥，沿 $\beta$ 的相容式保证限制后再扩张恢复原余锥。两个操作与后复合 $X\to X'$ 相容，给出自然的余锥双射。

</div>

<div data-mb-solution="ct-6-11-answer" data-mb-for="ct-6-11">

**答案 6.11.** 若 $K\dashv R$，余单位 $\varepsilon_d:KRd\to d$ 给出 $K/d$ 中对象。任意 $(c,\alpha:Kc\to d)$ 的伴随转置为唯一 $\bar\alpha:c\to Rd$，满足 $\varepsilon_dK\bar\alpha=\alpha$，这正是 $(c,\alpha)\to(Rd,\varepsilon_d)$ 的唯一态射。

</div>

<div data-mb-solution="ct-6-12-answer" data-mb-for="ct-6-12">

**答案 6.12.** 对 $i:\{0,1\}\hookrightarrow[1]$，$0/i$ 有两个对象 $(0,\operatorname{id}:0\to0)$ 与 $(1,0\to1)$，且由于 $\{0,1\}$ 为离散范畴，没有二者之间的非恒等态射。因此
$$
(\operatorname{Ran}_iF)(0)\cong A\times B.
$$
$1/i$ 只有 $(1,\operatorname{id})$，因为不存在 $1\to0$，所以
$$
(\operatorname{Ran}_iF)(1)\cong B.
$$
右 Kan 延拓给出的箭头 $A\times B\to B$ 是第二投影。

</div>

<div data-mb-solution="ct-6-13-answer" data-mb-for="ct-6-13">

**答案 6.13.** 取 $K:\varnothing\to *$ 和空图形 $F:\varnothing\to\mathcal E$。右 Kan 延拓在 $*$ 处应为 $\lim_\varnothing F$，即终对象。若 $\mathcal E$ 没有终对象，则该右 Kan 延拓不存在。

</div>

## 第七章

[返回章末练习](07_monads_and_algebras.md#练习)

<div data-mb-solution="ct-7-1-answer" data-mb-for="ct-7-1">

**答案 7.1.** 单位把字 $w$ 看成长为一的“字的字”，乘法拼接；左右单位说明拼接单层括号不改变字，结合律说明去括号顺序不影响最终字。

</div>

<div data-mb-solution="ct-7-2-answer" data-mb-for="ct-7-2">

**答案 7.2.** 令 $T(A)=U\mathbb Z[A]$，其中 $[x]\in T(A)$ 表示生成元，乘法 $\mu$ 展开整数线性组合。给定代数 $a:T(A)\to A$，单位律给出 $a([x])=x$。将乘法律用于 $T^2(A)$ 中的外层组合，得到
$$
a\left(\sum_i n_i[a(w_i)]\right)=a\left(\sum_i n_iw_i\right)\qquad(w_i\in T(A),\ n_i\in\mathbb Z).
$$
定义 $0_A=a(0)$、$x+y=a([x]+[y])$、$-x=a(-[x])$。取两个内层组合 $w,w'$，上式给出 $a(w)+a(w')=a(w+w')$，取系数 $-1$ 给出 $-a(w)=a(-w)$。由于 $a$ 满射，$T(A)$ 的加法公理遂在 $A$ 上成立。于是 $a$ 是由恒等赋值 $x\mapsto x$ 延拓出的线性求值。反过来，任一阿贝尔群上的线性求值满足单项单位律及上面的展开等式，所以给出代数。代数同态保持零、和与逆，反过来群同态保持所有整系数求值，故两种构造在对象及态射上互逆。

</div>

<div data-mb-solution="ct-7-3-answer" data-mb-for="ct-7-3">

**答案 7.3.** $\eta_X(x)=\{x\}$。乘法 $\mu_X:\mathcal P\mathcal P(X)\to\mathcal P(X)$ 为并集：$\mathcal A\mapsto\bigcup_{A\in\mathcal A}A$。

</div>

<div data-mb-solution="ct-7-4-answer" data-mb-for="ct-7-4">

**答案 7.4.** 先复合 $f,g$，在 $x$ 处将 $[a,b],[],[a,b]$ 拼成 $[a,b,a,b]$。再用 $h$ 替换并拼接，得到 $[c,d,c,c,d,c]$。先复合 $g,h$，在 $u$ 处将 $[c]$ 与 $[d,c]$ 拼成 $[c,d,c]$，在 $v$ 处得到空列表。最后沿 $f(x)$ 拼接 $[c,d,c],[],[c,d,c]$，得到同一列表。

</div>

<div data-mb-solution="ct-7-5-answer" data-mb-for="ct-7-5">

**答案 7.5.** 余单子为 $(G,\epsilon,\delta)$，其中 $\epsilon:G\to\operatorname{id}$、$\delta:G\to G^2$，满足对偶单位律和结合律。余代数为 $a:A\to G A$，满足 $\epsilon_Aa=\operatorname{id}$ 与 $\delta_Aa=G(a)a$。

</div>

<div data-mb-solution="ct-7-6-answer" data-mb-for="ct-7-6">

**答案 7.6.** $J(\operatorname{id}_X)=\eta_X$，即 Kleisli 恒等。若 $X\xrightarrow{f}Y\xrightarrow{g}Z$，则
$$
Jg\circ_K Jf
=\mu_ZT(\eta_Zg)\eta_Yf
=\mu_ZT\eta_Z\,Tg\,\eta_Yf
=\eta_Zgf
=J(gf),
$$
其中用 $\eta$ 自然性和单位律。

</div>

<div data-mb-solution="ct-7-7-answer" data-mb-for="ct-7-7">

**答案 7.7.** 余单位在对象 $Y$ 处是 Kleisli 态射 $TY\to Y$，即 $\mathcal C$ 中的 $\operatorname{id}_{TY}:TY\to TY$。在 $Y=JX=X$ 时，右伴随 $G_T$ 把它送为
$$
T^2X\xrightarrow{T\operatorname{id}}T^2X\xrightarrow{\mu_X}TX,
$$
即单子乘法 $\mu_X$。

</div>

<div data-mb-solution="ct-7-8-answer" data-mb-for="ct-7-8">

**答案 7.8.** 给 $k:X\to A$，延拓必须满足 $h\eta_X=k$。候选为 $h=aTk$。它是代数同态且满足 $h\eta_X=k$。若 $h$ 是任意代数同态，则
$$
h=h\mu_XT\eta_X=aTh\,T\eta_X=aT(h\eta_X)=aTk,
$$
故唯一。

</div>

<div data-mb-solution="ct-7-9-answer" data-mb-for="ct-7-9">

**答案 7.9.** 列表单子的自由代数 $F^TX$ 是 $X$ 上有限字集合，代数结构为拼接。Eilenberg-Moore 代数是幺半群。Kleisli 态射 $X\to Y$ 是函数 $X\to T(Y)$，即给每个 $x$ 指定一个 $Y$ 中有限字。

</div>

<div data-mb-solution="ct-7-10-answer" data-mb-for="ct-7-10">

**答案 7.10.** 函子把 $f:X\to TY$ 送到 $\mu_YTf:TX\to TY$。对 $g:Y\to TZ$，
$$
\mu_ZT(\mu_ZTg f)
=\mu_ZT\mu_ZT^2gTf
=\mu_Z\mu_{TZ}T^2gTf
=\mu_ZTg\,\mu_YTf,
$$
其中用结合律和 $\mu$ 的自然性。右端正是两个代数同态的复合。

</div>

<div data-mb-solution="ct-7-11-answer" data-mb-for="ct-7-11">

**答案 7.11.** 恒等单子的 Kleisli Hom 为
$$
\mathcal C_{\operatorname{id}}(X,Y)=\mathcal C(X,Y),
$$
复合和恒等都为原来的复合和恒等。Eilenberg-Moore 代数为 $(A,a:A\to A)$，单位律强制 $a=\operatorname{id}_A$，代数同态条件自动化为普通态射条件。

</div>

<div data-mb-solution="ct-7-12-answer" data-mb-for="ct-7-12">

**答案 7.12.** 对反射 $L:\mathcal C\rightleftarrows\mathcal A:I$，诱导单子为 $T=IL$。单位为反射单位 $\eta_X:X\to ILX$。乘法为
$$
T^2=ILIL\xrightarrow{I\varepsilon L}IL=T,
$$
其中 $\varepsilon:LI\to\operatorname{id}_{\mathcal A}$ 是余单位。

</div>

<div data-mb-solution="ct-7-13-answer" data-mb-for="ct-7-13">

**答案 7.13.** 阿贝尔化反射的单子把群 $G$ 送到
$$
G_{\operatorname{ab}}=G/[G,G],
$$
再视为群。单位为商映射 $G\to G/[G,G]$。由于阿贝尔群再次阿贝尔化不变，乘法 $(G_{\operatorname{ab}})_{\operatorname{ab}}\to G_{\operatorname{ab}}$ 是同构。

</div>

<div data-mb-solution="ct-7-14-answer" data-mb-for="ct-7-14">

**答案 7.14.** 任意单子 $T$ 都由 Kleisli 伴随 $J\dashv G_T$ 诱导，也由 Eilenberg-Moore 伴随 $F^T\dashv U^T$ 诱导。二者中间范畴通常不同：前者的对象与 $\mathcal C$ 相同，态射为 $X\to TY$；后者对象为所有 $T$-代数。因此“由伴随产生单子”不确定唯一伴随。

</div>

## 第八章

[返回章末练习](08_monoidal_categories.md#练习)

<div data-mb-solution="ct-8-1-answer" data-mb-for="ct-8-1">

**答案 8.1.** $(\mathbf{Set},\sqcup,\varnothing)$ 是幺半范畴，结合和单位由集合余积同构给出。它不是笛卡尔幺半结构，因为单位应为终对象而非始对象。

</div>

<div data-mb-solution="ct-8-2-answer" data-mb-for="ct-8-2">

**答案 8.2.** 设唯一对象为 $*$，态射复合写作 $ab$，恒等写作 $1$。由张量的函子性，
$$
(a\otimes1)(1\otimes b)=a\otimes b=(1\otimes b)(a\otimes1).
$$
右单位约束自然性给出 $a\otimes1=\rho^{-1}a\rho$，左单位约束给出 $1\otimes b=\lambda^{-1}b\lambda$。两个共轭映射均为双射，所以任意两条态射都可分别写成这两个形式，从上式得知它们交换。既然复合交换，两个共轭都是恒等，故 $a\otimes b=ab$。反过来，给定交换幺半群，用其乘法同时定义单对象范畴的复合与张量。交换律保证张量保持复合，结合律和单位律允许所有约束取恒等。

</div>

<div data-mb-solution="ct-8-3-answer" data-mb-for="ct-8-3">

**答案 8.3.** 若 $A$ 有乘法 $m$ 和单位 $u$，则 $FA$ 的乘法为
$$
FA\otimes FA\xrightarrow{\phi}F(A\otimes A)\xrightarrow{F m}FA
$$
单位为 $\mathbb1\to F\mathbb1\xrightarrow{F u}FA$。相干图由 $F$ 的幺半相干性和 $A$ 的代数公理给出。

</div>

<div data-mb-solution="ct-8-4-answer" data-mb-for="ct-8-4">

**答案 8.4.** 余代数对象为 $C$ 加态射 $\Delta:C\to C\otimes C$ 与 $\epsilon:C\to\mathbb1$，满足对偶的余结合律和余单位律。

</div>

<div data-mb-solution="ct-8-5-answer" data-mb-for="ct-8-5">

**答案 8.5.** 第一条六边形起于 $X\otimes(Y\otimes Z)$，终止于 $(Y\otimes Z)\otimes X$。它要求
$$
\beta_{X,Y\otimes Z}
=\alpha_{Y,Z,X}^{-1}(\operatorname{id}_Y\otimes\beta_{X,Z})\alpha_{Y,X,Z}(\beta_{X,Y}\otimes\operatorname{id}_Z)\alpha_{X,Y,Z}^{-1}.
$$
第二条起于 $(X\otimes Y)\otimes Z$，终止于 $Z\otimes(X\otimes Y)$。它要求
$$
\beta_{X\otimes Y,Z}
=\alpha_{Z,X,Y}(\beta_{X,Z}\otimes\operatorname{id}_Y)\alpha_{X,Z,Y}^{-1}(\operatorname{id}_X\otimes\beta_{Y,Z})\alpha_{X,Y,Z}.
$$
对称性另要求 $\beta_{Y,X}\beta_{X,Y}=\operatorname{id}_{X\otimes Y}$。

</div>

<div data-mb-solution="ct-8-6-answer" data-mb-for="ct-8-6">

**答案 8.6.** 函子复合给出严格幺半范畴。余代数对象是自函子 $G$ 加自然变换
$$
\delta:G\Rightarrow G^2,\qquad \epsilon:G\Rightarrow\operatorname{id}_{\mathcal C}
$$
满足余结合律和余单位律。这正是余单子的定义。

</div>

<div data-mb-solution="ct-8-7-answer" data-mb-for="ct-8-7">

**答案 8.7.** 给定 $(A,m: A\times A\to A,u:1\to A)$，令 $e=u(*)$，二元运算为 $a\cdot b=m(a,b)$。代数对象结合律和单位律逐元素展开为
$$
(a\cdot b)\cdot c=a\cdot(b\cdot c),\qquad e\cdot a=a=a\cdot e.
$$
反向构造直接给出乘法和单位映射。保持代数结构的态射正是幺半群同态。

</div>

<div data-mb-solution="ct-8-8-answer" data-mb-for="ct-8-8">

**答案 8.8.** 单位映射 $\varnothing\to A$ 唯一。左单位律要求 $m:A\sqcup A\to A$ 在右副本上为恒等，右单位律要求它在左副本上为恒等，因此 $m$ 只能是折叠映射 $\nabla=[\operatorname{id},\operatorname{id}]$。该乘法与余积交换同构复合后仍是 $\nabla$，故它是交换代数对象。

</div>

<div data-mb-solution="ct-8-9-answer" data-mb-for="ct-8-9">

**答案 8.9.** 结合律左边为
$$
(FA\otimes FA)\otimes FA\to F(A\otimes A)\otimes FA\to F((A\otimes A)\otimes A)\to F(A\otimes A)\to FA.
$$
右边为
$$
(FA\otimes FA)\otimes FA\to FA\otimes(FA\otimes FA)\to FA\otimes F(A\otimes A)\to F(A\otimes(A\otimes A))\to F(A\otimes A)\to FA.
$$
松幺半函子的结合相干图把前半段识别，$A$ 的结合律把后半段识别，因此两边相等。

</div>

<div data-mb-solution="ct-8-10-answer" data-mb-for="ct-8-10">

**答案 8.10.** 设 $K_2$ 为常值二元集函子，$S(X)=X\times X$。若复合幺半结构有辫子，则有自然同构 $K_2S\cong SK_2$。但 $K_2S$ 是常值二元集函子，而 $SK_2$ 是常值四元集函子。二元集与四元集不同构，矛盾。

</div>

## 第九章

[返回章末练习](09_closed_categories_and_day_convolution.md#练习)

<div data-mb-solution="ct-9-1-answer" data-mb-for="ct-9-1">

**答案 9.1.** 评价映射 $\operatorname{ev}:Z^X\times X\to Z$ 为 $(f,x)\mapsto f(x)$。给 $g:Y\times X\to Z$，其 curry 化为 $\bar g(y)(x)=g(y,x)$，直接代入得 $\operatorname{ev}(\bar g(y),x)=g(y,x)$。

</div>

<div data-mb-solution="ct-9-2-answer" data-mb-for="ct-9-2">

**答案 9.2.** 闭幺半范畴给出伴随
$$
-\otimes X\dashv [X,-].
$$
任意左伴随保持所有存在的余极限。初对象是空图形的余极限，所以
$$
0\otimes X\simeq (-\otimes X)(0)
\simeq \operatorname{colim}_{\varnothing}(-\otimes X)
$$
仍是初对象。等价地，对任意 $Y$，
$$
\mathcal C(0\otimes X,Y)\cong\mathcal C(0,[X,Y])
$$
为单点集，因此 $0\otimes X$ 满足初对象的泛性质。

</div>

<div data-mb-solution="ct-9-3-answer" data-mb-for="ct-9-3">

**答案 9.3.** 若 $X$ 有限维，线性映射空间 $\operatorname{Hom}_k(X,Z)$ 自然同构于 $X^*\otimes Z$；同构依赖有限维性。

</div>

<div data-mb-solution="ct-9-4-answer" data-mb-for="ct-9-4">

**答案 9.4.** 由 Day 公式：
$$
(ya\star yb)(c)=\int^{u,v}\mathcal C(u,a)\times\mathcal C(v,b)\times\mathcal C(c,u\otimes v)
\cong\mathcal C(c,a\otimes b)
$$
两次 co-Yoneda 给出同构。

</div>

<div data-mb-solution="ct-9-5-answer" data-mb-for="ct-9-5">

**答案 9.5.** $\Pi_0=\varnothing$ 且 $\Pi_1=*$，因此 coend 的逐度公式只保留来自奇度的第一因子。于是 $(\Pi\star P)_0\cong P_1$、$(\Pi\star P)_1\cong P_0$。取 $P=\Pi$ 得 $\Pi\star\Pi\cong y0$。卷积的单位是 $y0$，其偶度有一个元素，而 $\Pi$ 的偶度为空。

</div>

<div data-mb-solution="ct-9-6-answer" data-mb-for="ct-9-6">

**答案 9.6.** 对态射 $h:Z\to Z'$，比较
$$
[\mathbb1,Z]\to[\mathbb1,Z']\qquad\text{与}\qquad Z\to Z'
$$
在任意 $Y$ 上表示的 Hom 映射。二者都对应复合
$$
\mathcal C(Y\otimes\mathbb1,Z)\xrightarrow{h\circ-}\mathcal C(Y\otimes\mathbb1,Z'),
$$
故命题 9.11 的同构对 $Z$ 自然。

</div>

<div data-mb-solution="ct-9-7-answer" data-mb-for="ct-9-7">

**答案 9.7.** 在笛卡尔闭范畴中 $[X,Z]=Z^X$ 且 $\otimes=\times$。命题 9.12 给出
$$
Z^{X\times Y}\cong (Z^Y)^X.
$$
这正是指数律；其 Hom 集证明为
$$
\mathcal C(T,Z^{X\times Y})\cong\mathcal C(T\times X\times Y,Z)
\cong\mathcal C(T,(Z^Y)^X).
$$

</div>

<div data-mb-solution="ct-9-8-answer" data-mb-for="ct-9-8">

**答案 9.8.** 若 $-\sqcup X$ 有右伴随，则它是左伴随，因此保持初对象。但初对象 $\varnothing$ 被送到 $X$。当 $X\ne\varnothing$ 时，$X$ 不是初对象，矛盾。

</div>

<div data-mb-solution="ct-9-9-answer" data-mb-for="ct-9-9">

**答案 9.9.** 在对象 $c$ 处，
$$
(P\star y\mathbb1)(c)=\int^{a,b}P(a)\times\mathcal C(b,\mathbb1)\times\mathcal C(c,a\otimes b).
$$
先对 $b$ 用 co-Yoneda，得
$$
\int^a P(a)\times\mathcal C(c,a\otimes\mathbb1).
$$
由右单位约束化为 $\int^aP(a)\times\mathcal C(c,a)$，再用 co-Yoneda 得 $P(c)$。

</div>

<div data-mb-solution="ct-9-10-answer" data-mb-for="ct-9-10">

**答案 9.10.** 在偏序范畴中，有限积是交 $\wedge$。笛卡尔闭要求对每个 $x$，函子 $(-)\wedge x$ 有右伴随 $(-)^x$，即
$$
y\wedge x\le z\Longleftrightarrow y\le z^x.
$$
这正是偏序意义下右伴随的定义。反过来，若这些右伴随存在，则指数对象由 $z^x$ 给出，故范畴笛卡尔闭。

</div>

## 第十章

[返回章末练习](10_enriched_categories.md#练习)

<div data-mb-solution="ct-10-1-answer" data-mb-for="ct-10-1">

**答案 10.1.** $\mathbf{Ab}$-富范畴的复合是阿贝尔群同态
$$
\mathcal A(B,C)\otimes\mathcal A(A,B)\to\mathcal A(A,C),
$$
等价于双线性映射 $\mathcal A(B,C)\times\mathcal A(A,B)\to\mathcal A(A,C)$。

</div>

<div data-mb-solution="ct-10-2-answer" data-mb-for="ct-10-2">

**答案 10.2.** 令 $\mathbf{2}$ 为幺半偏序 $0<1$ 且张量为 $\wedge$，单位为 $1$。给预序集 $(P,\le)$ 构造 $\mathbf{2}$-富范畴：对象为 $P$，并置
$$
\mathcal P(x,y)=
\begin{cases}
1,&x\le y,\\
0,&x\nleq y.
\end{cases}
$$
单位公理要求 $1\le\mathcal P(x,x)$，等价于 $x\le x$。复合公理要求
$$
\mathcal P(y,z)\wedge\mathcal P(x,y)\le\mathcal P(x,z),
$$
这正是从 $x\le y$ 和 $y\le z$ 推出 $x\le z$。反向地，任一 $\mathbf{2}$-富范畴定义关系 $x\le y$ 当且仅当 $\mathcal P(x,y)=1$，单位和复合公理给出自反性与传递性；若再按双向可达关系取商，则得到偏序集。

</div>

<div data-mb-solution="ct-10-3-answer" data-mb-for="ct-10-3">

**答案 10.3.** $\mathbf{Cat}$-富范畴的数据为：对象；对每对对象 $A,B$ 给 Hom 范畴 $\mathcal K(A,B)$；复合函子
$$
\mathcal K(B,C)\times\mathcal K(A,B)\to\mathcal K(A,C);
$$
以及单位函子 $1\to\mathcal K(A,A)$。Hom 范畴的对象就是严格 2-范畴中的 $1$-态射，Hom 范畴的态射就是 $2$-态射。富范畴的结合律和单位律是严格相等，因此给出严格 2-范畴；反过来，严格 2-范畴的 Hom 范畴和水平复合正给出一个 $\mathbf{Cat}$-富范畴。

</div>

<div data-mb-solution="ct-10-4-answer" data-mb-for="ct-10-4">

**答案 10.4.** 对常值单点权重，一条自然变换从每个单点中选出一条 $A\to D(j)$，自然性恰是锥的相容式。因此定义 10.11 的右边是以 $A$ 为顶点的锥集合。对 $\mathcal J=*$ 和二元集权重，右边变成 $\mathbf{Set}(\{0,1\},\mathcal A(A,B))\cong\mathcal A(A,B)^2$。这个双射对 $A$ 自然，二元积的泛性质以 $B\times B$ 表示它，故 $\{W,D\}\cong B\times B$。

</div>

<div data-mb-solution="ct-10-5-answer" data-mb-for="ct-10-5">

**答案 10.5.** 新作用仍把度数加 $1$，而作用两次 $t$ 后度数和标签都恢复，因此满足 $t^2=e$。结合律和单位律于是成立。度数为 $d$ 的富自然分量须满足 $f(mn)=f(m)\cdot n$，特别是 $f(t)=f(e)\cdot t$。反过来取 $f(e)\in R_d$，用 $f(m)=f(e)\cdot m$ 定义即可。允许的像对为
$$
\begin{array}{c|c}
0&(r_0,s_1),\ (s_0,r_1)\\
1&(r_1,s_0),\ (s_1,r_0).
\end{array}
$$

</div>

<div data-mb-solution="ct-10-6-answer" data-mb-for="ct-10-6">

**答案 10.6.** 若 $\mathcal A$ 是预加性范畴，$F:\mathcal A^{\operatorname{op}}\to\mathbf{Ab}$ 是加性函子，则
$$
\operatorname{Nat}_{\mathbf{Ab}}(\mathcal A(-,A),F)\cong F(A)
$$
是阿贝尔群同构。自然变换由 $\operatorname{id}_A$ 的像决定，任意 $x\in F(A)$ 给出 $\alpha_B(f:B\to A)=F(f)(x)$。

</div>

<div data-mb-solution="ct-10-7-answer" data-mb-for="ct-10-7">

**答案 10.7.** 证明需要把态射 $X\to[\mathcal A(B,A),F(B)]$ 与评价型态射 $X\otimes\mathcal A(B,A)\to F(B)$ 互相转换；这正是内部 Hom 与张量的伴随，即闭结构。

</div>

<div data-mb-solution="ct-10-8-answer" data-mb-for="ct-10-8">

**答案 10.8.** 若富范畴只有一个对象 $*$，唯一 Hom 对象 $M=\mathcal A(*,*)$ 带复合 $M\otimes M\to M$ 和单位 $\mathbb1\to M$。富范畴公理正是结合律和单位律。反向由任意代数对象 $M$ 构造一对象富范畴。

</div>

<div data-mb-solution="ct-10-9-answer" data-mb-for="ct-10-9">

**答案 10.9.** 对 $A,B$，富 Yoneda 把从 $yA$ 到 $yB$ 的 Hom 对象同构到 $\mathcal A(A,B)$，方法是取 $A$ 处分量后沿 $j_A:\mathbb1\to\mathcal A(A,A)$ 评价。定义 10.9 的 Yoneda Hom 态射由富复合给出，该分量沿 $j_A$ 评价是 $\mathcal A(A,B)\otimes\mathbb1\xrightarrow{\operatorname{id}\otimes j_A}\mathcal A(A,B)\otimes\mathcal A(A,A)\to \mathcal A(A,B)$，即右单位约束。因此上面的富 Yoneda 同构与 Yoneda 的 Hom 态射复合为恒等，故 Hom 态射是同构。

</div>

<div data-mb-solution="ct-10-10-answer" data-mb-for="ct-10-10">

**答案 10.10.** 在 $([0,\infty],\ge,+,0)$ 中，复合态射
$$
d(y,z)+d(x,y)\to d(x,z)
$$
存在当且仅当 $d(y,z)+d(x,y)\ge d(x,z)$，即三角不等式。单位态射 $0\to d(x,x)$ 存在当且仅当 $0\ge d(x,x)$，即 $d(x,x)=0$。富函子的 Hom 态射存在当且仅当 $d_Y(Fx,Fx')\le d_X(x,x')$。

</div>

<div data-mb-solution="ct-10-11-answer" data-mb-for="ct-10-11">

**答案 10.11.** 加权极限定义给出
$$
\mathcal A(B,\{W,D\})
\cong
\operatorname{Fun}_{\mathcal V}(\mathcal J,\mathcal V)(W,\mathcal A(B,A)).
$$
当 $\mathcal J$ 为一对象单位富范畴时，右边等于 $[W,\mathcal A(B,A)]$。这正是余张量 $A^W$ 的泛性质，所以 $\{W,D\}\cong A^W$。

</div>

<div data-mb-solution="ct-10-12-answer" data-mb-for="ct-10-12">

**答案 10.12.** 富函子范畴的 Hom 对象通常是
$$
\int_A \mathcal B(FA,GA)
$$
或闭情形下的相应内部 Hom end。end 的等化子公式需要对所有对象取积。若 $\mathcal V$ 没有所需无限积，该 end 可能没有对象承载，因此富函子范畴 Hom 对象可能不存在。

</div>

## 第十一章

[返回章末练习](11_ends_and_coends.md#练习)

<div data-mb-solution="ct-11-1-answer" data-mb-for="ct-11-1">

**答案 11.1.** 在 coend 的余等化子中，源余积按态射 $f:C\to C'$ 取一份 $H(C',C)$。第一箭头使用第一变量的反变性，
$$
H(C',C)\xrightarrow{H(f,C)}H(C,C),
$$
并落入目标余积的 $C$ 分量。第二箭头使用第二变量的协变性，
$$
H(C',C)\xrightarrow{H(C',f)}H(C',C'),
$$
并落入 $C'$ 分量。余等化条件要求分量 $q_C:H(C,C)\to E$ 对每个 $f$ 满足
$$
q_C H(f,C)=q_{C'}H(C',f).
$$

</div>

<div data-mb-solution="ct-11-2-answer" data-mb-for="ct-11-2">

**答案 11.2.** 若 $\mathcal C$ 离散，除恒等态射外没有态射。end 等化子中的所有条件都来自恒等态射，而恒等态射给出的两条映射相同，所以没有额外限制：
$$
\int_C H(C,C)\cong\prod_C H(C,C).
$$
coend 对偶地由余等化子给出；恒等态射产生的两条箭头相同，不再施加非平凡商关系，因此
$$
\int^C H(C,C)\cong\coprod_C H(C,C).
$$

</div>

<div data-mb-solution="ct-11-3-answer" data-mb-for="ct-11-3">

**答案 11.3.** 设 $\alpha:F\Rightarrow G$ 与 $\beta:G\Rightarrow H$。end 描述给出族 $\alpha_C:FC\to GC$、$\beta_C:GC\to HC$，并分别满足
$$
Gf\,\alpha_C=\alpha_D\,Ff,\qquad
Hf\,\beta_C=\beta_D\,Gf
$$
对每个 $f:C\to D$ 成立。逐点复合定义为 $(\beta\alpha)_C=\beta_C\alpha_C$。检查自然性：
$$
Hf(\beta_C\alpha_C)=(Hf\beta_C)\alpha_C
=(\beta_DGf)\alpha_C
=\beta_D(Gf\alpha_C)
=\beta_D(\alpha_DFf)
=(\beta_D\alpha_D)Ff.
$$
故逐点复合仍满足 end 的等化子条件。

</div>

<div data-mb-solution="ct-11-4-answer" data-mb-for="ct-11-4">

**答案 11.4.** co-Yoneda 中 $[C,x,f]$ 映到 $P(f)(x)$。逆把 $a$ 送到 $[A,a,\operatorname{id}]$。关系 $(C,P(u)y,f)\sim(D,y,uf)$ 下二者同映到 $P(f)P(u)y=P(uf)y$，故良定义。

</div>

<div data-mb-solution="ct-11-5-answer" data-mb-for="ct-11-5">

**答案 11.5.** 对任意测试对象 $A\in\mathcal C$，元素范畴上的逐点余极限由三元组 $(C,x,v:A\to C)$ 构成，其中 $x\in P(C)$。若 $u:C\to D$、$z\in P(D)$，关系生成元为
$$
(C,P(u)z,v)\sim(D,z,uv).
$$
因为 $u$ 正是从 $(C,P(u)z)$ 到 $(D,z)$ 的元素范畴态射，这给出了余极限的全部生成关系。在定理 11.7 的 coend 上，命题 11.8 给出相同的代表和关系。故两边逐点识别，且沿 $A'\to A$ 的限制都由与 $v$ 的预复合给出。co-Yoneda 定理再用 $[C,x,v]\mapsto P(v)(x)$ 把这个预层同构到 $P$。

</div>

<div data-mb-solution="ct-11-6-answer" data-mb-for="ct-11-6">

**答案 11.6.** 给一个集合 $E$ 上的余 dinatural 族 $q_C:H(C,C)\to E$，等价于给出从余积 $\coprod_C H(C,C)$ 到 $E$ 的映射，且对每个 $f:C\to C'$ 与 $x\in H(C',C)$ 有
$$
q_C(H(f,C)x)=q_{C'}(H(C',f)x).
$$
这正是该映射在命题 11.8 的等价关系上常值。故它唯一分解过商集合，商集合满足 coend 的始性。

</div>

<div data-mb-solution="ct-11-7-answer" data-mb-for="ct-11-7">

**答案 11.7.** 因为 $\mathcal C$ 离散，end 为
$$
\prod_{C\in\mathcal C}\{0,1\},
$$
coend 为
$$
\coprod_{C\in\mathcal C}\{0,1\}.
$$
说明它们在 $\mathbf{FinSet}$ 中也不存在。令 $I=\operatorname{Ob}(\mathcal C)$。若有限集 $E$ 实现 end，测试对象 $1$ 给出
$$
\mathbf{FinSet}(1,E)\cong \prod_{i\in I}\mathbf{FinSet}(1,\{0,1\}),
$$
左侧有限，右侧有 $2^{|I|}$ 个元素。若有限集 $Q$ 实现 coend，测试对象 $2=\{0,1\}$ 给出
$$
\mathbf{FinSet}(Q,2)\cong \prod_{i\in I}\mathbf{FinSet}(\{0,1\},2),
$$
左侧有限，右侧有 $4^{|I|}$ 个元素。两者均矛盾。

</div>

<div data-mb-solution="ct-11-8-answer" data-mb-for="ct-11-8">

**答案 11.8.** 由命题 11.6，
$$
\int_C\mathbf{Set}(\mathcal C(C,A),P(C))
\cong
\operatorname{Nat}(\mathcal C(-,A),P).
$$
反变 Yoneda 引理把右边自然同构于 $P(A)$。

</div>

<div data-mb-solution="ct-11-9-answer" data-mb-for="ct-11-9">

**答案 11.9.** 映射 $\Phi$ 把代表 $(C,f:C\to A,x\in F(C))$ 送到 $F(f)(x)$。逆映射把 $a\in F(A)$ 送到代表
$$
[A,\operatorname{id}_A,a].
$$
由 coend 关系，任意代表 $[C,f,x]$ 等于 $[A,\operatorname{id}_A,F(f)(x)]$，故两者互逆。

</div>

<div data-mb-solution="ct-11-10-answer" data-mb-for="ct-11-10">

**答案 11.10.** 一对象范畴中每个态射是 $m\in M$。余等化子源的一份 $H(*,*)$ 可记为 $S$。第一箭头由第一变量作用给出 $x\mapsto x\cdot m$，第二箭头由第二变量作用给出 $x\mapsto m\cdot x$，所以 coend 商关系为 $x\cdot m\sim m\cdot x$。

</div>

<div data-mb-solution="ct-11-11-answer" data-mb-for="ct-11-11">

**答案 11.11.** 离散有限情形中没有非恒等态射关系，故
$$
\int^{c\in C}\int^{d\in D}H(c,d,c,d)
\cong
\coprod_{c\in C}\coprod_{d\in D}H(c,d,c,d).
$$
有限余积可按索引重排，得到
$$
\coprod_{(c,d)\in C\times D}H(c,d,c,d)
\cong
\int^{(c,d)}H(c,d,c,d).
$$

</div>

## 第十二章

[返回章末练习](12_presentable_and_accessible_categories.md#练习)

<div data-mb-solution="ct-12-1-answer" data-mb-for="ct-12-1">

**答案 12.1.** 要证有限集合 $A$ 为 $\omega$-紧，即证明
$$
\mathbf{Set}(A,\operatorname{colim}_jX_j)\to
\operatorname{colim}_j\mathbf{Set}(A,X_j)
$$
为双射。给定 $f:A\to\operatorname{colim}X_j$，由于 $A$ 有限，所有 $f(a)$ 可分别由有限多个阶段 $X_{j_a}$ 中元素表示；滤过性给出共同上界 $k$，于是 $f$ 由某个 $A\to X_k$ 表示，得满射。若两个 $A\to X_i,X_j$ 在余极限中相同，则对每个 $a\in A$，它们在某个后续阶段相等；有限多个相等条件再由滤过性合并到一个共同后续阶段，得单射。

</div>

<div data-mb-solution="ct-12-2-answer" data-mb-for="ct-12-2">

**答案 12.2.** 对无限集合 $A$，恒等映射 $A\to\operatorname{colim}_{B\subset A,\ B finite}B=A$ 不经过任一有限阶段，故 $A$ 不是 $\omega$-紧。

</div>

<div data-mb-solution="ct-12-3-answer" data-mb-for="ct-12-3">

**答案 12.3.** 对预层 $P:\mathcal C^{op}\to\mathbf{Set}$，元素范畴 $\int P$ 的对象为 $(C,x\in P(C))$。有典范图形
$$
\int P\to\widehat{\mathcal C},\qquad (C,x)\mapsto yC.
$$
其余极限到 $P$ 的态射由每个元素 $x\in P(C)$ 对应的 Yoneda 态射 $yC\to P$ 给出。对任意预层 $Q$，
$$
\widehat{\mathcal C}(P,Q)\cong
\lim_{(C,x)\in\int P}\widehat{\mathcal C}(yC,Q)
\cong
\lim_{(C,x)\in\int P}Q(C),
$$
这正是从所有元素 $x$ 兼容地给出 $Q$ 中像的集合。因此该余极限满足表示 $P$ 的泛性质。

</div>

<div data-mb-solution="ct-12-4-answer" data-mb-for="ct-12-4">

**答案 12.4.** 设 $G=\operatorname{colim}_j G_j$ 为滤过余极限。可在底层集合余极限上定义乘法：先把两个代表移到公共阶段，再取积。逆元和单位同样从代表诱导。若改变代表或公共阶段，有限次等式可移到同一个更后阶段，故运算良定义且满足群公理。任一相容的群同态族在集合余极限上诱导的函数保持这些运算，所以这就是群的余极限。现在 $\mathbf{Grp}(C_n,G)$ 对应满足 $g^n=1$ 的 $g\in G$。把 $g$ 取代表 $g_j$，关系 $g_j^n=1$ 在某个后继阶段成立，因此每个同态来自某个阶段。若两个同态在 $G$ 中相等，则它们在生成元上的像已在某个公共阶段相等，故两个同态代表在那里相等。于是 Hom 的比较映射为双射。

</div>

<div data-mb-solution="ct-12-5-answer" data-mb-for="ct-12-5">

**答案 12.5.** 生成族 $\mathcal G$ 的作用是检测态射：若 $f,g:X\rightrightarrows Y$ 在所有 $\mathcal C(G,-)$ 上相同，则 $f=g$。强生成还可检测同构。紧生成则包含两个额外条件：$\mathcal G$ 中对象紧，即 $\mathcal C(G,-)$ 保持相应滤过余极限；并且每个对象可由这些紧对象通过滤过余极限生成。因此“生成”是检测性质，“紧生成”同时控制构造方式和 Hom 与滤过余极限的交换。

</div>

<div data-mb-solution="ct-12-6-answer" data-mb-for="ct-12-6">

**答案 12.6.** 由 Yoneda，
$$
\widehat{\mathcal C}(yC,P)\cong P(C).
$$
滤过余极限逐点计算，因此
$$
\widehat{\mathcal C}(yC,\operatorname{colim}_jP_j)
\cong(\operatorname{colim}_jP_j)(C)
\cong\operatorname{colim}_jP_j(C)
\cong\operatorname{colim}_j\widehat{\mathcal C}(yC,P_j).
$$

</div>

<div data-mb-solution="ct-12-7-answer" data-mb-for="ct-12-7">

**答案 12.7.** 预层密度定理给出
$$
P\cong\operatorname{colim}_{(C,x)\in\int P}yC.
$$
因此任意预层都由可表预层经小余极限生成；若两个态射在所有可表预层上相同，则由该余极限表达式推出它们处处相同。

</div>

<div data-mb-solution="ct-12-8-answer" data-mb-for="ct-12-8">

**答案 12.8.** 强生成子不仅检测平行态射是否相等，还检测态射是否为同构：$f$ 是同构当且仅当所有 $\mathcal C(G,f)$ 都是双射。这把大范畴中的同构问题化为小生成对象上的集合映射问题。

</div>

<div data-mb-solution="ct-12-9-answer" data-mb-for="ct-12-9">

**答案 12.9.** 保持所有小余极限的函子保持小的 $\omega$-滤过余极限，因而满足定义 12.11。由外部输入定理 12.16，局部可表现范畴之间的函子有右伴随，当且仅当它保持所有小余极限。它有左伴随，当且仅当它保持所有小极限且可达。

</div>

<div data-mb-solution="ct-12-10-answer" data-mb-for="ct-12-10">

**答案 12.10.** 有限个有限子集 $T_1,\dots,T_n\subset S$ 被有限并集 $T_1\cup\cdots\cup T_n$ 支配。空有限族由空集支配。由于偏序范畴中平行箭头至多一条，等化平行箭头条件自动成立。因此 $\operatorname{Fin}(S)$ 滤过。

</div>

<div data-mb-solution="ct-12-11-answer" data-mb-for="ct-12-11">

**答案 12.11.** 写 $X\cong\operatorname{colim}_iA_i$。因 $F,G$ 保持该滤过余极限，
$$
FX\cong\operatorname{colim}_iFA_i,\qquad GX\cong\operatorname{colim}_iGA_i.
$$
自然性给出图形间自然变换 $(FA_i)\to(GA_i)$，其余极限态射正是 $\eta_X$。若每个 $\eta_{A_i}$ 为同构，则该图形同构的余极限仍为同构。

</div>

<div data-mb-solution="ct-12-12-answer" data-mb-for="ct-12-12">

**答案 12.12.** 可数无限集合 $A$ 在 $\mathbf{Set}$ 中不是 $\omega$-紧，因为它不是有限集合；但 $|A|<\omega_1$，由例子 12.5 它是 $\omega_1$-紧对象。

</div>

## 第十三章

[返回章末练习](13_exact_abelian_grothendieck_categories.md#练习)

<div data-mb-solution="ct-13-1-answer" data-mb-for="ct-13-1">

**答案 13.1.** 零态射 $X\to Y$ 是复合 $X\to0\to Y$。由于 $0$ 终，$X\to0$ 唯一；由于 $0$ 始，$0\to Y$ 唯一，故复合唯一。

</div>

<div data-mb-solution="ct-13-2-answer" data-mb-for="ct-13-2">

**答案 13.2.** 在 $\mathbf{Ab}$ 中，核为子群
$$
\ker f=\{a\in A\mid f(a)=0\}
$$
连同包含映射 $\ker f\hookrightarrow A$。若 $u:X\to A$ 满足 $fu=0$，则 $u$ 的像落在该子群中，并唯一分解经 $\ker f$，所以满足核的泛性质。余核为商群
$$
\operatorname{coker}f=B/\operatorname{im}f
$$
及商映射 $B\to B/\operatorname{im}f$。任意 $v:B\to Y$ 若 $vf=0$，则 $v$ 在 $\operatorname{im}f$ 上为零，因而唯一分解过该商群。

</div>

<div data-mb-solution="ct-13-3-answer" data-mb-for="ct-13-3">

**答案 13.3.** biproduct 带 $i_A,i_B,p_A,p_B$，满足 $p_Ai_A=1$、$p_Bi_B=1$、$i_Ap_A+i_Bp_B=1$。这些等式给出积和余积泛性质。

</div>

<div data-mb-solution="ct-13-4-answer" data-mb-for="ct-13-4">

**答案 13.4.** 取 $R=k[\epsilon]/(\epsilon^2)$，考虑有限生成自由左 $R$-模及线性映射组成的范畴。它含零模及有限直和，且 Hom 为阿贝尔群、复合双线性，所以是加性范畴。若乘以 $\epsilon$ 的自同态 $R\to R$ 在其中有核 $i:P\to R$，用自由模 $R$ 测试核的泛性质，再按 $1$ 的像识别 $\operatorname{Hom}_R(R,-)$，得到 $i$ 将 $P$ 双射到 $(\epsilon)$。因此 $P\cong(\epsilon)$。但 $(\epsilon)\ne0$ 且被 $\epsilon$ 消去，任意非零自由模都有被 $\epsilon$ 乘后仍非零的基元。矛盾，所以这个加性范畴不是阿贝尔范畴。

</div>

<div data-mb-solution="ct-13-5-answer" data-mb-for="ct-13-5">

**答案 13.5.** 令一族短正合列按小集合 $I$ 索引。对每个有限子集 $J\subseteq I$，取这些列的有限直和。有限直和同时为有限积和有限余积，逐分量计算核与余核，故仍短正合。$\operatorname{Fin}(I)$ 按包含为滤过偏序集。有限直和的相容出射映射族等价于对每个加项分别给出一条出射映射，故每一项的滤过余极限就是 $I$ 上的全余积。由 AB5，取该滤过余极限保短正合，所以得到 AB4。

</div>

<div data-mb-solution="ct-13-6-answer" data-mb-for="ct-13-6">

**答案 13.6.** 在 $\mathbf{Ab}$ 中，
$$
\operatorname{coim}(f)=A/\ker(f),\qquad
\operatorname{im}(f)=f(A)\subseteq B.
$$
第一同构定理给出 $A/\ker(f)\cong f(A)$，这正是 coimage 到 image 的典范同构。

</div>

<div data-mb-solution="ct-13-7-answer" data-mb-for="ct-13-7">

**答案 13.7.** 若 $k:K\to A$ 是 $f:A\to B$ 的核且 $ku=kv$，则 $k(u-v)=0$。核态射本身作为等化子是单态射；等价地，等化子的泛性质直接给 $u=v$。

</div>

<div data-mb-solution="ct-13-8-answer" data-mb-for="ct-13-8">

**答案 13.8.** 短正合列由核和余核刻画。正合函子保持核、余核以及有限 biproduct 中的零对象，因此把 $0\to A\to B\to C\to0$ 送到仍在中间项正合、左端单且右端满的短正合列。

</div>

<div data-mb-solution="ct-13-9-answer" data-mb-for="ct-13-9">

**答案 13.9.** 若 $f,g:M\rightrightarrows N$ 不同，取 $m\in M$ 使 $f(m)\ne g(m)$。态射 $R\to M$ 由 $1\mapsto m$ 决定，于是 $f$ 与 $g$ 预复合该态射后不同。因此 $R$ 检测平行态射。

</div>

<div data-mb-solution="ct-13-10-answer" data-mb-for="ct-13-10">

**答案 13.10.** 令 $R=\operatorname{End}_{\mathcal A}(G)$，乘法为复合。$\mathcal A(G,X)$ 以预复合 $h\cdot r=h\circ r$ 成为右 $R$-模。Gabriel–Popescu 定理给出完全忠实的右伴随 $\mathcal A(G,-):\mathcal A\to\mathbf{Mod}\text{-}R$，其左伴随正合，从而将 $\mathcal A$ 实现为右 $R$-模范畴的正合反射局部化。也可把右 $R$-模写成左 $R^{\operatorname{op}}$-模。

</div>

<div data-mb-solution="ct-13-11-answer" data-mb-for="ct-13-11">

**答案 13.11.** $N$ 是与恒等置换等价的偶置换群 $A_3$，商映射为符号同态 $S_3\to C_2$。两种奇偶性各有三个置换，所以核偶有 $3^2+3^2=18$ 个元素。一个群同态若等化核偶两条投影，它在每个陪集上取同一个值，因而唯一经由 $S_3/A_3$ 分解。这正是余等化子的泛性质。

</div>

<div data-mb-solution="ct-13-12-answer" data-mb-for="ct-13-12">

**答案 13.12.** 群同态 $f:A\to B$ 单射当且仅当 $\ker f=0$。它满射当且仅当 $B/\operatorname{im}f=0$，而后者正是 $\operatorname{coker}f=0$。这验证了命题 13.18 在 $\mathbf{Ab}$ 中的具体形式。

</div>

<div data-mb-solution="ct-13-13-answer" data-mb-for="ct-13-13">

**答案 13.13.** 正合函子保持核和余核，因此
$$
F(\operatorname{im}f)
=F(\ker(\operatorname{coker}f))
\cong
\ker(\operatorname{coker}(Ff))
=\operatorname{im}(Ff).
$$

</div>

<div data-mb-solution="ct-13-14-answer" data-mb-for="ct-13-14">

**答案 13.14.** 若有限阿贝尔群中的可数余积 $P=\coprod_{n\in\mathbb N}\mathbb Z/2$ 存在，测试对象 $\mathbb Z/2$ 也属于该范畴，故
$$
\operatorname{Hom}(P,\mathbb Z/2)
\cong \prod_{n\in\mathbb N}\operatorname{Hom}(\mathbb Z/2,\mathbb Z/2).
$$
左边有限，右边是无穷个二元集合的积，矛盾。

</div>

## 第十四章

[返回章末练习](14_sites_sheaves_and_topoi.md#练习)

<div data-mb-solution="ct-14-1-answer" data-mb-for="ct-14-1">

**答案 14.1.** 生成筛由那些存在 $i$ 使 $V\subseteq U_i$ 的开子集 $V\subseteq U$ 组成。因为生成操作对箭头取预复合，$V\hookrightarrow U$ 必须整体经某个 $U_i\hookrightarrow U$ 分解。

</div>

<div data-mb-solution="ct-14-2-answer" data-mb-for="ct-14-2">

**答案 14.2.** 在 $X$ 上覆盖 $x$ 的开集只能是 $X$，所以每个覆盖筛都含 $\operatorname{id}_X$，从而是最大筛。在 $\{y\}$ 上，只有最大筛能够覆盖 $y$。对最大筛，匹配族由该开集上的截面确定。空开集则可用空筛计算，其匹配族只有一个。因此 $P_A^+$ 在 $\varnothing,\{y\},X$ 上依次取值 $*,A,A$，非空开集间的限制为恒等。再做一次 plus 时，各开集仍可用同一个筛计算，故单位 $P_A^+\to P_A^{++}$ 逐开集为双射。

</div>

<div data-mb-solution="ct-14-3-answer" data-mb-for="ct-14-3">

**答案 14.3.** subcanonical 意味每个 $yU$ 是 sheaf，因此 Yoneda 嵌入 $\mathcal C\to\widehat{\mathcal C}$ 的像落入 $\operatorname{Sh}(\mathcal C,J)$。

</div>

<div data-mb-solution="ct-14-4-answer" data-mb-for="ct-14-4">

**答案 14.4.** 按命题 3.12 将层图形的预层极限逐点构造。任意筛 $S$ 上，$\operatorname{Nat}(S,-)$ 作为 Hom 函子保持极限，评价 $F\mapsto F(U)$ 也保持极限。因此各层的粘合双射取极限后仍是双射，所得预层仍是层。包含全忠实，于是同一锥满足层范畴的极限泛性质。这就是命题 14.15 的论证。定理 14.9 的作用在另一条函子上，它说明把任意预层送成层的左伴随 $a$ 也保持有限极限。

</div>

<div data-mb-solution="ct-14-5-answer" data-mb-for="ct-14-5">

**答案 14.5.** 有限极限和小余积都在预层范畴中逐点计算。集合的余积分支是单射、不同分支相交为空，并且沿函数拉回时逐分支取原像，因此预层余积也不交且拉回稳定。内部等价关系在每个对象处是等价关系，限制函数保持这些关系，因而诱导商集上的限制函数。逐点取商，其核偶由第三章的逐点极限公式计算，恰为原等价关系。集合等价类的商沿任意函数拉回仍为相应关系的商，故预层商拉回稳定。由命题 5.8，满态射逐点满，每个分量是自己的核偶的余等化子。由于余等化子也逐点计算，原满态射就是其核偶的余等化子。最后由命题 5.6，所有 $yC$ 给出小生成族。

</div>

<div data-mb-solution="ct-14-6-answer" data-mb-for="ct-14-6">

**答案 14.6.** 对覆盖筛 $S$，预层 $F$ 的 separated 条件要求
$$
F(U)\to\operatorname{Nat}(S,F)
$$
为单射。因此若两个全局截面限制到覆盖上相同，它们本来就相同，这是粘合的唯一性。sheaf 条件要求同一映射为双射；除了单射，还要求每个匹配族都来自某个全局截面，即粘合存在性。因此 separated 是 sheaf 条件的唯一性部分。

</div>

<div data-mb-solution="ct-14-7-answer" data-mb-for="ct-14-7">

**答案 14.7.** $F^+(U)$ 的元素可表示为一对 $(S,\alpha)$，其中 $S$ 是覆盖 $U$ 的筛，
$\alpha:S\to F$ 是自然变换。把 $S$ 看成由所有局部对象 $V\to U$ 组成的覆盖数据，
则 $\alpha$ 给每个 $V\to U$ 一个截面 $\alpha_V\in F(V)$，并要求这些截面对 $S$ 中态射自然相容，
这正是匹配族。两个表示 $(S,\alpha)$ 与 $(T,\beta)$ 等价，当存在共同覆盖细化
$R\subseteq S\cap T$，使 $\alpha|_R=\beta|_R$。因此 $F^+$ 是“匹配族按共同细化取商”。

</div>

<div data-mb-solution="ct-14-8-answer" data-mb-for="ct-14-8">

**答案 14.8.** 对任意覆盖筛 $S$，sheaf 条件要求限制映射
$$
F(U)\to\operatorname{Nat}(S,F)
$$
为双射。Separated 条件只要求这同一映射为单射。双射蕴含单射，所以任意 sheaf 自动 separated。用截面语言说，若两个全局截面有相同的局部限制，则它们是同一个匹配族的两个粘合；sheaf 条件中的唯一性迫使二者相等。

</div>

<div data-mb-solution="ct-14-9-answer" data-mb-for="ct-14-9">

**答案 14.9.** 几何态射 $f:\mathcal E\to\mathcal F$ 中，$f^*:\mathcal F\to\mathcal E$ 左伴随于 $f_*:\mathcal E\to\mathcal F$。要求 $f^*$ 左正合是为了让 inverse image 保持有限极限，从而保留逻辑连接词、交和终对象等几何结构。

</div>

<div data-mb-solution="ct-14-10-answer" data-mb-for="ct-14-10">

**答案 14.10.** 平凡拓扑中每个对象只有最大筛作为覆盖。于是
$$
F^+(U)=\operatorname{Nat}(yU,F)\cong F(U)
$$
由 Yoneda 引理得到，所以 plus 构造不改变预层。

</div>

<div data-mb-solution="ct-14-11-answer" data-mb-for="ct-14-11">

**答案 14.11.** 若 $F,G$ 是 sheaf，则预层积 $(F\times G)(U)=F(U)\times G(U)$。对覆盖筛 $S$，
$$
\operatorname{Nat}(S,F\times G)\cong\operatorname{Nat}(S,F)\times\operatorname{Nat}(S,G)
\cong F(U)\times G(U).
$$
故 $F\times G$ 是 sheaf，并给出 sheaf 范畴中的二元积。

</div>

<div data-mb-solution="ct-14-12-answer" data-mb-for="ct-14-12">

**答案 14.12.** 若 $F$ 是 sheaf，则 $F$ 已在反射子范畴中。由命题 14.16，对任意 sheaf $G$，
$$
\operatorname{Sh}(aF,G)\cong\widehat{\mathcal C}(F,iG)\cong\operatorname{Sh}(F,G).
$$
由 Yoneda 引理，$aF\cong F$，单位 $F\to iaF$ 是同构。

</div>

<div data-mb-solution="ct-14-13-answer" data-mb-for="ct-14-13">

**答案 14.13.** 若 $f^*,g^*$ 都保持有限极限，则复合 $f^*g^*$ 也保持有限极限，因为有限极限先被 $g^*$ 送为有限极限，再被 $f^*$ 保持。复合 inverse image 仍是左伴随，右伴随为对应 direct image 的反向复合。

</div>

## 第十五章

[返回章末练习](15_two_categories_and_bicategories.md#练习)

<div data-mb-solution="ct-15-1-answer" data-mb-for="ct-15-1">

**答案 15.1.** 若 $\alpha:F\Rightarrow G$、$\beta:H\Rightarrow K$，横向复合在对象 $A$ 上为
$$
(\beta*\alpha)_A=\beta_{G A}\circ H(\alpha_A)=K(\alpha_A)\circ\beta_{F A}.
$$

</div>

<div data-mb-solution="ct-15-2-answer" data-mb-for="ct-15-2">

**答案 15.2.** 设 $\alpha:F\Rightarrow G$、$\alpha':G\Rightarrow H$、$\beta:K\Rightarrow L$、$\beta':L\Rightarrow M$。交换律比较
$$
(\beta'\beta)*(\alpha'\alpha)
$$
与
$$
(\beta'*\alpha')(\beta*\alpha).
$$
在对象 $A$ 上展开，左边是沿大矩形先纵向复合再横向复合的外边，右边是先把矩形分成两个小方块再纵向复合。自然性给出中间小方块交换，普通态射复合的结合律允许去括号，因此两条复合路径相等。

</div>

<div data-mb-solution="ct-15-3-answer" data-mb-for="ct-15-3">

**答案 15.3.** 环 $R,S,T$ 之间的水平态射可取双模。若 $M$ 是 $(R,S)$-双模、$N$ 是 $(S,T)$-双模，则复合为相对张量积
$$
M\otimes_SN.
$$
给三重双模 $M,N,P$ 时，$(M\otimes_SN)\otimes_TP$ 与 $M\otimes_S(N\otimes_TP)$ 由相对张量积的泛性质给出典范同构，但它们不是字面相同的对象。因此结合律只能由指定的结合约束同构表达，连同单位双模的左右单位约束，构成双范畴而非严格 2-范畴。

</div>

<div data-mb-solution="ct-15-4-answer" data-mb-for="ct-15-4">

**答案 15.4.** 严格 2-函子 $F$ 满足
$$
F(gf)=F(g)F(f),\qquad F(1_x)=1_{Fx}
$$
为严格等式，并严格保持 $2$-态射的水平、纵向复合。伪函子则给出指定的可逆 $2$-胞腔
$$
F(g)F(f)\Rightarrow F(gf),\qquad 1_{Fx}\Rightarrow F(1_x),
$$
用这些胞腔替代严格等式。为了使三重和含单位的复合不依赖括号移动路径，还必须满足五边形和三角形相干公理。

</div>

<div data-mb-solution="ct-15-5-answer" data-mb-for="ct-15-5">

**答案 15.5.** Bicategory coherence theorem 的作用是控制弱结合和弱单位带来的括号选择。它说明由结合约束和单位约束构成的典范比较图都交换，并且任意双范畴在适当双等价意义下可由更严格的模型表示。它推广了 Mac Lane 幺半相干性：幺半范畴是一对象双范畴，因此幺半范畴中的括号相干只是双范畴相干的一对象特例。

</div>

<div data-mb-solution="ct-15-6-answer" data-mb-for="ct-15-6">

**答案 15.6.** 设 $\mathcal K$ 只有一个对象 $*$。Hom 范畴 $\mathcal K(*,*)$ 的对象是 $1$-态射，态射是 $2$-态射。水平复合给出函子
$$
\mathcal K(*,*)\times\mathcal K(*,*)\to\mathcal K(*,*),
$$
单位 $1$-态射给出幺半单位。严格 $2$-范畴公理给出张量严格结合和严格单位律，因此得到严格幺半范畴。

</div>

<div data-mb-solution="ct-15-7-answer" data-mb-for="ct-15-7">

**答案 15.7.** 普通范畴等价给出函子 $F:\mathcal C\to\mathcal D$、拟逆 $G:\mathcal D\to\mathcal C$ 和自然同构 $GF\cong\operatorname{id}_{\mathcal C}$、$FG\cong\operatorname{id}_{\mathcal D}$。在 $\mathbf{Cat}$ 中自然同构就是可逆 $2$-态射，所以 $F$ 是 $2$-范畴意义下的等价。

</div>

<div data-mb-solution="ct-15-8-answer" data-mb-for="ct-15-8">

**答案 15.8.** 若 $M$ 是 $(S,R)$-双模，$N$ 是 $(T,S)$-双模，$P$ 是 $(U,T)$-双模，则结合同构为
$$
(P\otimes_TN)\otimes_SM\cong P\otimes_T(N\otimes_SM),
$$
具体方向取决于双模复合的书写约定。它来自张量积的泛性质和平衡关系。

</div>

<div data-mb-solution="ct-15-9-answer" data-mb-for="ct-15-9">

**答案 15.9.** 设 $f:A\to B$、$g:B\to C$、$h:C\to D$，复合按从右到左读。伪函子的复合约束 $m_{g,f}:Fg\,Ff\Rightarrow F(gf)$ 必须满足

$$
F(a_{h,g,f})\,m_{hg,f}\,(m_{h,g}Ff)
=
m_{h,gf}\,(Fh\,m_{g,f})\,a_{Fh,Fg,Ff}.
$$

两边都从 $(Fh\,Fg)Ff$ 到 $F(h(gf))$。左边先在目标中合并 $Fh,Fg$，最后应用源结合子的像；右边先使用目标结合子，再合并 $Fg,Ff$。双范畴本身的五边形条件比较四条可复合 $1$-态射的两条重新加括号路径。

</div>

## 第十六章

[返回章末练习](16_model_categories_and_homotopy_categories.md#练习)

<div data-mb-solution="ct-16-1-answer" data-mb-for="ct-16-1">

**答案 16.1.** 模型范畴公理要求弱等价类满足 $2$-out-of-$3$：对可复合态射
$$
X\xrightarrow{f}Y\xrightarrow{g}Z,
$$
若 $f,g,gf$ 中任意两个属于弱等价类，则第三个也属于弱等价类。这个条件保证把弱等价形式反演时复合行为稳定；例如若 $f$ 与 $gf$ 已可逆，则 $g=(gf)f^{-1}$ 在局部化中也可逆。

</div>

<div data-mb-solution="ct-16-2-answer" data-mb-for="ct-16-2">

**答案 16.2.** 平凡纤维化是交集
$$
\operatorname{Fib}\cap W
$$
中的态射，即同时为纤维化和弱等价。平凡余纤维化是
$$
\operatorname{Cof}\cap W
$$
中的态射，即同时为余纤维化和弱等价。这里“平凡”不表示态射为同构，而表示它在同伦意义下为等价；提升和分解公理正以这两个交集为核心。

</div>

<div data-mb-solution="ct-16-3-answer" data-mb-for="ct-16-3">

**答案 16.3.** 链复形的 quasi-isomorphism 是在所有同调对象上诱导同构的链映射。导出范畴的目标是只保留由同调能检测的同伦信息，因此必须把 quasi-isomorphism 反演。反演后，两个 quasi-isomorphic 的复形代表同一个导出对象；短正合列、解析分辨率和投射/内射分辨率给出的不同模型也因此变为等价。

</div>

<div data-mb-solution="ct-16-4-answer" data-mb-for="ct-16-4">

**答案 16.4.** 模型范畴或 $\infty$-范畴的映射对象通常是空间或单纯集；同伦范畴的 Hom 集只取这些映射空间的连通分支：
$$
\operatorname{Ho}(\mathcal M)(X,Y)\simeq \pi_0\operatorname{Map}(QX,RY).
$$
因此它记录“态射到同伦为止”，但不记录路径之间的路径、更高同伦群，也不记录复合的高阶相干数据。两个不同高阶同伦理论可能有等价的同伦范畴，但映射空间不同。

</div>

<div data-mb-solution="ct-16-5-answer" data-mb-for="ct-16-5">

**答案 16.5.** Kan fibration 是单纯集映射 $p:X\to Y$ 的提升性质：对所有 $0\le i\le n$ 的 horn 包含 $\Lambda_i^n\hookrightarrow\Delta^n$，任意相容方块都有填充。Quasi-category 是单纯集 $C$ 的内 horn 填充条件：只要求 $0<i<n$ 的 horn $\Lambda_i^n\to C$ 可填充。外 horn 对应可逆性或解方程条件；quasi-category 不要求外 horn，所以允许非可逆 $1$-态射，而 Kan 复形要求所有 horn，因而建模 $\infty$-群胚。

</div>

<div data-mb-solution="ct-16-6-answer" data-mb-for="ct-16-6">

**答案 16.6.** 若弱等价就是同构，则局部化没有新增需要反演的态射；所有已被要求可逆的态射在原范畴中已经可逆。因此局部化泛性质由恒等函子 $\mathcal C\to\mathcal C$ 满足。

</div>

<div data-mb-solution="ct-16-7-answer" data-mb-for="ct-16-7">

**答案 16.7.** 在离散模型结构中，平凡纤维化和平凡余纤维化都是同构。若方块中 $i$ 是同构，对角线可取上边复合 $i^{-1}$；若 $p$ 是同构，对角线可取 $p^{-1}$ 复合下边。交换性由原方块交换和同构逆的唯一性给出。

</div>

<div data-mb-solution="ct-16-8-answer" data-mb-for="ct-16-8">

**答案 16.8.** 若 $X$ cofibrant，则 $\varnothing\to X$ 是余纤维化。左 Quillen 函子保持初对象和余纤维化，所以 $F\varnothing\to FX$ 是余纤维化，而 $F\varnothing\cong\varnothing$，故 $FX$ cofibrant。

</div>

<div data-mb-solution="ct-16-9-answer" data-mb-for="ct-16-9">

**答案 16.9.** 相对范畴只指定哪些态射是弱等价。构造余纤维替换需要模型范畴的余纤维化、纤维化、提升和分解资料。把初对象到待替换对象的态射分解为余纤维化后接平凡纤维化，中间对象是余纤维对象，平凡纤维化从它指向待替换对象。

</div>

<div data-mb-solution="ct-16-10-answer" data-mb-for="ct-16-10">

**答案 16.10.** 同伦范畴等价只比较反演弱等价后的 $1$-范畴。Quillen 等价还要求模型结构相容，并诱导底层同伦理论或 $\infty$-范畴等价；它保留映射空间和导出函子层面的信息。

</div>

## 第十七章

[返回章末练习](17_simplicial_sets_and_quasicategories.md#练习)

<div data-mb-solution="ct-17-1-answer" data-mb-for="ct-17-1">

**答案 17.1.** 保序映射 $[1]\to[2]$ 有六个：$(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)$。非退化边对应 $(0,1),(0,2),(1,2)$，其余为退化边。

</div>

<div data-mb-solution="ct-17-2-answer" data-mb-for="ct-17-2">

**答案 17.2.** $\delta^i$ 是漏掉 $i$ 的严格递增函数，故保序；$\sigma^i$ 只把 $i,i+1$ 合并，其余保持顺序，故保序。

</div>

<div data-mb-solution="ct-17-3-answer" data-mb-for="ct-17-3">

**答案 17.3.** Yoneda 给
$$
\mathbf{sSet}(\Delta^n,X)=\operatorname{Nat}(\Delta(-,[n]),X)\cong X([n])=X_n
$$
对 $X$ 和 $[n]$ 自然。

</div>

<div data-mb-solution="ct-17-4-answer" data-mb-for="ct-17-4">

**答案 17.4.** $\Lambda_1^2$ 有三个顶点 $0,1,2$，非退化边为 $0\to1$ 和 $1\to2$，缺少面 $0\to2$ 所在边作为复合边，因此表示两条可复合边。

</div>

<div data-mb-solution="ct-17-5-answer" data-mb-for="ct-17-5">

**答案 17.5.** $N(\mathcal C)_3$ 是函子 $[3]\to\mathcal C$，即对象 $X_0,\dots,X_3$ 和相容态射 $X_i\to X_j$。长边 $X_0\to X_2$、$X_1\to X_3$、$X_0\to X_3$ 由相邻边复合决定。

</div>

<div data-mb-solution="ct-17-6-answer" data-mb-for="ct-17-6">

**答案 17.6.** 内 horn 编码复合存在性；外 horn 编码可逆性或解方程性质。Kan 复形要求所有 horn 填充，对应 $\infty$-群胚；quasi-category 只要求内 horn，因此允许非可逆态射。

</div>

<div data-mb-solution="ct-17-7-answer" data-mb-for="ct-17-7">

**答案 17.7.** 若 $N(\mathcal C)$ 是 Kan 复形，则由命题 17.18，其同伦范畴中每条边都是同构。但 $hN(\mathcal C)\cong\mathcal C$，所以 $\mathcal C$ 中每个态射都可逆。若 $\mathcal C$ 有非可逆态射，矛盾。

</div>

<div data-mb-solution="ct-17-8-answer" data-mb-for="ct-17-8">

**答案 17.8.** Kan–Quillen 模型的纤维对象是 Kan 复形，弱等价由几何实现的弱同伦等价检测；它呈示空间的 $\infty$-范畴。Joyal 模型的纤维对象是 quasi-categories，弱等价是范畴等价；它呈示 $\infty$-范畴的范畴。例如 $N([1])=\Delta^1\to\Delta^0$ 是 Kan–Quillen 弱等价，因为实现后两个空间都可缩；在 Joyal 模型中，取同伦范畴得到 $[1]\to *$，其中 $1\to0$ 在源中不存在，故函子不全忠实。这个映射不是范畴等价。

</div>

<div data-mb-solution="ct-17-9-answer" data-mb-for="ct-17-9">

**答案 17.9.** $\infty$-群胚应只有可逆态射及高阶可逆同伦。命题 17.18 说明 Kan 复形作为 quasi-category 时，所有 $1$-态射在同伦范畴中可逆，符合 $\infty$-群胚直觉。

</div>

<div data-mb-solution="ct-17-10-answer" data-mb-for="ct-17-10">

**答案 17.10.** 对任意 $m$，
$$
N([n])_m=\operatorname{Fun}([m],[n])=\Delta([m],[n])=(\Delta^n)_m.
$$
对 $\Delta$ 中态射的作用都是预复合，所以这些逐级双射组成单纯集同构。

</div>

<div data-mb-solution="ct-17-11-answer" data-mb-for="ct-17-11">

**答案 17.11.** $\Lambda_2^3$ 缺少第 $2$ 个面，即漏掉顶点 $2$ 的面 $(0,1,3)$。给定 $X_0\to X_1\to X_2\to X_3$ 后，所有长边由复合确定：$X_0\to X_2$、$X_1\to X_3$、$X_0\to X_3$。缺失面 $(0,1,3)$ 的三角关系要求 $X_0\to X_3$ 等于 $(X_1\to X_3)(X_0\to X_1)$，这由结合律唯一成立。

</div>

<div data-mb-solution="ct-17-12-answer" data-mb-for="ct-17-12">

**答案 17.12.** $0$-单纯形给出对象函数，$1$-单纯形给出态射函数。源、目标由 $d_1,d_0$ 保持确定；恒等由退化 $s_0$ 确定；复合由 $2$-单纯形的长边确定。因此 nerve 映射一旦在 $0$、$1$ 维给定并与这些结构相容，高维单纯形都由可复合态射串唯一决定。

</div>

<div data-mb-solution="ct-17-13-answer" data-mb-for="ct-17-13">

**答案 17.13.** 外角填充表达求逆或解方程。若 $\mathcal C$ 是群胚，缺失的外边可用已有边的逆和复合构造；所有二维相容关系由范畴复合和逆律满足。高维 horn 的填充由相邻边串及其复合唯一决定。

</div>

<div data-mb-solution="ct-17-14-answer" data-mb-for="ct-17-14">

**答案 17.14.** $\Delta^0=N(*)$，其中 $*$ 是群胚，故由命题 17.22 它是 Kan 复形。$\Delta^1=N([1])$，而 $[1]$ 中 $0\to1$ 不可逆，不是群胚，故 $\Delta^1$ 不是 Kan 复形。

</div>

## 第十八章

[返回章末练习](18_limits_adjunctions_in_infinity_categories.md#练习)

<div data-mb-solution="ct-18-1-answer" data-mb-for="ct-18-1">

**答案 18.1.** $hC$ 只记录 $\pi_0\operatorname{Map}_C(x,y)$，不记录映射空间的高阶同伦群、路径之间的路径或相干复合。

</div>

<div data-mb-solution="ct-18-2-answer" data-mb-for="ct-18-2">

**答案 18.2.** $N(\mathcal C)$ 的顶点与边就是 $\mathcal C$ 的对象与态射。若 $2$-单纯形的顶点为 $x,x,y$ 且 $01=\operatorname{id}_x$，其长边等于短边的复合 $12\circ\operatorname{id}_x=12$，因此生成同伦关系没有把两条不同态射识别起来。对可复合的边 $f,g$，内角由唯一的函子 $[2]\to\mathcal C$ 填充，长边为 $g\circ f$。单位由退化边给出。故 $hN(\mathcal C)\cong\mathcal C$，并且这个同构对普通函子自然。

</div>

<div data-mb-solution="ct-18-3-answer" data-mb-for="ct-18-3">

**答案 18.3.** 对象 $t$ 终，当且仅当对所有 $x$，映射空间 $\operatorname{Map}_C(x,t)$ 可缩。

</div>

<div data-mb-solution="ct-18-4-answer" data-mb-for="ct-18-4">

**答案 18.4.** 若 $R=\lim p$ 且 $G$ 是右伴随，则对任意 $x$：
$$
\operatorname{Map}_C(x,GR)\simeq\operatorname{Map}_D(Fx,R)
\simeq\lim_k\operatorname{Map}_D(Fx,p(k))
\simeq\lim_k\operatorname{Map}_C(x,Gp(k)).
$$
故 $GR$ 是 $Gp$ 的极限。

</div>

<div data-mb-solution="ct-18-5-answer" data-mb-for="ct-18-5">

**答案 18.5.** HTT 中伴随可由 correspondence 或 adjunction data 定义。本章定义 18.13 是压缩表述；精确定义要求单位、余单位和全部高阶相干三角数据。

</div>

<div data-mb-solution="ct-18-6-answer" data-mb-for="ct-18-6">

**答案 18.6.** 由 $\Delta^m\star\Delta^n\cong\Delta^{m+n+1}$，取 $m=0,n=1$ 得 $\Delta^0\star\Delta^1\cong\Delta^2$。顶点顺序为新锥顶在 $\Delta^1$ 两个顶点之前。

</div>

<div data-mb-solution="ct-18-7-answer" data-mb-for="ct-18-7">

**答案 18.7.** 由 slice 泛性质，$C_{/x}$ 的对象是映射 $\Delta^0\star\Delta^0\to C$，其在右端顶点限制为 $x$。因 $\Delta^0\star\Delta^0\cong\Delta^1$，这就是所有指向 $x$ 的边 $y\to x$。

</div>

<div data-mb-solution="ct-18-8-answer" data-mb-for="ct-18-8">

**答案 18.8.** 对象 $s$ 始，当且仅当对所有 $x$，映射空间 $\operatorname{Map}_C(s,x)$ 可缩。证明与终对象情形对偶，使用 cocone/slice 的对偶定义。

</div>

<div data-mb-solution="ct-18-9-answer" data-mb-for="ct-18-9">

**答案 18.9.** 两个锥为 $(X,u:X\to A,v:X\to B)$ 与 $(X',u':X'\to A,v':X'\to B)$。一个 $1$-单纯形对应态射 $h:X\to X'$，满足 $u'h=u$ 且 $v'h=v$；这些等式自动与 $A\to C\leftarrow B$ 的相容条件兼容。

</div>

<div data-mb-solution="ct-18-10-answer" data-mb-for="ct-18-10">

**答案 18.10.** 始对象对偶地满足对所有 $x$，$\operatorname{Map}_{N(\mathcal C)}(s,x)$ 可缩。该映射空间等价于离散集合 $\mathcal C(s,x)$，故可缩当且仅当 $\mathcal C(s,x)$ 为单点，即 $s$ 是 ordinary initial object。

</div>

<div data-mb-solution="ct-18-11-answer" data-mb-for="ct-18-11">

**答案 18.11.** $0$-单纯形是边 $x\to y$。$1$-单纯形是顶点依次为 $x,x,y$ 的三角形，$01$ 边退化为 $\operatorname{id}_x$，$02$ 与 $12$ 两边是待比较的 $x\to y$，给出一条右同伦。

</div>

<div data-mb-solution="ct-18-12-answer" data-mb-for="ct-18-12">

**答案 18.12.** 左映射空间的 $n$-单纯形是函子 $[n+1]\to\mathcal A$，首顶点为 $x$，由 $1,\dots,n+1$ 张成的面常值为 $y$。该函子唯一由边 $0\to1$ 的像 $f:x\to y$ 决定，且每个 $f$ 都给出这样的单纯形。面和退化保留 $f$，因此所得单纯集离散，点集为 $\mathcal A(x,y)$。

</div>

<div data-mb-solution="ct-18-13-answer" data-mb-for="ct-18-13">

**答案 18.13.** 普通范畴情形下，correspondence 是双函子
$$
H:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}.
$$
左可表示意味着存在 $F:\mathcal C\to\mathcal D$，使得对所有 $x,y$ 有自然同构 $H(x,y)\cong\mathcal D(Fx,y)$。

</div>

<div data-mb-solution="ct-18-14-answer" data-mb-for="ct-18-14">

**答案 18.14.** 若同一 $H$ 又右可表示，即 $H(x,y)\cong\mathcal C(x,Gy)$，则复合两个自然同构得到
$$
\mathcal D(Fx,y)\cong H(x,y)\cong\mathcal C(x,Gy),
$$
这正是第四章 Hom 自然同构定义的伴随 $F\dashv G$。

</div>

<div data-mb-solution="ct-18-15-answer" data-mb-for="ct-18-15">

**答案 18.15.** coCartesian 边把源纤维中的对象沿基底箭头 $0\to1$ 推到目标纤维，所以给出 $C=M_0\to M_1=D$。Cartesian 边以目标纤维对象为终点，并把它沿 $0\to1$ 拉回到源纤维，所以给出 $D=M_1\to M_0=C$。

</div>

<div data-mb-solution="ct-18-16-answer" data-mb-for="ct-18-16">

**答案 18.16.** coCartesian 边 $x\to Fx$ 和以 $Fx$ 为终点的 Cartesian 边 $GFx\to Fx$ 覆盖同一基底箭头。Cartesian 泛性质使分解及相容同伦的选择空间可缩，其中的纤维内箭头 $x\to GFx$ 给出单位 $\eta_x$。

</div>

<div data-mb-solution="ct-18-17-answer" data-mb-for="ct-18-17">

**答案 18.17.** 第一条三角恒等式 $(\varepsilon f)\circ(f\eta)=\operatorname{id}_f$ 作用在左伴随 $f$ 上；第二条 $(g\varepsilon)\circ(\eta g)=\operatorname{id}_g$ 作用在右伴随 $g$ 上。

</div>

<div data-mb-solution="ct-18-18-answer" data-mb-for="ct-18-18">

**答案 18.18.** 传到同伦范畴时，同伦类被当作相等，因此三角恒等式变成严格等式。但原 $\infty$-范畴中仍保留这些同伦本身以及同伦之间的更高相干；这些数据没有消失，只是 $hC$ 不记录它们。

</div>

<div data-mb-solution="ct-18-19-answer" data-mb-for="ct-18-19">

**答案 18.19.** marked simplicial set 标记 $1$-单纯形，常用于记录等价边或 Cartesian edges。scaled simplicial set 标记 $2$-单纯形，常用于记录哪些 $2$-态射应视为 thin 或相干等式。

</div>

<div data-mb-solution="ct-18-20-answer" data-mb-for="ct-18-20">

**答案 18.20.** 严格 $2$-函子把 $+$ 送到 $\mathcal C$，把 $-$ 送到 $\mathcal D$；把 $f:+\to-$ 送到 $F:\mathcal C\to\mathcal D$，把 $g:-\to+$ 送到 $G:\mathcal D\to\mathcal C$。

</div>

<div data-mb-solution="ct-18-21-answer" data-mb-for="ct-18-21">

**答案 18.21.** 只有 $F,G,\eta,\varepsilon$ 还不足以表达伴随；还必须要求复合
$$
F\xrightarrow{F\eta}FGF\xrightarrow{\varepsilon F}F
$$
和
$$
G\xrightarrow{\eta G}GFG\xrightarrow{G\varepsilon}G
$$
等于恒等。高阶口径中这些等式提升为指定相干 $2$-维数据。

</div>

<div data-mb-solution="ct-18-22-answer" data-mb-for="ct-18-22">

**答案 18.22.** correspondence 定义强调 Hom 或 mapping space 的表示性等价；walking adjunction 定义强调由单位、余单位和三角相干生成的代数型结构。二者等价，但突出的是伴随的不同面向。

</div>

<div data-mb-solution="ct-18-23-answer" data-mb-for="ct-18-23">

**答案 18.23.** 若 $f:x\to y$ 是普通范畴 $\mathcal C$ 中的同构，取逆 $g:y\to x$。在 $hN(\mathcal C)\cong\mathcal C$ 中，$[g][f]=[\operatorname{id}_x]$ 且 $[f][g]=[\operatorname{id}_y]$。因此 $f$ 在 $hN(\mathcal C)$ 中是同构，按定义是 $N(\mathcal C)$ 中的等价边。

</div>

<div data-mb-solution="ct-18-24-answer" data-mb-for="ct-18-24">

**答案 18.24.** 同伦范畴的 Hom 集定义为边按 $2$-单纯形生成的同伦关系取商。映射空间 $\operatorname{Map}_C(x,y)$ 的连通分支正是这些同伦类，因此
$$
hC(x,y)\cong\pi_0\operatorname{Map}_C(x,y).
$$
更高同伦群和高阶路径不进入 Hom 集。

</div>

<div data-mb-solution="ct-18-25-answer" data-mb-for="ct-18-25">

**答案 18.25.** 若 $C$ 是 Kan 复形，则任意边都有外 horn 填充给出的左右逆，故在 $hC$ 中可逆。于是作为 $\infty$-范畴时，它的所有 $1$-态射都是等价，没有非可逆 $1$-态射。

</div>

## 第十九章

[返回章末练习](19_cartesian_fibrations_and_straightening.md#练习)

<div data-mb-solution="ct-19-1-answer" data-mb-for="ct-19-1">

**答案 19.1.** 普通 fibration 中，覆盖 $\alpha:b\to p(e)$ 的箭头 $\tilde\alpha:e'\to e$ Cartesian，若任意 $g:x\to e$ 及分解 $p(g)=\alpha\beta$ 唯一提升为 $x\to e'$。

</div>

<div data-mb-solution="ct-19-2-answer" data-mb-for="ct-19-2">

**答案 19.2.** coCartesian lift 沿边 $\alpha:s\to t$ 把纤维 $X_s$ 中对象向前推到 $X_t$，因此给出协变传输。

</div>

<div data-mb-solution="ct-19-3-answer" data-mb-for="ct-19-3">

**答案 19.3.** 对伪函子 $F:B^{op}\to\mathbf{Cat}$，Grothendieck construction 对象为 $(b,x\in F(b))$；态射 $(b,x)\to(c,y)$ 为 $\alpha:b\to c$ 和 $x\to F(\alpha)(y)$。

</div>

<div data-mb-solution="ct-19-4-answer" data-mb-for="ct-19-4">

**答案 19.4.** 第六章在普通逗号范畴 $K/d$ 上取余极限。定理 19.10 在高阶切片 $C\times_DD_{/d}$ 上取余极限，图形由该切片向 $C$ 的投影和待延拓函子复合给出。

</div>

<div data-mb-solution="ct-19-5-answer" data-mb-for="ct-19-5">

**答案 19.5.** HTT 的 horn 定义用 marked/inner fibration lifting 表达 Cartesian 边的泛性质；映射空间定义是其等价的同伦不变表述。

</div>

<div data-mb-solution="ct-19-6-answer" data-mb-for="ct-19-6">

**答案 19.6.** $C^\natural$ 标记所有等价边；$C^\sharp$ 标记所有边；$C^\flat$ 只标记退化边。通常有包含关系 $C^\flat\subseteq C^\natural\subseteq C^\sharp$。

</div>

<div data-mb-solution="ct-19-7-answer" data-mb-for="ct-19-7">

**答案 19.7.** Cartesian fibration 不只需要总空间和基空间，还需要区分哪些边实现拉回传输。marked simplicial sets 允许把这些 Cartesian edges 作为结构的一部分记录下来。

</div>

<div data-mb-solution="ct-19-8-answer" data-mb-for="ct-19-8">

**答案 19.8.** 普通 Cartesian arrow 要求任意箭头按基底分解唯一提升；映射空间同伦拉回条件把“唯一”替换为“提升空间可缩”，因此是同伦化的唯一分解性质。

</div>

<div data-mb-solution="ct-19-9-answer" data-mb-for="ct-19-9">

**答案 19.9.** 对 $(\alpha,\varphi):(b,x)\to(c,y)$，右乘 $(\operatorname{id}_b,\operatorname{id}_x)$ 给
$$
(\alpha\operatorname{id}_b,\ F(\operatorname{id}_b)(\varphi)\operatorname{id}_x)=(\alpha,\varphi).
$$
左乘 $(\operatorname{id}_c,\operatorname{id}_y)$ 同理给 $(\alpha,\operatorname{id}_{F(\alpha)y}\varphi)=(\alpha,\varphi)$。

</div>

<div data-mb-solution="ct-19-10-answer" data-mb-for="ct-19-10">

**答案 19.10.** 对象为 $(0,a)$ 与 $(1,b)$，其中 $a\in\mathcal A,b\in\mathcal B$。纤维分别是 $\mathcal A$ 与 $\mathcal B$。跨纤维态射只能从 $(0,a)$ 到 $(1,b)$，由 $\alpha:0\to1$ 和态射 $a\to u(b)$ 组成；没有从 $1$ 到 $0$ 的跨纤维态射。

</div>

<div data-mb-solution="ct-19-11-answer" data-mb-for="ct-19-11">

**答案 19.11.** 设有跨纤维态射 $(0,a)\to(1,b)$，它由 $\mathcal A$ 中态射 $\phi:a\to u(b)$ 给出。若它覆盖 $0\to1$，则经 Cartesian lift
$$
(0,u b)\to(1,b)
$$
分解时，唯一候选为纤维 $0$ 中的态射 $(0,a)\to(0,u b)$，即 $\phi:a\to u(b)$。复合公式给回原态射，唯一性由 $\phi$ 被原跨纤维态射唯一决定。

</div>

<div data-mb-solution="ct-19-12-answer" data-mb-for="ct-19-12">

**答案 19.12.** 设 $e:x\to y$、$e':x'\to y$ 都是覆盖同一条 $\alpha:s\to t$ 的 Cartesian 提升。对 $e$ 应用定义 19.1，以 $e'$ 为待分解的边，并在基中取因子 $\operatorname{id}_s$，得到纤维中的态射 $u:x'\to x$ 及相容三角形 $eu\simeq e'$；这份相容分解的空间可缩。交换 $e,e'$ 得到 $v:x\to x'$，使 $e'v\simeq e$。于是 $uv$ 与 $\operatorname{id}_x$ 都是在同一底边上对 $e$ 经自身的分解，因而同伦；同理 $vu\simeq\operatorname{id}_{x'}$。故两个源对象在 $X_s$ 中等价。

</div>

<div data-mb-solution="ct-19-13-answer" data-mb-for="ct-19-13">

**答案 19.13.** 设 $e:x\to y$ 覆盖 $\alpha$、$f:y\to z$ 覆盖 $\beta$ 且二者 Cartesian。任意箭头 $w\to z$ 若基底分解经过 $\beta\alpha$，先由 $f$ 的 Cartesian 性唯一分解到 $y$，再由 $e$ 的 Cartesian 性唯一分解到 $x$。两次唯一性合成给出 $fe$ 的 Cartesian 性。

</div>

<div data-mb-solution="ct-19-14-answer" data-mb-for="ct-19-14">

**答案 19.14.** 对 $x\in\mathcal C_2$，等式 $u_{02}=u_{01}u_{12}$ 表示直接把 $x$ 从纤维 $2$ 限制到纤维 $0$，等于先限制到纤维 $1$ 再限制到纤维 $0$：
$$
u_{02}(x)=u_{01}(u_{12}(x)).
$$

</div>

<div data-mb-solution="ct-19-15-answer" data-mb-for="ct-19-15">

**答案 19.15.** 当 $S=[1]$ 且限制函子为 $u:\mathcal B\to\mathcal A$ 时，Cartesian section 由 $a\in\mathcal A$、$b\in\mathcal B$ 和等价 $a\to u(b)$ 组成。在普通模型中此箭头是同构。给定 $b$，可用 $a=u(b)$ 与恒等箭头作为一个标准选择。

</div>

<div data-mb-solution="ct-19-16-answer" data-mb-for="ct-19-16">

**答案 19.16.** Descent data 要求在各局部对象上选择数据，并在交叠和高重交叠上给出相容等价。把这些局部范畴组织为覆盖单纯形上的 Cartesian fibration 后，Cartesian sections 正是这种同伦相干的相容选择；定理 19.H 把它识别为相应图形的极限。

</div>

<div data-mb-solution="ct-19-17-answer" data-mb-for="ct-19-17">

**答案 19.17.** 给定 $F(b)$ 中态射 $\varphi:x\to y$，令 Grothendieck construction 中的态射为
$$
(\operatorname{id}_b,\varphi):(b,x)\to(b,y).
$$
它覆盖 $B$ 中的 $\operatorname{id}_b$。由于 $F(\operatorname{id}_b)=\operatorname{id}_{F(b)}$，这正是定义 19.A 的态射数据。

</div>

<div data-mb-solution="ct-19-18-answer" data-mb-for="ct-19-18">

**答案 19.18.** 对象映射为 $(b,a)\mapsto(b,a)\in B\times\mathcal A$。态射 $(\alpha:b\to c,\varphi:a\to a')$ 在常值函子的 Grothendieck construction 中对应 $(\alpha,\varphi):(b,a)\to(c,a')$，因为限制函子为恒等。复合公式化为 $(\beta,\psi)(\alpha,\varphi)=(\beta\alpha,\psi\varphi)$，与乘积范畴复合一致。

</div>

<div data-mb-solution="ct-19-19-answer" data-mb-for="ct-19-19">

**答案 19.19.** 当 $S=\Delta^0$ 时，straightening 对应常值为总纤维 $X$ 的图形。Cartesian section 只是选择 $X$ 中一个对象；section 之间的态射就是 $X$ 中的态射。因此 $\operatorname{Sect}^{Cart}_{\Delta^0}(X)\simeq X$，与定理 19.H 的点状极限一致。

</div>

## 第二十章

[返回章末练习](20_stable_infinity_categories_and_spectra.md#练习)

<div data-mb-solution="ct-20-1-answer" data-mb-for="ct-20-1">

**答案 20.1.** 若 $0$ 是零对象，$X\to0$ 与 $0\to Y$ 唯一，故复合 $X\to0\to Y$ 给出唯一零态射。

</div>

<div data-mb-solution="ct-20-2-answer" data-mb-for="ct-20-2">

**答案 20.2.** 链映射 $f:A\to B$ 的映射锥为 $\operatorname{Cone}(f)^n=B^n\oplus A^{n+1}$，微分 $d(b,a)=(d_Bb+f(a),-d_Aa)$。在导出 $\infty$-范畴中它表示余纤维。

</div>

<div data-mb-solution="ct-20-3-answer" data-mb-for="ct-20-3">

**答案 20.3.** 上同调次数 $-1,0$ 上的两项复形 $\mathbb Z/4\xrightarrow{2}\mathbb Z/4$ 是 $f$ 的锥。其 $H^{-1}=\ker(2)=\{0,2\}\cong\mathbb Z/2$，$H^0=\operatorname{coker}(2)\cong\mathbb Z/2$。其余上同调为零。由 $\operatorname{fib}(f)\simeq\operatorname{cofib}(f)[-1]$，心中的核是 $H^0(\operatorname{fib}(f))=H^{-1}(\operatorname{cofib}(f))$，余核是 $H^0(\operatorname{cofib}(f))$。

</div>

<div data-mb-solution="ct-20-4-answer" data-mb-for="ct-20-4">

**答案 20.4.** sequential spectrum 为 pointed spaces 序列 $E_n$ 和结构映射 $\Sigma E_n\to E_{n+1}$；$\Omega$-谱要求伴随映射 $E_n\to\Omega E_{n+1}$ 为弱等价。

</div>

<div data-mb-solution="ct-20-5-answer" data-mb-for="ct-20-5">

**答案 20.5.** heart 为阿贝尔范畴需要稳定性提供纤维/余纤维和正合三角，t-结构提供截断和正负正交，从而定义核、余核并证明阿贝尔公理。

</div>

<div data-mb-solution="ct-20-6-answer" data-mb-for="ct-20-6">

**答案 20.6.** $\Sigma X$ 是 $0\leftarrow X\to0$ 的推出。稳定性使该推出方块同时为拉回，因此 $X$ 是 $0\to\Sigma X\leftarrow0$ 的拉回，即 $\Omega\Sigma X\simeq X$。

</div>

<div data-mb-solution="ct-20-7-answer" data-mb-for="ct-20-7">

**答案 20.7.** $\Sigma X=\operatorname{cofib}(X\to0)$。正合函子保持零对象和余纤维，故
$$
F(\Sigma X)\simeq F\operatorname{cofib}(X\to0)\simeq\operatorname{cofib}(FX\to0)=\Sigma F(X).
$$

</div>

<div data-mb-solution="ct-20-8-answer" data-mb-for="ct-20-8">

**答案 20.8.** 结构映射为 $\sigma_n:\Sigma E_n\to E_{n+1}$。由 $\Sigma\dashv\Omega$，它对应伴随映射
$$
\tilde\sigma_n:E_n\to\Omega E_{n+1}.
$$
$\Omega$-谱条件要求每个 $\tilde\sigma_n$ 都是等价。

</div>

<div data-mb-solution="ct-20-9-answer" data-mb-for="ct-20-9">

**答案 20.9.** 结构映射取 $\Sigma S^n\simeq S^{n+1}$ 的标准识别。$n=0$ 时，$S^0$ 有两个连通分支，而 $\pi_0(\Omega S^1)=\pi_1(S^1)\cong\mathbb Z$。伴随映射 $S^0\to\Omega S^1$ 因此无法在连通分支上给出双射，球面预谱需经谱化才能得到 $\Omega$-谱。

</div>

<div data-mb-solution="ct-20-10-answer" data-mb-for="ct-20-10">

**答案 20.10.** 对每个整数 $n$，带悬挂的 $hC$ 给出 $\pi_n\operatorname{Map}^{\operatorname{Sp}}_C(X,Y)\cong hC(\Sigma^nX,Y)$。谱富化还给出承载这些群的谱，以及谱之间相干的复合，包括它们的高阶同伦结构。

</div>

<div data-mb-solution="ct-20-11-answer" data-mb-for="ct-20-11">

**答案 20.11.** 正合函子与悬挂相容，所以给出
$$
hC(\Sigma^nX,Y)\to hD(F\Sigma^nX,FY)\cong hD(\Sigma^nFX,FY).
$$
这就是映射谱同伦群上的诱导映射。

</div>

<div data-mb-solution="ct-20-12-answer" data-mb-for="ct-20-12">

**答案 20.12.** $\mathbf{Sp}$ 是幺半 $\infty$-范畴，乘法为 smash product。一个 $E_1$-代数正是带同伦相干结合乘法和单位的对象，因此 ring spectrum 应定义为 $\mathbf{Sp}$ 中的 $E_1$-代数。

</div>

<div data-mb-solution="ct-20-13-answer" data-mb-for="ct-20-13">

**答案 20.13.** 按定义 $H^0(Y)=\tau_{\le0}\tau_{\ge0}Y$。先截到 $C_{\ge0}$，再截到 $C_{\le0}$，所得对象同时在 $C_{\ge0}$ 和 $C_{\le0}$ 中，因此属于 heart。

</div>

<div data-mb-solution="ct-20-14-answer" data-mb-for="ct-20-14">

**答案 20.14.** 余核对象 $Q$ 应满足：对任意 heart 对象 $T$，从 $Q$ 到 $T$ 的映射等价于从 $B$ 到 $T$ 且复合 $A\to B\to T$ 为零的映射。$\operatorname{cofib}(f)$ 表示在稳定范畴中杀掉 $A$ 后的对象；取 $H^0$ 把它返回 heart，因此给出 heart 中余核。

</div>

<div data-mb-solution="ct-20-15-answer" data-mb-for="ct-20-15">

**答案 20.15.** 两步滤过为 $0=F_{-1}X\to F_0X\to F_1X=X$。因此
$$
\operatorname{gr}_0X=\operatorname{cofib}(0\to F_0X)\simeq F_0X,
$$
$$
\operatorname{gr}_1X=\operatorname{cofib}(F_0X\to X).
$$

</div>

<div data-mb-solution="ct-20-16-answer" data-mb-for="ct-20-16">

**答案 20.16.** 正合偶在 $E$ 处正合，故 $kj=0$。对 $d=jk:E\to E$，按这个次序复合得到 $d^2=(jk)(jk)=j(kj)k=0$。因此 $\operatorname{im}d\subseteq\ker d$，可以在心中形成商 $\ker d/\operatorname{im}d$。

</div>

<div data-mb-solution="ct-20-17-answer" data-mb-for="ct-20-17">

**答案 20.17.** 若滤过有限，例如 $F_pX=0$ 对 $p<a$ 且 $F_pX=X$ 对 $p>b$，则 $\operatorname{gr}_pX=0$ 除有限多个 $p$ 外皆为零。固定总次数 $n=p+q$ 时，只有这些有限个 $p$ 可能贡献 $E_1^{p,q}$。

</div>

<div data-mb-solution="ct-20-18-answer" data-mb-for="ct-20-18">

**答案 20.18.** $E_\infty$ 页描述的是目标 $H^*(X)$ 上某个滤过的 associated graded，即各层商 $F_p/F_{p-1}$。从层商恢复对象还需要扩张数据；不同扩张可能有相同 associated graded。

</div>

<div data-mb-solution="ct-20-19-answer" data-mb-for="ct-20-19">

**答案 20.19.** 若 $A,B$ 有 biproduct，则
$$
f+g=
A\xrightarrow{\Delta}A\oplus A\xrightarrow{f\oplus g}B\oplus B\xrightarrow{\nabla}B.
$$
这里 $\Delta$ 是对角态射，$\nabla$ 是余对角态射。

</div>

<div data-mb-solution="ct-20-20-answer" data-mb-for="ct-20-20">

**答案 20.20.** 若 $fu=fv$，则 $f(u-v)=0$。由核的泛性质，$u-v$ 唯一经 $\ker(f)$ 分解。若 $\ker(f)=0$，则 $u-v=0$，故 $u=v$。因此 $f$ 是 monomorphism。

</div>

<div data-mb-solution="ct-20-21-answer" data-mb-for="ct-20-21">

**答案 20.21.** 短正合列给出三角 $A\to B\to C\to\Sigma A$，长正合列为
$$
\cdots\to H^n(A)\to H^n(B)\to H^n(C)\xrightarrow{\partial}
H^{n+1}(A)\to H^{n+1}(B)\to\cdots.
$$
若 $A,B,C$ 本身位于 heart，则只有 $n=0$ 附近非零，并恢复通常短正合列的 exactness。

</div>

<div data-mb-solution="ct-20-22-answer" data-mb-for="ct-20-22">

**答案 20.22.** 三步滤过为 $0=F_{-1}X\to F_0X\to F_1X\to F_2X=X$。因此
$$
\operatorname{gr}_0X\simeq F_0X,\qquad
\operatorname{gr}_1X=\operatorname{cofib}(F_0X\to F_1X),
$$
$$
\operatorname{gr}_2X=\operatorname{cofib}(F_1X\to X).
$$

</div>

<div data-mb-solution="ct-20-23-answer" data-mb-for="ct-20-23">

**答案 20.23.** 有限滤过使每个总次数只含有限多个 filtration degree。导出 exact couple 时，微分不可能从任意远处持续进入或离开固定项，因此没有无限链导致的 $\lim^1$ 或无限扩张障碍。

</div>

<div data-mb-solution="ct-20-24-answer" data-mb-for="ct-20-24">

**答案 20.24.** 标准 t-结构中，heart 由只在次数 $0$ 有上同调的复形组成，等价于原阿贝尔范畴。通常上同调 $H^n(X)$ 被视为集中在次数 $0$ 的对象，因此属于 heart。

</div>

<div data-mb-solution="ct-20-25-answer" data-mb-for="ct-20-25">

**答案 20.25.** Exhaustive filtration 意味滤过的所有层合起来恢复原对象，即 $\operatorname{colim}_pF_pX\to X$ 是等价。它排除“滤过只覆盖了对象一部分”的情况。

</div>

<div data-mb-solution="ct-20-26-answer" data-mb-for="ct-20-26">

**答案 20.26.** 分离性要求 $\lim_{p\to-\infty}F_pX\simeq0$。完备性要求 $X\to\lim_{p\to-\infty}\operatorname{cofib}(F_pX\to X)$ 为等价。若相关极限存在，在稳定范畴中对滤过的逐层纤维序列取极限仍给出纤维序列，所以这里两条件等价。

</div>

<div data-mb-solution="ct-20-27-answer" data-mb-for="ct-20-27">

**答案 20.27.** 左完备要求比较函子
$$
C\longrightarrow\lim_{n\ge0} C_{\le n},\qquad X\longmapsto(\tau_{\le n}X)_{n\ge0}
$$
为等价，过渡函子是 $\tau_{\le n}:C_{\le n+1}\to C_{\le n}$。于是每个对象由截断塔的极限恢复，且每个相容的截断塔都由某个对象的截断实现。

</div>

<div data-mb-solution="ct-20-28-answer" data-mb-for="ct-20-28">

**答案 20.28.** 有限滤过只有有限多个 graded pieces，因此不存在无限下降链、无限上升链或 $\lim^1$ 型完成障碍。谱序列在每个总次数经过有限步即稳定。

</div>

<div data-mb-solution="ct-20-29-answer" data-mb-for="ct-20-29">

**答案 20.29.** 按定义 20.H 的上同调次数与截断约定，Postnikov 塔相邻层满足
$$
\operatorname{fib}(\tau_{\le n}X\to\tau_{\le n-1}X)
\simeq \Sigma^n H^{-n}(X).
$$
该纤维在截断次数 $n$ 的一层，向下悬挂 $n$ 次后得到 heart 中的 $H^{-n}(X)$。

</div>

<div data-mb-solution="ct-20-30-answer" data-mb-for="ct-20-30">

**答案 20.30.** 固定总次数 $n$。进入与离开该次数的微分连接总次数 $n-1,n,n+1$ 的项。这三个次数上的初始页各自只在有限多个滤过位置非零，后续页的非零位置仍在这些集合中。由于 $d_r$ 的滤过位移为 $-r$，当 $r$ 超过这些位置间的最大距离后，微分已无可能的非零源靶对，因此第 $n$ 个总次数上的各项稳定。

</div>

<div data-mb-solution="ct-20-31-answer" data-mb-for="ct-20-31">

**答案 20.31.** 在稳定 $\infty$-范畴中，态射 $f:X\to Y$ 产生纤维-余纤维序列
$$
\operatorname{fib}(f)\to X\to Y\to\operatorname{cofib}(f).
$$
稳定性把该序列延长为
$$
\Omega\operatorname{cofib}(f)\to X\to Y\to\operatorname{cofib}(f).
$$
前两项正是 $f$ 的纤维序列，因此
$$
\operatorname{fib}(f)\simeq\Omega\operatorname{cofib}(f).
$$

</div>

<div data-mb-solution="ct-20-32-answer" data-mb-for="ct-20-32">

**答案 20.32.** 若 $F$ 保持零对象和有限余极限，则保持悬挂：
$$
F\Sigma X\simeq F\operatorname{cofib}(X\to0)\simeq\operatorname{cofib}(FX\to0)=\Sigma FX.
$$
由于在稳定范畴中 $\Omega$ 是 $\Sigma$ 的逆等价，对 $X=\Sigma\Omega X$ 应用上式得 $\Sigma F\Omega X\simeq FX$，再取 $\Omega$ 得 $F\Omega X\simeq\Omega FX$。

</div>

<div data-mb-solution="ct-20-33-answer" data-mb-for="ct-20-33">

**答案 20.33.** 三角函子保持悬挂，因而诱导各次 $hC(\Sigma^nX,Y)$ 上的同态，并保持三角。要得到谱富化的函子，还需要这些同态由映射谱之间的映射诱导，以及相应的高阶复合相容性。

</div>

## 第二十一章

[返回章末练习](21_higher_topos_theory.md#练习)

<div data-mb-solution="ct-21-1-answer" data-mb-for="ct-21-1">

**答案 21.1.** 集合值 sheaf 的下降是等化子条件；space 值 sheaf 的下降是同伦极限条件，包含高阶相容同伦。

</div>

<div data-mb-solution="ct-21-2-answer" data-mb-for="ct-21-2">

**答案 21.2.** 平凡站点 $*$ 上的 $\infty$-sheaf 范畴就是 $\operatorname{Fun}(*,\mathcal S)\simeq\mathcal S$。

</div>

<div data-mb-solution="ct-21-3-answer" data-mb-for="ct-21-3">

**答案 21.3.** 纤维为 $\{a,b\}$ 与 $\{c\}$。第 $n$ 层是 $\{a,b\}^{n+1}\sqcup\{(c,\ldots,c)\}$，所以前三层分别有 $3,5,9$ 个元素。删去 $c$ 后，只剩 $\{a,b\}^{n+1}$。这是任意两个对象间都有唯一态射的群胚的 nerve，实现是一个可缩分量。增广将它送到 $0$，遗漏了目标的分量 $1$。

</div>

<div data-mb-solution="ct-21-4-answer" data-mb-for="ct-21-4">

**答案 21.4.** left exact localization 是保持有限极限的反射 $L:\mathcal P\to\mathcal X$。sheaf 化应保持有限极限，因为 sheaf topos 的有限极限应与局部粘合相容。

</div>

<div data-mb-solution="ct-21-5-answer" data-mb-for="ct-21-5">

**答案 21.5.** 普通 Giraud 用集合值范畴的余极限普遍性、等价关系有效等；高阶 Giraud 把等价关系替换为群胚对象有效，把集合级条件提升为同伦相容条件。

</div>

<div data-mb-solution="ct-21-6-answer" data-mb-for="ct-21-6">

**答案 21.6.** 离散 space 值 $\infty$-sheaf 对覆盖族的 Čech nerve 给出同伦极限。对离散对象取 $\pi_0$ 后，同伦极限条件化为普通等化子条件，因此得到 ordinary sheaf。

</div>

<div data-mb-solution="ct-21-7-answer" data-mb-for="ct-21-7">

**答案 21.7.** space $X$ 为 $0$-截断意味着对任意基点，其高阶同伦群消失，且路径空间离散；于是 $X$ 等价于离散 space $\pi_0X$。离散 spaces 正是集合。

</div>

<div data-mb-solution="ct-21-8-answer" data-mb-for="ct-21-8">

**答案 21.8.** 覆盖 $U_0\to U$ 的 Čech nerve 满足 $U_n=U_0^{\times_U(n+1)}$，是其第零层的相对余骨架。第零层的匹配映射是给定覆盖，各正维匹配映射都是同构或等价，故它满足超覆盖条件。

</div>

<div data-mb-solution="ct-21-9-answer" data-mb-for="ct-21-9">

**答案 21.9.** Čech descent 只检查由单个覆盖族反复取交叉得到的单纯对象。Hyperdescent 还允许每一维用新的覆盖去覆盖 matching object，因此检查高维粘合数据及其相容同伦，比 Čech descent 更强。

</div>

<div data-mb-solution="ct-21-10-answer" data-mb-for="ct-21-10">

**答案 21.10.** 对 $f:U\to X$，Čech nerve 为
$$
U,\quad U\times_XU,\quad U\times_XU\times_XU,\quad\ldots.
$$
其几何实现把 $U$ 中映到同一 $X$ 点的元素按全部高阶相容关系粘合。若 $f$ 是 effective epimorphism，该粘合结果正是 $X$。

</div>

<div data-mb-solution="ct-21-11-answer" data-mb-for="ct-21-11">

**答案 21.11.** 在 $\mathbf{Set}$ 中，$U\to X$ 的 Čech nerve 的几何实现是按关系“两个元素有相同像”取商。该商等于 $X$ 当且仅当 $U\to X$ 满射。

</div>

<div data-mb-solution="ct-21-12-answer" data-mb-for="ct-21-12">

**答案 21.12.** Groupoid object 是内部对象、箭头、复合、单位和逆的同伦相干版本。它描述对象之间的等价关系及其高阶相容同伦，因此是内部同伦等价关系。

</div>

<div data-mb-solution="ct-21-13-answer" data-mb-for="ct-21-13">

**答案 21.13.** 在 $\mathcal S$ 中，任意集合看成离散 space 是 $0$-截断对象。任意普通群胚的 nerve，或 $BG$，是 $1$-截断对象；它可能有非平凡 $\pi_1$，但高于 $1$ 的同伦群消失。

</div>

<div data-mb-solution="ct-21-14-answer" data-mb-for="ct-21-14">

**答案 21.14.** Postnikov tower 把对象逐层截断为 $0$-型、$1$-型、$2$-型等近似。它把高阶 sheaf 的信息拆成可逐级理解的同伦层，并为 hypercompletion 和同伦 sheaf cohomology 提供基础。

</div>

<div data-mb-solution="ct-21-15-answer" data-mb-for="ct-21-15">

**答案 21.15.** 超下降要求沿每个超覆盖的截面比较映射为等价。超完备化把 $\infty$-topos 反射到对所有无穷连通态射局部的对象。在小站点呈示下，超完备的层恰是满足超下降的层，见第二十一章的超覆盖判据。对象是否由其 Postnikov 塔的极限恢复是另一项收敛性质。

</div>

<div data-mb-solution="ct-21-16-answer" data-mb-for="ct-21-16">

**答案 21.16.** 几何态射 $f:\mathcal X\to\mathcal Y$ 给出
$$
f^*:\mathcal Y\rightleftarrows\mathcal X:f_*,
$$
其中 $f^*$ 是左伴随且保持有限极限，$f_*$ 是右伴随。

</div>

<div data-mb-solution="ct-21-17-answer" data-mb-for="ct-21-17">

**答案 21.17.** 点 $x$ 的 stalk $F_x$ 把 sheaf $F$ 送到其在 $x$ 附近的局部截面余极限。这个函子从 $\operatorname{Sh}_\infty(X)$ 到 $\mathcal S$，保持有限极限，并作为几何态射 $\mathcal S\to\operatorname{Sh}_\infty(X)$ 的 inverse image。

</div>

<div data-mb-solution="ct-21-18-answer" data-mb-for="ct-21-18">

**答案 21.18.** 条件形式相同：都有伴随 $f^*\dashv f_*$，并要求 inverse image $f^*$ 保持有限极限。差别在于 $\infty$-topos 中这些范畴、函子和极限都在 $\infty$-范畴意义下理解，保留高阶同伦相干。

</div>

<div data-mb-solution="ct-21-19-answer" data-mb-for="ct-21-19">

**答案 21.19.** 若 $F,G$ 是 $\infty$-sheaves，则定义
$$
(F\times G)(U)=F(U)\times G(U).
$$
对覆盖 Čech nerve $U_\bullet$，因为 $F$ 与 $G$ 分别满足下降，
$$
F(U)\times G(U)\simeq
\left(\lim_\Delta F(U_\bullet)\right)\times
\left(\lim_\Delta G(U_\bullet)\right)
\simeq
\lim_\Delta(F(U_\bullet)\times G(U_\bullet)).
$$
故逐点积仍是 sheaf，并满足积的泛性质。

</div>

<div data-mb-solution="ct-21-20-answer" data-mb-for="ct-21-20">

**答案 21.20.** 命题 21.P 要把
$$
\lim_\alpha\lim_\Delta F_\alpha(U_\bullet)
$$
改写为
$$
\lim_\Delta\lim_\alpha F_\alpha(U_\bullet).
$$
这正是极限的 Fubini 交换律；没有它，就不能把“每个 $F_\alpha$ 满足下降”传递给逐点极限。

</div>

<div data-mb-solution="ct-21-21-answer" data-mb-for="ct-21-21">

**答案 21.21.** 若 $F$ objectwise 离散，则对应集合值预层满足
$$
F(U)\to\prod_iF(U_i)\rightrightarrows\prod_{i,j}F(U_i\times_UU_j)
$$
为等化子。这里第一箭头是限制到覆盖，两个平行箭头是在双交上从两个覆盖分量限制得到。

</div>

## 第二十二章

[返回章末练习](22_higher_algebra_and_infinity_operads.md#练习)

<div data-mb-solution="ct-22-1-answer" data-mb-for="ct-22-1">

**答案 22.1.** 普通幺半范畴中的结合代数对象有乘法、单位及其交换图。定义 22.9 用保持 inert 边的函子赋予 $\mathcal O$ 指定的各阶运算及其相干复合。取 $\mathcal O=E_1$，且目标是普通幺半范畴的 nerve，得到命题 22.Y 的普通结合代数对象。

</div>

<div data-mb-solution="ct-22-2-answer" data-mb-for="ct-22-2">

**答案 22.2.** 令 $\mu$ 为所选二元运算。$E_\infty$ 的二元运算空间可缩，连接所选运算及其换位的路径给出 $\mu$ 与
$$
A\otimes A\xrightarrow{\tau}A\otimes A\xrightarrow{\mu}A
$$
之间的同伦，其他次数的运算空间控制与复合的高阶相容性。若目标来自普通范畴的 nerve，相关映射空间离散，故 $\mu=\mu\tau$。

</div>

<div data-mb-solution="ct-22-3-answer" data-mb-for="ct-22-3">

**答案 22.3.** $\mathbf{Fin}_*$ 对象为有限带基点集合 $\langle n\rangle=\{*,1,\dots,n\}$。inert morphism 是每个非基点的原像恰有一个非基点的映射。

</div>

<div data-mb-solution="ct-22-4-answer" data-mb-for="ct-22-4">

**答案 22.4.** 环谱是谱的幺半 $\infty$-范畴中的 $E_1$-代数：乘法 $A\wedge A\to A$ 和单位 $\mathbb S\to A$ 满足同伦相干结合律。

</div>

<div data-mb-solution="ct-22-5-answer" data-mb-for="ct-22-5">

**答案 22.5.** 自由代数构造用这一条件把张量与汇集各项运算的余极限交换。遗忘函子保存筛状余极限时，用到张量分别保持余极限，以及筛状指标的对角函子共尾，所以全部输入可以用同一指标取余极限。计算相对张量及其结合等价时，该条件允许先实现两侧 bar 构造的一项，再与其他因子张量。

</div>

<div data-mb-solution="ct-22-6-answer" data-mb-for="ct-22-6">

**答案 22.6.** 非基点中不被送到 $*$ 的集合为 $T=\{1,3\}$。令 $\rho:\langle3\rangle\to\langle2\rangle$ 把 $1\mapsto1,3\mapsto2,2\mapsto*,*\mapsto*$；这是 inert。令 $\alpha:\langle2\rangle\to\langle2\rangle$ 把 $1\mapsto1,2\mapsto1,*\mapsto*$；这是 active，且 $f=\alpha\rho$。

</div>

<div data-mb-solution="ct-22-7-answer" data-mb-for="ct-22-7">

**答案 22.7.** inert 态射要求目标每个非基点有唯一原像，因此只是在源中选出若干输入并按槽位投影。active 态射不把非基点送到基点，因此保留全部输入并把它们合成为目标输出，正对应多输入运算。

</div>

<div data-mb-solution="ct-22-8-answer" data-mb-for="ct-22-8">

**答案 22.8.** $\rho_2:\langle3\rangle\to\langle1\rangle$ 满足 $\rho_2(2)=1$，并把 $*,1,3$ 都送到 $*$。目标唯一非基点 $1$ 的原像恰为 $\{2\}$，所以 $\rho_2$ 是 inert。

</div>

<div data-mb-solution="ct-22-9-answer" data-mb-for="ct-22-9">

**答案 22.9.** Segal 条件说由 inert 投影诱导的函子
$$
\mathcal O^\otimes_{\langle n\rangle}\to\prod_{i=1}^n\mathcal O^\otimes_{\langle1\rangle}
$$
是等价。因此给定 $\langle n\rangle$ 上对象等价于给定它沿每个输入槽的投影，也就是给定 $n$ 个颜色的列表。

</div>

<div data-mb-solution="ct-22-10-answer" data-mb-for="ct-22-10">

**答案 22.10.** 若 $C$ 是普通集合或阿贝尔群上的幺半范畴，左 $A$-模作用就是映射 $A\otimes M\to M$。在普通环情形中，底层集合上写作 $A\times M\to M$，满足结合律 $(ab)m=a(bm)$ 和单位律 $1m=m$。

</div>

<div data-mb-solution="ct-22-11-answer" data-mb-for="ct-22-11">

**答案 22.11.** 由定义：
$$
\operatorname{Bar}_0(M,A,N)=M\otimes N,
$$
$$
\operatorname{Bar}_1(M,A,N)=M\otimes A\otimes N,
$$
$$
\operatorname{Bar}_2(M,A,N)=M\otimes A\otimes A\otimes N.
$$
面映射分别使用右作用、乘法和左作用；退化映射插入单位。

</div>

<div data-mb-solution="ct-22-12-answer" data-mb-for="ct-22-12">

**答案 22.12.** 省略单点因子后，$1$ 层是 $A\times A$，$0$ 层是 $A$，两个面映射分别把 $(m,a)$ 送到 $ma$ 和 $m$。集合中取几何实现就是取这两个面映射的余等化子。每个高层元素在余极限中等于其任一顶点的像，顶点之间由这些边生成等价关系。取 $m=1,a=s$ 得 $1\sim s$，所以 $M\otimes_A N$ 是单点。

</div>

<div data-mb-solution="ct-22-13-answer" data-mb-for="ct-22-13">

**答案 22.13.** 若 $M$ 是 $(A,B)$-双模，$N$ 是 $(B,C)$-双模，则复合应消去中间代数 $B$ 的左右作用。相对张量积 $M\otimes_BN$ 正是把 $mb\otimes n$ 与 $m\otimes bn$ 以同伦相干方式识别，因此得到 $(A,C)$-双模。

</div>

<div data-mb-solution="ct-22-14-answer" data-mb-for="ct-22-14">

**答案 22.14.** 普通代数中 $Z(A)=\{a\in A\mid ax=xa\ \forall x\in A\}$。它也可看作 $A$ 作为 $(A,A)$-双模的双模自同态。定义 22.I 正是把这个 endomorphism 描述提升到 $\infty$-范畴。

</div>

<div data-mb-solution="ct-22-15-answer" data-mb-for="ct-22-15">

**答案 22.15.** 定理 42.12 把圆周上的值算成 $A\otimes_{A\otimes A^{op}}A$。同一个导出 trace 可由循环 bar 的几何实现计算，其 $n$ 层为 $A^{\otimes(n+1)}$，面映射相乘相邻因子，包括末因子与首因子的循环相乘，退化插入单位。圆周切开后，两处交叠分别给出左、右作用，正是相对张量中 $A\otimes A^{op}$ 两个因子的来源。

</div>

<div data-mb-solution="ct-22-16-answer" data-mb-for="ct-22-16">

**答案 22.16.** 在 Morita $\infty$-范畴中，$M:{}_A\to{}_B$ 和 $N:{}_B\to{}_A$ 的复合分别是 $M\otimes_BN$ 与 $N\otimes_AM$。若它们等价于单位双模 $A$ 和 $B$，就正是说 $M$ 与 $N$ 互为逆 1-态射。

</div>

<div data-mb-solution="ct-22-17-answer" data-mb-for="ct-22-17">

**答案 22.17.** Dualizable 只要求对象有对偶以及评价/余评价。Fully dualizable 还要求这些评价/余评价态射本身继续有左右 adjoints，并递归到所有高阶层级，因此是更强的有限性条件。

</div>

<div data-mb-solution="ct-22-18-answer" data-mb-for="ct-22-18">

**答案 22.18.** Cobordism hypothesis 说 framed fully extended TFT 构成的 $\infty$-群胚等价于目标中 fully dualizable objects 的 $\infty$-群胚。等价由“取点的值”给出，因此一旦知道点的取值及其 fully dualizable 结构，整个场论由定理唯一延拓。

</div>

<div data-mb-solution="ct-22-19-answer" data-mb-for="ct-22-19">

**答案 22.19.** 单位双模 ${}_AA_A$ 的底层对象是 $A$。左作用和右作用都是乘法 $A\otimes A\to A$，分别作用在左因子和右因子上；结合律保证左右作用相容，单位律保证模单位公理。

</div>

<div data-mb-solution="ct-22-20-answer" data-mb-for="ct-22-20">

**答案 22.20.** 映射 $A\otimes_AM\to M$ 为 $a\otimes m\mapsto am$。其逆为 $m\mapsto1\otimes m$。平衡关系给出 $a\otimes m=1\otimes am$，所以两个复合都是恒等。

</div>

<div data-mb-solution="ct-22-21-answer" data-mb-for="ct-22-21">

**答案 22.21.** 对右 $A$-模 $P$，
$$
(P\otimes_AM)\otimes_BN
\cong P\otimes_A(M\otimes_BN)
\cong P\otimes_AA
\cong P.
$$
对右 $B$-模 $Q$ 同理得到
$$
(Q\otimes_BN)\otimes_AM\cong Q.
$$

</div>

<div data-mb-solution="ct-22-22-answer" data-mb-for="ct-22-22">

**答案 22.22.** 取标准基 $e_i$ 与对偶基 $e^j$。映射
$$
k^n\otimes(k^n)^*\to M_n(k)
$$
把 $e_i\otimes e^j$ 送到矩阵单位 $E_{ij}$，即只在第 $(i,j)$ 位为 $1$ 的矩阵。

</div>

<div data-mb-solution="ct-22-23-answer" data-mb-for="ct-22-23">

**答案 22.23.** Proper 条件要求 Hom 对象在基环上 perfect 或有限型。它说明任意两个对象之间的态射复形没有无限维不可控部分，是 Morita 理论中保证评价/余评价存在并有伴随的有限性条件之一。

</div>

<div data-mb-solution="ct-22-24-answer" data-mb-for="ct-22-24">

**答案 22.24.** 非退化配对给出 $A\cong A^*$，因此任意双线性型都唯一对应一个线性映射到对偶。要求
$$
\langle ab,c\rangle=\langle a\otimes b,\Delta(c)\rangle
$$
对所有 $a,b,c$ 成立，因配对非退化，$\Delta(c)$ 被唯一确定。

</div>

<div data-mb-solution="ct-22-25-answer" data-mb-for="ct-22-25">

**答案 22.25.** 圆柱是圆周到自身的恒等 bordism。代数上它可分解为单位后接乘法或余乘法后接余单位；Frobenius 代数的单位律和余单位律保证所得线性映射为 $\operatorname{id}_A$。

</div>

<div data-mb-solution="ct-22-26-answer" data-mb-for="ct-22-26">

**答案 22.26.** 普通二维 TFT 只给闭一维流形赋值，因此基本对象是圆周，其值为 Frobenius 代数。Fully extended TFT 还给点、区间和带角 bordism 赋值；cobordism hypothesis 说最高层数据由点上的 fully dualizable object 控制。

</div>

<div data-mb-solution="ct-22-27-answer" data-mb-for="ct-22-27">

**答案 22.27.** 普通幺半范畴中代数对象 $A$ 有乘法 $\mu:A\otimes A\to A$ 和单位 $\eta:\mathbb 1\to A$。结合律图要求
$$
\mu(\mu\otimes1)=\mu(1\otimes\mu):A\otimes A\otimes A\to A,
$$
单位律要求
$$
\mu(\eta\otimes1)=\operatorname{id}_A=\mu(1\otimes\eta)
$$
在单位约束识别后成立。

</div>

<div data-mb-solution="ct-22-28-answer" data-mb-for="ct-22-28">

**答案 22.28.** 同伦相干结合律通过比较路径和高阶单纯形来表达。若映射空间离散，则两个平行态射之间存在同伦当且仅当它们相等，且高阶同伦没有额外自由度。因此相干条件退化为普通交换图严格交换。

</div>

<div data-mb-solution="ct-22-29-answer" data-mb-for="ct-22-29">

**答案 22.29.** 强幺半函子给出结构等价
$$
F(A)\otimes F(A)\simeq F(A\otimes A),\qquad \mathbb 1_D\simeq F(\mathbb 1_C).
$$
于是 $FA$ 的乘法为
$$
FA\otimes FA\simeq F(A\otimes A)\xrightarrow{F\mu}FA,
$$
单位为
$$
\mathbb 1_D\simeq F\mathbb 1_C\xrightarrow{F\eta}FA.
$$
幺半函子的相干性把 $A$ 的结合律和单位律传递给 $FA$。

</div>

## 第二十三章

[返回章末练习](23_presentable_infinity_categories_and_localizations.md#练习)

<div data-mb-solution="ct-23-1-answer" data-mb-for="ct-23-1">

**答案 23.1.** 由 $\infty$-Yoneda，
$$
\operatorname{Map}_{\mathcal P(C)}(j(x),j(y))\simeq j(y)(x)=\operatorname{Map}_C(x,y).
$$
该等价对 $x,y$ 自然，所以 $j$ 全忠实。

</div>

<div data-mb-solution="ct-23-2-answer" data-mb-for="ct-23-2">

**答案 23.2.** 终对象 $1_{\mathcal P(C)}$ 应满足对任意 $F$，映射空间 $\operatorname{Map}(F,1)$ 可缩。逐点取 $1_{\mathcal S}$ 得到预层 $c\mapsto1_{\mathcal S}$，自然变换到它逐点唯一到可缩，因此它是终对象。

</div>

<div data-mb-solution="ct-23-3-answer" data-mb-for="ct-23-3">

**答案 23.3.** 对滤过图形 $F_i$，用 Yoneda 和逐点余极限：
$$
\operatorname{Map}(j(c),\operatorname{colim}_iF_i)
\simeq
(\operatorname{colim}_iF_i)(c)
\simeq
\operatorname{colim}_iF_i(c)
\simeq
\operatorname{colim}_i\operatorname{Map}(j(c),F_i).
$$

</div>

<div data-mb-solution="ct-23-4-answer" data-mb-for="ct-23-4">

**答案 23.4.** 第十二章用 Hom 集保持滤过余极限定义紧对象；定义 23.4 把 Hom 集替换为映射空间，并要求 $\operatorname{Map}_C(x,-)$ 保持滤过余极限。

</div>

<div data-mb-solution="ct-23-5-answer" data-mb-for="ct-23-5">

**答案 23.5.** $\operatorname{Ind}_\kappa(C)$ 是 $\mathcal P(C)$ 中包含所有可表预层 $j(c)$ 且对 $\kappa$-滤过余极限封闭的最小全子 $\infty$-范畴。

</div>

<div data-mb-solution="ct-23-6-answer" data-mb-for="ct-23-6">

**答案 23.6.** $\mathcal S\simeq\mathcal P(*)$，其中 $*$ 是终小 $\infty$-范畴。预层 $\infty$-范畴 presentable，因此 $\mathcal S$ presentable。

</div>

<div data-mb-solution="ct-23-7-answer" data-mb-for="ct-23-7">

**答案 23.7.** 若 $C,D$ presentable 且 $F:C\to D$ 保持所有小余极限，则 presentable $\infty$-范畴伴随函子定理说明 $F$ 是左伴随，因此有右伴随。

</div>

<div data-mb-solution="ct-23-8-answer" data-mb-for="ct-23-8">

**答案 23.8.** 若 $X$ 局部，则 $\eta_X:X\to LX$ 是等价。对 $LX$，局部化公理给出 $\eta_{LX}:LX\to L^2X$ 与 $L\eta_X$ 等价，而 $L\eta_X$ 是等价，所以 $LX$ 局部。

</div>

<div data-mb-solution="ct-23-9-answer" data-mb-for="ct-23-9">

**答案 23.9.** $Z$ 是 $S$-局部对象，若对每个 $f:A\to B$ 属于 $S$，
$$
\operatorname{Map}(B,Z)\to\operatorname{Map}(A,Z)
$$
是等价。这说明 $Z$ 无法区分 $f$ 的源和靶，即 $f$ 在映入 $Z$ 时被视为等价。

</div>

<div data-mb-solution="ct-23-10-answer" data-mb-for="ct-23-10">

**答案 23.10.** Sheaf 化把任意预层 $F$ 送到 sheaf $aF$，并且对任意 sheaf $G$ 有
$$
\operatorname{Map}(aF,G)\simeq\operatorname{Map}(F,G).
$$
局部对象是 sheaves，局部等价由覆盖下降检测，因此它是 Bousfield localization 的一个几何例子。

</div>

<div data-mb-solution="ct-23-11-answer" data-mb-for="ct-23-11">

**答案 23.11.** $\infty$-topos 可定义为预层 $\infty$-范畴的 left exact accessible localization。因此 left exact localization 是从自由预层世界构造高阶 sheaf 世界的机制。

</div>

<div data-mb-solution="ct-23-12-answer" data-mb-for="ct-23-12">

**答案 23.12.** 稳定 $\infty$-范畴中推出方块等价于拉回方块，纤维可由余纤维和环路表达，环路又是悬挂的逆。因此保持有限余极限和零对象就控制有限极限。

</div>

<div data-mb-solution="ct-23-13-answer" data-mb-for="ct-23-13">

**答案 23.13.** $\operatorname{Pr}^L$ 的对象是 presentable $\infty$-categories，态射是保持小余极限的函子，即左伴随。$\operatorname{Pr}^R$ 对象相同，态射是右伴随。

</div>

<div data-mb-solution="ct-23-14-answer" data-mb-for="ct-23-14">

**答案 23.14.** 等价 $(\operatorname{Pr}^L)^{op}\simeq\operatorname{Pr}^R$ 表示给左伴随 $F:C\to D$ 取其右伴随 $G:D\to C$，可反向得到 $\operatorname{Pr}^R$ 中的态射，并且这个过程在高阶相干意义下可逆。

</div>

<div data-mb-solution="ct-23-15-answer" data-mb-for="ct-23-15">

**答案 23.15.** 张量积 $C\otimes D$ 由泛性质刻画：
$$
\operatorname{Fun}^L(C\otimes D,E)
\simeq
\operatorname{Fun}^{L,L}(C\times D,E),
$$
右侧是分别保持余极限的双变量函子。

</div>

<div data-mb-solution="ct-23-16-answer" data-mb-for="ct-23-16">

**答案 23.16.** 若张量积分别保持余极限，则自由代数、模对象和 bar 几何实现能在 presentable 环境中构造，并且相对张量积与余极限相容。这是第二十二章模 $\infty$-范畴和相对张量积存在性的基本假设。

</div>

<div data-mb-solution="ct-23-17-answer" data-mb-for="ct-23-17">

**答案 23.17.** $L$-等价的定义是 $Lf$ 为等价。若 $f:X\to Y$ 本身是等价，则存在逆 $g:Y\to X$ 及同伦 $gf\simeq\operatorname{id}_X$、$fg\simeq\operatorname{id}_Y$。函子 $L$ 保持复合、单位和等价，于是 $Lg$ 是 $Lf$ 的逆，且
$$
Lg\,Lf\simeq L(gf)\simeq\operatorname{id}_{LX},\qquad
Lf\,Lg\simeq L(fg)\simeq\operatorname{id}_{LY}.
$$
因此 $Lf$ 是等价，故 $f$ 是 $L$-等价。

</div>

<div data-mb-solution="ct-23-18-answer" data-mb-for="ct-23-18">

**答案 23.18.** 在由 $S$ 生成的局部化中，局部对象正是 $S$-局部对象。命题 23.27 说明 $f:X\to Y$ 被 $L$ 送成等价，当且仅当对每个 $S$-局部对象 $Z$，
$$
\operatorname{Map}(Y,Z)\to\operatorname{Map}(X,Z)
$$
是等价。因此局部等价可由所有局部对象共同检测。

</div>

<div data-mb-solution="ct-23-19-answer" data-mb-for="ct-23-19">

**答案 23.19.** 若 $A,B$ 局部，则对任意 $X$，
$$
\operatorname{Map}(X,A\times B)\simeq\operatorname{Map}(X,A)\times\operatorname{Map}(X,B).
$$
把 $X$ 换成 $LX$，并用 $A,B$ 局部得到
$$
\operatorname{Map}(X,A\times B)\simeq\operatorname{Map}(LX,A\times B),
$$
故 $A\times B$ 局部。

</div>

## 第二十四章

[返回章末练习](24_profunctors_cauchy_completion_and_correspondences.md#练习)

<div data-mb-solution="ct-24-1-answer" data-mb-for="ct-24-1">

**答案 24.1.** 对 $F:\mathcal C\to\mathcal D$，
$$
F_*(c,d)=\mathcal D(Fc,d),\qquad
F^*(d,c)=\mathcal D(d,Fc).
$$

</div>

<div data-mb-solution="ct-24-2-answer" data-mb-for="ct-24-2">

**答案 24.2.** 若 $P:\mathcal C\nrightarrow\mathcal D$、$Q:\mathcal D\nrightarrow\mathcal E$，则
$$
(Q\circ P)(c,e)=\int^{d\in\mathcal D}P(c,d)\times Q(d,e).
$$

</div>

<div data-mb-solution="ct-24-3-answer" data-mb-for="ct-24-3">

**答案 24.3.** 在 $(c,d)$ 处，
$$
(\operatorname{id}_{\mathcal D}\circ P)(c,d)
=
\int^{d'}P(c,d')\times\mathcal D(d',d)
\cong P(c,d)
$$
由 co-Yoneda 得到。

</div>

<div data-mb-solution="ct-24-4-answer" data-mb-for="ct-24-4">

**答案 24.4.** 余单位
$$
\int^{c}\mathcal D(d,Fc)\times\mathcal D(Fc,d')\to\mathcal D(d,d')
$$
把一对态射 $d\to Fc$ 与 $Fc\to d'$ 送到它们在 $\mathcal D$ 中的复合。

</div>

<div data-mb-solution="ct-24-5-answer" data-mb-for="ct-24-5">

**答案 24.5.** 取 $d=\{0,2\}$，令 $j:d\hookrightarrow c$ 为包含，$p:c\to d$ 为把 $e$ 的值域取为 $d$ 所得的映射。于是 $jp=e$ 且 $pj=\operatorname{id}_d$。给定 $f$ 满足 $fe=f$，取 $f\circ j:d\to Y$。反向把 $g:d\to Y$ 送到 $g\circ p$，它满足 $(gp)e=gp$。两式互逆，并与沿 $Y\to Y'$ 的后复合相容。

</div>

<div data-mb-solution="ct-24-6-answer" data-mb-for="ct-24-6">

**答案 24.6.** 若 $u:(X,e)\to(Y,f)$、$v:(Y,f)\to(Z,g)$，则
$$
vu=gvu=vfu=vue,
$$
所以复合满足 Karoubi 态射条件。

</div>

<div data-mb-solution="ct-24-7-answer" data-mb-for="ct-24-7">

**答案 24.7.** 若 $\mathcal C$ 已幂等完备，则每个 $(X,e)$ 中的 $e$ 在 $\mathcal C$ 中分裂为某个对象 $Y$。于是 $(X,e)$ 同构于嵌入像中的 $(Y,\operatorname{id}_Y)$，故 $\mathcal C\to\operatorname{Kar}(\mathcal C)$ 本质满且完全忠实。

</div>

<div data-mb-solution="ct-24-8-answer" data-mb-for="ct-24-8">

**答案 24.8.** 普通余极限是常值单点权重 $1:\mathcal J^{op}\to\mathbf{Set}$ 的加权余极限：
$$
\operatorname{colim}_{j}D(j)\cong\int^{j}1\times D(j).
$$

</div>

<div data-mb-solution="ct-24-9-answer" data-mb-for="ct-24-9">

**答案 24.9.** 普通 profunctor 取集合值，只记录广义态射集合；$\infty$-correspondence 取 space 值，记录广义态射空间及其高阶同伦。

</div>

<div data-mb-solution="ct-24-10-answer" data-mb-for="ct-24-10">

**答案 24.10.** Profunctor 复合用 coend 平衡中间范畴变量；Morita 理论中双模复合用相对张量积 $M\otimes_BN$ 平衡中间代数 $B$ 的作用。后者是前者在线性、导出或谱值环境中的高阶代数版本。

</div>

<div data-mb-solution="ct-24-11-answer" data-mb-for="ct-24-11">

**答案 24.11.** 若 $P(c,d)\cong\mathcal D(Fc,d)$ 且 $P(c,d)\cong\mathcal C(c,Gd)$，合并得到自然同构
$$
\mathcal D(Fc,d)\cong\mathcal C(c,Gd).
$$
这正是伴随 $F\dashv G$ 的 Hom-集定义。

</div>

<div data-mb-solution="ct-24-12-answer" data-mb-for="ct-24-12">

**答案 24.12.** 离散范畴中没有非恒等态射，coend 的平衡关系没有额外识别。因此
$$
(Q\circ P)(c,e)=\coprod_d P(c,d)\times Q(d,e).
$$
若每个集合至多一个元素，该集合非空当且仅当存在 $d$ 使 $cPd$ 且 $dQe$，正是关系复合。

</div>

<div data-mb-solution="ct-24-13-answer" data-mb-for="ct-24-13">

**答案 24.13.** Profunctor 伴随的单位在 $(c,c')$ 处为
$$
\mathcal C(c,c')\to\mathcal D(Fc,Fc').
$$
单位为同构当且仅当所有这些 Hom 映射为双射，也就是 $F$ 完全忠实。

</div>

## 第二十五章

[返回章末练习](25_enriched_profunctors_equipments_and_base_change.md#练习)

<div data-mb-solution="ct-25-1-answer" data-mb-for="ct-25-1">

**答案 25.1.** $\mathcal V$-profunctor $M:\mathcal A\nrightarrow\mathcal B$ 是富函子
$$
M:\mathcal A^{op}\otimes\mathcal B\to\mathcal V.
$$

</div>

<div data-mb-solution="ct-25-2-answer" data-mb-for="ct-25-2">

**答案 25.2.** 当 $\mathcal V=\mathbf{Ab}$ 时，$\mathcal A,\mathcal B$ 是预加性范畴，profunctor 给每对对象一个阿贝尔群 $M(a,b)$，并且左右态射作用是双线性的。

</div>

<div data-mb-solution="ct-25-3-answer" data-mb-for="ct-25-3">

**答案 25.3.** 若 $M:\mathcal A\nrightarrow\mathcal B$、$N:\mathcal B\nrightarrow\mathcal C$，则
$$
(N\circ M)(a,c)=\int^{b\in\mathcal B}M(a,b)\otimes N(b,c).
$$

</div>

<div data-mb-solution="ct-25-4-answer" data-mb-for="ct-25-4">

**答案 25.4.** 右单位为
$$
\int^{b'}M(a,b')\otimes\mathcal B(b',b)\cong M(a,b),
$$
这是富 co-Yoneda 公式。

</div>

<div data-mb-solution="ct-25-5-answer" data-mb-for="ct-25-5">

**答案 25.5.** 在 equipment 中，companion 是垂直态射 $f:A\to B$ 对应的同向水平态射 $f_*:A\nrightarrow B$；conjoint 是反向水平态射 $f^*:B\nrightarrow A$，二者满足单位/余单位二重胞腔和三角恒等式。

</div>

<div data-mb-solution="ct-25-6-answer" data-mb-for="ct-25-6">

**答案 25.6.** 对富函子 $F:\mathcal A\to\mathcal B$，
$$
F_*(a,b)=\mathcal B(Fa,b),\qquad
F^*(b,a)=\mathcal B(b,Fa).
$$

</div>

<div data-mb-solution="ct-25-7-answer" data-mb-for="ct-25-7">

**答案 25.7.** 在 $\mathbf{Prof}$ 中，水平态射是双变量函子。带有垂直函子的二重胞腔正是使相应四边形相容的自然变换 $M(a,b)\to N(fa,gb)$。

</div>

<div data-mb-solution="ct-25-8-answer" data-mb-for="ct-25-8">

**答案 25.8.** Beck-Chevalley 条件说“先沿一个方向推/求和再拉回”与“先拉回再推/求和”得到同构。它是 base change 合理性的抽象表达。

</div>

<div data-mb-solution="ct-25-9-answer" data-mb-for="ct-25-9">

**答案 25.9.** 在 $p:E\to X$ 上，先拉回后求和给出 $X'\times_XE$，先求和后拉回给出 $Y'\times_YE$。沿单位 $e\mapsto(p(e),e)$、拉回识别 $g'^*f^*\cong f'^*g^*$、余单位这条路径，得到 $((y',x),e)\mapsto(y',e)$。源满足 $x=p(e)$，靶满足 $g(y')=fp(e)$，所以补回 $p(e)$ 给出自然逆映射。

</div>

<div data-mb-solution="ct-25-10-answer" data-mb-for="ct-25-10">

**答案 25.10.** 对伪函子 $\mathcal F:B^{op}\to\mathbf{Cat}$，Grothendieck construction 的对象是 $(b,x)$，其中 $x\in\mathcal F(b)$；态射 $(b,x)\to(c,y)$ 是 $\alpha:b\to c$ 与 $x\to\alpha^*y$。

</div>

<div data-mb-solution="ct-25-11-answer" data-mb-for="ct-25-11">

**答案 25.11.** 给定 fibration $p:E\to B$ 和 $\alpha:b\to c$，对 $y\in E_c$ 取 Cartesian lift $\alpha^*y\to y$。该选择对对象和态射给出重索引函子 $\alpha^*:E_c\to E_b$。

</div>

<div data-mb-solution="ct-25-12-answer" data-mb-for="ct-25-12">

**答案 25.12.** Indexed category 是普通伪函子 $B^{op}\to\mathbf{Cat}$；Cartesian fibration 是 $\infty$-范畴版本，编码 $S^{op}\to\mathcal{Cat}_\infty$。二者由 straightening/Grothendieck construction 相连。

</div>

<div data-mb-solution="ct-25-13-answer" data-mb-for="ct-25-13">

**答案 25.13.** Ordinary bicategory 只有对象、1-态射和 2-态射。Equipment 额外区分垂直态射与水平态射，并要求垂直态射有 companion/conjoint，从而能表达 base change 方块。

</div>

<div data-mb-solution="ct-25-14-answer" data-mb-for="ct-25-14">

**答案 25.14.** Morita 理论既有代数之间的结构保持映射，也有双模作为广义态射；复合由相对张量积给出。Equipment 或 $(\infty,2)$-equipment 能同时记录这些方向、二重胞腔和 Beck-Chevalley 型相干。

</div>

<div data-mb-solution="ct-25-15-answer" data-mb-for="ct-25-15">

**答案 25.15.** 若 $L\dashv R$、$L'\dashv R'$，左侧自然变换 $\alpha:LA\to BL'$ 的右 mate 为复合
$$
A R'\xrightarrow{\eta}R L A R'\xrightarrow{R\alpha R'}R B L'R'\xrightarrow{R B\varepsilon'}R B.
$$
这里 $\eta$ 是 $L\dashv R$ 的单位，$\varepsilon'$ 是 $L'\dashv R'$ 的余单位。

</div>

<div data-mb-solution="ct-25-16-answer" data-mb-for="ct-25-16">

**答案 25.16.** 在 $(a,b)$ 处，由两次 co-Yoneda 把 $v^*G_*u_*$ 化为 $\mathcal B'(Gu(a),v(b))$。因此二重胞腔的分量是
$$
\mathcal B(Fa,b)\longrightarrow\mathcal B'(Gu(a),v(b)),\qquad s\longmapsto v(s)\circ\alpha_a.
$$
对严格交换方块，$\alpha_a$ 为恒等。要取双侧 mate，先在右边接 $u^*$，再用 $u_*u^*\to\operatorname{id}_{\mathcal A'}$。在 $(a',b)$ 处，它是
$$
\int^{a\in\mathcal A}\mathcal A'(a',u(a))\times\mathcal B(Fa,b)
\longrightarrow \mathcal B'(Ga',v(b)),\qquad
[r,s]\longmapsto v(s)\circ\alpha_a\circ G(r).
$$
$G(r)$ 从 $Ga'$ 到 $Gu(a)$，中间的 $\alpha_a$ 把它接到 $vF(a)$，末段通向 $v(b)$。$\alpha$ 的自然性保证这个公式尊重 coend 中的平衡关系。取 $\mathcal A=\mathcal B=\mathcal B'=\mathbf1$，$\mathcal A'=\{a_0,a_1\}$ 离散，并令 $u(*)=a_0$。二重胞腔的唯一分量是单点到单点。双侧 mate 在 $(a_1,*)$ 处却是空集到单点，因为 $\mathcal A'(a_1,a_0)=\varnothing$。

</div>

<div data-mb-solution="ct-25-17-answer" data-mb-for="ct-25-17">

**答案 25.17.** Beck-Chevalley 比较表达沿方块两条路径得到的重索引/推前相同。若两个相邻方块的比较都是同构，则外矩形的两条路径可分解为这两个比较的复合，因此外矩形比较也是同构。故 exact squares 应对粘合封闭。

</div>

## 第二十六章

[返回章末练习](26_compact_generation_brown_representability_and_bousfield_localization.md#练习)

<div data-mb-solution="ct-26-1-answer" data-mb-for="ct-26-1">

**答案 26.1.** 对有滤过余极限的 $\infty$-范畴 $C$，对象 $K$ compact，若 $\operatorname{Map}_C(K,-)$ 保持滤过余极限。稳定情形可等价地用映射谱函子表述。

</div>

<div data-mb-solution="ct-26-2-answer" data-mb-for="ct-26-2">

**答案 26.2.** 对谱 $X$，若所有 $\pi_nX\cong\pi_0\operatorname{Map}_{\mathbf{Sp}}(\Sigma^n\mathbb S,X)$ 为零，则 $X\simeq0$。因此 $\mathbb S$ 及其悬挂检测零对象并生成 $\mathbf{Sp}$。

</div>

<div data-mb-solution="ct-26-3-answer" data-mb-for="ct-26-3">

**答案 26.3.** 在 $D(R)$ 中，
$$
\operatorname{Map}_{D(R)}(R,\Sigma^nX)
$$
计算 $X$ 的第 $n$ 个同调或上同调对象。若这些全为零，则复形为零对象，因此 $R$ 生成 $D(R)$。

</div>

<div data-mb-solution="ct-26-4-answer" data-mb-for="ct-26-4">

**答案 26.4.** 稳定范畴 $C$ 的 localizing subcategory $L\subseteq C$ 是一个稳定全子范畴，并且对 $C$ 中存在的所有小余积封闭。稳定全子范畴意味着它含零对象，并对有限极限、有限余极限、纤维、余纤维和悬挂/环路封闭。因此若 $X\to Y\to Z$ 是余纤维序列且 $X,Y\in L$，则 $Z\in L$；再加上任意小族 $\{X_i\}\subseteq L$ 的余积 $\coprod_iX_i$ 仍在 $L$，就得到“局部化核”应有的闭包性质。

</div>

<div data-mb-solution="ct-26-5-answer" data-mb-for="ct-26-5">

**答案 26.5.** Verdier quotient $q:C\to C/L$ 把 $L$ 中对象送为零，并且任意把 $L$ 送为零的正合函子 $C\to D$ 唯一因子化经 $C/L$。

</div>

<div data-mb-solution="ct-26-6-answer" data-mb-for="ct-26-6">

**答案 26.6.** 三角范畴中的 Verdier quotient 只控制同伦范畴和三角；稳定 $\infty$-范畴商保留映射空间/映射谱，并在传到同伦范畴后给出三角 Verdier quotient。

</div>

<div data-mb-solution="ct-26-7-answer" data-mb-for="ct-26-7">

**答案 26.7.** 按定理 26.10，若 $C$ 是紧生成的稳定可表现 $\infty$-范畴，$H:C^{op}\to\mathbf{Sp}$ 将余纤维序列送到纤维序列，并将小余积送到小积，则存在 $X\in C$，使 $H\simeq\operatorname{Map}^{\operatorname{Sp}}_C(-,X)$。

</div>

<div data-mb-solution="ct-26-8-answer" data-mb-for="ct-26-8">

**答案 26.8.** 保持小余积的正合函子在稳定 presentable 范畴中保持所有小余极限，因为小余极限由小余积和有限余极限生成。由 presentable 伴随函子定理，它有右伴随。

</div>

<div data-mb-solution="ct-26-9-answer" data-mb-for="ct-26-9">

**答案 26.9.** $X$ 是 $L$-acyclic，若 $LX\simeq0$。$Y$ 是 $L$-local，若单位 $Y\to LY$ 是等价。

</div>

<div data-mb-solution="ct-26-10-answer" data-mb-for="ct-26-10">

**答案 26.10.** 记 $q:C\to C_L$ 为到局部范畴的左伴随。若每个 $X_i$ 都无环，则
$$
q(\coprod_iX_i)\simeq\coprod_i^{C_L}q(X_i)\simeq0.
$$
这里 $q$ 保持小余积，右边的余积在局部范畴中计算。故原范畴中的 $\coprod_iX_i$ 也无环。

</div>

<div data-mb-solution="ct-26-11-answer" data-mb-for="ct-26-11">

**答案 26.11.** 令 $A_X=\operatorname{fib}(X\to LX)$。稳定范畴中纤维序列也是余纤维序列，因此有 $A_X\to X\to LX$。应用 $L$ 后 $LX\to L^2X$ 为等价，所以 $LA_X=0$。

</div>

<div data-mb-solution="ct-26-12-answer" data-mb-for="ct-26-12">

**答案 26.12.** Smashing localization 是形如 $LX\simeq E\otimes X$ 的 Bousfield localization。谱中写作 $LX\simeq E\wedge X$。

</div>

<div data-mb-solution="ct-26-13-answer" data-mb-for="ct-26-13">

**答案 26.13.** 若 $L\simeq E\otimes-$，则对每个图形 $X_i$ 有
$$
L(\operatorname{colim}_iX_i)\simeq
E\otimes\operatorname{colim}_iX_i.
$$
在闭幺半 presentable 稳定范畴中，$E\otimes-$ 是左伴随，其右伴随为内部 Hom $[E,-]$，所以保持所有小余极限。于是
$$
E\otimes\operatorname{colim}_iX_i
\simeq\operatorname{colim}_i(E\otimes X_i)
\simeq\operatorname{colim}_iLX_i.
$$
因此 smashing localization 保持所有小余极限，特别保持小余积。

</div>

<div data-mb-solution="ct-26-14-answer" data-mb-for="ct-26-14">

**答案 26.14.** $R$ 的两条轴在原点相交，所以完美复形的虚秩作为局部常值函数，在两条轴上取同一个值。反演 $s=x+y$ 后，$e=x/s$ 满足 $e^2=e$，在 $y=0$ 的分支取 $1$，在 $x=0$ 的分支取 $0$。投射模 $eR[1/s]$ 因而是 $qR$ 的紧直和因子，虚秩对是 $(1,0)$。原来任何完美对象的局部化仍有相同的两支虚秩，所以这个因子在小商中无代表。定理 26.20 的幂等完备化补入 $e$ 的分裂。

</div>

<div data-mb-solution="ct-26-15-answer" data-mb-for="ct-26-15">

**答案 26.15.** 若 $\operatorname{cofib}(f)$ 是 $L$-acyclic，则对余纤维序列
$$
X\to Y\to\operatorname{cofib}(f)
$$
应用 $L$ 得
$$
LX\to LY\to0.
$$
稳定范畴中余纤维为零等价于第一箭头为等价，因此 $Lf$ 是等价。

</div>

<div data-mb-solution="ct-26-16-answer" data-mb-for="ct-26-16">

**答案 26.16.** 序列 $A_X\to X\to LX$ 中第三项是局部化函子 $L$ 的值。局部化幂等性给出 $LX\to L^2X$ 为等价，因此 $LX$ 按定义是局部对象。

</div>

<div data-mb-solution="ct-26-17-answer" data-mb-for="ct-26-17">

**答案 26.17.** 有理化 $L(X)=H\mathbb Q\wedge X$。所以 $X$ 为 $L$-acyclic 当且仅当
$$
H\mathbb Q\wedge X\simeq0.
$$
态射 $f$ 为有理等价当且仅当 $H\mathbb Q\wedge\operatorname{cofib}(f)\simeq0$。

</div>

## 第二十七章

[返回章末练习](27_dg_categories_enhancements_and_derived_morita_theory.md#练习)

<div data-mb-solution="ct-27-1-answer" data-mb-for="ct-27-1">

**答案 27.1.** Small dg category 是 $\operatorname{Ch}(k)$-富范畴：有对象集、Hom 复形 $\mathcal A(x,y)$、链映射形式的复合
$$
\mathcal A(y,z)\otimes\mathcal A(x,y)\to\mathcal A(x,z)
$$
和单位 $k\to\mathcal A(x,x)$，满足结合律和单位律。

</div>

<div data-mb-solution="ct-27-2-answer" data-mb-for="ct-27-2">

**答案 27.2.** Hom 复形复合是链映射，所以 cycle 的复合仍为 cycle，boundary 与任意 cycle 复合后仍为 boundary。故复合下降到 $H^0$。链级结合律和单位律取 $H^0$ 后给出普通范畴公理。

</div>

<div data-mb-solution="ct-27-3-answer" data-mb-for="ct-27-3">

**答案 27.3.** dg 函子是对象函数加 Hom 复形链映射 $\mathcal A(x,y)\to\mathcal B(Fx,Fy)$，相容于单位和复合。Quasi-equivalence 要求这些 Hom 链映射都是 quasi-isomorphism，且 $H^0(F)$ 本质满。

</div>

<div data-mb-solution="ct-27-4-answer" data-mb-for="ct-27-4">

**答案 27.4.** Hom quasi-isomorphism 在 $H^0$ 上给出 Hom 集同构，因此 $H^0(F)$ 完全忠实。本质满是 quasi-equivalence 的第二条件，所以 $H^0(F)$ 是范畴等价。

</div>

<div data-mb-solution="ct-27-5-answer" data-mb-for="ct-27-5">

**答案 27.5.** 右 dg 模是 dg 函子 $M:\mathcal A^{op}\to\operatorname{Ch}(k)$。可表模为
$$
h_a=\mathcal A(-,a).
$$

</div>

<div data-mb-solution="ct-27-6-answer" data-mb-for="ct-27-6">

**答案 27.6.** 给定测试复形 $Q$，从 $Q$ 到 $\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,M)$ 的链映射对应于富自然的族 $Q\otimes h_a(b)\to M(b)$。在 $b=a$ 处沿单位 $k\to\mathcal A(a,a)$ 限制，得到 $Q\to M(a)$。反向通过右模作用
$$
Q\otimes\mathcal A(b,a)\longrightarrow M(a)\otimes\mathcal A(b,a)\longrightarrow M(b)
$$
恢复这族态射。单位律和富自然性给出互逆，故得到链复形同构 $\underline{\operatorname{Hom}}(h_a,M)\cong M(a)$。

</div>

<div data-mb-solution="ct-27-7-answer" data-mb-for="ct-27-7">

**答案 27.7.** 在导出范畴中，dg Yoneda 给出
$$
\operatorname{Map}_{D(\mathcal A)}(h_a,M)\simeq\operatorname{Map}_{D(k)}(k,M(a)).
$$
模的导出余极限逐点计算，且 $k$ 在 $D(k)$ 中紧。对滤过图形应用这两点，得到 $\operatorname{Map}_{D(\mathcal A)}(h_a,-)$ 保持滤过余极限，故 $h_a$ 紧。

</div>

<div data-mb-solution="ct-27-8-answer" data-mb-for="ct-27-8">

**答案 27.8.** Perfect modules 是 $D(\mathcal A)$ 中由可表模 $h_a$ 生成的最小稳定、幂等完备全子范畴。等价地，它们是有限锥、悬挂、有限直和和 retract 后得到的紧型对象。

</div>

<div data-mb-solution="ct-27-9-answer" data-mb-for="ct-27-9">

**答案 27.9.** Pretriangulated dg category 是可表模在 $D(\mathcal A)$ 中对有限稳定操作封闭的 dg category；于是 $H^0(\mathcal A)$ 从 dg 模导出范畴继承三角结构。

</div>

<div data-mb-solution="ct-27-10-answer" data-mb-for="ct-27-10">

**答案 27.10.** 三角范畴的 dg enhancement 是 $H^0(\mathcal A)\simeq T$。稳定 $\infty$-范畴的 dg enhancement 是 $N_{\operatorname{dg}}(\mathcal A)\simeq C$。后者保留映射空间或映射谱的高阶信息，比仅给出 $H^0$ 更强。

</div>

<div data-mb-solution="ct-27-11-answer" data-mb-for="ct-27-11">

**答案 27.11.** dg 函子 $F:\mathcal A\to\mathcal B$ 是 Morita equivalence，若限制函子
$$
F^*:D(\mathcal B)\to D(\mathcal A)
$$
是稳定 $\infty$-范畴等价。

</div>

<div data-mb-solution="ct-27-12-answer" data-mb-for="ct-27-12">

**答案 27.12.** 设 $F$ 为准等价。导出延拓 $F_!$ 把 $h_a$ 送到 $h_{Fa}$，而 $F^*$ 按对象限制。单位在 $h_a$ 上由 $F$ 对 Hom 复形的准同构给出，因此为等价。$F_!$ 与 $F^*$ 都保持余极限，且可表模生成整个导出模范畴，故单位处处为等价。$H^0(F)$ 本质满意味着在所有 $Fa$ 处检测等价就足以在 $\mathcal B$ 的全部对象处检测等价，故 $F^*$ 保守。由三角恒等式，余单位经 $F^*$ 后为等价，所以余单位也是等价。

</div>

<div data-mb-solution="ct-27-13-answer" data-mb-for="ct-27-13">

**答案 27.13.** $\mathcal A$-$\mathcal B$ dg bimodule 是 dg 函子
$$
M:\mathcal A^{op}\otimes\mathcal B\to\operatorname{Ch}(k).
$$
它也可看成从 $\mathcal A$ 到 $\mathcal B$ 的链复形值 profunctor。

</div>

<div data-mb-solution="ct-27-14-answer" data-mb-for="ct-27-14">

**答案 27.14.** 恒等双模为 $\mathcal A(-,-)$。对右模 $M$，在对象 $a$ 处以左模 $\mathcal A(a,-)$ 计算
$$
M\otimes_{\mathcal A}^{\mathbb L}\mathcal A(a,-)\simeq M(a).
$$
这是富 co-Yoneda 公式的导出版。左模版本使用右可表模 $\mathcal A(-,a)$。

</div>

<div data-mb-solution="ct-27-15-answer" data-mb-for="ct-27-15">

**答案 27.15.** 等价 $D(\mathcal A)^\omega\simeq\operatorname{Perf}(\mathcal A)$ 说明大导出模范畴的紧对象完全由可表模经有限稳定操作和 retract 生成。因此 Morita 理论可用小的 perfect 子范畴控制整个 $D(\mathcal A)$。

</div>

<div data-mb-solution="ct-27-16-answer" data-mb-for="ct-27-16">

**答案 27.16.** 把 $k$-代数 $A$ 看成单对象 dg 范畴，恒等双模是 $A$。一般交换基环 $k$ 上用导出包络代数，得
$$
HH(A/k)\simeq A\otimes^{\mathbb L}_{A^{op}\otimes_k^{\mathbb L}A}A.
$$
若 $A$ 在 $k$ 上平坦，包络代数可直接用 $A^{op}\otimes_k A$。

</div>

<div data-mb-solution="ct-27-17-answer" data-mb-for="ct-27-17">

**答案 27.17.** 在 dg Yoneda 中取 $M=h_b$，得到链复形同构
$$
\underline{\operatorname{Hom}}_{\operatorname{Mod}_{\mathcal A}}(h_a,h_b)\cong h_b(a)=\mathcal A(a,b).
$$
这个同构对 $a,b$ 自然，并与复合相容，故 dg Yoneda 嵌入在 Hom 复形上全忠实。

</div>

<div data-mb-solution="ct-27-18-answer" data-mb-for="ct-27-18">

**答案 27.18.** 单对象 dg category 的唯一 Hom 复形 $A=\mathcal A(*,*)$ 带有复合乘法 $A\otimes A\to A$ 和单位 $k\to A$，满足 dg algebra 公理。反过来，dg algebra $A$ 定义一个单对象 dg category，Hom 复形为 $A$，复合为乘法。

</div>

<div data-mb-solution="ct-27-19-answer" data-mb-for="ct-27-19">

**答案 27.19.** 若 Hom 复形集中在 $0$ 次，dg 函子在 Hom 上的链映射就是 $0$ 次 $k$-模同态，并且相容于复合和单位。因此它正是普通 $k$-线性范畴之间的 $k$-线性函子。

</div>

## 第二十八章

[返回章末练习](28_six_functor_formalism_base_change_and_projection_formula.md#练习)

<div data-mb-solution="ct-28-1-answer" data-mb-for="ct-28-1">

**答案 28.1.** 稳定系数系统是在有有限拉回的基 $\mathcal B$ 上的反变函子
$$
\mathcal D:\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}}).
$$
它把 $X$ 送到稳定闭幺半 presentable $\infty$-范畴 $\mathcal D(X)$，把 $f:X\to Y$ 送到拉回 $f^*:\mathcal D(Y)\to\mathcal D(X)$。

</div>

<div data-mb-solution="ct-28-2-answer" data-mb-for="ct-28-2">

**答案 28.2.** Presentable $\infty$-范畴伴随函子定理说，presentable $\infty$-范畴之间保持小余极限的函子是左伴随。因此保持小余极限的 $f^*$ 有右伴随 $f_*$。

</div>

<div data-mb-solution="ct-28-3-answer" data-mb-for="ct-28-3">

**答案 28.3.** 六个操作是
$$
f^*,\quad f_*,\quad f_!,\quad f^!,\quad -\otimes_X-,\quad \underline{\operatorname{Hom}}_X(-,-).
$$

</div>

<div data-mb-solution="ct-28-4-answer" data-mb-for="ct-28-4">

**答案 28.4.** 强对称幺半函子定义中包含结构等价
$$
f^*\mathbb 1_Y\simeq\mathbb 1_X,\qquad
f^*(A\otimes_YB)\simeq f^*A\otimes_Xf^*B,
$$
并要求它们满足单位、结合和对称相干。

</div>

<div data-mb-solution="ct-28-5-answer" data-mb-for="ct-28-5">

**答案 28.5.** 对 Cartesian 方块，先用单位
$$
g^*f_*\to f'_*f'^*g^*f_*,
$$
再用 $f'^*g^*\simeq g'^*f^*$，最后用余单位 $f^*f_*\to\operatorname{id}$，得到
$$
g^*f_*\to f'_*g'^*.
$$

</div>

<div data-mb-solution="ct-28-6-answer" data-mb-for="ct-28-6">

**答案 28.6.** $g^*f_!$ 的右伴随是 $f^!g_*$，$f'_!g'^*$ 的右伴随是 $g'_*f'^!$。对给定的非常比较取右 mate 得
$$
g'_*f'^!\longrightarrow f^!g_*.
$$
方向反转是因为对任意测试对象 $A,B$，比较先诱导从 $\operatorname{Map}(f'_!g'^*A,B)$ 到 $\operatorname{Map}(g^*f_!A,B)$ 的预复合，再沿两组伴随转置。

</div>

<div data-mb-solution="ct-28-7-answer" data-mb-for="ct-28-7">

**答案 28.7.** 投影公式是自然等价
$$
f_!(A\otimes_X f^*B)\simeq f_!A\otimes_YB.
$$
普通推前版本把 $f_!$ 换为 $f_*$。

</div>

<div data-mb-solution="ct-28-8-answer" data-mb-for="ct-28-8">

**答案 28.8.** $\mathcal D(Y)$-线性正是要求 $f_!$ 与 $\mathcal D(Y)$-作用相容：
$$
f_!(A\otimes_X f^*B)\simeq f_!A\otimes_YB.
$$
这就是投影公式。

</div>

<div data-mb-solution="ct-28-9-answer" data-mb-for="ct-28-9">

**答案 28.9.** 对 $f:X\to Y$、$g:Y\to Z$，
$$
(gf)_!(A\otimes f^*g^*C)
\simeq g_!f_!(A\otimes f^*g^*C)
\simeq g_!(f_!A\otimes g^*C)
\simeq g_!f_!A\otimes C.
$$
最后一项等于 $(gf)_!A\otimes C$。

</div>

<div data-mb-solution="ct-28-10-answer" data-mb-for="ct-28-10">

**答案 28.10.** 当 $f,f'$ 都 proper 时，用 $f_!\simeq f_*$ 与 $f'_!\simeq f'_*$ 替换两个推前。若这些识别把非常比较
$$
g^*f_!\longrightarrow f'_!g'^*
$$
送到普通比较
$$
g^*f_*\longrightarrow f'_*g'^*,
$$
则前者可逆蕴含后者可逆。

</div>

<div data-mb-solution="ct-28-11-answer" data-mb-for="ct-28-11">

**答案 28.11.** 对 $j:U\hookrightarrow X$ 和闭补 $i:Z\hookrightarrow X$，recollement 给出
$$
j_!j^*K\to K\to i_*i^*K
$$
和
$$
i_*i^!K\to K\to j_*j^*K.
$$

</div>

<div data-mb-solution="ct-28-12-answer" data-mb-for="ct-28-12">

**答案 28.12.** 若 $j^*K=0$ 且 $i^*K=0$，则第一条 recollement 余纤维序列两端为零：
$$
0\to K\to0.
$$
稳定范畴中这推出 $K=0$，所以 $j^*$ 与 $i^*$ 联合保守。

</div>

<div data-mb-solution="ct-28-13-answer" data-mb-for="ct-28-13">

**答案 28.13.** 若 $p_X:X\to *$，dualizing object 为
$$
\omega_X=p_X^!\mathbb 1_*.
$$
Verdier duality functor 为
$$
\mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X).
$$

</div>

<div data-mb-solution="ct-28-14-answer" data-mb-for="ct-28-14">

**答案 28.14.** 若 $K$ dualizable，则内部 Hom 满足
$$
\underline{\operatorname{Hom}}_X(K,M)\simeq K^\vee\otimes_XM.
$$
取 $M=\omega_X$ 得
$$
\mathbb D_X(K)\simeq K^\vee\otimes_X\omega_X.
$$

</div>

<div data-mb-solution="ct-28-15-answer" data-mb-for="ct-28-15">

**答案 28.15.** 普通右推前的比较 $g^*f_*\to f'_*g'^*$ 是拉回复合方块的右 mate。对每个 $B\in\mathcal D(Y')$，应用 $\operatorname{Map}_{Y'}(B,-)$ 并用 $f'^*\dashv f'_*$，得到测试映射
$$
\operatorname{Map}_{Y'}(B,g^*f_*A)\longrightarrow\operatorname{Map}_{X'}(f'^*B,g'^*A).
$$
它送 $u$ 到先取 $f'^*u$、再沿复合相干与 $g'^*\varepsilon_A$ 的复合。该映射对所有 $B$ 都是等价时，普通右推前的比较在 $A$ 可逆。非常推前的比较 $g^*f_!\to f'_!g'^*$ 由相应六操作理论给出。

</div>

<div data-mb-solution="ct-28-16-answer" data-mb-for="ct-28-16">

**答案 28.16.** 对恒等态射，$\operatorname{id}^*$、$\operatorname{id}_!$ 都是恒等函子。投影公式变为
$$
A\otimes_X\operatorname{id}^*B=A\otimes_XB\simeq A\otimes_XB=\operatorname{id}_!A\otimes_XB,
$$
因此是恒等同构。

</div>

<div data-mb-solution="ct-28-17-answer" data-mb-for="ct-28-17">

**答案 28.17.** 若 $f,g$ proper，则 $f_!\simeq f_*$、$g_!\simeq g_*$. 由复合相干
$$
(gf)_!\simeq g_!f_!,\qquad (gf)_*\simeq g_*f_*.
$$
代入 proper compatibility 得 $(gf)_!\simeq(gf)_*$。

</div>

<div data-mb-solution="ct-28-18-answer" data-mb-for="ct-28-18">

**答案 28.18.** Recollement 给出余纤维序列
$$
j_!j^*K\to K\to i_*i^*K.
$$
若 $j^*K=0$，则第一项为零，所以序列为
$$
0\to K\to i_*i^*K.
$$
稳定范畴中这推出 $K\simeq i_*i^*K$。

</div>

## 第二十九章

[返回章末练习](29_relative_categories_simplicial_localization_and_model_comparisons.md#练习)

<div data-mb-solution="ct-29-1-answer" data-mb-for="ct-29-1">

**答案 29.1.** Relative category 是一对 $(\mathcal C,W)$，其中 $\mathcal C$ 是普通范畴，$W$ 是含所有对象和恒等态射的宽子范畴；$W$ 中态射称为 weak equivalences。

</div>

<div data-mb-solution="ct-29-2-answer" data-mb-for="ct-29-2">

**答案 29.2.** $\infty$-categorical localization 是函子 $N\mathcal C\to\mathcal C[W^{-1}]$，把 $W$ 送为等价，并满足：对任意 $\infty$-范畴 $D$，从 $\mathcal C[W^{-1}]$ 到 $D$ 的函子等价于从 $N\mathcal C$ 到 $D$ 且把 $W$ 送为等价的函子。

</div>

<div data-mb-solution="ct-29-3-answer" data-mb-for="ct-29-3">

**答案 29.3.** 记局部化函子为 $\ell:N\mathcal C\to L$、$\ell':N\mathcal C\to L'$。泛性质给出 $u:L\to L'$、$v:L'\to L$ 及 $u\ell\simeq\ell'$、$v\ell'\simeq\ell$。于是 $vu\ell\simeq\ell$，$uv\ell'\simeq\ell'$。沿 $\ell,\ell'$ 预合成均全忠实，故 $vu\simeq\operatorname{id}_L$、$uv\simeq\operatorname{id}_{L'}$。

</div>

<div data-mb-solution="ct-29-4-answer" data-mb-for="ct-29-4">

**答案 29.4.** $W$ saturated，若 $f\in W$ 当且仅当 $f$ 在 ordinary localization $\mathcal C[W^{-1}]_{\operatorname{ord}}$ 中成为同构。等价地，$W$ 已包含所有被局部化强制为等价的态射。

</div>

<div data-mb-solution="ct-29-5-answer" data-mb-for="ct-29-5">

**答案 29.5.** Simplicial category 是 $\mathbf{sSet}$-富范畴：对象成集合，Hom 为单纯集 $\operatorname{Map}_{\mathcal A}(x,y)$，复合为单纯集映射并满足富范畴公理。

</div>

<div data-mb-solution="ct-29-6-answer" data-mb-for="ct-29-6">

**答案 29.6.** Simplicial functor $F:\mathcal A\to\mathcal B$ 是 Dwyer-Kan equivalence，若每个映射单纯集映射是弱同伦等价，且 $\pi_0F:\pi_0\mathcal A\to\pi_0\mathcal B$ 本质满。

</div>

<div data-mb-solution="ct-29-7-answer" data-mb-for="ct-29-7">

**答案 29.7.** 映射单纯集弱等价给出 $\pi_0$ 上 Hom 集同构，因此 $\pi_0F$ 完全忠实；再加本质满，$\pi_0F$ 是范畴等价。

</div>

<div data-mb-solution="ct-29-8-answer" data-mb-for="ct-29-8">

**答案 29.8.** 模型范畴 $\mathcal M$ 的 underlying $\infty$-category 是相对范畴 $(\mathcal M,W_\mathcal M)$ 的 $\infty$-局部化：
$$
\mathcal M_\infty=\mathcal M[W_\mathcal M^{-1}].
$$

</div>

<div data-mb-solution="ct-29-9-answer" data-mb-for="ct-29-9">

**答案 29.9.** 同伦范畴只记录 $\pi_0$ 级 Hom。$\infty$-范畴等价还必须比较高阶映射空间。Quillen 等价通过 cofibrant-fibrant derived mapping spaces 或 hammock localization 比较这些映射空间。

</div>

<div data-mb-solution="ct-29-10-answer" data-mb-for="ct-29-10">

**答案 29.10.** Coherent nerve
$$
N_{\operatorname{hc}}:\mathbf{sCat}\to\mathbf{sSet}
$$
把 simplicial category 转为 quasi-category；当 Hom 为 Kan 复形时，它保留同伦相干复合信息。

</div>

<div data-mb-solution="ct-29-11-answer" data-mb-for="ct-29-11">

**答案 29.11.** 设 $\pi_0\mathcal A$ 是将每个离散 Hom 单纯集视为集合所得的普通范畴。到 $\mathcal A$ 的单纯富函子由源的 $\pi_0$ 范畴到 $\pi_0\mathcal A$ 的普通函子唯一确定。在 $\mathfrak C[\Delta^n]$ 中，若 $i\le j$，映射单纯集是包含端点 $i,j$ 的子集偏序的 nerve。偏序有最小元 $\{i,j\}$，故其连通分支集为单点；$i>j$ 时映射单纯集为空。于是 $\pi_0\mathfrak C[\Delta^n]=[n]$。同伦相干 nerve 的 $n$-单纯形就是普通函子 $[n]\to\pi_0\mathcal A$，而面和退化都由预复合给出。

</div>

<div data-mb-solution="ct-29-12-answer" data-mb-for="ct-29-12">

**答案 29.12.** Simplicial space $X:\Delta^{op}\to\mathcal S$ 满足 Segal 条件，若对 $n\ge2$，
$$
X_n\simeq X_1\times_{X_0}\cdots\times_{X_0}X_1.
$$
这表示 $n$-单纯形由 $n$ 条可复合 $1$-态射控制。

</div>

<div data-mb-solution="ct-29-13-answer" data-mb-for="ct-29-13">

**答案 29.13.** Complete Segal space 是满足 Segal 条件的 simplicial space，且退化映射 $X_0\to X_{\operatorname{eq}}$ 为等价，其中 $X_{\operatorname{eq}}$ 是在同伦范畴中可逆的 $1$-态射空间。

</div>

<div data-mb-solution="ct-29-14-answer" data-mb-for="ct-29-14">

**答案 29.14.** Rezk nerve 把 relative category 送到 complete Segal space 模型，使只给定 weak equivalences 的数据能表示完整的同伦理论。

</div>

<div data-mb-solution="ct-29-15-answer" data-mb-for="ct-29-15">

**答案 29.15.** 若构造由 localization 泛性质刻画，则任何模型中得到的对象都满足同一泛性质。由 localization 的唯一性，不同模型给出等价结果。

</div>

<div data-mb-solution="ct-29-16-answer" data-mb-for="ct-29-16">

**答案 29.16.** 若 $F:(\mathcal C,W)\to(\mathcal D,V)$ 把 $W$ 送入 $V$，则复合
$$
N\mathcal C\to N\mathcal D\to\mathcal D[V^{-1}]
$$
把 $W$ 送为等价。由 $\mathcal C[W^{-1}]$ 的泛性质，它唯一因子化为
$$
\mathcal C[W^{-1}]\to\mathcal D[V^{-1}].
$$
两个因子化若预合成到 $N\mathcal C$ 后相同，则由泛性质中的全忠实性相同，所以选择空间可缩。

</div>

<div data-mb-solution="ct-29-17-answer" data-mb-for="ct-29-17">

**答案 29.17.** 若 $W$ 是所有同构，则任意函子 $N\mathcal C\to D$ 自动把 $W$ 送到等价。故 localization 泛性质给出
$$
\operatorname{Fun}(\mathcal C[W^{-1}],D)\simeq\operatorname{Fun}(N\mathcal C,D)
$$
对所有 $D$ 成立。由 Yoneda 判别，$\mathcal C[W^{-1}]\simeq N\mathcal C$。

</div>

<div data-mb-solution="ct-29-18-answer" data-mb-for="ct-29-18">

**答案 29.18.** 对复合 $\mathcal A\xrightarrow F\mathcal B\xrightarrow G\mathcal C$，同伦范畴上的等价满足 $2$-out-of-$3$。映射空间部分也满足 $2$-out-of-$3$。
唯一需注意的是从 $F$ 和 $GF$ 推出 $G$ 时，要用 $\pi_0F$ 本质满，把 $b,b'\in\mathcal B$ 替换为与某些 $Fx,Fx'$ 等价的对象。
映射空间为 Kan 复形时，与等价对象前后复合给出映射空间弱等价，于是把 $G$ 在 $\operatorname{Map}_{\mathcal B}(b,b')$ 上的判断化为像内对象的判断。
故 Dwyer-Kan equivalences 满足 $2$-out-of-$3$。

</div>

## 第三十章

[返回章末练习](30_dg_quotients_localizing_invariants_and_noncommutative_motives.md#练习)

<div data-mb-solution="ct-30-1-answer" data-mb-for="ct-30-1">

**答案 30.1.** Exact sequence 是正合函子列 $A\to B\to C$，其中 $A\to B$ 全忠实，复合 $A\to C$ 为零，并且 $\operatorname{Kar}(B/A)\to C$ 是等价。

</div>

<div data-mb-solution="ct-30-2-answer" data-mb-for="ct-30-2">

**答案 30.2.** 对小幂等完备稳定范畴 $B$ 中的幂等完备稳定全子范畴 $A$，商函子 $B\to B/A$ 送 $A$ 为零。再作幂等完备化，所得序列 $A\to B\to\operatorname{Kar}(B/A)$ 满足定义 30.1 的三个条件。

</div>

<div data-mb-solution="ct-30-3-answer" data-mb-for="ct-30-3">

**答案 30.3.** Flasque 稳定范畴是存在正合自函子 $T:C\to C$，使 $\operatorname{id}_C\oplus T\simeq T$ 的稳定范畴。

</div>

<div data-mb-solution="ct-30-4-answer" data-mb-for="ct-30-4">

**答案 30.4.** 自然等价 $\operatorname{id}_C\oplus T\simeq T$ 经过加性不变量给出
$$
\operatorname{id}_{E(C)}+E(T)=E(T)
$$
作为 $E(C)$ 的自映射等式。稳定范畴的 Hom 是加性群，消去 $E(T)$ 得 $\operatorname{id}_{E(C)}=0$，故 $E(C)\simeq0$。

</div>

<div data-mb-solution="ct-30-5-answer" data-mb-for="ct-30-5">

**答案 30.5.** 商的泛性质在小 $k$-线性 dg 范畴关于拟等价的局部化中表述。沿 $q:\mathcal B\to\mathcal B/\mathcal A$ 预复合，将从商到 $\mathcal D$ 的导出映射空间等价识别为从 $\mathcal B$ 到 $\mathcal D$ 的映射空间中符合下列条件的分支：$\mathcal A$ 中每个对象的像都可缩，也就是其恒等态射在 $H^0(\mathcal D)$ 中为零。

</div>

<div data-mb-solution="ct-30-6-answer" data-mb-for="ct-30-6">

**答案 30.6.** 在外部输入定理 30.6 的同伦平坦模型中，对每个 $a\in\mathcal A$ 添加次数 $-1$ 的 $\varepsilon_a$，规定 $d\varepsilon_a=\operatorname{id}_a$。因此 $a$ 的恒等态射在 $H^0$ 中为零，且从 $a$ 出发或止于 $a$ 的态射复形可用与 $\varepsilon_a$ 的复合收缩。

</div>

<div data-mb-solution="ct-30-7-answer" data-mb-for="ct-30-7">

**答案 30.7.** Additive invariant 是保持滤过余极限且把 split-exact sequences 送为直和分解的函子
$$
E:\operatorname{Cat}^{\operatorname{perf}}_\infty\to\mathcal D.
$$

</div>

<div data-mb-solution="ct-30-8-answer" data-mb-for="ct-30-8">

**答案 30.8.** Localizing invariant 是保持滤过余极限且把 exact sequences
$$
A\to B\to C
$$
送为纤维序列 $E(A)\to E(B)\to E(C)$ 的函子。

</div>

<div data-mb-solution="ct-30-9-answer" data-mb-for="ct-30-9">

**答案 30.9.** Split-exact sequence 是 exact sequence 的特殊情形。Localizing invariant 把它送为纤维序列；由于序列 split，该纤维序列 split，得到直和分解。因此它是 additive invariant。

</div>

<div data-mb-solution="ct-30-10-answer" data-mb-for="ct-30-10">

**答案 30.10.** 对 exact sequence $A\to B\to C$，非连通代数 $K$-理论给出谱纤维序列
$$
K(A)\to K(B)\to K(C).
$$

</div>

<div data-mb-solution="ct-30-11-answer" data-mb-for="ct-30-11">

**答案 30.11.** $\operatorname{Mot}_{\operatorname{add}}$ 配有 $U_{\operatorname{add}}$，使左伴随 $\operatorname{Mot}_{\operatorname{add}}\to\mathcal D$ 等价于取值于 $\mathcal D$ 的 additive invariants。

</div>

<div data-mb-solution="ct-30-12-answer" data-mb-for="ct-30-12">

**答案 30.12.** $\operatorname{Mot}_{\operatorname{loc}}$ 配有 $U_{\operatorname{loc}}$，使左伴随 $\operatorname{Mot}_{\operatorname{loc}}\to\mathcal D$ 等价于取值于 $\mathcal D$ 的 localizing invariants。

</div>

<div data-mb-solution="ct-30-13-answer" data-mb-for="ct-30-13">

**答案 30.13.** 任意 localizing invariant $E$ 因子化为 $\overline E\circ U_{\operatorname{loc}}$。若 $U_{\operatorname{loc}}(A)\simeq U_{\operatorname{loc}}(B)$，应用 $\overline E$ 得 $E(A)\simeq E(B)$。

</div>

<div data-mb-solution="ct-30-14-answer" data-mb-for="ct-30-14">

**答案 30.14.** 对交换基环 $k$ 上的代数 $A$，包络代数为 $A^e=A^{op}\otimes_k^{\mathbb L}A$。以对角 $A$-双模作导出 trace，得到
$$
HH_k(A)\simeq A\otimes_{A^e}^{\mathbb L}A .
$$
对小 $k$-线性 dg 范畴，将包络代数换成插入导出张量的包络 dg 范畴，并以对角双模计算。

</div>

<div data-mb-solution="ct-30-15-answer" data-mb-for="ct-30-15">

**答案 30.15.** 矩阵行与列双模给出 $k$-线性的 Morita 等价，所以完美模范畴等价。非连通 $K$-理论与相对于 $k$ 的 Hochschild 同调分别给出
$$
K(M_n(R))\simeq K(R),\qquad HH_k(M_n(R))\simeq HH_k(R).
$$

</div>

<div data-mb-solution="ct-30-16-answer" data-mb-for="ct-30-16">

**答案 30.16.** Localizing invariant 把 exact sequence $A\to B\to C$ 送为纤维序列
$$
E(A)\to E(B)\to E(C).
$$
若 $E(A)=0$，则 $E(B)\to E(C)$ 的纤维为零，故该态射是等价。

</div>

<div data-mb-solution="ct-30-17-answer" data-mb-for="ct-30-17">

**答案 30.17.** $A\to A\oplus B\to B$ 是 split-exact sequence。Additive invariant 按定义把它送为直和分解，故
$$
E(A\oplus B)\simeq E(A)\oplus E(B).
$$

</div>

<div data-mb-solution="ct-30-18-answer" data-mb-for="ct-30-18">

**答案 30.18.** Derived Morita equivalence 给出
$$
\operatorname{Perf}(\mathcal A)\simeq\operatorname{Perf}(\mathcal B)
$$
作为小幂等完备稳定 $\infty$-范畴等价。Additive 或 localizing invariant 是这类范畴上的函子，因而把等价对象送到等价对象。

</div>

## 第三十一章

[返回章末练习](31_perverse_sheaves_recollement_and_t_structures.md#练习)

<div data-mb-solution="ct-31-1-answer" data-mb-for="ct-31-1">

**答案 31.1.** 固定章内的有限复层化。$D^b_c(X,\Lambda)$ 是 $D^b(X,\Lambda)$ 的全子范畴，要求每个上同调层在各 stratum 上局部常值，且各茎有限维。

</div>

<div data-mb-solution="ct-31-2-answer" data-mb-for="ct-31-2">

**答案 31.2.** 对有限层化按 strata 数归纳。取开 stratum $j:U\hookrightarrow X$ 和闭补 $i:Z\hookrightarrow X$。若所有 stratum restrictions 为零，则 $j^*K=0$ 且 $i^*K=0$。由 recollement 序列 $j_!j^*K\to K\to i_*i^*K$ 得 $K=0$。

</div>

<div data-mb-solution="ct-31-3-answer" data-mb-for="ct-31-3">

**答案 31.3.** 标准 t-结构为
$$
D^{\le0}=\{K\mid H^i(K)=0,\ i>0\},\qquad
D^{\ge0}=\{K\mid H^i(K)=0,\ i<0\}.
$$

</div>

<div data-mb-solution="ct-31-4-answer" data-mb-for="ct-31-4">

**答案 31.4.** Middle perverse t-structure 给出
$$
H^i(i_\alpha^*K)=0\quad(i>-\dim_\mathbb C S_\alpha),
$$
和
$$
H^i(i_\alpha^!K)=0\quad(i<-\dim_\mathbb C S_\alpha).
$$

</div>

<div data-mb-solution="ct-31-5-answer" data-mb-for="ct-31-5">

**答案 31.5.** 一点空间唯一 stratum 的维数为 $0$，且 $i^*=i^!=\operatorname{id}$。Perverse 条件要求 cohomology 只在 $0$ 次非零，因此 heart 是有限维 $\Lambda$-模范畴。

</div>

<div data-mb-solution="ct-31-6-answer" data-mb-for="ct-31-6">

**答案 31.6.** Recollement 下 t-结构粘合指
$$
K\in D^{\le0}(X)\iff j^*K\in D^{\le0}(U),\ i^*K\in D^{\le0}(Z),
$$
且
$$
K\in D^{\ge0}(X)\iff j^*K\in D^{\ge0}(U),\ i^!K\in D^{\ge0}(Z).
$$

</div>

<div data-mb-solution="ct-31-7-answer" data-mb-for="ct-31-7">

**答案 31.7.** $K$ perverse 当且仅当 $j^*K$ perverse，$i^*K\in{}^pD^{\le0}(Z)$，且 $i^!K\in{}^pD^{\ge0}(Z)$。

</div>

<div data-mb-solution="ct-31-8-answer" data-mb-for="ct-31-8">

**答案 31.8.** 在反常 heart 中取像，$j_{!*}P=\operatorname{im}({}^pH^0j_!P\to{}^pH^0Rj_*P)$。穿孔球同伦等价于 $S^{2d-1}$，所以闭点处的 $i^*Rj_*\Lambda_U[d]$ 只在 $-d$ 和 $d-1$ 次有上同调，各为 $\Lambda$。当 $d\ge2$，$d-1>0$，闭层要求的支撑条件失败，故 $Rj_*\Lambda_U[d]$ 不在反常 heart 中。

</div>

<div data-mb-solution="ct-31-9-answer" data-mb-for="ct-31-9">

**答案 31.9.** 设 $Q\subseteq j_{!*}P$ 非零。由中间延拓的刻画，$Q$ 无法支撑在闭补上，因而 $j^*Q\ne0$。$j^*$ 正合，且 $P$ 单纯，所以 $j^*Q\cong P$。于是商 $j_{!*}P/Q$ 支撑在闭补上，再由中间延拓的刻画得此商为零。

</div>

<div data-mb-solution="ct-31-10-answer" data-mb-for="ct-31-10">

**答案 31.10.** Verdier 对偶交换 perverse t-结构两半：
$$
\mathbb D({}^pD^{\le0})={}^pD^{\ge0},\qquad
\mathbb D({}^pD^{\ge0})={}^pD^{\le0}.
$$
因此它给出 $\operatorname{Perv}(X)^{op}\simeq\operatorname{Perv}(X)$。

</div>

<div data-mb-solution="ct-31-11-answer" data-mb-for="ct-31-11">

**答案 31.11.** Verdier 对偶交换 $j_!$ 与 $j_*$，并把 perverse heart 反等价到自身。因此它把 image
$$
\operatorname{im}({}^pj_!P\to{}^pj_*P)
$$
送到
$$
\operatorname{im}({}^pj_!\mathbb D_UP\to{}^pj_*\mathbb D_UP),
$$
即 $j_{!*}(\mathbb D_UP)$。

</div>

<div data-mb-solution="ct-31-12-answer" data-mb-for="ct-31-12">

**答案 31.12.** 在本章的复代数或复解析语境中，$R\psi_f$ 用穿孔基圆盘的普遍覆盖取得靠近特殊纤维的极限，并带甲板变换给出的 monodromy。$R\phi_f(K)$ 是专化态射 $i^*K\to R\psi_f(j^*K)$ 的余纤维，度量这条态射偏离等价的部分。按未移位的定义，$R\psi_f[-1]$ 与 $R\phi_f[-1]$ 才是反常 t-exact 的。

</div>

<div data-mb-solution="ct-31-13-answer" data-mb-for="ct-31-13">

**答案 31.13.** 对 $H\in\operatorname{Perv}(Z)$，recollement 给出 $j^*i_*H=0$ 且 $i^*i_*H=i^!i_*H=H$，所以粘合条件说明 $i_*H$ perverse。若 $K\in\operatorname{Perv}(X)$ 且 $j^*K=0$，则三角
$$
j_!j^*K\to K\to i_*i^*K
$$
给出 $K\simeq i_*i^*K$。再由 $i^!K\simeq i^*K$ 和粘合条件可知 $i^*K\in\operatorname{Perv}(Z)$。因此闭支撑 perverse sheaves 正是 $i_*\operatorname{Perv}(Z)$。

</div>

## 第三十二章

[返回章末练习](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md#练习)

<div data-mb-solution="ct-32-1-answer" data-mb-for="ct-32-1">

**答案 32.1.** 谱 $E$ 的 Bousfield class 是
$$
\langle E\rangle=\{X\in\mathbf{Sp}\mid E\wedge X\simeq0\}.
$$
它记录 $E$ 看不见的谱。

</div>

<div data-mb-solution="ct-32-2-answer" data-mb-for="ct-32-2">

**答案 32.2.** 若 $E\simeq F\wedge G$ 且 $F\wedge X\simeq0$，则
$$
E\wedge X\simeq F\wedge G\wedge X\simeq0.
$$
所以所有 $F$-acyclic 都是 $E$-acyclic，$\langle E\rangle\le\langle F\rangle$。

</div>

<div data-mb-solution="ct-32-3-answer" data-mb-for="ct-32-3">

**答案 32.3.** 因为
$$
(\bigvee_iE_i)\wedge X\simeq\bigvee_i(E_i\wedge X),
$$
左边为零当且仅当每个 $E_i\wedge X$ 为零。因此楔和的 acyclics 是各 acyclics 的交，对应 Bousfield classes 的 join。

</div>

<div data-mb-solution="ct-32-4-answer" data-mb-for="ct-32-4">

**答案 32.4.** 固定素数 $p$，对 $n\ge 1$ 有
$$
K(n)_*\cong\mathbb F_p[v_n^{\pm1}],\qquad |v_n|=2(p^n-1).
$$
高度 $0$ 取 $K(0)=H\mathbb Q$，其系数只在零次为 $\mathbb Q$。

</div>

<div data-mb-solution="ct-32-5-answer" data-mb-for="ct-32-5">

**答案 32.5.** 有限 $p$-local 谱 $F$ 的 chromatic type 为 $n$，若 $K(m)_*F=0$ 对 $m<n$，且 $K(n)_*F\ne0$。

</div>

<div data-mb-solution="ct-32-6-answer" data-mb-for="ct-32-6">

**答案 32.6.** 厚子范畴定理说，$p$-local finite spectra 的 thick subcategories 由 chromatic type 分类，形成按 type 排列的链。

</div>

<div data-mb-solution="ct-32-7-answer" data-mb-for="ct-32-7">

**答案 32.7.** $v_n$-self map 是 $\Sigma^dF\to F$，在 $K(n)_*$ 上为同构并在其他高度上呈幂零行为。其 telescope 是迭代该自映射的余极限。

</div>

<div data-mb-solution="ct-32-8-answer" data-mb-for="ct-32-8">

**答案 32.8.** 固定素数 $p$ 和高度 $n$。在单高度表述中，telescope conjecture 断言对每个 $p$-局部谱 $X$，自然比较 $L_{T(n)}X\to L_{K(n)}X$ 都是等价。在累计高度表述中，比较 $L_n^fX\to L_nX$，其中 $L_n^f$ 对 $\bigvee_{i=0}^nT(i)$ 局部化，$L_n=L_{E(n)}$ 对 $\bigvee_{i=0}^n K(i)$ 局部化。高度 $0$、$1$ 的比较成立。每个素数的每个高度 $n\ge 2$ 都有反例，见外部输入定理 32.13。

</div>

<div data-mb-solution="ct-32-9-answer" data-mb-for="ct-32-9">

**答案 32.9.** 由有限局部化的描述，$L_n^f$ 的 acyclic 谱由下式检测
$$
(T(0)\vee\cdots\vee T(n))\wedge X\simeq0
$$
即各 $T(i)\wedge X$ 都为零。若累计高度的比较为等价，这也给出 $L_n$ 的零对象检测。在任意高度，$L_n$ 的 acyclic 谱由各 $K(i)\wedge X$ 是否为零检测。

</div>

<div data-mb-solution="ct-32-10-answer" data-mb-for="ct-32-10">

**答案 32.10.** Chromatic fracture square 形如
$$
\begin{array}{c}
L_nX\to L_{K(n)}X\\
\downarrow\quad\downarrow\\
L_{n-1}X\to L_{n-1}L_{K(n)}X.
\end{array}
$$
它是同伦拉回方块。

</div>

<div data-mb-solution="ct-32-11-answer" data-mb-for="ct-32-11">

**答案 32.11.** 若 $L_{n-1}X\simeq0$ 且 $L_{K(n)}X\simeq0$，右下角也为零，断裂方块给出 $L_nX\simeq0\times_00\simeq0$。反向对 $L_nX\simeq0$ 分别应用 $L_{n-1}$ 与 $L_{K(n)}$。两者都把 $X\to L_nX$ 送到等价，因为 $E(n)$ 的无环条件包含这两种局部化的无环条件。于是 $L_{n-1}X\simeq0$ 且 $L_{K(n)}X\simeq0$。

</div>

<div data-mb-solution="ct-32-12-answer" data-mb-for="ct-32-12">

**答案 32.12.** Chromatic localization 是以 $E=K(n)$、$E(n)$、$T(n)$ 或其楔和定义的 $E$-acyclics 为核的 Bousfield localization。

</div>

<div data-mb-solution="ct-32-13-answer" data-mb-for="ct-32-13">

**答案 32.13.** 若 smashing localization 的 acyclics 由 compact objects 生成，则 Neeman-Thomason 型定理描述 quotient 的 compact objects：
$$
(\mathbf{Sp}_{(p)}/A)^\omega\simeq\operatorname{Kar}(\mathbf{Sp}_{(p)}^\omega/A^\omega).
$$
对 $A=\ker L_n$，这里 $A^\omega$ 可识别为 $A\cap\mathbf{Sp}_{(p)}^\omega$。这个有限部分生成的局部化子范畴就是 $\ker L_n^f$。所以 $\ker L_n$ 由紧对象生成，当且仅当 $L_n^f\to L_n$ 为等价。两种局部化在有限谱上的无环对象相同，高度 $n\ge2$ 的差异来自它们对更大范畴的零检测。

</div>

<div data-mb-solution="ct-32-14-answer" data-mb-for="ct-32-14">

**答案 32.14.** $f:X\to Y$ 是 $E$-equivalence，若
$$
E\wedge\operatorname{cofib}(f)\simeq0.
$$
若 $\langle E\rangle=\langle F\rangle$，则 $\operatorname{cofib}(f)$ 为 $E$-acyclic 当且仅当为 $F$-acyclic，所以两者给出相同的局部等价类。

</div>

<div data-mb-solution="ct-32-15-answer" data-mb-for="ct-32-15">

**答案 32.15.** 若 $\langle E\rangle\le\langle F\rangle$ 且 $f$ 是 $F$-equivalence，则 $\operatorname{cofib}(f)$ 为 $F$-acyclic。由偏序定义，它也是 $E$-acyclic，故 $f$ 是 $E$-equivalence。

</div>

## 第三十三章

[返回章末练习](33_d_modules_riemann_hilbert_and_de_rham_functors.md#练习)

<div data-mb-solution="ct-33-1-answer" data-mb-for="ct-33-1">

**答案 33.1.** 对光滑 $X$，$D_X$ 是由 $\mathcal O_X$ 的乘法和 $\mathcal T_X$ 的求导在 $\mathcal{E}nd_{\mathbb C}(\mathcal O_X)$ 中生成的环层，按微分阶数过滤。与 connection 有关的两条关系为 $\xi f-f\xi=\xi(f)$ 与 $\xi\eta-\eta\xi=[\xi,\eta]$。

</div>

<div data-mb-solution="ct-33-2-answer" data-mb-for="ct-33-2">

**答案 33.2.** 左 $D_X$-module 给出切向量场对 $M$ 的作用，满足 Leibniz 公式，因此等价于 connection；$D_X$ 的 Lie bracket 关系对应曲率为零，即 flatness。反向由 flat connection 延拓出 $D_X$-作用。

</div>

<div data-mb-solution="ct-33-3-answer" data-mb-for="ct-33-3">

**答案 33.3.** 对 coherent $D_X$-module $M$，选 good filtration，取 associated graded 为 $\operatorname{gr}D_X\simeq\operatorname{Sym}\mathcal T_X$ 上的模。其在 $T^*X$ 中的支撑为 $\operatorname{Char}(M)$。

</div>

<div data-mb-solution="ct-33-4-answer" data-mb-for="ct-33-4">

**答案 33.4.** Bernstein inequality 说非零 coherent $D_X$-module 满足 $\dim\operatorname{Char}(M)\ge\dim X$。若等号成立，则 $M$ holonomic。

</div>

<div data-mb-solution="ct-33-5-answer" data-mb-for="ct-33-5">

**答案 33.5.** 点空间上 $D_X=\mathbb C$，所以 regular holonomic $D_X$-modules 就是有限维复向量空间。

</div>

<div data-mb-solution="ct-33-6-answer" data-mb-for="ct-33-6">

**答案 33.6.** 对左 $D_X$-模 $M$，归一化的解析 de Rham 复形为
$$
\operatorname{DR}_X(M)=
[M^{an}\to\Omega_{X^{an}}^1\otimes M^{an}\to\cdots\to
\Omega_{X^{an}}^{\dim X}\otimes M^{an}][\dim X],
$$
各张量在 $\mathcal O_{X^{an}}$ 上取。若 $X$ 是复流形，则直接用解析数据。

</div>

<div data-mb-solution="ct-33-7-answer" data-mb-for="ct-33-7">

**答案 33.7.** 平凡 connection 给出通常解析 de Rham complex。Poincaré lemma 说明它 quasi-isomorphic 于 $\mathbb C_X$，所以按本章约定
$$
\operatorname{DR}_X(\mathcal O_X)\simeq\mathbb C_X[\dim X].
$$

</div>

<div data-mb-solution="ct-33-8-answer" data-mb-for="ct-33-8">

**答案 33.8.** 对光滑复代数簇，$\operatorname{DR}$ 协变地把有界正则 holonomic $D$-模复形等价到解析化空间上相对于代数层化可构造的有界复形。$\operatorname{Sol}$ 给出反等价。用章节的平移归一化后，两者在标准 heart 与反常 heart 间分别给出等价与反等价。联络 $d-dx$ 的解析水平截面由 $e^x$ 生成，故其解析 de Rham 复形同样为 $\mathbb C[1]$。但在无穷远 $t=1/x$，联络形式为 $dt/t^2$。亚纯换基的对数微分至多有一阶极点，所以不能消去二阶极点。该代数联络不满足定理的正则性假设。

</div>

<div data-mb-solution="ct-33-9-answer" data-mb-for="ct-33-9">

**答案 33.9.** de Rham 或 solution functor 的平移约定使 regular holonomic $D_X$-module 的标准 heart 被送入 perverse t-结构 heart；因此 heart 层得到 regular holonomic modules 与 $\operatorname{Perv}(X)$ 的等价。

</div>

<div data-mb-solution="ct-33-10-answer" data-mb-for="ct-33-10">

**答案 33.10.** 令 $g=f^{an}$。在本章的正则 holonomic 口径和 $\operatorname{DR}$ 归一化下，$f_+$ 对应 $Rg_*$，$f_{D,!}$ 对应 $Rg_!$，$f_D^!$ 对应 $g^!$，$f_D^*$ 对应 $g^{-1}$。若 $f$ 适当，则 $Rg_!\simeq Rg_*$，相应地 $f_{D,!}\simeq f_+$。

</div>

<div data-mb-solution="ct-33-11-answer" data-mb-for="ct-33-11">

**答案 33.11.** 光滑复代数簇的闭嵌入 $i:Z\hookrightarrow X$ 沿 $i_+$ 诱导正合等价，从底层准凝聚的 $D_Z$-模到支撑在 $Z$ 的底层准凝聚 $D_X$-模，并限制到相干模。对复流形使用相干版本。在有界正则 holonomic 范畴中，目标是各上同调模均支撑在 $Z$ 的全子范畴。

</div>

<div data-mb-solution="ct-33-12-answer" data-mb-for="ct-33-12">

**答案 33.12.** Recollement 中闭部分由支撑在闭子空间的对象给出。Kashiwara equivalence 正是 $D$-module 理论中把闭部分识别为 $Z$ 上 $D_Z$-modules 的定理。

</div>

<div data-mb-solution="ct-33-13-answer" data-mb-for="ct-33-13">

**答案 33.13.** 设 $\Phi:\mathcal C\simeq\mathcal D$，把
$$
\mathcal C_{\le0}=\Phi^{-1}(\mathcal D_{\le0}),\qquad
\mathcal C_{\ge0}=\Phi^{-1}(\mathcal D_{\ge0})
$$
作为定义。平移闭合、正交性和截断三角都由 $\mathcal D$ 侧通过 $\Phi$ 和准逆运输回来。因此这是一组 t-结构；heart 是两半交，故 $\Phi$ 限制为 heart 等价。

</div>

<div data-mb-solution="ct-33-14-answer" data-mb-for="ct-33-14">

**答案 33.14.** 若 $F\dashv G$，并用等价 $\Phi_X,\Phi_Y$ 共轭得到 $\widetilde F=\Phi_YF\Phi_X^{-1}$、$\widetilde G=\Phi_XG\Phi_Y^{-1}$，则
$$
\operatorname{Map}(\widetilde F A,B)
\simeq
\operatorname{Map}(F\Phi_X^{-1}A,\Phi_Y^{-1}B)
\simeq
\operatorname{Map}(\Phi_X^{-1}A,G\Phi_Y^{-1}B)
\simeq
\operatorname{Map}(A,\widetilde G B).
$$
所以 $\widetilde F\dashv\widetilde G$。定理 33.12 先给出实际几何函子之间的比较，再由这种等价运输比较两对伴随。

</div>

## 第三十四章

[返回章末练习](34_derived_algebraic_geometry_cotangent_complexes_and_spectral_stacks.md#练习)

<div data-mb-solution="ct-34-1-answer" data-mb-for="ct-34-1">

**答案 34.1.** 三种常用模型是单纯交换环、特征零基域上的非正上同调交换 dg 代数，以及连通 $E_\infty$ 环。前两种在特征零基域上可比较为等价的派生交换代数模型。连通 $E_\infty$ 环给出谱口径，在特征零基域上也可用交换 dg 代数比较。

</div>

<div data-mb-solution="ct-34-2-answer" data-mb-for="ct-34-2">

**答案 34.2.** Derived affine scheme 是 $\operatorname{Spec}A$，其中 $A$ 是 connective $E_\infty$-ring；$\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}$。

</div>

<div data-mb-solution="ct-34-3-answer" data-mb-for="ct-34-3">

**答案 34.3.** 普通环 $R$ 给出离散 $E_\infty$-ring $HR$。离散对象之间的映射空间退化为普通环同态集合，因此普通仿射概形全忠实嵌入派生仿射概形。

</div>

<div data-mb-solution="ct-34-4-answer" data-mb-for="ct-34-4">

**答案 34.4.** Prestack 是函子 $F:\operatorname{dAff}^{op}\to\mathcal S$。若它对给定拓扑的覆盖满足 hyperdescent，则称为 derived stack。

</div>

<div data-mb-solution="ct-34-5-answer" data-mb-for="ct-34-5">

**答案 34.5.** 因 $\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}$，
$$
\operatorname{Map}_{\operatorname{dAff}}(\operatorname{Spec}B,\operatorname{Spec}A)
\simeq
\operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,B).
$$

</div>

<div data-mb-solution="ct-34-6-answer" data-mb-for="ct-34-6">

**答案 34.6.** 对 $\operatorname{Spec}A$，
$$
\operatorname{QCoh}(\operatorname{Spec}A)=\operatorname{Mod}_A.
$$

</div>

<div data-mb-solution="ct-34-7-answer" data-mb-for="ct-34-7">

**答案 34.7.** 按定义，
$$
\operatorname{QCoh}(X)=\lim_{(\operatorname{Spec}A\to X)\in(\operatorname{dAff}_{/X})^{op}}\operatorname{Mod}_A.
$$
沿 $\operatorname{Spec}B\to\operatorname{Spec}A$ 的过渡函子为拉回 $-\otimes_AB$。

</div>

<div data-mb-solution="ct-34-8-answer" data-mb-for="ct-34-8">

**答案 34.8.** 若 $X=\operatorname{Spec}A$，恒等态射是 $\operatorname{dAff}_{/X}$ 的终对象，因而是极限指标 $(\operatorname{dAff}_{/X})^{op}$ 的初对象。故极限为 $\operatorname{Mod}_A$。

</div>

<div data-mb-solution="ct-34-9-answer" data-mb-for="ct-34-9">

**答案 34.9.** Cotangent complex $L_A$ 表示导子：
$$
\operatorname{Map}_{\operatorname{Mod}_A}(L_A,M)\simeq\operatorname{Der}(A,M).
$$
相对版本 $L_{B/A}$ 表示 $A$-线性导子。

</div>

<div data-mb-solution="ct-34-10-answer" data-mb-for="ct-34-10">

**答案 34.10.** 一个 $B$-线性导子对应一个 $A$-线性导子以及它限制到 $B$ 后与零导子的指定同伦。因此在零导子处有纤维序列
$$
\operatorname{Der}_B(C,M)\to\operatorname{Der}_A(C,M)\to\operatorname{Der}_A(B,M).
$$
用余切复形表示各项，对最后一项使用标量延拓伴随，再应用余纤维的泛性质和 Yoneda，得到
$$
C\otimes_BL_{B/A}\to L_{C/A}\to L_{C/B}.
$$
对 $k\to k[x]\to k$，有 $L_{k[x]/k}\simeq k[x]\,dx$ 和 $L_{k/k}=0$。传递三角是 $k\,dx\to0\to L_{k/k[x]}$，故 $L_{k/k[x]}\simeq k[1]$。

</div>

<div data-mb-solution="ct-34-11-answer" data-mb-for="ct-34-11">

**答案 34.11.** 测试代数是特征零域 $k$ 上带增广的连通 $E_\infty$-$k$ 代数，其 $\pi_0$ 为剩余域 $k$ 的局部 Artin 环，各同伦群的直和为有限维。形式模问题是 $F:\operatorname{Art}_k\to\mathcal S$，满足 $F(k)\simeq *$，并把 $A'\times_A B$ 的同伦拉回送到空间的同伦拉回，条件是两条到 $A$ 的箭头在 $\pi_0$ 上都满。

</div>

<div data-mb-solution="ct-34-12-answer" data-mb-for="ct-34-12">

**答案 34.12.** 在特征零域 $k$ 上，定义 34.16 的形式模问题组成的 $\infty$-范畴等价于在拟同构处局部化的 dg Lie $k$-代数范畴，允许无界复形。对应的 dg Lie 代数的底层复形是 $T_F[-1]$。

</div>

<div data-mb-solution="ct-34-13-answer" data-mb-for="ct-34-13">

**答案 34.13.** 对 $k$ 上的导出栈，沿 $k\oplus M\to k$ 提升 $x$ 的空间为 $X(k\oplus M)\to X(k)$ 在 $x$ 处的纤维，由 $\operatorname{Map}_k(x^*L_{X/k},M)$ 给出。若 $x^*L_{X/k}$ 完美，其对偶 $T_xX$ 满足 $\operatorname{Map}_k(x^*L_{X/k},M)\simeq\Omega^\infty(T_xX\otimes_k M)$。

</div>

<div data-mb-solution="ct-34-14-answer" data-mb-for="ct-34-14">

**答案 34.14.** $\operatorname{QCoh}$ 记录准凝聚复形的张量及逐仿射拉回。对章节中的有限型导出概形，$\operatorname{IndCoh}$ 是有界相干复形范畴的 Ind 完成，保留这些复形为紧对象，适合表达 ! 拉回和奇异支撑。光滑时相干复形皆完美，该完成与 $\operatorname{QCoh}$ 等价。

</div>

<div data-mb-solution="ct-34-15-answer" data-mb-for="ct-34-15">

**答案 34.15.** 对任意测试对象 $\operatorname{Spec}T$，
$$
\operatorname{Map}(\operatorname{Spec}T,\operatorname{Spec}(A\otimes_BC))
\simeq
\operatorname{Map}_{\operatorname{CAlg}}(A\otimes_BC,T).
$$
由推出泛性质，右侧等于
$$
\operatorname{Map}(A,T)\times_{\operatorname{Map}(B,T)}\operatorname{Map}(C,T),
$$
这正是到 $\operatorname{Spec}A\times_{\operatorname{Spec}B}\operatorname{Spec}C$ 的映射空间。由 Yoneda 得结论。

</div>

<div data-mb-solution="ct-34-16-answer" data-mb-for="ct-34-16">

**答案 34.16.** 由表示性
$$
\operatorname{Der}_A(B,M)\simeq\operatorname{Map}_{\operatorname{Mod}_B}(L_{B/A},M).
$$
若 $L_{B/A}=0$，所有映射空间可缩。反过来，若右侧对所有 $M$ 可缩，则 $L_{B/A}$ 和零对象表示同一函子；由 Yoneda，$L_{B/A}\simeq0$。

</div>

<div data-mb-solution="ct-34-17-answer" data-mb-for="ct-34-17">

**答案 34.17.** 设 $f:X\to Y$ 是 $k$ 上的态射，$y=f(x)$。把 $x$ 在平方零扩张上的提升与 $f$ 复合，给出 $y$ 的提升。由相对余切复形的表示性，这对应 $y^*L_{Y/k}\to x^*L_{X/k}$。两者完美时，在 $k$ 上取对偶给出切复形映射 $T_xX\to T_yY$。

</div>

## 第三十五章

[返回章末练习](35_barr_beck_lurie_monadicity_and_descent.md#练习)

<div data-mb-solution="ct-35-1-answer" data-mb-for="ct-35-1">

**答案 35.1.** Monad 是函子 $T:C\to C$ 连同单位 $\eta:\operatorname{id}\to T$ 和乘法 $\mu:T^2\to T$，满足结合律和单位律的同伦相干形式。

</div>

<div data-mb-solution="ct-35-2-answer" data-mb-for="ct-35-2">

**答案 35.2.** 伴随 $F:C\rightleftarrows D:G$ 产生 monad $GF$；单位来自伴随单位，乘法为 $GFGF\xrightarrow{G\varepsilon F}GF$。

</div>

<div data-mb-solution="ct-35-3-answer" data-mb-for="ct-35-3">

**答案 35.3.** Comparison functor $K:D\to\operatorname{Alg}_{GF}(C)$ 把 $Y$ 送到 $GY$，其 $GF$-作用为 $GFGY\xrightarrow{G\varepsilon_Y}GY$。

</div>

<div data-mb-solution="ct-35-4-answer" data-mb-for="ct-35-4">

**答案 35.4.** Split augmented simplicial object 是带额外退化或 contracting homotopy 的增广单纯对象，使其同伦相干地收缩到增广目标。

</div>

<div data-mb-solution="ct-35-5-answer" data-mb-for="ct-35-5">

**答案 35.5.** 由外部输入定理 35.7，分裂增广的目标 $X_{-1}$ 实现底层单纯对象的余极限，且任意函子保持该余极限。因此 $|X_\bullet|\simeq X_{-1}$。

</div>

<div data-mb-solution="ct-35-6-answer" data-mb-for="ct-35-6">

**答案 35.6.** 对 $F:C\rightleftarrows D:G$，比较函子 $D\to\operatorname{Alg}_{GF}(C)$ 为等价，当且仅当右伴随 $G$ 保守，且 $D$ 有全部 $G$-分裂单纯对象的几何实现，并且 $G$ 保持这些实现。

</div>

<div data-mb-solution="ct-35-7-answer" data-mb-for="ct-35-7">

**答案 35.7.** 若 $D\simeq\operatorname{Alg}_T(C)$，遗忘函子反映等价，因为 algebra morphism 是等价当且仅当其底层 $C$ 中态射是等价。

</div>

<div data-mb-solution="ct-35-8-answer" data-mb-for="ct-35-8">

**答案 35.8.** 自由-遗忘伴随 $A\otimes-:\mathbf{Sp}\rightleftarrows\operatorname{Mod}_A:U$ 的复合 monad 是 $A\otimes-$，其代数正是 $A$-modules。

</div>

<div data-mb-solution="ct-35-9-answer" data-mb-for="ct-35-9">

**答案 35.9.** Functor $F:C\to D$ comonadic，若 $C\to\operatorname{Coalg}_{FG}(D)$ 是等价，其中 $FG$ 是由伴随产生的 comonad。

</div>

<div data-mb-solution="ct-35-10-answer" data-mb-for="ct-35-10">

**答案 35.10.** Cech nerve $U_\bullet$ 是 $U\times_X\cdots\times_XU$ 组成的增广单纯对象。Descent data 是 $U_\bullet$ 上对象及其所有高阶 cocycle 相容。

</div>

<div data-mb-solution="ct-35-11-answer" data-mb-for="ct-35-11">

**答案 35.11.** 取 $p_1,p_2:U\times_XU\to U$ 为两个投影。命题 35.14 的 Beck–Chevalley 条件在这里给出 $f^*f_*\simeq p_{2,*}p_1^*$，所以 $M\to f^*f_*M$ 的伴随是 $p_2^*M\to p_1^*M$。对整个增广图形都有相应的右伴随 Beck–Chevalley 等价时，$f^*$ 的余单子性提供保守性与分裂全化条件，因而 $\mathcal D(X)\simeq\operatorname{Tot}\mathcal D(U_\bullet)$。

</div>

<div data-mb-solution="ct-35-12-answer" data-mb-for="ct-35-12">

**答案 35.12.** $k\times k$ 上的模由一对向量空间 $(M_0,M_1)$ 给出。二重张量的 $(i,j)$ 分量要求同构 $g_{ij}:M_i\to M_j$，三重张量要求 $g_{j\ell}g_{ij}=g_{i\ell}$。所以 $g_{ii}=\operatorname{id}$、$g_{10}=g_{01}^{-1}$，由此可取 $M_0$ 为下降后的模。态射须满足 $v_1g_{01}=g'_{01}v_0$，因而 $v_0$ 可任取且唯一决定 $v_1=g'_{01}v_0g_{01}^{-1}$。这给出对态射的恢复。

</div>

<div data-mb-solution="ct-35-13-answer" data-mb-for="ct-35-13">

**答案 35.13.** Comparison functor 把 $Y\in D$ 送为 $GY$，其 $GF$-代数结构由 $GFGY\xrightarrow{G\varepsilon_Y}GY$ 给出。遗忘函子只忘掉这个结构，保留底层对象 $GY$，所以 $U\circ K\simeq G$。

</div>

<div data-mb-solution="ct-35-14-answer" data-mb-for="ct-35-14">

**答案 35.14.** 若 $E:D'\simeq D$ 且 $G:D\to C$ monadic，则 $G\circ E$ 的左伴随是 $E^{-1}F$，产生的 monad 仍等价于 $GF$。Comparison functor $D'\to\operatorname{Alg}_{GF}(C)$ 是 $E$ 后接 $D\simeq\operatorname{Alg}_{GF}(C)$，因此是等价。

</div>

<div data-mb-solution="ct-35-15-answer" data-mb-for="ct-35-15">

**答案 35.15.** 恒等覆盖的 Cech nerve 是常值单纯对象 $X_\bullet=X$。应用系数系统后得到常值 cosimplicial 对象 $\mathcal D(X)$。常值 cosimplicial 对象的 totalization 是其常值项，所以 descent 等价为恒等。

</div>

## 第三十六章

[返回章末练习](36_tannaka_duality_affine_group_schemes_and_higher_reconstruction.md#练习)

<div data-mb-solution="ct-36-1-answer" data-mb-for="ct-36-1">

**答案 36.1.** Neutral Tannakian category 是刚性 $k$-线性阿贝尔对称幺半范畴 $\mathcal C$，配 faithful exact $k$-线性对称幺半 fiber functor $\omega:\mathcal C\to\operatorname{Vect}_k^{fd}$。

</div>

<div data-mb-solution="ct-36-2-answer" data-mb-for="ct-36-2">

**答案 36.2.** 张量自同构群函子为
$$
\operatorname{Aut}^{\otimes}(\omega)(R)=\operatorname{Aut}^{\otimes}(\omega_R),
$$
其中 $\omega_R$ 是标量扩张后的 fiber functor。

</div>

<div data-mb-solution="ct-36-3-answer" data-mb-for="ct-36-3">

**答案 36.3.** 经典 Tannaka duality 说 $G=\operatorname{Aut}^{\otimes}(\omega)$ 是仿射群概形，且
$$
\mathcal C\simeq\operatorname{Rep}_k^{fd}(G)
$$
作为对称幺半范畴。

</div>

<div data-mb-solution="ct-36-4-answer" data-mb-for="ct-36-4">

**答案 36.4.** 在 $\operatorname{Vect}_k$ 中取
$$
H_\omega=\int^{X\in\mathcal C}\omega(X)^\vee\otimes_k\omega(X).
$$
对于 $f:X\to Y$，关系是 $[\lambda,\omega(f)x]_Y=[\lambda\circ\omega(f),x]_X$。余乘法将 $[\lambda,x]_X$ 送到 $\sum_i[\lambda,x_i]_X\otimes[x_i^\vee,x]_X$，余单位为 $\lambda(x)$，其中 $(x_i)$ 与 $(x_i^\vee)$ 是对偶基。若 $\mathcal C$ 是 $G$ 的有限维表示，矩阵系数给出 $H_\omega\cong k[G]$。

</div>

<div data-mb-solution="ct-36-5-answer" data-mb-for="ct-36-5">

**答案 36.5.** 设 $u$ 是纤维函子的张量自然变换，满足 $u_{\mathbb 1}=1$。对评价态射的自然性给出 $\operatorname{ev}(u_{X^\vee}\otimes u_X)=\operatorname{ev}$，对余评价则给出 $(u_X\otimes u_{X^\vee})\operatorname{coev}=\operatorname{coev}$。两式借助三角恒等式分别给出 $u_{X^\vee}$ 的转置是 $u_X$ 的左逆和右逆。

对 $\mathbb G_m$，写余作用 $\rho(v)=\sum_n v_n\otimes t^n$。余结合与余单位给出 $\rho(v_n)=v_n\otimes t^n$、$v=\sum_n v_n$。设 $u$ 对权 $n$ 的一维表示乘以 $r_n\in R^\times$。对每个权 $n$ 的向量考虑从该一维表示发出的映射，自然性迫使 $u$ 在整个权 $n$ 部分乘以 $r_n$。张量律要求 $r_{m+n}=r_mr_n$ 且 $r_0=1$，故 $r_n=r_1^n$。任意 $r_1\in R^\times$ 都定义这样的张量自同构，复合对应乘法，故自同构群为 $R^\times$。

</div>

<div data-mb-solution="ct-36-6-answer" data-mb-for="ct-36-6">

**答案 36.6.** 自然映射为
$$
X(A)\longrightarrow
\operatorname{Fun}^{L,\otimes}(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq,\qquad x\longmapsto x^*.
$$
右侧是保小余极限的对称幺半函子组成的最大子群胚，保留张量自然等价和更高同伦。定理 36.10 用保持连通及伪相干对象的函子给出自然映射的本质像。

</div>

<div data-mb-solution="ct-36-7-answer" data-mb-for="ct-36-7">

**答案 36.7.** 保小余极限的强对称幺半函子 $\operatorname{Mod}_R\to\operatorname{Mod}_A$ 识别两个单位，并在它们的自同态谱上诱导 $E_\infty$-环映射 $R\to A$。反过来，每个这样的环映射给出 $-\otimes_R A$。谱模范畴的对称幺半泛性质表明这两个构造在映射空间层面互逆，即
$$
\operatorname{Map}_{\operatorname{CAlg}}(R,A)\simeq
\operatorname{Fun}^{L,\otimes}(\operatorname{Mod}_R,\operatorname{Mod}_A)^\simeq.
$$

</div>

<div data-mb-solution="ct-36-8-answer" data-mb-for="ct-36-8">

**答案 36.8.** 设 $A\to B$ 忠实平坦，写 $B^n=B^{\otimes_A(n+1)}$。$\operatorname{Mod}_A\simeq\lim_{[n]\in\Delta}\operatorname{Mod}_{B^n}$ 给出目标模范畴的下降。于是从固定源 $\operatorname{QCoh}(X)$ 出发的保余极限张量函子可以按底变后的目标 $\operatorname{Mod}_{B^n}$ 粘合。使用 Tannaka 比较时，还要核对所采用的张量函子子空间满足相应的下降条件。点的一侧由 $X$ 的栈条件提供同一覆盖上的粘合。

</div>

<div data-mb-solution="ct-36-9-answer" data-mb-for="ct-36-9">

**答案 36.9.** $BG(A)$ 是 $\operatorname{Spec}A$ 上 fpqc 局部平凡的右 $G$-torsors 的群胚，在相应谱设定中取空间。平凡右 torsor 给出基点。

</div>

<div data-mb-solution="ct-36-10-answer" data-mb-for="ct-36-10">

**答案 36.10.** 平坦仿射群概形 $G$ 的基点 $\operatorname{Spec}k\to BG$ 是 fpqc 覆盖，其 Čech 神经第 $n$ 层为 $G^n$。对准凝聚复形作全化得到带相干 $k[G]$ 余作用的 $k$-模复形，记作 $\operatorname{Rep}(G)$。经典有限维表示是标准 heart 中的可对偶对象。

当 $k=\mathbb F_2$、$G=C_2$ 时，该相干作用范畴是 $D(k[C_2])$。令 $\epsilon=g-1$，则 $k[C_2]=k[\epsilon]/(\epsilon^2)$。用自由模 $k[C_2]$ 与各级乘 $\epsilon$ 的微分取得平凡模 $k$ 的自由分解，因为乘 $\epsilon$ 的核与像都是 $(\epsilon)$。应用 $\operatorname{Hom}_{k[C_2]}(-,k)$ 后所有微分为零，故 $\operatorname{Ext}^n(k,k)\cong k$ 对每个 $n\ge0$ 成立。若 $k$ 紧，则它是有界有限投射复形的收缩子，充分高次的 Ext 应消失。因此平凡表示不紧。它是张量单位，因而可对偶。

</div>

<div data-mb-solution="ct-36-11-answer" data-mb-for="ct-36-11">

**答案 36.11.** 对经典仿射群概形，沿基点忘掉余作用的函子保守且 $t$-正合，并检测复形集中于零次。于是和基点拉回相容的张量等价识别标准 heart，再限制到其中的可对偶对象得到有限维表示范畴及其纤维函子。对它应用 36.3 的经典 Tannaka 重构，即得 $G\simeq\operatorname{Aut}^{\otimes}(\omega)$. 若谱分类栈还满足 36.10，则可直接利用该等价在平凡 torsor 处取环路空间，见命题 36.19。

</div>

<div data-mb-solution="ct-36-12-answer" data-mb-for="ct-36-12">

**答案 36.12.** 令 $\Phi:\operatorname{QCoh}(X)\simeq\operatorname{QCoh}(Y)$ 及其逆都保持连通和伪相干对象。对每个连通环谱 $A$，预合成 $\Phi$ 给出等价
$$
\operatorname{Fun}^{L,\otimes}_{cn,pc}(\operatorname{QCoh}(Y),\operatorname{Mod}_A)^\simeq
\simeq
\operatorname{Fun}^{L,\otimes}_{cn,pc}(\operatorname{QCoh}(X),\operatorname{Mod}_A)^\simeq.
$$
在定理 36.10 的几何假设下，两侧分别为 $Y(A)$ 与 $X(A)$。所得等价随 $A$ 自然，故 Yoneda 给出 $X\simeq Y$。

</div>

<div data-mb-solution="ct-36-13-answer" data-mb-for="ct-36-13">

**答案 36.13.** 对点 $x:\operatorname{Spec}A\to X$，复合
$$
\operatorname{QCoh}(Y)\xrightarrow{f^*}\operatorname{QCoh}(X)\xrightarrow{x^*}\operatorname{Mod}_A
$$
是 $f\circ x$ 对应的 pullback。高阶 Tannaka 说明这些张量函子恢复所有 $A$-点，因此 $f^*$ 决定 $f$。

</div>

## 第三十七章

[返回章末练习](37_tensor_triangular_geometry_balmer_spectra_and_support.md#练习)

<div data-mb-solution="ct-37-1-answer" data-mb-for="ct-37-1">

**答案 37.1.** tt-category 是本质小幂等完备三角范畴，配有精确对称幺半结构 $\otimes$，且张量对每个变量保持三角。

</div>

<div data-mb-solution="ct-37-2-answer" data-mb-for="ct-37-2">

**答案 37.2.** Thick tensor ideal 是 thick subcategory $I\subseteq T$，满足若 $x\in I$ 且 $t\in T$，则 $x\otimes t\in I$。

</div>

<div data-mb-solution="ct-37-3-answer" data-mb-for="ct-37-3">

**答案 37.3.** 取所有包含给定对象族的 thick tensor ideals 的交。交仍对三角、直和项和张量封闭，因此是最小 thick tensor ideal。

</div>

<div data-mb-solution="ct-37-4-answer" data-mb-for="ct-37-4">

**答案 37.4.** Proper thick tensor ideal $\mathfrak p$ prime，若 $x\otimes y\in\mathfrak p$ 蕴含 $x\in\mathfrak p$ 或 $y\in\mathfrak p$。

</div>

<div data-mb-solution="ct-37-5-answer" data-mb-for="ct-37-5">

**答案 37.5.** $\operatorname{Spc}(T)$ 是 prime thick tensor ideals 的集合。对象 $x$ 的支撑为
$$
\operatorname{supp}(x)=\{\mathfrak p\mid x\notin\mathfrak p\}.
$$

</div>

<div data-mb-solution="ct-37-6-answer" data-mb-for="ct-37-6">

**答案 37.6.** 对 prime $\mathfrak p$，$x\otimes y\notin\mathfrak p$ 当且仅当 $x\notin\mathfrak p$ 且 $y\notin\mathfrak p$。因此
$$
\operatorname{supp}(x\otimes y)=\operatorname{supp}(x)\cap\operatorname{supp}(y).
$$

</div>

<div data-mb-solution="ct-37-7-answer" data-mb-for="ct-37-7">

**答案 37.7.** Thomason subset 是 quasi-compact open subsets 的补的并。Spectral/noetherian 情形中它与常见 specialization-closed 条件相容。

</div>

<div data-mb-solution="ct-37-8-answer" data-mb-for="ct-37-8">

**答案 37.8.** Balmer 分类定理将 tt-范畴中的根厚张量理想与 $\operatorname{Spc}(T)$ 的 Thomason 子集对应。正向将 $I$ 送到 $\bigcup_{x\in I}\operatorname{supp}(x)$，反向取所有支撑包含在给定 Thomason 子集中的对象。

</div>

<div data-mb-solution="ct-37-9-answer" data-mb-for="ct-37-9">

**答案 37.9.** 对交换环 $R$，
$$
\operatorname{Spc}(\operatorname{Perf}(R))\cong\operatorname{Spec}R.
$$
Perfect complex 的支撑对应局部化后非零的素理想集合。

</div>

<div data-mb-solution="ct-37-10-answer" data-mb-for="ct-37-10">

**答案 37.10.** 若所有 $P_\mathfrak p\simeq0$，则由局部化的正合性，每个上同调模在所有素理想处的局部化为零。若其中某个模含有非零元，该元在包含其零化理想的素理想处仍非零，矛盾。因此每个上同调模为零，故 $P\simeq0$。

</div>

<div data-mb-solution="ct-37-11-answer" data-mb-for="ct-37-11">

**答案 37.11.** 有限 $p$-local spectra 的 thick tensor ideals 由 chromatic type 分类；Balmer primes 与高度层相联系，反映 Morava $K(n)$ 的检测层级。

</div>

<div data-mb-solution="ct-37-12-answer" data-mb-for="ct-37-12">

**答案 37.12.** 若 $I$ 是 tensor ideal，商中被倒置的态射张量任意对象后仍被倒置。因此张量由 Verdier quotient 泛性质下降到 $T/I$。

</div>

<div data-mb-solution="ct-37-13-answer" data-mb-for="ct-37-13">

**答案 37.13.** 若 prime $\mathfrak p$ 不在 $\operatorname{supp}(x)\cup\operatorname{supp}(z)$ 中，则 $x,z\in\mathfrak p$。因为 $\mathfrak p$ 是 triangulated subcategory，三角中两项在 $\mathfrak p$ 蕴含第三项 $y$ 也在 $\mathfrak p$。故 $\mathfrak p\notin\operatorname{supp}(y)$。

</div>

<div data-mb-solution="ct-37-14-answer" data-mb-for="ct-37-14">

**答案 37.14.** 由张量支撑公式，
$$
\operatorname{supp}(x^{\otimes n})
=\operatorname{supp}(x)\cap\cdots\cap\operatorname{supp}(x)
=\operatorname{supp}(x).
$$

</div>

<div data-mb-solution="ct-37-15-answer" data-mb-for="ct-37-15">

**答案 37.15.** 设 $\mathfrak q\in\operatorname{Spc}(T')$。原像 $F^{-1}(\mathfrak q)$ 对三角、直和项和任意张量因子封闭。这里 $F(\mathbb1)\simeq\mathbb1'$ 保证原像排除单位，因而是真理想。积落入原像时，张量相容性与 $\mathfrak q$ 的素性迫使至少一个因子落入原像。对基本开集 $U_T(x)=\operatorname{supp}_T(x)^c$，其逆像为 $U_{T'}(F(x))$，故所得映射连续。零函子把单位送到零对象，使素零理想的原像成为整个范畴，失败发生在真理想条件。

</div>

## 第三十八章

[返回章末练习](38_topological_hochschild_homology_cyclotomic_trace_and_tc.md#练习)

<div data-mb-solution="ct-38-1-answer" data-mb-for="ct-38-1">

**答案 38.1.** $THH(C)$ 是小稳定幂等完备 $\infty$-范畴 $C$ 的谱值 Hochschild trace，即 Morita $(\infty,2)$-范畴中恒等 bimodule 的 trace。

</div>

<div data-mb-solution="ct-38-2-answer" data-mb-for="ct-38-2">

**答案 38.2.** 对 $E_1$-ring $R$，cyclic bar construction 为 $[n]\mapsto R^{\otimes(n+1)}$，几何实现给出 $THH(R)$。

</div>

<div data-mb-solution="ct-38-3-answer" data-mb-for="ct-38-3">

**答案 38.3.** Morita equivalence 识别双模理论和恒等 bimodule，因此识别恒等 bimodule 的 trace，故 $THH$ Morita invariant。

</div>

<div data-mb-solution="ct-38-4-answer" data-mb-for="ct-38-4">

**答案 38.4.** Cyclic bar construction 有循环对称性；这些循环算子组合成 $S^1$-作用。因此 $THH$ 自然是带圆作用的谱。

</div>

<div data-mb-solution="ct-38-5-answer" data-mb-for="ct-38-5">

**答案 38.5.** 对每个素数 $p$，Frobenius 的方向为 $\varphi_p:X\to X^{tC_p}$。靶是有限群范数 $\operatorname{Nm}:X_{hC_p}\to X^{hC_p}$ 的余纤维，带有剩余的 $\mathbb T/C_p$ 作用。沿 $[z]\mapsto z^p$ 的逆 $\mathbb T\xrightarrow{\sim}\mathbb T/C_p$ 拉回靶的作用，$\varphi_p$ 对这样识别后的圆作用等变。

</div>

<div data-mb-solution="ct-38-6-answer" data-mb-for="ct-38-6">

**答案 38.6.** $THH(C)$ 不仅有圆作用，还自然带 Frobenius/Tate 型 cyclotomic 结构，因此提升为 cyclotomic spectrum。

</div>

<div data-mb-solution="ct-38-7-answer" data-mb-for="ct-38-7">

**答案 38.7.** 整系数公式为
$$
TC(X)\simeq\operatorname{fib}\left(
X^{h\mathbb T}\xrightarrow{(\varphi_p^{h\mathbb T}-\operatorname{can}_p)_p}
\prod_{p\text{ prime}}(X^{tC_p})^{h(\mathbb T/C_p)}
\right).
$$
$\operatorname{can}_p$ 由 $X^{h\mathbb T}\simeq (X^{hC_p})^{h(\mathbb T/C_p)}$ 和 $X^{hC_p}\to X^{tC_p}$ 诱导。若底层谱下有界，则 $TC(X)^\wedge_p$ 是 $TC^-(X)^\wedge_p\to TP(X)^\wedge_p$ 上这两个比较映射之差的纤维。

</div>

<div data-mb-solution="ct-38-8-answer" data-mb-for="ct-38-8">

**答案 38.8.** $TC$ 是 cyclotomic spectra 上的函子；若 $X\simeq Y$ 为 cyclotomic 等价，则应用 $TC$ 得 $TC(X)\simeq TC(Y)$。

</div>

<div data-mb-solution="ct-38-9-answer" data-mb-for="ct-38-9">

**答案 38.9.** Cyclotomic trace 是自然变换
$$
\operatorname{tr}_{cycl}:K(C)\to TC(C).
$$

</div>

<div data-mb-solution="ct-38-10-answer" data-mb-for="ct-38-10">

**答案 38.10.** Dennis trace $K(C)\to THH(C)$ 是 cyclotomic trace $K(C)\to TC(C)$ 后接 $TC(C)\to THH(C)^{h\mathbb T}\to THH(C)$ 的复合。

</div>

<div data-mb-solution="ct-38-11-answer" data-mb-for="ct-38-11">

**答案 38.11.** 对连通 $E_1$-环谱的映射 $A\to B$，若 $\pi_0A\to\pi_0B$ 满射且核幂零，则 cyclotomic trace 在相对连通 $K$-理论与相对 $TC$ 之间给出整系数等价
$$
\operatorname{fib}(K(A)\to K(B))\simeq\operatorname{fib}(TC(A)\to TC(B)).
$$
在每个素数处取完成后仍为等价。

</div>

<div data-mb-solution="ct-38-12-answer" data-mb-for="ct-38-12">

**答案 38.12.** Cyclotomic trace 把 $K$-理论与 cyclotomic $THH$ 构造的 $TC$ 联系起来。圆作用、Tate 构造和 Frobenius 提供求 $TC$ 的方法。满足定理 38.15 的条件时，可用相对 $TC$ 计算相对连通 $K$-理论。

</div>

<div data-mb-solution="ct-38-13-answer" data-mb-for="ct-38-13">

**答案 38.13.** 对 exact functor $C\to D$，
$$
K(C,D)=\operatorname{fib}(K(C)\to K(D)),\qquad
TC(C,D)=\operatorname{fib}(TC(C)\to TC(D)).
$$

</div>

<div data-mb-solution="ct-38-14-answer" data-mb-for="ct-38-14">

**答案 38.14.** 自然变换 $K\to TC$ 给出交换方块
$$
\begin{array}{c}
K(C)\to K(D)\\
\downarrow\quad\downarrow\\
TC(C)\to TC(D).
\end{array}
$$
稳定范畴中交换方块诱导纤维之间的映射，因此得到 $K(C,D)\to TC(C,D)$。

</div>

<div data-mb-solution="ct-38-15-answer" data-mb-for="ct-38-15">

**答案 38.15.** $THH$ localizing，故 exact sequence $A\to B\to C$ 给出纤维序列
$$
THH(A)\to THH(B)\to THH(C).
$$
若 $THH(A)=0$，则 $THH(B)\to THH(C)$ 的纤维为零，故为等价。

</div>

## 第三十九章

[返回章末练习](39_goodwillie_calculus_excisive_functors_and_derivatives.md#练习)

<div data-mb-solution="ct-39-1-answer" data-mb-for="ct-39-1">

**答案 39.1.** Reduced functor 是满足 $F(0)\simeq0$ 的函子。

</div>

<div data-mb-solution="ct-39-2-answer" data-mb-for="ct-39-2">

**答案 39.2.** $1$-excisive functor 把 homotopy pushout squares 送到 homotopy pullback squares。

</div>

<div data-mb-solution="ct-39-3-answer" data-mb-for="ct-39-3">

**答案 39.3.** $1$-excisive 要把推出方块送到拉回方块。$F$ 保持推出，而在稳定目标中推出方块也是拉回方块，所以条件成立。

</div>

<div data-mb-solution="ct-39-4-answer" data-mb-for="ct-39-4">

**答案 39.4.** $F$ 为 $n$-excisive，若它把 strongly homotopy cocartesian $(n+1)$-cubes 送到 homotopy cartesian $(n+1)$-cubes。

</div>

<div data-mb-solution="ct-39-5-answer" data-mb-for="ct-39-5">

**答案 39.5.** $P_nF$ 是从 $F$ 到 $n$-excisive functor 的 universal approximation：任意 $F\to G$ 且 $G$ 为 $n$-excisive，唯一因子化经 $P_nF$。

</div>

<div data-mb-solution="ct-39-6-answer" data-mb-for="ct-39-6">

**答案 39.6.** Goodwillie tower 是 $\cdots\to P_nF\to P_{n-1}F\to\cdots$。第 $n$ 层为
$$
D_nF=\operatorname{fib}(P_nF\to P_{n-1}F).
$$

</div>

<div data-mb-solution="ct-39-7-answer" data-mb-for="ct-39-7">

**答案 39.7.** $n$-homogeneous functor 是 $n$-excisive 且 $P_{n-1}F\simeq0$ 的函子。

</div>

<div data-mb-solution="ct-39-8-answer" data-mb-for="ct-39-8">

**答案 39.8.** 对 reduced $F$，
$$
\operatorname{cr}_2F(X,Y)=\operatorname{fib}(F(X\vee Y)\to F(X)\times F(Y)).
$$

</div>

<div data-mb-solution="ct-39-9-answer" data-mb-for="ct-39-9">

**答案 39.9.** 在带基点空间中，考虑楔和的两个投影给出的方块
$$
\begin{array}{ccc}
X\vee Y &\longrightarrow& X\\
\downarrow && \downarrow\\
Y &\longrightarrow& 0 .
\end{array}
$$
上方箭头将 $Y$ 压到基点，左侧箭头将 $X$ 压到基点。两条投影的同伦推出为 $0$，因为对任意测试空间，两类映射限制到 $X\vee Y$ 后的同伦拉回是两个基点映射空间上各自的恒等映射与基点映射的拉回，因而可缩。将方块交给 $1$-excisive 的 $F$，并用 $F(0)\simeq 0$，得到比较 $F(X\vee Y)\to F(X)\times F(Y)$ 为等价。二重 cross-effect 是这个比较的纤维，故为零。

</div>

<div data-mb-solution="ct-39-10-answer" data-mb-for="ct-39-10">

**答案 39.10.** $\operatorname{cr}_nF$ 由所有子集楔和形成的立方图全纤维定义。置换变量置换该立方图，因此给出自然 $\Sigma_n$-作用。

</div>

<div data-mb-solution="ct-39-11-answer" data-mb-for="ct-39-11">

**答案 39.11.** 对从带基点空间到谱的约化、保持滤过余极限的函子，
$$
D_nF(X)\simeq\bigl(\partial_nF\wedge(\Sigma^\infty X)^{\wedge n}\bigr)_{h\Sigma_n}.
$$
若目标为带基点空间，就在右侧再取 $\Omega^\infty$。对称群同时作用于导数和各 smash 因子。

</div>

<div data-mb-solution="ct-39-12-answer" data-mb-for="ct-39-12">

**答案 39.12.** 设 $G:\mathcal B\to\mathcal C$、$F:\mathcal C\to\mathcal D$ 均约化，外层 $F$ 保持滤过余极限，三类范畴均取带基点空间或谱。链式法则为
$$
\partial_*(F\circ G)\simeq B(\partial_*F,\partial_*\operatorname{id}_{\mathcal C},\partial_*G).
$$
相对 bar 使用外层导数的右模结构与内层导数的左模结构。中间范畴为谱时，恒等函子的导数 operad 是复合积的单位，右侧简化为普通复合积 $\partial_*F\circ\partial_*G$。

</div>

<div data-mb-solution="ct-39-13-answer" data-mb-for="ct-39-13">

**答案 39.13.** Tower 在 $X$ 处收敛，若
$$
F(X)\to\lim_nP_nF(X)
$$
为等价。

</div>

## 第四十章

[返回章末练习](40_motivic_homotopy_a1_localization_and_six_operations.md#练习)

<div data-mb-solution="ct-40-1-answer" data-mb-for="ct-40-1">

**答案 40.1.** 取拟紧拟分离基概形 $S$，$\operatorname{Sm}_S$ 是 $S$ 上光滑有限表现概形的范畴，空间值预层范畴为
$$
\mathcal P(\operatorname{Sm}_S)=\operatorname{Fun}(\operatorname{Sm}_S^{op},\mathcal S).
$$

</div>

<div data-mb-solution="ct-40-2-answer" data-mb-for="ct-40-2">

**答案 40.2.** Nisnevich sheaves of spaces 是 $\operatorname{Sm}_S$ 上对 Nisnevich 覆盖满足下降的 space-valued sheaves。

</div>

<div data-mb-solution="ct-40-3-answer" data-mb-for="ct-40-3">

**答案 40.3.** Motivic spaces $\mathbf H(S)$ 是 Nisnevich sheaves of spaces 关于所有 $X\times\mathbb A^1\to X$ 的 accessible localization。

</div>

<div data-mb-solution="ct-40-4-answer" data-mb-for="ct-40-4">

**答案 40.4.** 预层范畴 presentable；Nisnevich sheaf 化是 accessible localization；再作 $\mathbb A^1$ accessible localization 仍 presentable。因此 $\mathbf H(S)$ presentable。

</div>

<div data-mb-solution="ct-40-5-answer" data-mb-for="ct-40-5">

**答案 40.5.** $F$ 为 $\mathbb A^1$-invariant，若对所有 $X$，
$$
F(X)\simeq F(X\times\mathbb A^1).
$$

</div>

<div data-mb-solution="ct-40-6-answer" data-mb-for="ct-40-6">

**答案 40.6.** 局部对象对 $X\times\mathbb A^1\to X$ 取映射空间为等价。由 Yoneda，这等价于 $F(X)\simeq F(X\times\mathbb A^1)$。

</div>

<div data-mb-solution="ct-40-7-answer" data-mb-for="ct-40-7">

**答案 40.7.** 在带基点的 motivic spaces 中，$T=\operatorname{cofib}((\mathbb A^1_S\setminus0)_+\to(\mathbb A^1_S)_+)$，其中 $(-)_+$ 是另加基点。仿射直线在 $\mathbb A^1$-局部化后可缩，余纤维是 $\mathbb G_m$ 的非约化悬挂。压去经单位点连接两个顶点的路径，得到 $T\simeq S^1\wedge(\mathbb G_m,1)$。

</div>

<div data-mb-solution="ct-40-8-answer" data-mb-for="ct-40-8">

**答案 40.8.** Stable motivic homotopy category 是
$$
\mathbf{SH}(S)=\operatorname{Sp}_T(\mathbf H_*(S)).
$$

</div>

<div data-mb-solution="ct-40-9-answer" data-mb-for="ct-40-9">

**答案 40.9.** 将 $X\mapsto X(\mathbb C)$ 的同伦型沿 Yoneda 作余极限延拓。复点上的 Nisnevich 覆盖局部有截面，故这一步尊重下降。$\mathbb A^1$ 投影实现为带可缩因子的投影，故函子经过 motivic 局部化。复点保持有限积，所以带基点的实现保持 smash product，并将 $T$ 送到 $S^2$。加上谱的悬挂谱函子后，该图像可逆，稳定化的泛性质给出 $\mathbf{SH}(\mathbb C)\to\mathbf{Sp}$。

</div>

<div data-mb-solution="ct-40-10-answer" data-mb-for="ct-40-10">

**答案 40.10.** 在 Noetherian 有限维基概形的口径下，任意态射 $f$ 有 $f^*\dashv f_*$，分离有限型的 $f$ 另有 $f_!\dashv f^!$。连同张量积与内部 Hom，这六项操作满足开闭局部化、$f_!$ 的拉回基变换及投影公式。适当 $f$ 有 $f_!\simeq f_*$，故得到适当直像的基变换。光滑且分离有限型的 $f$ 有 $f^!\simeq\Sigma^{T_f}f^*$。

</div>

<div data-mb-solution="ct-40-11-answer" data-mb-for="ct-40-11">

**答案 40.11.** 对开闭分解 $j:U\hookrightarrow X$、$i:Z\hookrightarrow X$，
$$
j_!j^*E\to E\to i_*i^*E
$$
是 motivic localization triangle。

</div>

<div data-mb-solution="ct-40-12-answer" data-mb-for="ct-40-12">

**答案 40.12.** 对有限 Krull 维的 Noetherian 基底 $S$，若 $Z\hookrightarrow X$ 是光滑 $S$-概形之间的闭嵌入，则向法丛的形变给出 $X/(X\setminus Z)\simeq\operatorname{Th}(N_{Z/X})$。

令 $U=\mathbb A^1_S\setminus0$。两个开集 $U\times_S\mathbb A^1_S$、$\mathbb A^1_S\times_SU$ 覆盖 $\mathbb A^2_S\setminus0$，交集为 $U\times_SU$。开集并在 Nisnevich 层中是沿交集的推出。因为带基点的 smash product 分别保持余极限，两个方向先后压去 $U$ 的余纤维是
$$
\mathbb A^2_S/(\mathbb A^2_S\setminus0)\simeq
\bigl(\mathbb A^1_S/U\bigr)\wedge\bigl(\mathbb A^1_S/U\bigr)=T\wedge T.
$$
复 Betti 实现把 $T$ 送到 $S^2$，故把这个商送到 $S^4$。

</div>

<div data-mb-solution="ct-40-13-answer" data-mb-for="ct-40-13">

**答案 40.13.** 零向量丛总空间为 $X$，补为空，所以
$$
\operatorname{Th}(0_X)=X/\varnothing\simeq X_+.
$$

</div>

<div data-mb-solution="ct-40-14-answer" data-mb-for="ct-40-14">

**答案 40.14.** 若 $\mathcal G$ 是 compact generators，则 $X=0$ 当且仅当
$$
\operatorname{Map}(\Sigma^mG,X)\simeq *
$$
对所有 $G\in\mathcal G$ 和 $m\in\mathbb Z$ 成立。因为与 $X$ 正交的对象形成 localizing subcategory，若它包含所有生成子就包含整个范畴；于是 $X$ 与自身正交，恒等态射为零。态射是否为等价可对其纤维应用同一判别。Realization functor 是否保守是额外信息，不能仅由 compact generation 推出。

</div>

## 第四十一章

[返回章末练习](41_categorical_logic_dependent_type_theory_and_univalence.md#练习)

<div data-mb-solution="ct-41-1-answer" data-mb-for="ct-41-1">

**答案 41.1.** $\operatorname{Sub}_{\mathcal C}(X)$ 是所有单态 $U\hookrightarrow X$ 的同构类，按因子化排序。

</div>

<div data-mb-solution="ct-41-2-answer" data-mb-for="ct-41-2">

**答案 41.2.** 态射 $f:X\to Y$ 把子对象 $V\hookrightarrow Y$ 拉回为 $f^*V\hookrightarrow X$。恒等态射的拉回为恒等，复合态射的拉回由 pullback 粘合性质等于迭代拉回，所以得到反变函子。

</div>

<div data-mb-solution="ct-41-3-answer" data-mb-for="ct-41-3">

**答案 41.3.** Regular category 是有有限极限、每个态射有 image factorization，且 regular epimorphisms 在 pullback 下稳定的范畴。

</div>

<div data-mb-solution="ct-41-4-answer" data-mb-for="ct-41-4">

**答案 41.4.** 对投影 $\pi$，每个 $x$ 的截面纤维记作 $S_x$。此例 $S_0=\{a,b\}$、$S_1=\{b\}$，故 $\exists_\pi(S)=\{0,1\}$，因为两纤维均非空。$\forall_\pi(S)=\{0\}$，因为只有在 $0$ 上取到了整个原纤维。依赖和 $\Sigma_\pi(S)$ 保留纤维里的具体见证，所以在 $0,1$ 上的纤维分别有 $2,1$ 个元素。

</div>

<div data-mb-solution="ct-41-5-answer" data-mb-for="ct-41-5">

**答案 41.5.** Cartesian closed category 是有有限积且每个 $-\times A$ 有右伴随 $(-)^A$ 的范畴。

</div>

<div data-mb-solution="ct-41-6-answer" data-mb-for="ct-41-6">

**答案 41.6.** Heyting implication $P\Rightarrow Q$ 由伴随条件
$$
R\le(P\Rightarrow Q)\Longleftrightarrow R\wedge P\le Q
$$
刻画。

</div>

<div data-mb-solution="ct-41-7-answer" data-mb-for="ct-41-7">

**答案 41.7.** Locally Cartesian closed category 是有有限极限且每个 slice $\mathcal C/X$ 都 Cartesian closed 的范畴。

</div>

<div data-mb-solution="ct-41-8-answer" data-mb-for="ct-41-8">

**答案 41.8.** $\Sigma_f(U\to X)=U\to X\xrightarrow fY$。Slice 态射 $\Sigma_fU\to V$ 等价于 $U\to X\times_YV$，故 $\Sigma_f\dashv f^*$。

</div>

<div data-mb-solution="ct-41-9-answer" data-mb-for="ct-41-9">

**答案 41.9.** $\Pi_f$ 是 $f^*$ 的右伴随；在类型论中它把 $X$ 上依赖于 $f$ 的族送到 $Y$ 上的依赖函数类型。

</div>

<div data-mb-solution="ct-41-10-answer" data-mb-for="ct-41-10">

**答案 41.10.** Comprehension category 是 fibration $p:\mathcal T\to\mathcal C$ 配到箭头范畴的 comprehension 函子，解释上下文、类型和上下文扩张。

</div>

<div data-mb-solution="ct-41-11-answer" data-mb-for="ct-41-11">

**答案 41.11.** 类型 $A$ 在上下文 $\Gamma$ 中给出投影 $\Gamma.A\to\Gamma$；项就是选择每个上下文元素上的一个元素，即 section $\Gamma\to\Gamma.A$。

</div>

<div data-mb-solution="ct-41-12-answer" data-mb-for="ct-41-12">

**答案 41.12.** 在类型的群胚语义中，$x$ 与 $y$ 的恒等证据是从 $x$ 到 $y$ 的可逆箭头。路径对象是箭头群胚，映到端点对；箭头群胚里的态射是两条竖边可逆的交换方块。恒等箭头给出群胚到箭头群胚的嵌入，其与端点映射的复合是对角态射。

</div>

<div data-mb-solution="ct-41-13-answer" data-mb-for="ct-41-13">

**答案 41.13.** 单价宇宙是一个分类指定小类型的纤维化。对同一语境中的任意两个类型，沿宇宙中路径作运输所得的典范映射 $\operatorname{idtoequiv}:\operatorname{Id}_{\mathcal U}(A,B)\to\operatorname{Equiv}(A,B)$ 必须给出等价。

</div>

<div data-mb-solution="ct-41-14-answer" data-mb-for="ct-41-14">

**答案 41.14.** 几何态射的逆像 $f^*$ 保持有限极限和小余极限，因此保持解释原子等式与合取的拉回和有限交。它保持单态射，也保持正则满态射，因为后者是其核偶的余等化子。因此它保留像分解。存在量词由沿投影取像给出，析取由子对象的不交并到原对象的像给出。对式子的构造归纳便得几何解释与 $f^*$ 相容，相继式的包含关系也随之保持。

</div>

## 第四十二章

[返回章末练习](42_factorization_homology_en_algebras_and_nonabelian_poincare_duality.md#练习)

<div data-mb-solution="ct-42-1-answer" data-mb-for="ct-42-1">

**答案 42.1.** $\operatorname{Disk}_n$ 以有限个标准 framed $\mathbb R^n$ 的不交并为对象。态射为光滑开嵌入和 framing 的相容同伦，张量为不交并。

</div>

<div data-mb-solution="ct-42-2-answer" data-mb-for="ct-42-2">

**答案 42.2.** $E_n$-代数是对称幺半函子 $A:\operatorname{Disk}_n\to C$。

</div>

<div data-mb-solution="ct-42-3-answer" data-mb-for="ct-42-3">

**答案 42.3.** 因为 $A$ 对称幺半，
$$
A\left(\bigsqcup_I\mathbb R^n\right)\simeq\bigotimes_I A(\mathbb R^n).
$$

</div>

<div data-mb-solution="ct-42-4-answer" data-mb-for="ct-42-4">

**答案 42.4.** 因子化同调定义为
$$
\int_MA=(\operatorname{Lan}_{\operatorname{Disk}_n\hookrightarrow\operatorname{Mfld}_n}A)(M)
\simeq\operatorname*{colim}_{\operatorname{Disk}_{n/M}}A(U).
$$

</div>

<div data-mb-solution="ct-42-5-answer" data-mb-for="ct-42-5">

**答案 42.5.** $\operatorname{id}_{\mathbb R^n}$ 是 $\operatorname{Disk}_{n/\mathbb R^n}$ 的终对象，所以余极限等于 $A(\mathbb R^n)$。

</div>

<div data-mb-solution="ct-42-6-answer" data-mb-for="ct-42-6">

**答案 42.6.** 每个嵌入 $M\sqcup N$ 的连通圆盘落在唯一一侧，切片中的态射与相容同伦也按两侧分解。于是 $\operatorname{Disk}_{n/(M\sqcup N)}\simeq\operatorname{Disk}_{n/M}\times\operatorname{Disk}_{n/N}$。对应的系数值为 $A(U_M)\otimes A(U_N)$。用张量分别保持余极限，先取一边再取另一边，得到 $\int_{M\sqcup N}A\simeq\int_MA\otimes\int_NA$。

</div>

<div data-mb-solution="ct-42-7-answer" data-mb-for="ct-42-7">

**答案 42.7.** 若 $M=M_-\cup_{N\times\mathbb R}M_+$，则
$$
\int_MA\simeq
\left(\int_{M_-}A\right)\otimes_{\int_{N\times\mathbb R}A}
\left(\int_{M_+}A\right).
$$

</div>

<div data-mb-solution="ct-42-8-answer" data-mb-for="ct-42-8">

**答案 42.8.** 先把每个已知圆盘块换成其系数值，不交并换成张量。对给定的有限柱形分解，每次需要知道重叠柱形上的结合代数及两侧的作用。用对应的相对张量积代替一对块，按分解顺序重复，即得整个流形的因子化同调。

</div>

<div data-mb-solution="ct-42-9-answer" data-mb-for="ct-42-9">

**答案 42.9.** 对满足定义 42.5 系数条件的 $E_1$-代数，$\int_{S^1}A\simeq A\otimes_{A\otimes A^{op}}A\simeq HH(A)$。$C_2$ 的共轭作用平凡，所以共轭作用群胚有两个对象，每个对象的自同构群都是 $C_2$，对象之间无箭头。空间值同调为 $BC_2\sqcup BC_2$，集合值同调为两个共轭类组成的两点集。

</div>

<div data-mb-solution="ct-42-10-answer" data-mb-for="ct-42-10">

**答案 42.10.** $S^1$ 的旋转作用在 $\operatorname{Disk}_{1/S^1}$ 上，因此作用在余极限 $\int_{S^1}A$ 上；经 $\int_{S^1}A\simeq HH(A)$ 得到 $HH(A)$ 的圆作用。

</div>

<div data-mb-solution="ct-42-11-answer" data-mb-for="ct-42-11">

**答案 42.11.** $E_n$-空间 $A$ grouplike，若 $\pi_0(A)$ 在诱导乘法下为群。

</div>

<div data-mb-solution="ct-42-12-answer" data-mb-for="ct-42-12">

**答案 42.12.** 非阿贝尔 Poincare 对偶说，对 grouplike $E_n$-空间 $A$，
$$
\int_MA\simeq\operatorname{Map}_c(M,B^nA).
$$

</div>

<div data-mb-solution="ct-42-13-answer" data-mb-for="ct-42-13">

**答案 42.13.** 当 $M=\mathbb R^n$，右侧为 $\operatorname{Map}_*(S^n,B^nA)\simeq\Omega^nB^nA\simeq A$，与 $\int_{\mathbb R^n}A\simeq A$ 一致。

</div>

<div data-mb-solution="ct-42-14-answer" data-mb-for="ct-42-14">

**答案 42.14.** 不交乘法是从 $\bigotimes_i F(U_i)$ 到含有各 $U_i$ 的开集 $V$ 的 $F(V)$ 的结构映射。Weiss 覆盖要求每个有限点集都落在某个覆盖元内，下降要求相应有限交的一元包含图所给的余极限恢复 $F(V)$。乘法性要求在 $V=\bigsqcup_iU_i$ 时该结构映射是等价。定理 42.19 取带标准框架的 $\mathbb R^n$，目标范畴可表现且张量分别保持小余极限，使用有单位、满足乘法性且局部常值的因子化代数模型。圆盘的值及圆盘嵌入诱导的相干运算给出 $E_n$-代数。

</div>

## 第四十三章

[返回章末练习](43_condensed_sets_solid_modules_and_analytic_categories.md#练习)

<div data-mb-solution="ct-43-1-answer" data-mb-for="ct-43-1">

**答案 43.1.** $\operatorname{ProFin}$ 的覆盖族是有限族 $\{S_i\to S\}$，使 $\coprod_iS_i\to S$ 为满射。

</div>

<div data-mb-solution="ct-43-2-answer" data-mb-for="ct-43-2">

**答案 43.2.** Condensed set 是 $\operatorname{ProFin}$ 上的 set-valued sheaf；condensed abelian group 是 abelian group-valued sheaf。

</div>

<div data-mb-solution="ct-43-3-answer" data-mb-for="ct-43-3">

**答案 43.3.** 对集合 $A$，令 $\underline A(S)=\operatorname{Map}_{cts}(S,A_{disc})$。连续映射到离散目标可沿 profinite 满覆盖粘合，因此是 sheaf。

</div>

<div data-mb-solution="ct-43-4-answer" data-mb-for="ct-43-4">

**答案 43.4.** 自然变换 $\underline A\to\underline B$ 由点 $*$ 上的函数 $A\to B$ 决定；任意函数又由复合诱导自然变换，所以全忠实。

</div>

<div data-mb-solution="ct-43-5-answer" data-mb-for="ct-43-5">

**答案 43.5.** 拓扑空间 $T$ 的凝聚化为 $\underline T(S)=\operatorname{Map}_{cts}(S,T)$。

</div>

<div data-mb-solution="ct-43-6-answer" data-mb-for="ct-43-6">

**答案 43.6.** 若 $T$ 离散，则 $\operatorname{Map}_{cts}(S,T)$ 正是离散集合嵌入的定义。

</div>

<div data-mb-solution="ct-43-7-answer" data-mb-for="ct-43-7">

**答案 43.7.** 自由 condensed abelian group $\mathbb Z[X]$ 是遗忘函子 $\operatorname{Cond}(\mathbf{Ab})\to\operatorname{Cond}(\mathbf{Set})$ 的左伴随作用于 $X$。

</div>

<div data-mb-solution="ct-43-8-answer" data-mb-for="ct-43-8">

**答案 43.8.** 它有足够 colimits、生成元，且 filtered colimits exact；因此可进行通常的 Abelian 和 derived 同调代数。

</div>

<div data-mb-solution="ct-43-9-answer" data-mb-for="ct-43-9">

**答案 43.9.** Solidification 是 $\operatorname{Solid}\hookrightarrow\operatorname{Cond}(\mathbf{Ab})$ 的左伴随。Solid 对象是对各 $\mathbb Z[S]\to\mathbb Z[S]^{\mathrm{solid}}$ 局部的对象，其中 $\mathbb Z[S]^{\mathrm{solid}}$ 是 $S$ 的有限截断所得自由对象的逆极限。

对收敛列，写 $S_m=\{0,1,1/2,\ldots,1/m\}$，把下一层新增的点送到 $0$。在第 $m$ 层的自由阿贝尔群用 $[0]$ 与 $e_n=[1/n]-[0]$（$1\le n\le m$）作基。过渡保持 $[0]$ 与前 $m$ 个 $e_n$，并把 $e_{m+1}$ 送到零。层的极限可逐对象计算，相容元正是一个总质量及任意一列孤立点质量，故 $\mathbb Z[S]^{\mathrm{solid}}(\ast)\cong \mathbb Z\times\prod_{n\ge1}\mathbb Z$。

</div>

<div data-mb-solution="ct-43-10-answer" data-mb-for="ct-43-10">

**答案 43.10.** Solid tensor product 定义为
$$
M\otimes^{\mathrm{solid}} N=(M\otimes N)^{\mathrm{solid}}.
$$

</div>

<div data-mb-solution="ct-43-11-answer" data-mb-for="ct-43-11">

**答案 43.11.** $M\otimes^{\mathrm{solid}} N$ 是某对象经 solidification 后的值，故属于 solid objects 的本质像。

</div>

<div data-mb-solution="ct-43-12-answer" data-mb-for="ct-43-12">

**答案 43.12.** 对 solid commutative algebra $A$，solid $A$-module 是 $\operatorname{Solid}$ 中的 $A$-module。

</div>

<div data-mb-solution="ct-43-13-answer" data-mb-for="ct-43-13">

**答案 43.13.** 定理 43.16 给出稳定反射伴随 $L_{\mathrm{solid}}\dashv i$。对 solid 对象 $M$ 有
$$
\operatorname{Map}(L_{\mathrm{solid}}(\operatorname{colim}_j C_j),M)\simeq
\lim_j\operatorname{Map}(L_{\mathrm{solid}}C_j,M),
$$
先用反射伴随，再用余极限的泛性质，最后逐项用伴随。这就是 $\operatorname{colim}_j L_{\mathrm{solid}}C_j$ 的泛性质。

</div>

<div data-mb-solution="ct-43-14-answer" data-mb-for="ct-43-14">

**答案 43.14.** 两个凝聚对象在 $*$ 上的值都是 $S$ 的底层集合，所给映射在这一值上为恒等。$\operatorname{id}_S$ 是 $\underline S(S)$ 的元素。它若有原像，原像作为集合函数必为恒等，从 $S$ 到 $S_{\mathrm d}$，但离散值域的开集 $\{0\}$ 的原像在 $S$ 中不开。因此在 $S$ 上非满，点值遗漏了序列 $1/n\to0$ 对连续映射施加的条件。

</div>

## 第四十四章

[返回章末练习](44_syntactic_categories_classifying_toposes_and_tripos.md#练习)

<div data-mb-solution="ct-44-1-answer" data-mb-for="ct-44-1">

**答案 44.1.** 有限极限语法范畴的对象为上下文中的公式 $\{\vec x\mid\varphi\}$，态射为可证唯一存在的函数式关系，并按理论可证等价取商。

</div>

<div data-mb-solution="ct-44-2-answer" data-mb-for="ct-44-2">

**答案 44.2.** 空有限积理论中对象只记录有限变量上下文 $n$；从 $n$ 到 $m$ 的代换等价于函数 $m\to n$，故得到有限集范畴的对偶骨架。

</div>

<div data-mb-solution="ct-44-3-answer" data-mb-for="ct-44-3">

**答案 44.3.** Regular 逻辑允许有限合取和存在量词，并按可证蕴含解释为子对象排序。

</div>

<div data-mb-solution="ct-44-4-answer" data-mb-for="ct-44-4">

**答案 44.4.** Coherent category 是 regular category，并且每个子对象格有有限并且 pullback 保持这些有限并。

</div>

<div data-mb-solution="ct-44-5-answer" data-mb-for="ct-44-5">

**答案 44.5.** 析取由子对象的并解释，故 $P\vee Q=\{a,b,c\}$。它缺少 $d$，所以这两个子对象不覆盖 $X$。沿 $\{b,d\}\hookrightarrow X$ 拉回后，两个子对象都成为 $\{b\}$。先并再拉回也得到 $\{b\}$，验证了本例中重索引与析取相容。

</div>

<div data-mb-solution="ct-44-6-answer" data-mb-for="ct-44-6">

**答案 44.6.** 分类 topos $\mathcal E_T$ 满足
$$
\operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq\operatorname{Mod}_T(\mathcal F)
$$
自然于 Grothendieck topos $\mathcal F$。

</div>

<div data-mb-solution="ct-44-7-answer" data-mb-for="ct-44-7">

**答案 44.7.** 若 $\mathcal E,\mathcal E'$ 都分类同一理论，记比较等价为 $\Phi_\mathcal F:\operatorname{Geom}(\mathcal F,\mathcal E)\simeq\operatorname{Geom}(\mathcal F,\mathcal E')$，拟逆为 $\Psi_\mathcal F$。令 $f=\Phi_\mathcal E(\operatorname{id}_\mathcal E)$、$g=\Psi_{\mathcal E'}(\operatorname{id}_{\mathcal E'})$。沿 $g$ 的自然性给 $\Phi_{\mathcal E'}(g)\cong fg$，拟逆条件把左边识别为 $\operatorname{id}_{\mathcal E'}$。沿 $f$ 用 $\Psi$ 给出 $gf\cong\operatorname{id}_{\mathcal E}$，故两 topos 等价。

</div>

<div data-mb-solution="ct-44-8-answer" data-mb-for="ct-44-8">

**答案 44.8.** 泛模型是分类 topos 中对应恒等几何态射的 $T$-模型。

</div>

<div data-mb-solution="ct-44-9-answer" data-mb-for="ct-44-9">

**答案 44.9.** $\mathcal F$ 中模型 $M$ 对应几何态射 $f:\mathcal F\to\mathcal E_T$，且 $M\simeq f^*U_T$。

</div>

<div data-mb-solution="ct-44-10-answer" data-mb-for="ct-44-10">

**答案 44.10.** 本书取有限极限范畴 $\mathcal C$ 上的 $P:\mathcal C^{op}\to\mathbf{Heyt}$。沿 $f$ 的重索引有量词伴随 $\exists_f\dashv f^*\dashv\forall_f$，且量词满足拉回的 Beck–Chevalley 条件。对每个 $X$ 有弱幂对象 $P_X$ 和谓词 $\varepsilon_X\in P(X\times P_X)$，每个 $\varphi\in P(X\times A)$ 都是沿某个 $\operatorname{id}_X\times\chi$ 的拉回，见定义 44.13。

</div>

<div data-mb-solution="ct-44-11-answer" data-mb-for="ct-44-11">

**答案 44.11.** 泛谓词是某个 $\Omega$ 上的元素 $\mathsf{tr}\in P(\Omega)$。对每个 $\varphi\in P(X)$，存在 $f:X\to\Omega$ 使 $f^*(\mathsf{tr})=\varphi$。在子对象 tripos 中，$\mathsf{tr}$ 由真值箭头 $1\hookrightarrow\Omega$ 表示。

</div>

<div data-mb-solution="ct-44-12-answer" data-mb-for="ct-44-12">

**答案 44.12.** 对初等 topos $\mathcal E$，取 $P(X)=\operatorname{Sub}_{\mathcal E}(X)$。若 $\Omega$ 为子对象分类子，弱幂对象取 $\Omega^X$，其成员谓词由评价映射拉回真值单态得到。$\exists_f$ 由像给出，$\forall_f$ 由切片上的 $\Pi_f$ 限制到子对象得到，两者满足拉回的 Beck–Chevalley，见命题 44.15。

</div>

<div data-mb-solution="ct-44-13-answer" data-mb-for="ct-44-13">

**答案 44.13.** Tripos-to-topos 把 tripos 生成 elementary topos；对象可由 partial equivalence relations 表示，态射由功能性关系表示。

</div>

<div data-mb-solution="ct-44-14-answer" data-mb-for="ct-44-14">

**答案 44.14.** 给定 $X$ 上的部分等价关系 $R$，先取支撑子对象 $\{x\in X\mid R(x,x)\}$。对称性与传递性保证 $R$ 只关联支撑中的元素，限制后成为等价关系。在 topos 中取该关系的有效商。功能性关系正诱导这些商之间的态射，每个原范畴对象也可由其相等关系表示，因而恢复原 topos。

</div>

<div data-mb-solution="ct-44-15-answer" data-mb-for="ct-44-15">

**答案 44.15.** 任一模型 $M$ 由某几何态射 $f:\mathcal F\to\mathcal E_T$ 满足 $M\simeq f^*U_T$ 得到。几何态射的逆像 $f^*$ 保持有限极限和余极限，因此保持几何公式的解释。故泛模型中成立的几何 sequent 拉回后在 $M$ 中成立。

</div>

## 第四十五章

[返回章末练习](45_exact_completions_relations_allegories_and_regular_logic.md#练习)

<div data-mb-solution="ct-45-1-answer" data-mb-for="ct-45-1">

**答案 45.1.** 关系 $R:X\nrightarrow Y$ 是子对象 $R\hookrightarrow X\times Y$。

</div>

<div data-mb-solution="ct-45-2-answer" data-mb-for="ct-45-2">

**答案 45.2.** 复合为
$$
S\circ R=\exists_{\pi_{XZ}}\bigl(\pi_{XY}^*R\wedge\pi_{YZ}^*S\bigr)\hookrightarrow X\times Z.
$$

</div>

<div data-mb-solution="ct-45-3-answer" data-mb-for="ct-45-3">

**答案 45.3.** 在集合中该子集由所有 $(x,z)$ 组成，使存在 $y$ 满足 $(x,y)\in R$ 且 $(y,z)\in S$，即通常关系复合。

</div>

<div data-mb-solution="ct-45-4-answer" data-mb-for="ct-45-4">

**答案 45.4.** 态射 $f:X\to Y$ 的图像关系是 $(\operatorname{id}_X,f):X\to X\times Y$ 的 image。

</div>

<div data-mb-solution="ct-45-5-answer" data-mb-for="ct-45-5">

**答案 45.5.** $\Gamma_g\circ\Gamma_f$ 由存在 $y=f(x)$ 且 $z=g(y)$ 描述，等价于 $z=gf(x)$，故为 $\Gamma_{gf}$。

</div>

<div data-mb-solution="ct-45-6-answer" data-mb-for="ct-45-6">

**答案 45.6.** Regular completion 是 regular category $\mathcal C_{\mathrm{reg}}$ 与 lex 函子 $\mathcal C\to\mathcal C_{\mathrm{reg}}$，使
$$
\operatorname{Reg}(\mathcal C_{\mathrm{reg}},\mathcal R)\simeq\operatorname{Lex}(\mathcal C,\mathcal R).
$$

</div>

<div data-mb-solution="ct-45-7-answer" data-mb-for="ct-45-7">

**答案 45.7.** Exact category 是 regular category，其中每个内部等价关系都是某个态射的 kernel pair。

</div>

<div data-mb-solution="ct-45-8-answer" data-mb-for="ct-45-8">

**答案 45.8.** 若 $\mathcal C$ 正则，$\mathrm{ex/reg}$ 的单位 $j:\mathcal C\to\mathcal C_{\mathrm{ex/reg}}$ 是正则函子，预合成诱导 $\operatorname{Ex}(\mathcal C_{\mathrm{ex/reg}},\mathcal E)\simeq\operatorname{Reg}(\mathcal C,\mathcal E)$。将 $\mathcal C$ 视为有限极限范畴时，$\mathrm{ex/lex}$ 的单位 $i:\mathcal C\to\mathcal C_{\mathrm{ex/lex}}$ 保持有限极限，预合成诱导 $\operatorname{Ex}(\mathcal C_{\mathrm{ex/lex}},\mathcal E)\simeq\operatorname{Lex}(\mathcal C,\mathcal E)$。两式中 $\mathcal E$ 为 Barr 正合范畴，$\operatorname{Ex}$ 的函子为正合范畴间的正则函子。

</div>

<div data-mb-solution="ct-45-9-answer" data-mb-for="ct-45-9">

**答案 45.9.** 对 Barr 正合的 $\mathcal C$，$\operatorname{Ex}(\mathcal C,\mathcal E)=\operatorname{Reg}(\mathcal C,\mathcal E)$。因此 $\operatorname{id}_{\mathcal C}$ 已满足 $\mathrm{ex/reg}$ 的泛性质，由表示对象的唯一性有 $\mathcal C_{\mathrm{ex/reg}}\simeq\mathcal C$。

</div>

<div data-mb-solution="ct-45-10-answer" data-mb-for="ct-45-10">

**答案 45.10.** 内部等价关系 $R\rightrightarrows X$ effective，若它是某个 $q:X\to Q$ 的 kernel pair。

</div>

<div data-mb-solution="ct-45-11-answer" data-mb-for="ct-45-11">

**答案 45.11.** 设内部等价关系 $R$ 是 $q:X\to Q$ 的核偶。将 $q$ 分解为正则满态射 $e$ 后接单态射 $m$，则 $e$ 的核偶仍是 $R$。正则满态射是其核偶的余等化子，因为 $e$ 所余等化的任意一对定义箭头都经 $R$ 分解。拉回 $e$ 仍为正则满，且核偶是相应拉回的关系，所以拉回后的箭头仍给出关系商。

</div>

<div data-mb-solution="ct-45-12-answer" data-mb-for="ct-45-12">

**答案 45.12.** Allegory 是 locally posetal 2-category，带关系反向 involution 和 meet/关系演算公理。

</div>

<div data-mb-solution="ct-45-13-answer" data-mb-for="ct-45-13">

**答案 45.13.** 若 $R\hookrightarrow X\times Y$，则 $R^\circ\hookrightarrow Y\times X$ 由乘积交换 $X\times Y\cong Y\times X$ 得到。

</div>

<div data-mb-solution="ct-45-14-answer" data-mb-for="ct-45-14">

**答案 45.14.** 拉回后取交解释 $R(x,y)\wedge S(y,z)$，沿 $X\times Y\times Z\to X\times Z$ 取 image 解释 $\exists y$，所以得到关系复合。

</div>

<div data-mb-solution="ct-45-15-answer" data-mb-for="ct-45-15">

**答案 45.15.** 左单位为
$$
\exists x'\,(x=x'\wedge R(x',y))\Longleftrightarrow R(x,y),
$$
右单位同理。范畴上，对角线给出的等式关系经 pullback 后不改变原关系，沿投影取 image 仍回到 $R$。

</div>

<div data-mb-solution="ct-45-16-answer" data-mb-for="ct-45-16">

**答案 45.16.** 省略自由变量 $x,w$，两种括号给出
$$
\exists y\bigl(R(x,y)\wedge\exists z(S(y,z)\wedge T(z,w))\bigr),
\qquad
\exists z\bigl((\exists y(R(x,y)\wedge S(y,z)))\wedge T(z,w)\bigr).
$$
变量 $z$ 不在 $R$ 中自由出现，$y$ 不在 $T$ 中自由出现。用 Frobenius 公式把与量词无关的合取并入量词，再用投影的存在量词复合，两式都等价于 $\exists(y,z)(R(x,y)\wedge S(y,z)\wedge T(z,w))$。

</div>

## 第四十六章

[返回章末练习](46_cohesive_toposes_modalities_and_differential_cohesion.md#练习)

<div data-mb-solution="ct-46-1-answer" data-mb-for="ct-46-1">

**答案 46.1.** 典型伴随串为
$$
\Pi\dashv\operatorname{Disc}\dashv\Gamma\dashv\operatorname{Codisc}.
$$

</div>

<div data-mb-solution="ct-46-2-answer" data-mb-for="ct-46-2">

**答案 46.2.** $\Pi$ 取 shape，$\operatorname{Disc}$ 给离散对象，$\Gamma$ 取全局截面，$\operatorname{Codisc}$ 给余离散对象。

</div>

<div data-mb-solution="ct-46-3-answer" data-mb-for="ct-46-3">

**答案 46.3.** 对 $L\dashv R$ 的源中任意 $S,T$，把 $\operatorname{Map}(S,T)\to\operatorname{Map}(LS,LT)$ 经伴随改写为沿单位 $\eta_T:T\to RLT$ 后复合的映射。若单位是等价，这条映射对所有 $S$ 为等价，故 $L$ 全忠实。反向若 $L$ 全忠实，则这些映射对每个 $S$ 为等价，由 Yoneda 判别 $\eta_T$ 为等价。

</div>

<div data-mb-solution="ct-46-4-answer" data-mb-for="ct-46-4">

**答案 46.4.** $\int=\operatorname{Disc}\Pi$，$\flat=\operatorname{Disc}\Gamma$，$\sharp=\operatorname{Codisc}\Gamma$。

</div>

<div data-mb-solution="ct-46-5-answer" data-mb-for="ct-46-5">

**答案 46.5.** 若 $\Gamma\operatorname{Disc}\simeq\operatorname{id}$，则
$$
\flat\flat=\operatorname{Disc}\Gamma\operatorname{Disc}\Gamma\simeq\operatorname{Disc}\Gamma=\flat.
$$
这个等价来自 $\operatorname{Disc}\dashv\Gamma$，对应余单子的余乘法可逆，故 $\flat$ 是幂等余单子。

</div>

<div data-mb-solution="ct-46-6-answer" data-mb-for="ct-46-6">

**答案 46.6.** Left exact modality 是保持有限极限的反射性局部化，等价于 left exact 幂等 monad。

</div>

<div data-mb-solution="ct-46-7-answer" data-mb-for="ct-46-7">

**答案 46.7.** Pullback 是有限极限；left exact localization 按定义保持有限极限，故保持 pullback。

</div>

<div data-mb-solution="ct-46-8-answer" data-mb-for="ct-46-8">

**答案 46.8.** 对类型 $A\to\Gamma$ 的两个截面 $x,y$，恒等类型由 $(x,y)$ 与相对对角线形成的拉回 $\Gamma\times_{A\times_\Gamma A}A$ 给出。左正合性使 $L$ 把它送到 $L\Gamma$ 上 $Lx,Ly$ 的同类拉回。若仍在 $\Gamma$ 上解释，沿 $\Gamma\to L\Gamma$ 再取拉回。

</div>

<div data-mb-solution="ct-46-9-answer" data-mb-for="ct-46-9">

**答案 46.9.** 类型上的模态带有单位、幂等性和替换相容。在本章的语义中，对 $A\to\Gamma$ 取 $\bigcirc_\Gamma A=\Gamma\times_{L\Gamma}LA$。若沿 $\Delta\to\Gamma$ 替换，递次形成拉回得到 $\Delta\times_{L\Gamma}LA$，它也由先替换 $A$ 再应用模态得到。第二次应用同一模态时，$L(\bigcirc_\Gamma A)\simeq LA$，所以结果等价于一次。

</div>

<div data-mb-solution="ct-46-10-answer" data-mb-for="ct-46-10">

**答案 46.10.** 在第零层取 $S$，在第一层取 $S^2$。$d_0$ 删去前一个坐标，$d_1$ 删去后一个坐标，$s_0$ 是对角映射。右伴随 $\operatorname{Codisc}$ 的余单位 $\Gamma\operatorname{Codisc}(S)\to S$ 是第零层的恒等，因此 $\operatorname{Codisc}$ 全忠实。

</div>

<div data-mb-solution="ct-46-11-answer" data-mb-for="ct-46-11">

**答案 46.11.** 对空间值预栈 $X$，令 $X_{\mathrm{dR}}(R)=X(jR_{\mathrm{red}})$，其中 $R_{\mathrm{red}}=\pi_0R/\sqrt0$，$j$ 把普通约化环视为离散谱环。预栈的协变性沿 $R\to jR_{\mathrm{red}}$ 给出单位。

</div>

<div data-mb-solution="ct-46-12-answer" data-mb-for="ct-46-12">

**答案 46.12.** 局部对象的条件是在每个测试环 $R$ 上，$X(R)\to X(jR_{\mathrm{red}})$ 是等价。这个映射已是单位在 $R$ 处的分量，逐点检验即得 $X\simeq X_{\mathrm{dR}}$。

</div>

<div data-mb-solution="ct-46-13-answer" data-mb-for="ct-46-13">

**答案 46.13.** 给定系数对象 $A$ 的指定 $n$ 重 delooping $B^nA$，其上同调集合为 $H^n(X;A)=\pi_0\operatorname{Map}_{\mathcal H}(X,B^nA)$。例如空间中的离散阿贝尔群 $A$ 取 $B^nA=K(A,n)$。

</div>

<div data-mb-solution="ct-46-14-answer" data-mb-for="ct-46-14">

**答案 46.14.** 由 $\Pi\dashv\operatorname{Disc}$，
$$
\operatorname{Map}_{\mathcal H}(X,\operatorname{Disc}B^nA)
\simeq
\operatorname{Map}_{\mathcal S}(\Pi X,B^nA),
$$
取 $\pi_0$ 得到 shape 上的 cohomology。

</div>

<div data-mb-solution="ct-46-15-answer" data-mb-for="ct-46-15">

**答案 46.15.** 若 $D:K\to\mathcal H$ 是有限图形且各 $D(k)$ 局部，则 left exactness 给出
$$
L(\lim_KD)\simeq\lim_KLD\simeq\lim_KD.
$$
因此 $\lim_KD$ 的局部化单位为等价，局部对象对有限极限封闭。

</div>

## 第四十七章

[返回章末练习](47_stratified_homotopy_exit_path_categories_and_constructible_sheaves.md#练习)

<div data-mb-solution="ct-47-1-answer" data-mb-for="ct-47-1">

**答案 47.1.** 层化空间是拓扑空间 $X$ 配一个连续映射 $X\to P$。在偏序集 $P$ 上取开集为上闭集的 Alexandrov 拓扑，各纤维 $X_p$ 为 strata。

</div>

<div data-mb-solution="ct-47-2-answer" data-mb-for="ct-47-2">

**答案 47.2.** 在每个 $x\in X_p$ 附近要求有层化开邻域 $V\times C(L)$，其中 $V$ 是沿本层的局部因子，锥顶处标为 $p$，其余层由 $P_{>p}$ 层化的链接 $L$ 给出。开锥的锥顶邻域包含某个 $\{*\}\cup (L\times(0,\epsilon))$，离开锥顶用乘积拓扑。

</div>

<div data-mb-solution="ct-47-3-answer" data-mb-for="ct-47-3">

**答案 47.3.** Exit path 是路径 $\gamma$，使层标号随时间只能沿偏序增大。

</div>

<div data-mb-solution="ct-47-4-answer" data-mb-for="ct-47-4">

**答案 47.4.** 给每个拓扑单纯形上的点赋层标 $p_i$，其中 $p_0\le\cdots\le p_n$，$i$ 是最大非零重心坐标下标。$\operatorname{Exit}(X)$ 的 $n$-单纯形是保持该层标的连续映射 $|\Delta^n|\to X$，面与退化由标准仿射映射诱导。其顶点是 $X$ 的点。跨层的 $1$-单纯形从任意正参数起都已在较高层。

</div>

<div data-mb-solution="ct-47-5-answer" data-mb-for="ct-47-5">

**答案 47.5.** 单层时 exit 条件自动满足，exit simplicial set 等于 singular complex，即 fundamental $\infty$-groupoid。

</div>

<div data-mb-solution="ct-47-6-answer" data-mb-for="ct-47-6">

**答案 47.6.** 若闭层 $Z$ 小于开层 $U$，单调条件允许路径先在 $Z$ 再进入 $U$。能否连接给定两点还取决于空间。路径从 $U$ 进入 $Z$ 会使层指标下降，违反 exit 条件。

</div>

<div data-mb-solution="ct-47-7-answer" data-mb-for="ct-47-7">

**答案 47.7.** Constructible sheaf 是在每个 stratum 上限制为 locally constant 的 sheaf。

</div>

<div data-mb-solution="ct-47-8-answer" data-mb-for="ct-47-8">

**答案 47.8.** 若 $X$ 锥形层化且各层局部弱可缩，取可表现系数 $C$ 并要求各层超限制联合保守，例如 $C=\mathcal S$。此时
$$
\operatorname{Cons}^{\mathrm{hyp}}_P(X;C)\simeq\operatorname{Fun}(\operatorname{Exit}(X),C).
$$
左侧是超可构造超层。在相应的层范畴均超完备时，可以直接使用通常的可构造层。

</div>

<div data-mb-solution="ct-47-9-answer" data-mb-for="ct-47-9">

**答案 47.9.** 单层时 $\operatorname{Exit}(X)\simeq\Pi_\infty(X)$，超可构造条件化为局部常值超层，故分类由 $\operatorname{Fun}(\Pi_\infty(X),\mathcal S)$ 给出。满足 47.11 的超完备条件时，左侧也可直接取通常的局部常值层。

</div>

<div data-mb-solution="ct-47-10-answer" data-mb-for="ct-47-10">

**答案 47.10.** 开闭分解的数据是 $(F_U,F_Z,F_Z\to i^*j_*F_U)$。对于穿孔圆盘，$i^*j_*F_U$ 是小穿孔圆盘上的导出截面。该圆盘收缩到圆周，截面为 $\operatorname{id}_M$ 与 $T$ 的同伦等化子，在稳定范畴中等于 $\operatorname{fib}(T-\operatorname{id}_M)$。若闭点茎为 $N$，闭点余茎为粘合态射 $N\to\operatorname{fib}(T-\operatorname{id}_M)$ 的纤维。

</div>

<div data-mb-solution="ct-47-11-answer" data-mb-for="ct-47-11">

**答案 47.11.** 在第 31 章的复代数或复解析层化和域系数口径中，反常层是在相应的有界可构造导出范畴里同时满足按复维数规定的支撑和余支撑条件的对象，即反常 heart 的对象。

</div>

<div data-mb-solution="ct-47-12-answer" data-mb-for="ct-47-12">

**答案 47.12.** 记 $F_Z=i^*F$，则闭层的支撑条件是 $H^a(F_Z)=0$ 对所有 $a>-\dim_{\mathbb C}Z$ 成立。在稳定系数下，$i^!F$ 为 $F_Z\to i^*j_*F_U$ 的纤维，余支撑条件是该纤维的 $H^a$ 对所有 $a<-\dim_{\mathbb C}Z$ 为零。还须让 $F_U$ 满足开层的反常条件。

</div>

<div data-mb-solution="ct-47-13-answer" data-mb-for="ct-47-13">

**答案 47.13.** 选定锥形光滑层化空间的一类带切向结构的基本模型 $\mathcal B$，在张量积逐变量保持小余极限的可表现对称幺半目标中，沿 $\operatorname{Disk}(\mathcal B)$ 到 $\mathcal B$-流形的包含对代数作左 Kan 延拓，得到满足层化领圈张量切除的同调。

</div>

<div data-mb-solution="ct-47-14-answer" data-mb-for="ct-47-14">

**答案 47.14.** 只保留光滑 $n$ 维基本模型，并取第 42 章同样的 framing，局部模型和嵌入组成普通的 $\operatorname{Disk}_n$。沿该包含的左 Kan 延拓就是普通 framed 因子化同调。

</div>

<div data-mb-solution="ct-47-15-answer" data-mb-for="ct-47-15">

**答案 47.15.** 若 exit-simplex 的像落在单个 stratum $X_p$，层标号恒为 $p$，exit 条件自动满足；反过来 $X_p$ 的任意 singular simplex 作为 $X$ 中 simplex 也满足 exit 条件。因此二者 simplices 相同，得到 $X_p$ 的 singular complex。

</div>

## 第四十八章

[返回章末练习](48_higher_morita_traces_and_en_koszul_duality.md#练习)

<div data-mb-solution="ct-48-1-answer" data-mb-for="ct-48-1">

**答案 48.1.** 对象为 $E_n$-代数，1-态射是在适当双模中带相容 $E_{n-1}$ 结构的对象，较高层用迭代双模定义。定理 48.2 的模型还保留第 $n+1$ 层的双模映射，本章的 $\operatorname{Alg}_n(C)$ 在这一层取等价。

</div>

<div data-mb-solution="ct-48-2-answer" data-mb-for="ct-48-2">

**答案 48.2.** 若双模从 $A$ 到 $B$、从 $B$ 到 $D$，其复合是 $M\otimes_BN$。在普通幺半范畴上，保留任意双模同态作为 2-态射即普通 Morita 双范畴。第 $2$ 层只取双模同构时，得到定义 48.1 的 $n=1$ 情形。

</div>

<div data-mb-solution="ct-48-3-answer" data-mb-for="ct-48-3">

**答案 48.3.** Proper 要求底层 $k$-模完美，光滑要求对角双模 $A$ 在 $A^{op}\otimes_k^{\mathbb L}A$ 上完美。

</div>

<div data-mb-solution="ct-48-4-answer" data-mb-for="ct-48-4">

**答案 48.4.** 在定理 48.6 中以 $\operatorname{Ind}$-完备化之间的 $k$-线性余极限保持函子为 1-态射。完全可对偶等价于同时光滑且 proper。若取的是小范畴间的正合函子所成的对称幺半 $(\infty,1)$-范畴，同一条件刻画对象可对偶。

</div>

<div data-mb-solution="ct-48-5-answer" data-mb-for="ct-48-5">

**答案 48.5.** Hochschild 链复形从 $1$ 次到 $0$ 次的微分把 $a\otimes b$ 送到 $ab-ba$，故 $HH_0(M_n(k))$ 是矩阵空间对交换子张成子空间的商。每个交换子的迹为零。反过来，对 $i\ne j$ 有 $E_{ij}=[E_{ii},E_{ij}]$ 与 $E_{ii}-E_{jj}=[E_{ij},E_{ji}]$，这些矩阵张成迹为零的子空间。矩阵迹在 $E_{11}$ 上为 $1$，因而在商上给出同构到 $k$。单位矩阵的类映到 $n\cdot1$，特征整除 $n$ 时该类为零。

</div>

<div data-mb-solution="ct-48-6-answer" data-mb-for="ct-48-6">

**答案 48.6.** 取 $A^{op}$ 为对偶，用正则双模作余评价与评价。trace 由余评价、交换对偶因子和评价复合得到，取值于张量单位的自态射范畴。

</div>

<div data-mb-solution="ct-48-7-answer" data-mb-for="ct-48-7">

**答案 48.7.** 在定理 48.9 的系数条件下，对 $E_1$-代数 $A$，带平移不变框架的圆周满足
$$
\operatorname{Tr}(\operatorname{id}_A)\simeq HH(A)\simeq\int_{S^1}A .
$$

</div>

<div data-mb-solution="ct-48-8-answer" data-mb-for="ct-48-8">

**答案 48.8.** 取 Morita 双模 $P,Q$，使 $P\otimes_BQ\simeq A$、$Q\otimes_AP\simeq B$。展开中间相对张量的 bar，再应用带系数的 Hochschild 单纯 bar，得到双指标的系数 $P\otimes B^{\otimes n}\otimes Q\otimes A^{\otimes m}$。把两段循环换位后，它成为计算 $HH(B;Q\otimes_AP)$ 的双单纯对象，端面仍由相同的四个左右作用给出。逐变量保几何实现允许交换两次实现，故 $HH(A)\simeq HH(B)$。

</div>

<div data-mb-solution="ct-48-9-answer" data-mb-for="ct-48-9">

**答案 48.9.** 逐个取圆周 trace，在积框架下得到
$$
\int_{(S^1)^r\times\mathbb R^{n-r}}A .
$$
积投影的推前比较每一次对圆周积分和对整个积流形积分的结果。

</div>

<div data-mb-solution="ct-48-10-answer" data-mb-for="ct-48-10">

**答案 48.10.** $r=1,n=1$ 时空间为 $S^1$，故得到 $\int_{S^1}A\simeq HH(A)$。

</div>

<div data-mb-solution="ct-48-11-answer" data-mb-for="ct-48-11">

**答案 48.11.** 增广 $E_n$-代数是 $E_n$-代数 $A$ 配态射 $\epsilon:A\to\mathbb 1$。

</div>

<div data-mb-solution="ct-48-12-answer" data-mb-for="ct-48-12">

**答案 48.12.** 余代数型对偶是 $\operatorname{Bar}^n(A)$。在 $k$-模中，其代数型线性对偶为 $A^!=\underline{\operatorname{Hom}}_k(\operatorname{Bar}^n(A),k)$。当 $n=1$ 时，$\operatorname{Bar}(A)\simeq k\otimes_A^{\mathbb L}k$，故其线性对偶的底层对象可由张量–Hom 伴随写成 $\underline{\operatorname{End}}_A(k)$。

</div>

<div data-mb-solution="ct-48-13-answer" data-mb-for="ct-48-13">

**答案 48.13.** 取 $A=k$ 带恒等增广。其 bar 构造在每个单纯次数取单位 $k$，结构映射由单位识别，所以实现仍为 $k$。迭代得 $\operatorname{Bar}^n(k)\simeq k$，取线性对偶即 $k^!\simeq k$。

</div>

<div data-mb-solution="ct-48-14-answer" data-mb-for="ct-48-14">

**答案 48.14.** 归一化后的第 $m$ 项为 $V^{\otimes m}$，位于同调次数 $m$。首尾面在增广理想上为零，中间面相乘也为零。故 $m\ge0$ 时 $H_m(\operatorname{Bar}(k\oplus V))$ 有 $2^m$ 维，其他次数为零。取 $k$-线性对偶后，$H_{-m}((k\oplus V)^!)$ 有 $2^m$ 维，其他次数为零。

</div>

<div data-mb-solution="ct-48-15-answer" data-mb-for="ct-48-15">

**答案 48.15.** 自反性由恒等双模 $A:{}_AA_A$ 给出；若 $M:{}_AM_B$ 与 $N:{}_BN_A$ 互逆，则同一数据反向给出对称性；若 $A\sim B$ 与 $B\sim C$ 分别由可逆双模给出，则复合双模的相对张量积给出 $A\sim C$，结合律保证逆双模复合后的评价仍为恒等双模。

</div>

## 第四十九章

[返回章末练习](49_derivators_homotopy_kan_extensions_and_stable_derivators.md#练习)

<div data-mb-solution="ct-49-1-answer" data-mb-for="ct-49-1">

**答案 49.1.** 预 derivator 是严格 2-函子 $\mathbb D:\mathbf{Cat}^{op}\to\mathbf{CAT}$。

</div>

<div data-mb-solution="ct-49-2-answer" data-mb-for="ct-49-2">

**答案 49.2.** 对 $I\xrightarrow uJ\xrightarrow vK$，2-函子反变给出
$$
(vu)^*=\mathbb D(vu)=\mathbb D(u)\mathbb D(v)=u^*v^*.
$$

</div>

<div data-mb-solution="ct-49-3-answer" data-mb-for="ct-49-3">

**答案 49.3.** 核心公理包括：小 coproducts 送 products、点值联合保守、每个 $u^*$ 有左右伴随 $u_!\dashv u^*\dashv u_*$、Kan 延拓满足同伦点态公式。

</div>

<div data-mb-solution="ct-49-4-answer" data-mb-for="ct-49-4">

**答案 49.4.** $u_!$ 是同伦左 Kan 延拓，$u_*$ 是同伦右 Kan 延拓。

</div>

<div data-mb-solution="ct-49-5-answer" data-mb-for="ct-49-5">

**答案 49.5.** 唯一函子 $u:I\to *$ 的限制 $u^*$ 取常值图形，其左、右伴随分别求同伦余极限与同伦极限。离散三点集到两份点的双映射柱是两顶点间的三条边。把其中一条边当成生成树收缩，得到同伦推出 $S^1\vee S^1$。在 $h\mathcal S$ 中，向任意 $Y$ 的两个点的映射类相容，当且仅当两点所选分支相同，故普通推出为点。

</div>

<div data-mb-solution="ct-49-6-answer" data-mb-for="ct-49-6">

**答案 49.6.** 左 Kan 延拓点态公式为
$$
j^*u_!X\simeq\operatorname{hocolim}_{(u/j)}X|_{(u/j)}.
$$

</div>

<div data-mb-solution="ct-49-7-answer" data-mb-for="ct-49-7">

**答案 49.7.** 若 $u$ 有拟逆 $v$，则 $u^*v^*\cong(uv)^*\cong\operatorname{id}$ 且 $v^*u^*\cong(vu)^*\cong\operatorname{id}$。

</div>

<div data-mb-solution="ct-49-8-answer" data-mb-for="ct-49-8">

**答案 49.8.** Stable derivator 是 pointed derivator，且 cocartesian squares 与 cartesian squares 一致。

</div>

<div data-mb-solution="ct-49-9-answer" data-mb-for="ct-49-9">

**答案 49.9.** 稳定性定义即说明同伦 pushout square 同时为同伦 pullback square，反之亦然。

</div>

<div data-mb-solution="ct-49-10-answer" data-mb-for="ct-49-10">

**答案 49.10.** 若 $\mathbb D$ 同时稳定且强，则 $\mathbb D(*)$ 有由同伦余纤维给出的典范三角结构。强性要求底层箭头函子 $\mathbb D(I\times[1])\to\operatorname{Fun}([1],\mathbb D(I))$ 满且本质满，故可用相干箭头表示底层态射，再补成用于计算余纤维的同伦推出方块。

</div>

<div data-mb-solution="ct-49-11-answer" data-mb-for="ct-49-11">

**答案 49.11.** 对 $\infty$-category $C$，定义
$$
\mathbb D_C(I)=h\operatorname{Fun}(N(I),C).
$$

</div>

<div data-mb-solution="ct-49-12-answer" data-mb-for="ct-49-12">

**答案 49.12.** $N(*)=\Delta^0$，$\operatorname{Fun}(\Delta^0,C)\simeq C$，故 $\mathbb D_C(*)\simeq hC$。

</div>

<div data-mb-solution="ct-49-13-answer" data-mb-for="ct-49-13">

**答案 49.13.** Derivator 公理把图形范畴的 coproduct 送为范畴的 product。空图形是空 coproduct，故其像为空 product 即终范畴；二元 coproduct $I\amalg J$ 的像为二元 product，故 $\mathbb D(I\amalg J)\simeq\mathbb D(I)\times\mathbb D(J)$。

</div>

## 第五十章

[返回章末练习](50_stacks_gerbes_and_nonabelian_cohomology.md#练习)

<div data-mb-solution="ct-50-1-answer" data-mb-for="ct-50-1">

**答案 50.1.** Groupoid-valued prestack 是伪函子 $F:\mathcal C^{op}\to\mathbf{Grpd}$。

</div>

<div data-mb-solution="ct-50-2-answer" data-mb-for="ct-50-2">

**答案 50.2.** Stack 条件要求对每个覆盖 $U_\bullet\to U$，$F(U)\to\operatorname{Desc}(F,U_\bullet)$ 为 groupoids 的等价。

</div>

<div data-mb-solution="ct-50-3-answer" data-mb-for="ct-50-3">

**答案 50.3.** Set 可视为离散 groupoid；sheaf 的唯一粘合条件正是离散 groupoid 情形的 descent 等价。

</div>

<div data-mb-solution="ct-50-4-answer" data-mb-for="ct-50-4">

**答案 50.4.** 下降数据为局部对象 $x_i$ 与重叠同构 $\phi_{ij}:x_i|_{U_{ij}}\to x_j|_{U_{ij}}$，三重交上须有 $\phi_{jk}\phi_{ij}=\phi_{ik}$。去往 $(y_i,\psi_{ij})$ 的态射是一族同构 $\alpha_i:x_i\to y_i$，限制到二重交时满足 $\psi_{ij}\alpha_i=\alpha_j\phi_{ij}$。

</div>

<div data-mb-solution="ct-50-5-answer" data-mb-for="ct-50-5">

**答案 50.5.** 比较函子的本质满性给出全局粘合对象及其限制与指定下降数据的同构。完全忠实性保证两个这样的粘合对象之间有恰好一个与所给识别相容的同构。

</div>

<div data-mb-solution="ct-50-6-answer" data-mb-for="ct-50-6">

**答案 50.6.** $G$-torsor 是带右 $G$-作用、局部同构于 $G$ 正则作用的 sheaf。

</div>

<div data-mb-solution="ct-50-7-answer" data-mb-for="ct-50-7">

**答案 50.7.** $BG(U)$ 是 $U$ 上 $G|_U$-torsors 的 groupoid。

</div>

<div data-mb-solution="ct-50-8-answer" data-mb-for="ct-50-8">

**答案 50.8.** $H^1(U,G)$ 是 $G$-torsor 同构类组成的带基点集合 $\pi_0BG(U)$，基点由平凡 torsor 给出。

</div>

<div data-mb-solution="ct-50-9-answer" data-mb-for="ct-50-9">

**答案 50.9.** 平凡群的 torsor 局部且全局均为单点 sheaf，故每个 $BG(U)$ 为终 groupoid。

</div>

<div data-mb-solution="ct-50-10-answer" data-mb-for="ct-50-10">

**答案 50.10.** Gerbe 是对每个 $V$ 局部有对象，且 $\mathcal G(V)$ 中任意两个对象局部同构的群胚值栈。对阿贝尔群层 $A$，$A$-band 还给出 $\underline{\operatorname{Aut}}(x)\cong A|_V$，与限制相容，并把对象同构诱导的共轭作用识别为 $A|_V$ 的恒等。

</div>

<div data-mb-solution="ct-50-11-answer" data-mb-for="ct-50-11">

**答案 50.11.** 固定阿贝尔群层 $A$，切片站点上的 $H^2(U,A)$ 分类 $A$-banded gerbes 的保 band 等价类。零类是 $BA|_U$，恰好对应有全局对象的 gerbes。给定全局对象 $x$，取 $\underline{\operatorname{Iso}}(x,-)$ 得到等价到 $A$-torsors 的栈。

</div>

<div data-mb-solution="ct-50-12-answer" data-mb-for="ct-50-12">

**答案 50.12.** 设 $\phi_i$ 为右 $G$-torsor 的局部平凡化。过渡 $\phi_i\phi_j^{-1}$ 是左乘 $g_{ij}$，因此三重交上的复合给出 $g_{ij}g_{jk}=g_{ik}$。第 $i$ 个平凡化再左乘 $h_i$ 时，过渡变为 $h_i g_{ij}h_j^{-1}$。

对圆周上的这两个连通开弧，过渡由两个重叠分量上的值 $(a,b)\in(\mathbb Z/2)^2$ 决定。改换平凡化同时给 $a,b$ 加上 $h_U-h_V$。故 $b-a$ 完全分类，共有两个同构类。全局截面在两开弧上分别由常数 $s_U,s_V$ 表示，要求 $s_U-s_V=a=b$。所以只有平凡类有全局截面，$(a,b)=(0,1)$ 无全局截面。

</div>

<div data-mb-solution="ct-50-13-answer" data-mb-for="ct-50-13">

**答案 50.13.** Higher stack 是满足超下降的 space-valued 或 $\infty$-groupoid-valued sheaf。

</div>

<div data-mb-solution="ct-50-14-answer" data-mb-for="ct-50-14">

**答案 50.14.** 群胚取 nerve 得到 $1$-截断空间，函子与自然同构给出相应的映射空间。逐点取 nerve 将群胚下降的群胚极限识别为空间的 Čech 极限，反向用基本群胚恢复局部对象、过渡和相容性。有限截断的空间值层超完备，故这给出群胚值栈与超完备空间值层的 $1$-截断部分的等价。

</div>

<div data-mb-solution="ct-50-15-answer" data-mb-for="ct-50-15">

**答案 50.15.** Stack 条件给 $F(U)\to\operatorname{Desc}(F,U_\bullet)$ 的完全忠实性。相容的局部同构族正是 descent groupoid 中两个 descent data 之间的态射，因此唯一来自全局同构，说明 isomorphism presheaf 满足 sheaf 条件。

</div>

## 第五十一章

[返回章末练习](51_categorical_galois_theory_descent_and_effective_descent.md#练习)

<div data-mb-solution="ct-51-1-answer" data-mb-for="ct-51-1">

**答案 51.1.** Descent datum 是 $X\to E$ 配同构 $\pi_1^*X\simeq\pi_2^*X$，满足三重纤维积上的 cocycle 条件。

</div>

<div data-mb-solution="ct-51-2-answer" data-mb-for="ct-51-2">

**答案 51.2.** Descent category 的对象为带 descent datum 的对象，态射为与 datum 相容的态射。

</div>

<div data-mb-solution="ct-51-3-answer" data-mb-for="ct-51-3">

**答案 51.3.** $\operatorname{cmp}_p$ 将 $Y\to B$ 送到 $p^*Y=E\times_BY$ 及其典范下降数据。沿 $E\times_BE$ 的两个投影拉回后，都得到 $E\times_BE\times_BY$。用两个识别给出过渡同构，三重交上的复合及对角条件来自拉回泛性质。

</div>

<div data-mb-solution="ct-51-4-answer" data-mb-for="ct-51-4">

**答案 51.4.** $p$ 是有效下降态射，若比较函子 $\operatorname{cmp}_p:\mathcal C_{/B}\to\operatorname{Desc}(p)$ 是等价。

</div>

<div data-mb-solution="ct-51-5-answer" data-mb-for="ct-51-5">

**答案 51.5.** 若 $p$ 是同构，则 $E\times_BE\cong E$，沿对角线的条件迫使过渡同构为恒等。于是 $\operatorname{Desc}(p)\to\mathcal C_{/E}$ 与拉回 $p^*$ 都是等价，故比较函子 $\operatorname{cmp}_p$ 为等价。

</div>

<div data-mb-solution="ct-51-6-answer" data-mb-for="ct-51-6">

**答案 51.6.** Grothendieck topos 是 Barr 正合范畴，其中上满也是正则上满。由定理 51.6，上满 $p$ 的下降比较 $\operatorname{cmp}_p$ 是等价。核偶的余等化子保证相容态射唯一下降，而正合性还把对象的过渡关系实现为其商的核偶。反过来，若比较是等价，则 $p^*$ 保守。把 $p$ 分解为上满再接单态 $m$，由于 $p^*m$ 是同构，$m$ 也是同构，所以 $p$ 上满。

</div>

<div data-mb-solution="ct-51-7-answer" data-mb-for="ct-51-7">

**答案 51.7.** 伴随 $\Sigma_p\dashv p^*$ 的单子 $T=p^*\Sigma_p$ 将 $q:X\to E$ 送到 $E\times_BX\to E$。用广义元素写，作用 $a:TX\to X$ 满足 $a(q(x),x)=x$ 与 $a(e'',a(e',x))=a(e'',x)$。过渡 $\theta_{e,e'}$ 以 $a(e',-)$ 给出，反向过渡由 $a(e,-)$ 给出，单位律和乘法律保证它们互逆并满足三重相容。反过来由过渡定义 $a$，两式也成立。该识别把单子比较函子送到 $\operatorname{cmp}_p$，于是右伴随 $p^*$ 具有单子性，当且仅当 $p$ 是有效下降态射。

</div>

<div data-mb-solution="ct-51-8-answer" data-mb-for="ct-51-8">

**答案 51.8.** 结构由伴随 $I:\mathcal C\rightleftarrows\mathcal X:H$、单位与余单位，以及扩张类 $\mathcal E,\mathcal F$ 组成。两类均包含同构、在所需拉回下稳定并对复合封闭，且 $I(\mathcal E)\subseteq\mathcal F$、$H(\mathcal F)\subseteq\mathcal E$。可容许性要求各扩张切片上的右伴随 $H^B$ 完全忠实。

</div>

<div data-mb-solution="ct-51-9-answer" data-mb-for="ct-51-9">

**答案 51.9.** 平凡覆盖是单位自然性方块为拉回的扩张。覆盖是在某个单子扩张 $q:B'\to B$ 下拉回为平凡覆盖的扩张。这里的单子性针对指定扩张类所成的切片 $\mathcal C^{\mathcal E}_{/B}\to\mathcal C^{\mathcal E}_{/B'}$。

</div>

<div data-mb-solution="ct-51-10-answer" data-mb-for="ct-51-10">

**答案 51.10.** 在可容许的 Galois 结构中，$B$ 上平凡覆盖可写为 $B\times_{HIB}HQ\to B$，其中 $Q\to IB$ 属于 $\mathcal F$。沿 $h:B'\to B$ 拉回，用 $H$ 保持拉回和单位的自然性，将它写为
$$
B'\times_{HIB'}H(IB'\times_{IB}Q)\longrightarrow B'.
$$
因 $\mathcal F$ 在拉回下稳定，$IB'\times_{IB}Q\to IB'$ 仍是扩张。所以上式属于右伴随 $H^{B'}$ 的本质像。该右伴随由可容许性全忠实，其单位在本质像上是同构，故拉回仍为平凡覆盖。

</div>

<div data-mb-solution="ct-51-11-answer" data-mb-for="ct-51-11">

**答案 51.11.** 正规扩张 $p$ 是满足 $p^*p$ 为平凡覆盖的单子扩张，也就是被自身分裂的单子扩张。

</div>

<div data-mb-solution="ct-51-12-answer" data-mb-for="ct-51-12">

**答案 51.12.** 对正规扩张，把 $I$ 应用于核偶群胚 $E\times_BE\rightrightarrows E$。两个投影都为平凡覆盖，反射保持定义复合所需的拉回，所以反射后的图形有内部群胚的复合。

</div>

<div data-mb-solution="ct-51-13-answer" data-mb-for="ct-51-13">

**答案 51.13.** 在 admissible Galois 结构中，单子扩张 $p:E\to B$ 分裂的覆盖由 Galois 预群胚 $\operatorname{Gal}_\Gamma(p)$ 上的内部离散纤维化分类，纤维化各分量属于 $\mathcal F$。单子性先保证在扩张切片中从下降数据恢复对象与态射。$p$ 正规时，反射还保留核偶的可复合对的拉回，此时可用内部群胚及其作用表述分类。

</div>

<div data-mb-solution="ct-51-14-answer" data-mb-for="ct-51-14">

**答案 51.14.** 对有限 Galois 扩张 $L/K$，有
$$
L\otimes_K L\xrightarrow{\sim}\prod_{\sigma\in G}L,\qquad
a\otimes b\longmapsto (a\sigma(b))_\sigma.
$$
在 $\sigma$ 分量，两个结构映射分别为恒等与 $\sigma$，下降同构的逆与 $v\mapsto 1\otimes v$ 复合得到 $\sigma$-半线性的 $\rho_\sigma$。三重张量积的分量 $a\otimes b\otimes c\mapsto a\sigma(b)\sigma\tau(c)$ 把过渡律写成 $\rho_\sigma\rho_\tau=\rho_{\sigma\tau}$。这也识别了相容态射。

对 $\mathbb C/\mathbb R$，假设共轭元素对应半线性对合 $c$。任取 $v\in V$，令 $u=(v+c(v))/2$、$w=(v-c(v))/(2i)$。由 $c^2=1$ 和半线性，$u,w$ 均在不动子空间 $V^c$ 中，且 $v=u+iw$。若 $u+iw=0$，施加 $c$ 得 $u-iw=0$，所以 $u=w=0$。由此 $\mathbb C\otimes_{\mathbb R}V^c\to V$ 是同构，且与共轭作用相容。

</div>

<div data-mb-solution="ct-51-15-answer" data-mb-for="ct-51-15">

**答案 51.15.** 同构 $e:E'\simeq E$ 诱导的拉回等价 $\mathcal C_{/E}\simeq\mathcal C_{/E'}$ 将二重、三重重叠及其下降相容性分别运输为 $pe$ 的相应数据。在所得等价 $\operatorname{Desc}(p)\simeq\operatorname{Desc}(pe)$ 下，$\operatorname{cmp}_p$ 与 $\operatorname{cmp}_{pe}$ 对应，故两者同时为等价。

</div>

## 第五十二章

[返回章末练习](52_polynomial_functors_species_analytic_functors_and_w_types.md#练习)

<div data-mb-solution="ct-52-1-answer" data-mb-for="ct-52-1">

**答案 52.1.** 由 $I\xleftarrow{s}E\xrightarrow pB\xrightarrow tJ$ 定义 $P=\Sigma_t\Pi_ps^*:\mathcal C_{/I}\to\mathcal C_{/J}$。

</div>

<div data-mb-solution="ct-52-2-answer" data-mb-for="ct-52-2">

**答案 52.2.** 当 $I=J=1$，$\Pi_p$ 在每个 $b$ 上给 $X^{E_b}$，$\Sigma_t$ 对 $b\in B$ 求和，得 $P(X)=\sum_{b\in B}X^{E_b}$。

</div>

<div data-mb-solution="ct-52-3-answer" data-mb-for="ct-52-3">

**答案 52.3.** Container 是 shapes 集合 $B$ 与 positions 映射 $E\to B$，扩张为 $X\mapsto\sum_{b\in B}X^{E_b}$。

</div>

<div data-mb-solution="ct-52-4-answer" data-mb-for="ct-52-4">

**答案 52.4.** 容器 $E\to B$ 给出一元多项式 $1\leftarrow E\to B\to1$，扩张为 $\sum_{b\in B}X^{E_b}$。若 $\eta$ 是从此扩张到由 $E'\to B'$ 得到的扩张的自然变换，取 $X=E_b$ 并应用 $\eta_{E_b}$ 到 $(b,\operatorname{id}_{E_b})$，得到形状 $g(b)$ 与位置映射 $h_b:E'_{g(b)}\to E_b$。对任意标号 $x:E_b\to X$，沿 $x$ 的自然性给出 $\eta_X(b,x)=(g(b),x\circ h_b)$。反过来，给定这些形状和位置映射，公式对标号的后复合自然，故定义一个自然变换。

</div>

<div data-mb-solution="ct-52-5-answer" data-mb-for="ct-52-5">

**答案 52.5.** Species 是函子 $F:\mathbf{FinBij}\to\mathbf{Set}$。

</div>

<div data-mb-solution="ct-52-6-answer" data-mb-for="ct-52-6">

**答案 52.6.** 解析函子为
$$
\widehat F(X)=\sum_{n\ge0}F[n]\times_{\Sigma_n}X^n.
$$

</div>

<div data-mb-solution="ct-52-7-answer" data-mb-for="ct-52-7">

**答案 52.7.** 若 $F[n]=1$，则 $\widehat F(X)=\sum_nX^n/\Sigma_n$，即有限多重集。

</div>

<div data-mb-solution="ct-52-8-answer" data-mb-for="ct-52-8">

**答案 52.8.** $\Sigma_n$ 同时重排结构标号和标签位置；取商即遗忘具体编号。

</div>

<div data-mb-solution="ct-52-9-answer" data-mb-for="ct-52-9">

**答案 52.9.** W-type 是 $P$ 的初代数。令 $X_0=\varnothing$，$X_{n+1}=1\sqcup X_n^3$，大小依次为 $0,1,2,9$。把第一项的元素解释为叶，三重积解释为有序的三个子树，就得到高度小于 $n$ 的有限有序三叉树。链的余极限含所有这类有限树。若 $\beta:1\sqcup B^3\to B$，先把叶送到 $\beta$ 在零元项上的值，再把三叉结点送到 $\beta$ 作用于三个子树的像所得的值。按高度递归构造同态，代数交换条件在每一步唯一决定它。

</div>

<div data-mb-solution="ct-52-10-answer" data-mb-for="ct-52-10">

**答案 52.10.** $1+X$-代数是对象 $A$ 配零点 $z$ 与后继 $s$。自然数对象的泛性质要求到每个这样的对象有唯一态射，保持零点和后继。这正是该代数范畴的初性。在集合中对应的函数由 $n\mapsto s^n(z)$ 给出。

</div>

<div data-mb-solution="ct-52-11-answer" data-mb-for="ct-52-11">

**答案 52.11.** 多项式单子是多项式函子配满足单子律的单位 $\eta:\operatorname{id}\to P$ 和乘法 $\mu:P^2\to P$。两者都是与多项式强度相容的笛卡尔自然变换，其自然性方块为拉回。

</div>

<div data-mb-solution="ct-52-12-answer" data-mb-for="ct-52-12">

**答案 52.12.** 列表函子的单位把元素送到单元素列表，乘法展平列表的列表。把整个列表放入一个单元素外层列表再展平，或先把每个元素包成单元素列表再展平，所得都是原列表，这给出两条单位律。乘法的结合律来自拼接的结合律。

</div>

<div data-mb-solution="ct-52-13-answer" data-mb-for="ct-52-13">

**答案 52.13.** 对 pullback $X\times_ZY$，逐个 shape 有
$$
(X\times_ZY)^{E_b}\cong X^{E_b}\times_{Z^{E_b}}Y^{E_b}.
$$
而 $P(X)\times_{P(Z)}P(Y)$ 中两边元素必须有同一 shape $b$，故它分解为上述 pullback 的不交并，等于 $P(X\times_ZY)$。

对 $D=\{0,1\}$，$Q(D\times D)\to Q(D)\times Q(D)$ 把一对无序的坐标对送到两份投影多重集。只要任一份多重集有重复，匹配方式就唯一。两份都等于 $[0,1]$ 时恰有两种，分别为 $\{(0,0),(1,1)\}$ 与 $\{(0,1),(1,0)\}$。故目标九个点中一个有两个原像，其余八个各有一个。

</div>

## 第五十三章

[返回章末练习](53_infinity_cosmoi_model_independent_infinity_category_theory.md#练习)

<div data-mb-solution="ct-53-1-answer" data-mb-for="ct-53-1">

**答案 53.1.** 它是映射对象为拟范畴的单纯富范畴，并配有满足封闭性和表示性公理的 isofibration 类。定义 53.1 具体列出所需的富极限、余张量、Leibniz 余张量和映射对象上的提升条件。

</div>

<div data-mb-solution="ct-53-2-answer" data-mb-for="ct-53-2">

**答案 53.2.** 例子包括 quasi-categories、完全 Segal 空间、以及将等价边全部标记的自然标记 quasi-categories。对 quasi-category 的模型，富映射对象是整个 $\operatorname{Fun}(A,B)$，其中还含有不可逆的自然变换；指定的 isofibrations 是有等价提升性质的内纤维化。对其余两个模型，要配合该模型的单纯富化与指定的 isofibrations 验证定义 53.1。

</div>

<div data-mb-solution="ct-53-3-answer" data-mb-for="ct-53-3">

**答案 53.3.** $\mathcal K_2$ 与 $\mathcal K$ 同对象，Hom category 为 $h\operatorname{map}_{\mathcal K}(A,B)$。

</div>

<div data-mb-solution="ct-53-4-answer" data-mb-for="ct-53-4">

**答案 53.4.** Quasi-category 的同伦范畴以 0-单纯形为对象，1-单纯形按 2-单纯形同伦取商；内角填充保证复合，取商后为普通范畴。

</div>

<div data-mb-solution="ct-53-5-answer" data-mb-for="ct-53-5">

**答案 53.5.** Equivalence 是在 homotopy 2-category $\mathcal K_2$ 中成为等价的态射。

</div>

<div data-mb-solution="ct-53-6-answer" data-mb-for="ct-53-6">

**答案 53.6.** Isofibration 是 $\infty$-cosmos 公理指定的 fibration-like maps，支持等价提升并在 pullback 下稳定。

</div>

<div data-mb-solution="ct-53-7-answer" data-mb-for="ct-53-7">

**答案 53.7.** Isofibration 的 pullback 稳定是 $\infty$-cosmos 公理之一。

</div>

<div data-mb-solution="ct-53-8-answer" data-mb-for="ct-53-8">

**答案 53.8.** $\infty$-cosmos 中 adjunction 是 $\mathcal K_2$ 中的 adjunction，配单位、余单位并满足三角恒等式。

</div>

<div data-mb-solution="ct-53-9-answer" data-mb-for="ct-53-9">

**答案 53.9.** 若 $f\dashv u$ 且 $c$ 表示 $D$ 的 colimit，则
$$
\mathcal K_2(fc,y)\cong\mathcal K_2(c,uy)\cong\lim\mathcal K_2(D-,uy)\cong\lim\mathcal K_2(fD-,y).
$$

</div>

<div data-mb-solution="ct-53-10-answer" data-mb-for="ct-53-10">

**答案 53.10.** 在第五十三章的方差约定下，广义态射 $A\nrightarrow B$ 给出 isofibration $M\to A\times B$。在 $\mathcal K/B$ 中对 $A$ 作 Cartesian 提升，在 $\mathcal K/A$ 中对 $B$ 作 coCartesian 提升，并且 $M$ 在 $\mathcal K/(A\times B)$ 中是群胚性的。这给出对 $A$ 反变、对 $B$ 协变的传输。

</div>

<div data-mb-solution="ct-53-11-answer" data-mb-for="ct-53-11">

**答案 53.11.** 先用终态射 $B\to1$ 和 $\partial\Delta^1\hookrightarrow\Delta^1$ 的 Leibniz 余张量得到取端点的 isofibration $B^{\Delta^1}\to B\times B$。沿 $f\times\operatorname{id}_B:A\times B\to B\times B$ 拉回，得到表示 $f$ 的逗号对象 $f\downarrow B$。箭头对象表示恒等函子，其 module 的两种提升以及群胚性在这个变基下保留。在 quasi-category 模型中，$(a,b)$ 上的纤维是从 $fa$ 到 $b$ 的映射空间，即 $\operatorname{Map}_B(fa,b)$。

</div>

<div data-mb-solution="ct-53-12-answer" data-mb-for="ct-53-12">

**答案 53.12.** $\infty$-cosmos 抽取不同 $\infty$-category 模型共有结构，使伴随、极限、Kan 延拓等定理可跨模型转移。

</div>

<div data-mb-solution="ct-53-13-answer" data-mb-for="ct-53-13">

**答案 53.13.** Equivalence 按定义是在 homotopy 2-category 中为等价。2-category 中等价 1-态射由拟逆和单位余单位给出；拟逆可反向复合，且若两个复合因子中任意两个为等价，第三个也由拟逆复合得到。因此满足 $2$-out-of-$3$。

</div>

## 第五十四章

[返回章末练习](54_orthogonality_factorization_systems_and_weak_factorization.md#练习)

<div data-mb-solution="ct-54-1-answer" data-mb-for="ct-54-1">

**答案 54.1.** $f\perp g$ 指任意以 $f$ 为左边、$g$ 为右边的交换方块存在唯一对角填充。

</div>

<div data-mb-solution="ct-54-2-answer" data-mb-for="ct-54-2">

**答案 54.2.** 若 $\mathcal S\subseteq\mathcal T$，正交于 $\mathcal T$ 中所有态射当然正交于 $\mathcal S$ 中所有态射，故 ${}^\perp\mathcal T\subseteq{}^\perp\mathcal S$；右正交同理。

</div>

<div data-mb-solution="ct-54-3-answer" data-mb-for="ct-54-3">

**答案 54.3.** 正交因子化系统是态射类 $(\mathcal E,\mathcal M)$，每个态射分解为 $me$，且 $\mathcal E={}^\perp\mathcal M$、$\mathcal M=\mathcal E^\perp$。

</div>

<div data-mb-solution="ct-54-4-answer" data-mb-for="ct-54-4">

**答案 54.4.** 两个分解 $me=m'e'$ 之间由 $e\perp m'$ 与 $e'\perp m$ 得到互逆比较态射；唯一填充保证复合为恒等。

</div>

<div data-mb-solution="ct-54-5-answer" data-mb-for="ct-54-5">

**答案 54.5.** 每个函数 $f:X\to Y$ 可分成到像的满射 $e:X\to\operatorname{im}f$ 和像包含 $m:\operatorname{im}f\to Y$。设满射 $e':A\to B$ 在一个交换方块的左边，单射 $m':U\to V$ 在右边，上边为 $a$、下边为 $b$。对 $t\in B$，令填充 $h(t)$ 为 $a$ 在非空纤维 $(e')^{-1}(t)$ 上的值。方块交换使这一纤维的像都在 $(m')^{-1}(b(t))$ 内，单射性保证该值唯一。由此得到且唯一得到 $he'=a$、$m'h=b$。

最后核对两类确是彼此的正交类。若 $f=me$ 左正交于所有单射，用 $f$ 对像包含 $m$ 提升，以上边 $e$、下边 $\operatorname{id}_Y$ 给方块，得到 $m$ 的右逆，因此 $m$ 可逆而 $f$ 满射。若 $f$ 右正交于所有满射，用到像的满射 $e$ 对 $f$ 提升，以上边 $\operatorname{id}_X$、下边 $m$ 给方块，得到 $e$ 的左逆，因此 $e$ 可逆而 $f$ 单射。

</div>

<div data-mb-solution="ct-54-6-answer" data-mb-for="ct-54-6">

**答案 54.6.** $X$ 为 $\mathcal S$-局部，若对每个 $s:A\to B$，$\mathcal C(B,X)\to\mathcal C(A,X)$ 为双射。

</div>

<div data-mb-solution="ct-54-7-answer" data-mb-for="ct-54-7">

**答案 54.7.** $s\perp(X\to1)$ 的填充正是把任意 $A\to X$ 唯一延拓为 $B\to X$，等价于上述 Hom 映射双射。

</div>

<div data-mb-solution="ct-54-8-answer" data-mb-for="ct-54-8">

**答案 54.8.** 弱因子化系统是 $(\mathcal L,\mathcal R)$，每个态射分解为 $rl$，且 $\mathcal L$、$\mathcal R$ 由相互提升性质刻画，提升不要求唯一。

</div>

<div data-mb-solution="ct-54-9-answer" data-mb-for="ct-54-9">

**答案 54.9.** 正交因子化系统已给出所需分解。设 $f=m e$ 对右类中每条态射有左提升性。用 $f$ 对 $m$ 提升，得到 $s$ 满足 $s f=e$、$m s=\operatorname{id}$。于是 $sm$ 和恒等态射都是由 $e\perp m$ 给出的同一方块的填充，故 $sm=\operatorname{id}$。所以 $m$ 可逆，$f$ 属于左类。对偶论证识别右类。两类原本互相正交，亦已互相满足所需的存在提升性。

</div>

<div data-mb-solution="ct-54-10-answer" data-mb-for="ct-54-10">

**答案 54.10.** 设 $f:A\to B$ 在箭头范畴中是 $g:C\to D$ 的收缩子，收缩数据为 $i_A,i_B,r_A,r_B$，其中 $r_Ai_A=\operatorname{id}_A$、$r_Bi_B=\operatorname{id}_B$。假设 $g\in\mathcal L$，给定对 $p:X\to Y$ 的任意方块，其左边为 $f$，上下边为 $a:A\to X$、$b:B\to Y$。把上下边换成 $ar_A$、$br_B$，就得到左边为 $g$ 的方块，因为 $r_Bg=fr_A$。若 $p\in\mathcal R$，该新方块有填充 $h:D\to X$。原方块用 $hi_B$ 填充，因为 $hi_Bf=hgi_A=ar_Ai_A=a$ 且 $p h i_B=b r_B i_B=b$。故 $f\in\mathcal L$。对偶论证得到 $\mathcal R$ 对收缩封闭。

</div>

<div data-mb-solution="ct-54-11-answer" data-mb-for="ct-54-11">

**答案 54.11.** 同构与任意态射正交，所以属于两类。若 $e_1,e_2\in\mathcal E$，则对任意 $m\in\mathcal M$ 的提升问题可先用 $e_1\perp m$ 再用 $e_2\perp m$ 逐步唯一填充，故 $e_2e_1\in\mathcal E$；$\mathcal M$ 的复合封闭对偶。

</div>

## 第五十五章

[返回章末练习](55_sketches_doctrines_and_categorical_theories.md#练习)

<div data-mb-solution="ct-55-1-answer" data-mb-for="ct-55-1">

**答案 55.1.** Sketch 是小范畴配一族指定锥和指定余锥。

</div>

<div data-mb-solution="ct-55-2-answer" data-mb-for="ct-55-2">

**答案 55.2.** Sketch 在 $\mathcal C$ 中的模型是函子 $\mathcal S\to\mathcal C$，把指定锥送为极限锥、指定余锥送为余极限余锥。

</div>

<div data-mb-solution="ct-55-3-answer" data-mb-for="ct-55-3">

**答案 55.3.** 空 sketch 没有额外条件，因此模型就是所有函子 $\mathcal S\to\mathcal C$，态射为自然变换。

</div>

<div data-mb-solution="ct-55-4-answer" data-mb-for="ct-55-4">

**答案 55.4.** 有限积理论是带有限积的小范畴；模型是保持有限积的函子。

</div>

<div data-mb-solution="ct-55-5-answer" data-mb-for="ct-55-5">

**答案 55.5.** 群对象由 $m:G\times G\to G$、$e:1\to G$、$i:G\to G$ 及群公理交换图组成，这些只用有限积。

</div>

<div data-mb-solution="ct-55-6-answer" data-mb-for="ct-55-6">

**答案 55.6.** Doctrine 指定一类结构及保持该结构的函子，如 finite product、finite limit、regular、coherent、geometric doctrine。

</div>

<div data-mb-solution="ct-55-7-answer" data-mb-for="ct-55-7">

**答案 55.7.** 若 doctrine 更强，则保持其结构的函子自动保持较弱 doctrine 的结构，因此模型类包含关系反向。

</div>

<div data-mb-solution="ct-55-8-answer" data-mb-for="ct-55-8">

**答案 55.8.** Essentially algebraic theory 允许部分运算，其定义域由有限极限条件给出；等价地可由有限极限 sketch 表示。

</div>

<div data-mb-solution="ct-55-9-answer" data-mb-for="ct-55-9">

**答案 55.9.** 小范畴的复合只定义在 $M\times_OM$ 上，这是 pullback 定义域，故是 essentially algebraic。

</div>

<div data-mb-solution="ct-55-10-answer" data-mb-for="ct-55-10">

**答案 55.10.** 用 sorts $O,M$、源靶 $s,t$、恒等 $e$、pullback $M\times_OM$ 和复合 $c$，再加入结合与单位交换图，即得到小范畴的有限极限 sketch。

</div>

<div data-mb-solution="ct-55-11-answer" data-mb-for="ct-55-11">

**答案 55.11.** 定理 55.12 取小的纯极限 sketch，并要求每个指定锥的指标范畴的态射数严格小于无限正则基数 $\kappa$。若目标 $\mathcal C$ 局部 $\kappa$-可表现，则模型范畴局部 $\kappa$-可表现，且包含到函子范畴的函子保持 $\kappa$-滤过余极限。集合值有限极限 sketch 可取 $\kappa=\omega$。本章的两个指定互异点的集合由有限混合 sketch 刻画，其模型范畴缺少相应的余等化子，说明混合情形需要另核对余极限存在。

</div>

<div data-mb-solution="ct-55-12-answer" data-mb-for="ct-55-12">

**答案 55.12.** 模型是满足保持指定锥/余锥条件的函子；模型间态射仍是普通自然变换，所以模型范畴是函子范畴的 full subcategory。

</div>

<div data-mb-solution="ct-55-13-answer" data-mb-for="ct-55-13">

**答案 55.13.** 若 $M:\mathcal S\to\mathcal C$ 把指定锥送为极限锥，且 $F:\mathcal C\to\mathcal D$ 保持这些极限，则 $FM$ 也把它们送为极限锥；指定余锥同理。自然变换后合成仍为自然变换，故得到模型范畴间函子。

</div>

## 第五十六章

[返回章末练习](56_idempotents_karoubi_envelopes_and_absolute_colimits.md#练习)

<div data-mb-solution="ct-56-1-answer" data-mb-for="ct-56-1">

**答案 56.1.** 幂等态射是满足 $e^2=e$ 的自态射 $e:X\to X$。

</div>

<div data-mb-solution="ct-56-2-answer" data-mb-for="ct-56-2">

**答案 56.2.** 幂等 $e$ 分裂，若存在 $r:X\to Y$、$s:Y\to X$，使 $rs=\operatorname{id}_Y$ 且 $sr=e$。

</div>

<div data-mb-solution="ct-56-3-answer" data-mb-for="ct-56-3">

**答案 56.3.** 两个分裂 $e=sr=s'r'$ 给 $u=r's$ 与 $v=rs'$；计算得 $vu=\operatorname{id}$、$uv=\operatorname{id}$。

</div>

<div data-mb-solution="ct-56-4-answer" data-mb-for="ct-56-4">

**答案 56.4.** $\operatorname{Kar}(\mathcal C)$ 的对象为 $(X,e)$，其中 $e$ 幂等；态射 $f:(X,e)\to(Y,d)$ 满足 $f=dfe$。

</div>

<div data-mb-solution="ct-56-5-answer" data-mb-for="ct-56-5">

**答案 56.5.** 若 $p$ 是 $(X,e)$ 上幂等，则 $(X,p)$ 存在，$p:(X,e)\to(X,p)$ 与 $p:(X,p)\to(X,e)$ 给出分裂。

</div>

<div data-mb-solution="ct-56-6-answer" data-mb-for="ct-56-6">

**答案 56.6.** 从 $(X,\operatorname{id})$ 到 $(Y,\operatorname{id})$ 的态射条件为空条件，故 Hom 集与 $\mathcal C(X,Y)$ 相同。

</div>

<div data-mb-solution="ct-56-7-answer" data-mb-for="ct-56-7">

**答案 56.7.** 幂等完备范畴是每个幂等都分裂的范畴。

</div>

<div data-mb-solution="ct-56-8-answer" data-mb-for="ct-56-8">

**答案 56.8.** 嵌入全忠实；任意 $(X,e)$ 中 $e$ 在 $\mathcal C$ 分裂，所以 $(X,e)$ 同构于某个 $(Y,\operatorname{id})$，故本质满。

</div>

<div data-mb-solution="ct-56-9-answer" data-mb-for="ct-56-9">

**答案 56.9.** 绝对余极限是被所有函子保持的余极限。

</div>

<div data-mb-solution="ct-56-10-answer" data-mb-for="ct-56-10">

**答案 56.10.** 若 $qf=qg$、$qs=\operatorname{id}$、$ft=\operatorname{id}$、$gt=sq$，任意余等化 $f,g$ 的 $h$ 都满足 $h=hft=hgt=hsq$。若 $kq=h$，则 $k=kqs=hs$，所以分解唯一。任何函子都保持这四条等式，像图形仍给出余等化子。

在幺半群 $\{1,e\}$ 的单对象范畴中，余等化 $\operatorname{id}_X,e$ 的唯一候选是 $e$。但 $1\circ e=e\circ e$，分解失去唯一性。在 Karoubi 包络中取 $q=e:X\to(X,e)$、$s=e:(X,e)\to X$ 及 $t=\operatorname{id}_X$，这时 $qs=e=\operatorname{id}_{(X,e)}$，$et=sq=e$，另外两条分裂等式直接成立，故得到绝对余等化子。

</div>

<div data-mb-solution="ct-56-11-answer" data-mb-for="ct-56-11">

**答案 56.11.** 普通范畴是 Cauchy 完备的，当且仅当每个幂等态射都分裂。对富范畴的一般绝对权重刻画见外部输入定理 56.12。

</div>

<div data-mb-solution="ct-56-12-answer" data-mb-for="ct-56-12">

**答案 56.12.** 若 $\mathcal D$ 幂等完备，沿 $\mathcal C\to\operatorname{Kar}(\mathcal C)$ 限制给出函子范畴等价
$$
\operatorname{Fun}(\operatorname{Kar}(\mathcal C),\mathcal D)
\simeq \operatorname{Fun}(\mathcal C,\mathcal D).
$$
扩张由在 $\mathcal D$ 中选择幂等分裂构造。两个扩张之间恰有一个与原函子识别相容的自然同构，见命题 56.13。

</div>

<div data-mb-solution="ct-56-13-answer" data-mb-for="ct-56-13">

**答案 56.13.** $\operatorname{Kar}(\mathcal C)$ 已幂等完备，因此由幂等完备范畴嵌入其 Karoubi 包络为等价，得到
$$
\operatorname{Kar}(\operatorname{Kar}(\mathcal C))\simeq\operatorname{Kar}(\mathcal C).
$$

</div>

## 附录 A

[返回章末练习](A_universes_and_size.md#练习)

<div data-mb-solution="ct-a-1-answer" data-mb-for="ct-a-1">

**答案 A.1.** $\mathbf{Set}_{\mathcal U}$ 的对象集可取为
$\mathcal U$。若它是 $\mathcal U$-小的，则存在
$x\in\mathcal U$ 与 $\mathcal U$ 双射。由于
$\mathcal P(x)\in\mathcal U$ 且 $\mathcal U$ 传递，有注入
$\mathcal P(x)\hookrightarrow\mathcal U\cong x$，与 Cantor 定理矛盾。

</div>

<div data-mb-solution="ct-a-2-answer" data-mb-for="ct-a-2">

**答案 A.2.** 若 $\mathcal C,\mathcal D$ 为 $\mathcal U$-小，函子由
$\operatorname{Ob}(\mathcal C)\to\operatorname{Ob}(\mathcal D)$
和
$\operatorname{Mor}(\mathcal C)\to\operatorname{Mor}(\mathcal D)$
两函数编码，并受源、靶、恒等和复合等式约束。两个函数集均为
$\mathcal U$-小，满足这些等式的子集仍为 $\mathcal U$-小。

</div>

<div data-mb-solution="ct-a-3-answer" data-mb-for="ct-a-3">

**答案 A.3.** 选择原则用于对每个 $D\in\mathcal D$ 同时选择
$G(D)\in\mathcal C$ 和同构 $F(GD)\cong D$。默认
$\operatorname{Ob}(\mathcal D)$ 为 $\mathcal V$-小集合，所以这是
$\mathcal V$-小族上的选择；后续态射作用由完全忠实性唯一决定，不再需要选择。若对象超出固定 universe 成为真类，则该论证会需要本书没有假设的全局选择。

</div>

## 附录 B

[返回章末练习](B_simplex_category_and_nerve_details.md#练习)

<div data-mb-solution="ct-b-1-answer" data-mb-for="ct-b-1">

**答案 B.1.** 例 $\alpha(0)=0,\alpha(1)=2,\alpha(2)=2$。像为 $\{0,2\}$，先满射 $[2]\to[1]$ 给 $0\mapsto0,1,2\mapsto1$，再单射 $[1]\to[4]$ 给 $0\mapsto0,1\mapsto2$。

</div>

<div data-mb-solution="ct-b-2-answer" data-mb-for="ct-b-2">

**答案 B.2.** 对 $k\in[n-2]$，两边都把 $k$ 送到 $[n]$ 中漏掉 $i$ 和 $j$ 后的第 $k$ 个元素；逐点相等。

</div>

<div data-mb-solution="ct-b-3-answer" data-mb-for="ct-b-3">

**答案 B.3.** $\Lambda_1^3$ 是 $\Delta^3$ 的四个二维面中去掉第 1 个面的并。第 $i$ 个面为漏掉顶点 $i$ 的面，所以缺失面是 $(0,2,3)$；保留的三个面是 $(1,2,3)$、$(0,1,3)$、$(0,1,2)$。

</div>

## 附录 C

[返回章末练习](C_universal_property_templates.md#练习)

<div data-mb-solution="ct-c-1-answer" data-mb-for="ct-c-1">

**答案 C.1.** 设 $(P,p_A,p_B)$ 与 $(Q,q_A,q_B)$ 都是
$A,B$ 的积。由 $Q$ 的泛性质有唯一
$u:P\to Q$ 满足 $q_Au=p_A,q_Bu=p_B$；由 $P$ 的泛性质有唯一
$v:Q\to P$ 满足 $p_Av=q_A,p_Bv=q_B$。于是 $vu$ 与
$\operatorname{id}_P$ 经 $p_A,p_B$ 后相同，故 $vu=\operatorname{id}_P$；
同理 $uv=\operatorname{id}_Q$。任何保持两投影的 $P\to Q$ 都由
$Q$ 的泛性质等于 $u$，所以唯一性只针对保持投影的同构。

</div>

<div data-mb-solution="ct-c-2-answer" data-mb-for="ct-c-2">

**答案 C.2.** 自由群 $F(S)$ 表示函子
$G\mapsto\mathbf{Set}_{\mathcal U}(S,U G)$。表示映射
$$
\mathbf{Grp}(F(S),G)\to\mathbf{Set}_{\mathcal U}(S,UG)
$$
把群同态限制到生成元 $S$；逆映射把集合函数唯一延拓为群同态。对
$h:G\to H$，限制 $h\bar f$ 得 $Uh\circ f$，故该双射对 $G$ 自然。

</div>

<div data-mb-solution="ct-c-3-answer" data-mb-for="ct-c-3">

**答案 C.3.** 双射由 currying 给出：
$$
\mathbf{Set}_{\mathcal U}(X\times A,Y)
\cong\mathbf{Set}_{\mathcal U}(X,Y^A).
$$
它把 $f$ 送到 $\widehat f(x)(a)=f(x,a)$，逆映射把 $g$ 送到
$\check g(x,a)=g(x)(a)$。两式逐点互逆。若 $u:X'\to X$，则
$\widehat{f(u\times\operatorname{id}_A)}=\widehat f\,u$；若
$v:Y\to Y'$，则 $\widehat{vf}=v^A\widehat f$，所以双射对两个变量自然。
单位是 $x\mapsto(a\mapsto(x,a))$ 的转置形式，余单位为评价映射
$Y^A\times A\to Y$。

</div>

## 附录 E

[返回章末练习](E_higher_categorical_technical_models.md#练习)

<div data-mb-solution="ct-e-1-answer" data-mb-for="ct-e-1">

**答案 E.1.** $(\Delta^0\star\Delta^0)_n$ 的元素由 $[n]$ 的一个前段和余下的后段给出，允许其中一段为空。把前段送到 $0$，后段送到 $1$，得到保序映射 $[n]\to[1]$。沿保序映射限制时，两种描述都拉回这两段，故双射给出单纯集同构。

</div>

<div data-mb-solution="ct-e-2-answer" data-mb-for="ct-e-2">

**答案 E.2.** $C_{/x}$ 的对象是映射 $\Delta^0\star\Delta^0\cong\Delta^1\to C$，其在右端顶点为 $x$；因此对象是 $C$ 中所有指向 $x$ 的边 $y\to x$。

</div>

<div data-mb-solution="ct-e-3-answer" data-mb-for="ct-e-3">

**答案 E.3.** Kan complex 对所有 horn $\Lambda_i^n\to\Delta^n$ 有填充；quasi-category 只要求内 horn 填充。因此 Kan complex 自动满足 quasi-category 条件。

</div>

<div data-mb-solution="ct-e-4-answer" data-mb-for="ct-e-4">

**答案 E.4.** $C^\natural$ 标记所有等价边；$C^\sharp$ 标记全部 $1$-单纯形；$C^\flat$ 只标记退化边。三者满足 $C^\flat\subseteq C^\natural\subseteq C^\sharp$。

</div>

<div data-mb-solution="ct-e-5-answer" data-mb-for="ct-e-5">

**答案 E.5.** 设 $p:E\to B$ 为普通函子，末边为 $e:x\to y$。上方的 $\Lambda_2^2$ 数据还给出边 $g:z\to y$。底下的三角形给出 $\beta:p(z)\to p(x)$，满足 $p(e)\beta=p(g)$。填充是边 $h:z\to x$，满足 $p(h)=\beta$ 和 $eh=g$。当 $e$ 是普通 $p$-Cartesian 态射时，它的泛性质给出唯一的 $h$，而 nerve 中该三角形由这条复合等式确定。

</div>

<div data-mb-solution="ct-e-6-answer" data-mb-for="ct-e-6">

**答案 E.6.** marked simplicial set 标记边，即 $1$-单纯形；scaled simplicial set 标记 $2$-单纯形。前者适合记录等价或 Cartesian 边，后者适合记录 $2$-态射层面的可逆性和相干关系。

</div>

<div data-mb-solution="ct-e-7-answer" data-mb-for="ct-e-7">

**答案 E.7.** 数据是三个对象、三条 $1$-态射 $f_{01},f_{12},f_{02}$，以及比较 $2$-态射 $f_{02}\Rightarrow f_{12}f_{01}$。该三角形的 thin 标记表示比较 $2$-态射可逆。

</div>

<div data-mb-solution="ct-e-8-answer" data-mb-for="ct-e-8">

**答案 E.8.** 普通有向图只能记录 $f$ 和 $g$ 两条箭头。伴随还需要单位 $\eta:\operatorname{id}\Rightarrow gf$、余单位 $\varepsilon:fg\Rightarrow\operatorname{id}$ 以及三角恒等式，这些都是 $2$-态射及其关系，因此必须使用 $2$-维数据。

</div>
