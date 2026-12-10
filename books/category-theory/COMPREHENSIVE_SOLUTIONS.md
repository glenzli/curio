# 综合习题答案

按题号查答案。每道题解均可回到对应题面。[全部综合题](COMPREHENSIVE_EXERCISES.md)

## 综合题 1

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-1)

<div data-mb-solution="ct-comprehensive-1-answer" data-mb-for="ct-comprehensive-1">

1. 对有限图形 $D:\mathcal J\to\mathcal C$，令
   $$
   P=\prod_{j\in\operatorname{Ob}\mathcal J}D(j),\qquad
   Q=\prod_{\alpha:j\to k}D(k).
   $$
   两个态射 $s,t:P\rightrightarrows Q$ 的 $\alpha:j\to k$ 分量分别为 $D(\alpha)p_j$ 与 $p_k$。取等化子 $E\to P$，则 $E$ 是极限。
2. 若 $\theta:D\Rightarrow D'$ 是图形自然变换，由积泛性质得到 $P\to P'$ 与 $Q\to Q'$，并与 $s,t$ 相容；等化子泛性质给出 $E\to E'$。这就是极限对图形的函子性。
3. Pullback 是图形 $A\to C\leftarrow B$ 的极限；按上述构造，它是 $A\times B$ 上两个态射 $f p_A,g p_B:A\times B\rightrightarrows C$ 的等化子。

</div>

## 综合题 2

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-2)

<div data-mb-solution="ct-comprehensive-2-answer" data-mb-for="ct-comprehensive-2">

1. 函数 $h:A\times X\to Y$ 的转置把 $x$ 送到 $a\mapsto h(a,x)$，把这个族逐点求值就恢复 $h$。沿 $u:X'\to X$ 预复合将公式中的 $x$ 换成 $u(x')$。沿 $v:Y\to Y'$ 后复合则对族中的每个函数后复合 $v$。这给出所需的两变量自然性。
2. 由 $\operatorname{id}_{A\times X}$ 和 $\operatorname{id}_{Y^A}$ 的转置得到 $\eta_X(x)(a)=(a,x)$ 与 $\varepsilon_Y(a,\phi)=\phi(a)$。例如 $\varepsilon_{F X}\circ F(\eta_X)$ 把 $(a,x)$ 送到 $(a,\eta_X(x))$ 再求值，结果为 $(a,x)$。
3. 原余等化子把 $a,b$ 合并，得到 $\{*\}$，直积后得到两个元素 $(0,*),(1,*)$。若先取直积，关系只把 $(i,a)$ 与 $(i,b)$ 合并，$i=0,1$ 各产生一个等价类。把第 $i$ 类送到 $(i,*)$ 给出典范比较双射。
4. 一般地，若 $q:B\to Q$ 是 $u,v:C\rightrightarrows B$ 的余等化子，则对任意 $Y$，$\mathcal D(FQ,Y)\cong\mathcal C(Q,GY)$（此处左、右伴随分别取值于 $\mathcal D,\mathcal C$）。右边是由 $u,v$ 的预复合给出的 $\mathcal C(B,GY)\rightrightarrows\mathcal C(C,GY)$ 的等化子。借助伴随的自然性，这正是 $Fu,Fv$ 在 $\mathcal D$ 中要求的等化子，所以 $Fq$ 是余等化子。本题的 $F$ 把单点送到两点集，保持终对象的条件失败。

</div>

## 综合题 3

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-3)

<div data-mb-solution="ct-comprehensive-3-answer" data-mb-for="ct-comprehensive-3">

1. Yoneda 将 $y0\to P$ 识别为 $a,b$ 两个选择，将 $y1\to P$ 识别为 $u,v$ 两个选择。预合成 $y0\to y1$ 对应 $P(1)\to P(0)$，所以两个选择都送到 $a$。
2. 元素范畴的非恒等箭头是 $(0,a)\to(1,u)$ 与 $(0,a)\to(1,v)$，对象 $(0,b)$ 单独成一个分支。余极限为 $(y1\sqcup_{y0}y1)\sqcup y0$。在 $1$ 处，两份 $y1$ 各给一点，另两处 $y0$ 的值均为空。在 $0$ 处，推出将两份 $y1$ 的限制粘成同一点 $a$，余积额外给一点 $b$。
3. 设分量为 $r:P(0)\to P(0)$ 和 $s:P(1)\to P(1)$。自然性是 $r(a)=a$。$r(b)$ 有两个选择，$s$ 为两个元素上的任意函数，共四个选择，故有八个自然自变换。要可逆，$r$ 必为恒等，$s$ 可任取两个置换，故有两个自同构。密度图的指标函子在对象上用 $r,s$ 替换标签，箭头仍投到原底箭头。两条非恒等箭头按 $s$ 送到各自的新目标。预层自变换由此诱导出余极限的自变换。

</div>

## 综合题 4

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-4)

<div data-mb-solution="ct-comprehensive-4-answer" data-mb-for="ct-comprehensive-4">

1. 富自然变换对象：
   $$
   \operatorname{Nat}_{\mathcal V}(F,G)=\int_A\mathcal B(F A,G A).
   $$
   将它展开为 $\prod_A\mathcal B(FA,GA)\rightrightarrows\prod_{A,B}[\mathcal A(A,B),\mathcal B(FA,GB)]$ 的等化子。两箭头分别由 $F$ 和 $G$ 的富 Hom 态射诱导的复合给出。若 $\mathcal B=\mathcal V$ 取自富化，左侧各分量为 $[FA,GA]$。
2. 对预层 $F:\mathcal A^{op}\to\mathcal V$，
   $$
   \operatorname{Fun}_{\mathcal V}(\mathcal A^{op},\mathcal V)(\mathcal A(-,A),F)
   =
   \int_B[\mathcal A(B,A),F(B)].
   $$
   对测试对象 $X\in\mathcal V$，由闭结构，映入该 end 等价于富自然的族 $X\otimes\mathcal A(B,A)\to F(B)$。在 $B=A$ 处用单位 $I\to\mathcal A(A,A)$ 取值，得到 $X\to F(A)$。反向用 $F$ 的作用 $F(A)\otimes\mathcal A(B,A)\to F(B)$ 构造这族态射。单位律给出一边互逆，富自然性给出另一边，故 end 表示与 $F(A)$ 同一个函子。
3. 取 $\mathcal V=\mathbf{Ab}$，得到
   $$
   \operatorname{Nat}_{add}(\mathcal A(-,A),F)\cong F(A),
   $$
   且为阿贝尔群同构。

</div>

## 综合题 5

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-5)

<div data-mb-solution="ct-comprehensive-5-answer" data-mb-for="ct-comprehensive-5">

1. 指标范畴离散，coend 是余积。Hom 集 $\mathcal C(c,a+b)$ 在 $a+b=c$ 时为单点，否则为空，因而
   $$
   \begin{aligned}
   (P\star Q)_0&=(P_0\times Q_0)\sqcup(P_1\times Q_1),\\
   (P\star Q)_1&=(P_0\times Q_1)\sqcup(P_1\times Q_0).
   \end{aligned}
   $$
   元素数分别为 $2\cdot1+1\cdot3=5$ 与 $2\cdot3+1\cdot1=7$。
2. $y1$ 只在奇度有一个元素，因此 $(y1\star P)_0\cong P_1$、$(y1\star P)_1\cong P_0$。将同一公式用于 $P=y1$，得到集中在偶度的单点，即 $y0$。
3. 在一般小幺半范畴中，先对 $u$ 使用 co-Yoneda，再对 $v$ 使用一次，得到
   $$
   \int^{u,v}\mathcal C(u,a)\times\mathcal C(v,b)\times\mathcal C(c,u\otimes v)
   \cong\mathcal C(c,a\otimes b)
   $$
   并在 $c$ 上自然。离散情形的 coend 商只有恒等态射给出的关系，因此可以直接数余积各项。

</div>

## 综合题 6

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-6)

<div data-mb-solution="ct-comprehensive-6-answer" data-mb-for="ct-comprehensive-6">

1. 覆盖筛由 $U,V,W,\varnothing$ 到 $X$ 的包含组成。匹配族由在 $U,V$ 上的一对整数 $(m,n)$ 决定，要求二者模 $2$ 相同。故 $F(X)\cong\{(m,n)\in\mathbb Z^2\mid m\equiv n\pmod 2\}$，两条限制是两个投影。
2. $U$ 的覆盖必须包含 $U$ 本身才能覆盖 $u$。覆盖 $V$ 时用 $v$ 作同样判断，$W$ 只有一个点，也只有最大筛覆盖它。空覆盖要求 $F(\varnothing)$ 是单点，因而兼容条件都由第 1 问的交叠给出。
3. 对同一个覆盖筛取空间值的极限。向 $G(\varnothing)=*$ 的相容性是可缩的，剩余数据组成同伦拉回 $*\times^h_{BC_2}*\simeq\Omega BC_2$，即离散的两点。局部值的连通分支都只有一个元素。若先逐个取 $\pi_0$，普通匹配族也只有一个，丢失了区分两条相容路径的信息。

</div>

## 综合题 7

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-7)

<div data-mb-solution="ct-comprehensive-7-answer" data-mb-for="ct-comprehensive-7">

1. 内角的两条边是 $\varnothing\to U$ 与 $U\to T$，填充的长边是包含 $\varnothing\to T$。一般地，普通 nerve 的单纯形由相邻边组成的态射串确定。内角先确定这条串，再由复合补出所需长边和面，给出唯一填充，见[附录 B](B_simplex_category_and_nerve_details.md)。
2. $N(\mathcal C)$ 中对象和边就是原范畴中的对象和态射。在同伦范畴中取边的同伦类，任意给定端点间至多有一条边，故无额外识别。由第 1 问，$2$-单纯形所规定的复合恰好是包含关系的传递，因此 $hN(\mathcal C)\cong\mathcal C$。
3. 锥尖须同时包含在 $U,V$ 中，即包含在 $U\cap V=\{b\}$ 中。两个锥的尖分别为 $\varnothing,\{b\}$，唯一非恒等锥态射由 $\varnothing\to\{b\}$ 给出。由命题 E.4，$N(\mathcal C)_{/N(D)}$ 是该锥范畴的 nerve。取 $\{b\}$ 的锥为终对象，极限锥的腿是 $\{b\}\hookrightarrow U,V$ 的包含。

</div>

## 综合题 8

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-8)

<div data-mb-solution="ct-comprehensive-8-answer" data-mb-for="ct-comprehensive-8">

1. $\Lambda_0^2$ 缺第 $0$ 面即边 $12$，已知边为 $01$ 与 $02$。在指定顶点下，两边分别为 $0\to1$ 和 $\operatorname{id}_0$。填充必须含有 $1\to0$，所以这个外角无填充。结合第 7 题的内角结论，$N([1])$ 是拟范畴，其 Kan 条件失败。
2. 在单对象群胚中，取 $01=s$、$02=1$。待定边 $12=t$ 必须满足 $ts=1$，所以 $t=s$。对应的乘法三角就是填充。
3. 对 $f:x\to y$，先取顶点 $(x,y,x)$，令 $01=f,02=\operatorname{id}_x$。填 $\Lambda_0^2$ 得到 $g:y\to x$ 满足 $[g][f]=1_x$。再取 $(y,x,y)$，令 $12=f,02=\operatorname{id}_y$。填 $\Lambda_2^2$ 得到 $h:y\to x$ 满足 $[f][h]=1_y$。结合律给 $[g]=[g][f][h]=[h]$，所以 $[f]$ 可逆。

</div>

## 综合题 9

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-9)

<div data-mb-solution="ct-comprehensive-9-answer" data-mb-for="ct-comprehensive-9">

1. 记 $a=(0,0)$、$b=(0,1)$、$c=(1,*)$。总范畴的非恒等态射是 $a\to b$、$b\to c$ 和复合 $a\to c$，故总范畴为 $[2]$。$a\to b$ 覆盖 $\operatorname{id}_0$，另外两条覆盖 $\alpha:0\to1$。
2. 将总范畴取 nerve，映射空间都是离散的。对 $b\to c$，若 $z=a,b$，则 $\operatorname{Map}(z,b)$ 和比较映射右端 $\operatorname{Map}(z,c)\times_{\operatorname{Map}_S(0,1)}\operatorname{Map}_S(0,0)$ 都是单点。若 $z=c$，两端都为空。所以 $b\to c$ 是 Cartesian。对 $a\to c$ 取 $z=b$，比较映射从空的 $\operatorname{Map}(b,a)$ 到单点，对应 $b\to c$ 无法经 $a$ 分解。
3. 截面 $\sigma_a,\sigma_b$ 分别以 $a,b$ 为 $0$ 上的值，以 $c$ 为 $1$ 上的值。纤维内的 $a\to b$ 和 $\operatorname{id}_c$ 组成唯一非恒等自然变换 $\sigma_a\to\sigma_b$，自然性等式就是三角形的复合。普通截面范畴同构于 $[1]$。Cartesian 截面只含 $\sigma_b$，组成终范畴。
4. $S^{op}$ 的初对象是 $1$，所以极限为 $F(1)=*$。第十九章中的截面极限定理将它识别为 Cartesian 截面范畴。沿唯一函子 $S^{op}\to *$ 作点态右 Kan 延拓时，从目标点出发的逗号范畴就是 $S^{op}$，因此该延拓在目标点处的值是同一个极限。

</div>

## 综合题 10

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-10)

<div data-mb-solution="ct-comprehensive-10-answer" data-mb-for="ct-comprehensive-10">

1. $i$ 的锥在次数 $1,0$ 为 $A\xrightarrow{i}B$。在次数 $0$ 通过 $q$ 映到 $A$，给出准同构 $\operatorname{cofib}(i)\simeq A$。$q$ 的锥是 $B\xrightarrow{q}A$，仍置于次数 $1,0$。由 $i$ 在次数 $1$ 嵌入这个锥，得到准同构 $A[1]\simeq\operatorname{cofib}(q)$。
2. 由 $\operatorname{fib}(f)\simeq\operatorname{cofib}(f)[-1]$，得到 $\operatorname{fib}(i)\simeq A[-1]$ 与 $\operatorname{fib}(q)\simeq A$。Heart 中的核取纤维的 $H_0$，余核取余纤维的 $H_0$，所以 $i$ 的核、余核分别为 $0,A$，$q$ 的核、余核分别为 $A,0$。派生对象中还保留由移位记录的非零同调。
3. 余纤维三角为 $A\xrightarrow{i}B\xrightarrow{q}A\xrightarrow{\partial}A[1]$。若 $\partial=0$，映射出 $A$ 的长正合列给出 $s:A\to B$ 使 $qs=\operatorname{id}_A$。两端都在 heart 中，$s$ 是普通群同态。但 $s(1)$ 的阶至多为 $2$，故在 $B$ 中只能是 $0$ 或 $2$，两者被 $q$ 送到 $0$，矛盾。

</div>

## 综合题 11

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-11)

<div data-mb-solution="ct-comprehensive-11-answer" data-mb-for="ct-comprehensive-11">

选 [EXT-19](THEOREM_DEPENDENCIES.md)，即定理 19.7。

1. 对小底范畴 $S$，该定理把以小范畴为值的反变图形识别为 $S$ 上具有小纤维的 Cartesian 纤维化，并把自然变换对应到保持 Cartesian 边的底上函子。
2. 进入定理前，第 19.1 节给出 Cartesian 边的映射空间条件，第 19.3 节用普通 Grothendieck 构造演示传输如何读出纤维。进入定理后，第 19.5 节把 Cartesian 截面转换为从常值终范畴到 $F$ 的自然变换，再用任意常值测试范畴得到极限泛性质。
3. 例 19.C 和第 9 题的有限构造可直接验证。一般底范畴上的纤维化与反变图形的双向恢复，以及经由该对应导出的 Cartesian 截面公式，则需要这条外部输入或它的替代证明。

</div>

## 综合题 12

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-12)

<div data-mb-solution="ct-comprehensive-12-answer" data-mb-for="ct-comprehensive-12">

1. 在笛卡尔幺半的集合范畴中，$S_3$ 的群乘法和单位给出结合有单位的幺半对象，由命题 22.Y 得到相应的 $E_1$-代数。
2. 在单位圆盘中，可取半径 $1/4$ 的小圆盘，圆心沿 $\pm\tfrac12(\cos\pi t,\sin\pi t)$ 移动，$0\le t\le1$。路径始终由两个不交的小圆盘组成，终点正是由输入换位作用在起点上所得的配置。$E_2$ 的运算映射把这条路径送到乘法与交换输入后的乘法之间的路径。
3. 在 $N(\mathbf{Set})$ 中，$\operatorname{Map}(S_3\times S_3,S_3)$ 离散，路径迫使两个函数相等。$S_3$ 中 $(12)(23)\ne(23)(12)$，所以这份 $E_1$-结构没有 $E_2$-延伸。一般目标的映射空间可以有非平凡路径，由此得到一条乘法相容同伦，并有运算空间的高阶单纯形控制它与其他同伦的相容性。

</div>

## 综合题 13

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-13)

<div data-mb-solution="ct-comprehensive-13-answer" data-mb-for="ct-comprehensive-13">

1. 预层范畴余极限逐点计算。由预层密度定理，
   $$
   P\cong\operatorname{colim}_{(C,x)\in\int P}yC.
   $$
   可表预层满足
   $$
   \widehat{\mathcal C}(yC,\operatorname{colim}_jP_j)
   \cong
   \operatorname{colim}_j\widehat{\mathcal C}(yC,P_j),
   $$
   因为左边等于逐点值 $(\operatorname{colim}_jP_j)(C)$。取可表预层的有限余极限，得到本质小的有限呈示对象族。有限呈示性来自集合中的有限极限与滤过余极限交换。密度公式中的任意余极限可由图形中有限对象和有限条态射给出的部分余极限滤过逼近，见命题 12.13。因此每个预层是这族对象的滤过余极限，且预层范畴有小余极限，故它局部有限可表现。
2. 若态射 $u:P\to Q$ 在所有 $yC$ 上诱导双射，则 $u_C:P(C)\to Q(C)$ 对所有 $C$ 为双射，故 $u$ 是同构。由 Yoneda，映射出 $yC$ 正是取 $C$ 点值。
3. 由第 1 点与 $\mathcal E$ 的局部可表现性，外部输入定理 12.16 适用。$L$ 保持所有小余极限，故有右伴随。

</div>

## 综合题 14

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-14)

<div data-mb-solution="ct-comprehensive-14-answer" data-mb-for="ct-comprehensive-14">

1. $R\text{-}\mathbf{Mod}$ 是阿贝尔范畴，小余极限由直和与余等化子构造。滤过余极限由底层集合创建，且与有限极限交换。于是它保持模的核，又作为余极限保持余核，故保持短正合列。左正则模 $R$ 是生成元，因为 $m\in M$ 对应态射 $R\to M,\ 1\mapsto m$。
2. 对 $f:M\to N$，
   $$
   \operatorname{coim}(f)=M/\ker(f),\qquad
   \operatorname{im}(f)=f(M)\subseteq N.
   $$
   第一同构定理给出 $M/\ker(f)\cong f(M)$。
3. 对 Grothendieck 范畴 $\mathcal A$ 的生成元 $G$，令 $R=\operatorname{End}_{\mathcal A}(G)$。由外部输入定理 13.16，函子 $\mathcal A(G,-)$ 全忠实地嵌入右 $R$-模范畴，其左伴随正合。预复合给出 Hom 上的右作用。

</div>

## 综合题 15

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-15)

<div data-mb-solution="ct-comprehensive-15-answer" data-mb-for="ct-comprehensive-15">

1. Mapping space 口径要求对 $x\in C,y\in D$ 有自然等价
   $$
   \operatorname{Map}_D(Fx,y)\simeq\operatorname{Map}_C(x,Gy).
   $$
2. Correspondence 口径取 $H:C^{op}\times D\to\mathcal S$，要求
   $$
   H(x,y)\simeq\operatorname{Map}_D(Fx,y)
   \simeq\operatorname{Map}_C(x,Gy).
   $$
3. Walking adjunction/scaled nerve 口径包含两个对象、两个 $1$-态射 $F,G$、单位 $\eta:\operatorname{id}\to GF$、余单位 $\varepsilon:FG\to\operatorname{id}$，以及三角恒等式的相干 $2$-维数据。
4. 普通伴随给出 Hom 自然同构，也给出 correspondence 的集合值表示性；单位余单位满足严格三角恒等式，因此诱导 $\operatorname{Adj}\to\mathbf{Cat}$ 的严格 $2$-函子，再嵌入 $\mathcal{Cat}_\infty$。

</div>

## 综合题 16

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-16)

<div data-mb-solution="ct-comprehensive-16-answer" data-mb-for="ct-comprehensive-16">

1. 对 $y\in X_t$ 选择覆盖 $\alpha:s\to t$ 的 Cartesian lift
   $$
   \alpha^*y\to y.
   $$
   Cartesian lift 的可缩选择空间给出函子 $\alpha^*:X_t\to X_s$。
2. 对 $z\in X_u$，复合
   $$
   \alpha^*\beta^*z\to\beta^*z\to z
   $$
   覆盖 $\beta\alpha$。Cartesian 边在复合下保持 Cartesian，因此它与 $(\beta\alpha)^*z\to z$ 由同一泛性质唯一到等价地比较，得到自然等价。
3. Straightening 下有
   $$
   \operatorname{Sect}^{Cart}_S(X)\simeq\lim_{s\in S^{op}}F(s).
   $$
4. Descent data 是在各局部对象上选对象，并在交叠、高重交叠上给相容等价。Cartesian fibration 把这些局部范畴组织为随基变化的范畴族，Cartesian sections 正是同伦相干的相容选择。

</div>

## 综合题 17

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-17)

<div data-mb-solution="ct-comprehensive-17-answer" data-mb-for="ct-comprehensive-17">

1. $\operatorname{gr}_0K$ 是次数 $0$ 的 $kb$，$\operatorname{gr}_1K$ 是次数 $1$ 的 $k\bar a$。各片内部的微分都为零，所以非零项为 $E^1_{0,0}=kb$ 与 $E^1_{1,0}=k\bar a$。
2. 将商复形中的循环 $\bar a$ 提升为 $a$ 并取边界 $b$，得到连接映射 $H_1(K/F_0K)\to H_0(F_0K)$ 的值。这就是该两列情形中的 $d^1:E^1_{1,0}\to E^1_{0,0}$，且为同构。微分记录了 $K$ 的边界从第一片落到第零片。
3. $E^2$ 各项为零，有限滤过的收敛给出 $H_*(K)$ 的诱导滤过各片为零，故 $H_*(K)=0$。直接计算也成立，因为唯一非零微分 $ka\to kb$ 把一组基送到另一组基。

</div>

## 综合题 18

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-18)

<div data-mb-solution="ct-comprehensive-18-answer" data-mb-for="ct-comprehensive-18">

1. 对滤过图形 $F_i$，
   $$
   \operatorname{Map}_{\mathcal P(C)}(j(c),\operatorname{colim}_iF_i)
   \simeq
   (\operatorname{colim}_iF_i)(c)
   \simeq
   \operatorname{colim}_iF_i(c)
   \simeq
   \operatorname{colim}_i\operatorname{Map}_{\mathcal P(C)}(j(c),F_i).
   $$
   第一和第三步是 $\infty$-Yoneda，中间一步是预层余极限逐点计算。
2. Sheaf 化把预层局部化到满足覆盖下降的局部对象；Bousfield localization 把对象局部化到对指定态射族 $S$ 满足映射空间等价的局部对象。二者都是由“局部对象”刻画的 accessible localization。
3. 若 $C,D$ presentable，外部输入定理 23.11 说 $F:C\to D$ 是左伴随当且仅当它保持所有小余极限。因此保持小余极限已经给出右伴随的存在。
4. $\operatorname{Pr}^L$ 的张量积把“分别保持余极限的双变量函子”表示为单变量左伴随。高阶代数中的 presentable 幺半 $\infty$-category、代数对象和模范畴都要求张量积与余极限相容，这正由 $\operatorname{Pr}^L$ 的幺半结构组织。

</div>

## 综合题 19

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-19)

<div data-mb-solution="ct-comprehensive-19-answer" data-mb-for="ct-comprehensive-19">

1. Profunctor $P:\mathcal C\nrightarrow\mathcal D$ 是函子
   $$
   P:\mathcal C^{op}\times\mathcal D\to\mathbf{Set}.
   $$
   若 $Q:\mathcal D\nrightarrow\mathcal E$，则
   $$
   (Q\circ P)(c,e)=\int^{d\in\mathcal D}P(c,d)\times Q(d,e).
   $$
2. 右单位在 $(c,d)$ 处为
   $$
   \int^{d'}P(c,d')\times\mathcal D(d',d)\cong P(c,d),
   $$
   由 co-Yoneda 得到。左单位同理。
3. 函子 $F:\mathcal C\to\mathcal D$ 给出
   $$
   F_*(c,d)=\mathcal D(Fc,d),\qquad
   F^*(d,c)=\mathcal D(d,Fc).
   $$
   单位来自 $\mathcal C(c,c')\to\mathcal D(Fc,Fc')$，余单位来自 $\mathcal D$ 中复合。
4. Profunctor 复合把中间对象 $d$ 通过 coend 商掉；双模复合 $M\otimes_BN$ 把中间代数 $B$ 的左右作用平衡掉。二者都是“沿中间变量作同伦/代数平衡合成”的形式。

</div>

## 综合题 20

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-20)

<div data-mb-solution="ct-comprehensive-20-answer" data-mb-for="ct-comprehensive-20">

1. 富 profunctor 为富函子
   $$
   M:\mathcal A^{op}\otimes\mathcal B\to\mathcal V.
   $$
   若 $N:\mathcal B\nrightarrow\mathcal C$，则
   $$
   (N\circ M)(a,c)=\int^{b\in\mathcal B}M(a,b)\otimes N(b,c).
   $$
2. 富函子 $F:\mathcal A\to\mathcal B$ 给出
   $$
   F_*(a,b)=\mathcal B(Fa,b),\qquad
   F^*(b,a)=\mathcal B(b,Fa).
   $$
   它们把垂直态射 $F$ 表示为水平广义态射。
3. 对拉回方块 $X'\cong Y'\times_YX$ 和对象 $E\to X$，先推前再拉回得到 $Y'\times_YE$；先拉回到 $X'$ 再推前得到 $X'\times_XE$。由拉回同构，两者自然同构。
4. Indexed category 是伪函子 $B^{op}\to\mathbf{Cat}$；Grothendieck construction 把它变成 fibration；Cartesian fibration 是该事实的 $\infty$-版本。Equipment 在这些纤维和重索引函子之外，还允许 profunctors 作为水平态射，并用二重胞腔表达 base change。

</div>

## 综合题 21

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-21)

<div data-mb-solution="ct-comprehensive-21-answer" data-mb-for="ct-comprehensive-21">

1. 稳定 presentable $\infty$-范畴 $C$ compactly generated，若存在一小集 compact objects $\mathcal G$，使 $X=0$ 当且仅当所有 $\pi_0\operatorname{Map}(\Sigma^nG,X)$ 为零。等价地，$\mathcal G$ 生成的 localizing subcategory 是整个 $C$。
2. Brown 表示性说合适的 cohomological functor 可表示；对函子 $F:C\to D$，固定 $Y\in D$ 后 $X\mapsto\operatorname{Map}_D(FX,Y)$ 若满足 Brown 条件，就由某个 $G(Y)$ 表示，从而构造右伴随 $G$。
3. 取局部化单位 $\eta_X:X\to LX$，令 $A_X=\operatorname{fib}(\eta_X)$。因 $LX\to L^2X$ 是等价，应用 $L$ 后得 $LA_X=0$，故 $A_X$ acyclic，并有余纤维序列 $A_X\to X\to LX$。
4. 普通 Bousfield localization 是 exact accessible localization。Smashing localization 还要求存在 $E$ 使 $LX\simeq E\otimes X$；因此它由张量控制，自动保持小余极限，并与幺半结构强相容。

</div>

## 综合题 22

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-22)

<div data-mb-solution="ct-comprehensive-22-answer" data-mb-for="ct-comprehensive-22">

1. Small dg category 是 $\operatorname{Ch}(k)$-富范畴，有对象集、Hom 复形 $\mathcal A(x,y)$、链映射复合和单位。定义
   $$
   H^0(\mathcal A)(x,y)=H^0(\mathcal A(x,y)).
   $$
   因复合是链映射，它下降到 $0$ 次同调，给出普通范畴。
2. 由 dg Yoneda，
   $$
   \operatorname{Map}_{D(\mathcal A)}(h_a,M)\simeq M(a).
   $$
   对滤过图形 $M_i$，导出模范畴余极限逐点计算，所以
   $$
   \operatorname{Map}(h_a,\operatorname{colim}_iM_i)
   \simeq
   \operatorname{colim}_i\operatorname{Map}(h_a,M_i).
   $$
   因此 $h_a$ compact。
3. Quasi-equivalence 要求 Hom 复形 quasi-isomorphism 且 $H^0$ 本质满，因而是链级的强等价。Morita equivalence 要求诱导 $D(\mathcal B)\to D(\mathcal A)$ 等价。前者推出后者；后者允许加入锥、悬挂、retract 和 perfect modules，所以更粗。
4. 把 $A$ 看成单对象 dg category，则
   $$
   HH(A)\simeq A\otimes^{\mathbb L}_{A^{op}\otimes A}A.
   $$
   Morita 不变性说若 $A$ 与 $B$ 的导出模范畴等价，则相应 Hochschild 型不变量等价；它依赖的是模块理论而不是代数的逐元素呈现。

</div>

## 综合题 23

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-23)

<div data-mb-solution="ct-comprehensive-23-answer" data-mb-for="ct-comprehensive-23">

1. 稳定系数系统是
   $$
   \mathcal D:\mathcal B^{op}\to\operatorname{CAlg}(\operatorname{Pr}^L_{\operatorname{st}}).
   $$
   六操作额外给出 $f^*,f_*,f_!,f^!$、张量、内 Hom、基变换、投影公式、proper compatibility、recollement 和对偶性相干。
2. 对方块
   $$
   \begin{array}{c}
   X'\xrightarrow{g'}X\\
   \downarrow f'\quad\downarrow f\\
   Y'\xrightarrow{g}Y
   \end{array}
   $$
   用单位得
   $$
   g^*f_*\to f'_*f'^*g^*f_*.
   $$
   由方块相干 $f'^*g^*\simeq g'^*f^*$，再用余单位 $f^*f_*\to\operatorname{id}$，得到
   $$
   g^*f_*\to f'_*g'^*.
   $$
3. 若 $f:X\to Y$、$g:Y\to Z$ 都满足投影公式，则
   $$
   (gf)_!(A\otimes f^*g^*C)
   \simeq g_!f_!(A\otimes f^*g^*C)
   \simeq g_!(f_!A\otimes g^*C)
   \simeq g_!f_!A\otimes C
   \simeq (gf)_!A\otimes C.
   $$
4. 若 $j^*K=0$ 且 $i^*K=0$，则 recollement 余纤维序列
   $$
   j_!j^*K\to K\to i_*i^*K
   $$
   两端为零，故 $K=0$。因此 $j^*$ 与 $i^*$ 联合保守。
5. 若 $K$ dualizable，则
   $$
   \underline{\operatorname{Hom}}_X(K,M)\simeq K^\vee\otimes_XM.
   $$
   令 $M=\omega_X$，得到
   $$
   \mathbb D_X(K)=\underline{\operatorname{Hom}}_X(K,\omega_X)\simeq K^\vee\otimes_X\omega_X.
   $$

</div>

## 综合题 24

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-24)

<div data-mb-solution="ct-comprehensive-24-answer" data-mb-for="ct-comprehensive-24">

1. Relative category 是 $(\mathcal C,W)$，其中 $W$ 是指定 weak equivalences 的宽子范畴。$\infty$-categorical localization 是
   $$
   N\mathcal C\to\mathcal C[W^{-1}]
   $$
   把 $W$ 送为等价，并且对任意 $D$，从 $\mathcal C[W^{-1}]$ 到 $D$ 的函子等价于从 $N\mathcal C$ 到 $D$ 且把 $W$ 送为等价的函子。
2. 若 $L$ 与 $L'$ 都满足该泛性质，则分别取目标为对方得到 $L\to L'$ 和 $L'\to L$。两个复合预合成到 $N\mathcal C$ 后等于恒等；由全忠实性，复合等价于恒等。因此 $L\simeq L'$。
3. Dwyer-Kan equivalence 是映射单纯集弱等价且同伦范畴本质满的 simplicial functor。映射空间弱等价给出 $\pi_0$ Hom 集同构，所以同伦范畴完全忠实；再加本质满，诱导同伦范畴等价。
4. 若 $\mathcal M$ 是 simplicial model category，$x$ cofibrant、$y$ fibrant，则
   $$
   \operatorname{Map}_{\mathcal M_\infty}(x,y)\simeq\operatorname{Map}_{\mathcal M}(x,y).
   $$
   一般模型范畴先作 cofibrant-fibrant replacement，再用 cosimplicial/simplicial resolutions 或 hammock localization 计算。
5. Quasi-category 适合直接做 $\infty$-范畴内部构造；simplicial category 适合显式映射空间和富化；complete Segal space 适合把对象空间和态射空间分层呈现。模型比较定理说明三者表示同一同伦理论。

</div>

## 综合题 25

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-25)

<div data-mb-solution="ct-comprehensive-25-answer" data-mb-for="ct-comprehensive-25">

1. Exact sequence 是 $A\to B\to C$，其中 $A\to B$ 全忠实，复合到 $C$ 为零，且
   $$
   \operatorname{Kar}(B/A)\simeq C.
   $$
2. 在同伦平坦的 dg 模型中，Drinfeld quotient 给每个 $a\in\mathcal A$ 加入次数 $-1$ 的 $\varepsilon_a$，满足
   $$
   d\varepsilon_a=\operatorname{id}_a.
   $$
   因此 $\operatorname{id}_a$ 在 $H^0$ 中为零。一般交换基环上可以先做外部输入定理 30.6 所述的同伦平坦替换。
3. Split-exact sequence 是 exact sequence 的特殊情形。Localizing invariant 把 exact sequence 送为纤维序列；split 情况下纤维序列分裂，所以得到直和分解。故 localizing invariant 是 additive。
4. $\operatorname{Mot}_{\operatorname{loc}}$ 配有 $U_{\operatorname{loc}}$，使左伴随 $\operatorname{Mot}_{\operatorname{loc}}\to\mathcal D$ 等价于取值于 $\mathcal D$ 的 localizing invariants。若 $U_{\operatorname{loc}}(A)\simeq U_{\operatorname{loc}}(B)$，任意 $E=\overline E U_{\operatorname{loc}}$ 给出 $E(A)\simeq E(B)$。
5. $M_n(R)$ 与 $R$ 的完美模范畴有 $k$-线性等价，给出导出 Morita 等价。非连通 $K$-理论和相对于 $k$ 的 Hochschild 同调因此满足
   $$
   K(M_n(R))\simeq K(R),\qquad HH_k(M_n(R))\simeq HH_k(R).
   $$

</div>

## 综合题 26

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-26)

<div data-mb-solution="ct-comprehensive-26-answer" data-mb-for="ct-comprehensive-26">

1. 对 stratum $i_\alpha:S_\alpha\hookrightarrow X$，
   $$
   K\in{}^pD^{\le0}\iff H^i(i_\alpha^*K)=0\quad(i>-\dim_\mathbb C S_\alpha),
   $$
   $$
   K\in{}^pD^{\ge0}\iff H^i(i_\alpha^!K)=0\quad(i<-\dim_\mathbb C S_\alpha).
   $$
2. 先检验零对象。对 strata 数归纳，取开 stratum $j:U\hookrightarrow X$ 和闭补 $i:Z\hookrightarrow X$。若所有 stratum restrictions 为零，则 $j^*K=0$ 且归纳给出 $i^*K=0$。由
   $$
   j_!j^*K\to K\to i_*i^*K
   $$
   得 $K=0$。各限制为正合函子，对态射取余纤维即可检测等价。
3. 在开闭分解下，粘合 t-结构由
   $$
   K\in D^{\le0}(X)\iff j^*K\in D^{\le0}(U),\ i^*K\in D^{\le0}(Z)
   $$
   和
   $$
   K\in D^{\ge0}(X)\iff j^*K\in D^{\ge0}(U),\ i^!K\in D^{\ge0}(Z)
   $$
   定义。
4. 中间延拓为
   $$
   j_{!*}P=\operatorname{im}({}^pH^0j_!P\to{}^pH^0Rj_*P).
   $$
   若 $P$ 单纯且 $Q\subseteq j_{!*}P$ 非零，由中间延拓刻画，$j^*Q$ 非零。$j^*$ 正合，因此 $j^*Q=P$，商 $j_{!*}P/Q$ 支撑在闭补上。中间延拓没有非零的闭支撑商，故 $Q=j_{!*}P$。
5. 在此有限维可构造的域系数口径下，Verdier 对偶交换 $j_!$ 与 $Rj_*$，并在反常 heart 上给出正合反等价。它将取反常零次上同调后的正向箭头对偶为 ${}^pH^0j_!\mathbb D_UP\to{}^pH^0Rj_*\mathbb D_UP$。正合反等价保持像，因此
   $$
   \mathbb D_X(j_{!*}P)\simeq j_{!*}(\mathbb D_UP).
   $$

</div>

## 综合题 27

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-27)

<div data-mb-solution="ct-comprehensive-27-answer" data-mb-for="ct-comprehensive-27">

1. Bousfield class 为
   $$
   \langle E\rangle=\{X\mid E\wedge X=0\}.
   $$
   偏序定义为 $\langle E\rangle\le\langle F\rangle$，若 $F$-acyclic 蕴含 $E$-acyclic。
2. 因
   $$
   (\bigvee_iE_i)\wedge X\simeq\bigvee_i(E_i\wedge X),
   $$
   左边为零当且仅当所有 $E_i\wedge X$ 为零。因此 acyclics 是交，对应 Bousfield classes 的 join。
3. 固定素数 $p$，高度 $0$ 取 $K(0)=H\mathbb Q$。对 $n\ge1$，
   $$
   K(n)_*\cong\mathbb F_p[v_n^{\pm1}],\qquad |v_n|=2(p^n-1).
   $$
   有限 $p$-local 谱的 type 为第一个使 $K(n)_*F\ne0$ 的高度 $n$。
4. 厚子范畴定理说，有限 $p$-局部谱的非零厚子范畴由“type 至少为 $n$”给出。历史上的 telescope conjecture 将 $L_{T(n)}$ 与 $L_{K(n)}$ 比较，累计高度的形式比较 $L_n^f\to L_n$。这两类比较在高度 $0,1$ 成立，且在每个素数的每个高度 $n\ge2$ 都有反例。见 [外部输入定理 32.13](32_chromatic_homotopy_bousfield_lattices_and_telescope_conjecture.md)。
5. 对 $n\ge1$，fracture square
   $$
   \begin{array}{c}
   L_nX\to L_{K(n)}X\\
   \downarrow\quad\downarrow\\
   L_{n-1}X\to L_{n-1}L_{K(n)}X
   \end{array}
   $$
   是拉回。若 $L_{n-1}X=0$ 且 $L_{K(n)}X=0$，则右下角也为零，故 $L_nX=0$。反向用到 $L_{n-1}L_n\simeq L_{n-1}$、$L_{K(n)}L_n\simeq L_{K(n)}$，因为 $L_n$ 的等价由 $K(0),\ldots,K(n)$ 同时检测，特别是后两种局部化的等价。

</div>

## 综合题 28

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-28)

<div data-mb-solution="ct-comprehensive-28-answer" data-mb-for="ct-comprehensive-28">

1. 左 $D_X$-module 给出 $\mathcal T_X$ 对 $M$ 的作用，满足 Leibniz 公式；这等价于 connection。$D_X$ 中 Lie bracket 关系要求曲率为零，所以 connection flat。反过来，flat connection 延拓为 $D_X$-作用。
2. 对 coherent $D_X$-module $M$，取 good filtration，$\operatorname{Char}(M)$ 是 associated graded 模在 $T^*X$ 中的支撑。Bernstein inequality 给出 $\dim\operatorname{Char}(M)\ge\dim X$；等号时 $M$ holonomic。
3. 平凡 connection 的 de Rham complex 是
   $$
   \mathcal O_{X^{an}}\to\Omega_{X^{an}}^1\to\cdots\to\Omega_{X^{an}}^{\dim X}.
   $$
   这里在解析空间上计算。Poincaré 引理将该复形识别为常值层 $\mathbb C_{X^{an}}$，归一化后为 $\mathbb C_{X^{an}}[\dim X]$。
4. 对光滑复代数簇，归一化的 $\operatorname{DR}$ 从 $D^b_{\operatorname{rh}}(D_X)$ 到 $D^b_c(X^{an},\mathbb C)$ 给出协变等价，层侧取相对于代数层化的可构造复形。在 heart 上，$\operatorname{DR}$ 给出正则 holonomic 模与反常层之间的等价，$\operatorname{Sol}$ 给出反等价。定理 33.12 将 $f_+$ 与 $f_D^!$ 分别识别为 $Rg_*$ 与 $g^!$。
5. 对光滑闭嵌入 $i:Z\hookrightarrow X$，有界正则 holonomic 版本的 Kashiwara 等价把 $D_Z$ 侧识别为 $D_X$ 侧上同调均支撑在 $Z$ 的全子范畴。$\operatorname{DR}$ 将 $i_+$ 对应到层侧闭嵌入的直接像，故这一子范畴就是 recollement 的闭支撑部分。

</div>

## 综合题 29

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-29)

<div data-mb-solution="ct-comprehensive-29-answer" data-mb-for="ct-comprehensive-29">

1. Derived affine scheme 是 $\operatorname{Spec}A$，其中 $A\in\operatorname{CAlg}^{cn}$。Derived stack 是 prestack $F:\operatorname{dAff}^{op}\to\mathcal S$，满足给定拓扑的 hyperdescent。
2. 因 $\operatorname{dAff}=(\operatorname{CAlg}^{cn})^{op}$，
   $$
   \operatorname{Map}_{\operatorname{dAff}}(\operatorname{Spec}B,\operatorname{Spec}A)
   \simeq
   \operatorname{Map}_{\operatorname{CAlg}^{cn}}(A,B).
   $$
3. 定义
   $$
   \operatorname{QCoh}(X)=\lim_{(\operatorname{Spec}B\to X)\in(\operatorname{dAff}_{/X})^{op}}\operatorname{Mod}_B.
   $$
   过渡函子为模的拉回。若 $X=\operatorname{Spec}A$，恒等态射是 $\operatorname{dAff}_{/X}$ 的终对象，因而在极限指标中是初对象，所以极限为 $\operatorname{Mod}_A$。
4. 对 $A\to B\to C$ 和 $C$-module $M$，导子给纤维序列
   $$
   \operatorname{Der}_B(C,M)\to\operatorname{Der}_A(C,M)\to\operatorname{Der}_A(B,M).
   $$
   由表示性和 Yoneda，得到余纤维序列
   $$
   C\otimes_BL_{B/A}\to L_{C/A}\to L_{C/B}.
   $$
   对 $k\to k[x]\to k$，第一项为 $k\,dx$，中项 $L_{k/k}$ 为零，因此 $L_{k/k[x]}\simeq k[1]$。
5. 特征零时，定义 34.16 的形式模问题范畴等价于 dg Lie $k$-代数在拟同构处的局部化，允许无界复形。对应的 dg Lie 代数的底层复形为 $T_F[-1]$。对 $k$ 上的导出栈，$x$ 的相对一阶变形由 $\operatorname{Map}_k(x^*L_{X/k},M)$ 表示。若 $x^*L_{X/k}$ 完美，则其对偶 $T_xX$ 满足 $\operatorname{Map}_k(x^*L_{X/k},M)\simeq\Omega^\infty(T_xX\otimes_k M)$。

</div>

## 综合题 30

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-30)

<div data-mb-solution="ct-comprehensive-30-answer" data-mb-for="ct-comprehensive-30">

1. 所给映射是复代数同态，左侧视为沿第一因子的复代数。基 $1\otimes1,1\otimes i$ 的像是 $(1,1),(i,-i)$，线性无关，故这是同构。在由 $g\in\{1,\text{共轭}\}$ 标记的分量上，两个拉回沿 $z\mapsto z$ 和 $z\mapsto g(z)$，因此拉回间的线性同构等价于 $M$ 上的 $g$-半线性映射 $\sigma_g$。三重张量的分量可标记为 $(g,h)$，在该分量取 $z\otimes w\otimes v\mapsto z g(w)(gh)(v)$。三个双重重叠分别读为 $g,h,gh$，所以 cocycle 条件是 $\sigma_{gh}=\sigma_g\sigma_h$。它令 $\sigma_1=\operatorname{id}$，令 $\sigma_{\text{共轭}}$ 为一个共轭半线性对合。
2. 取 $x=(m+\sigma m)/2$、$y=(m-\sigma m)/(2i)$。半线性和 $\sigma^2=\operatorname{id}$ 给出 $\sigma x=x$、$\sigma y=y$，且 $m=x+iy$。对这样的分解应用 $\sigma$ 得 $\sigma m=x-iy$，所以两项唯一。这样 $\mathbb C\otimes_{\mathbb R}M^\sigma\to M$ 为同构。与 $\sigma$ 相容的复线性映射限制为不动子空间之间的实线性映射。反过来，实线性映射按唯一分解延拓后与两个对合相容。
3. 扩张标量 $F=\mathbb C\otimes_{\mathbb R}-$ 是限制标量 $U$ 的左伴随。下降使用余单子性，检查 $F$ 保守并保持相应极限，比较函子取值于 $FU$ 的余代数。这里忘掉复结构后，$F$ 的值是两份实向量空间的直和，也就是两份的积。它反映同构并保持极限，复向量空间的极限由底层实向量空间创建，故可应用普通的对偶 Beck 定理。平坦的扩张 $\mathbb Q\otimes_{\mathbb Z}-$ 把 $0\to\mathbb Z/2$ 送到同构 $0\to0$，所以保守性失败。

</div>

## 综合题 31

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-31)

<div data-mb-solution="ct-comprehensive-31-answer" data-mb-for="ct-comprehensive-31">

1. Neutral Tannakian category 是本质小的刚性 $k$-线性阿贝尔对称幺半范畴 $\mathcal C$，要求 $\operatorname{End}(\mathbb 1)=k$，并配忠实、正合、$k$-线性的对称幺半纤维函子 $\omega:\mathcal C\to\operatorname{Vect}_k^{fd}$。
2. Matrix coefficient coalgebra 为
   $$
   \int^{X\in\mathcal C}\omega(X)^\vee\otimes\omega(X).
   $$
   它把所有对象的矩阵系数按自然性关系合并，恢复坐标 Hopf algebra。
3. 保小余极限的对称幺半函子将单位 $R$ 送到单位 $A$，在单位的自映射谱上给出交换环谱映射 $R\to A$。反过来沿它扩张标量。自由 $R$-模及其 bar 分辨生成全部 $R$-模，单位上的识别由余极限扩张到所有模，并与张量相容。因此两构造在映射空间上互逆，函子侧取其最大 $\infty$-群胚。见命题 36.9。
4. 取测试仿射上的忠实平坦覆盖 $A\to B$，令 $B^n=B^{\otimes_A(n+1)}$。点的一侧由栈条件给出 $X(A)\simeq\lim_{[n]\in\Delta}X(B^n)$。张量函子一侧固定源 $\operatorname{QCoh}(X)$，用 $\operatorname{Mod}_A\simeq\lim_{[n]\in\Delta}\operatorname{Mod}_{B^n}$ 作目标下降，再取最大 $\infty$-群胚。对定理 36.10 中指定的函子子空间，要同时检验保连通和保伪相干对象的条件。
5. 由基点处纤维函子检测上同调是否集中在零次，从 $\operatorname{QCoh}(BG)$ 取出标准 heart，再在其中取可对偶对象，得到带纤维函子的有限维表示范畴。经典 Tannaka 重构 $G$。在 $k=\mathbb F_2,G=C_2$ 的情形，张量单位 $k$ 可对偶，但作为 $k[C_2]$-模由乘 $g-1$ 的无限周期分解计算，任意次数的 $\operatorname{Ext}^n(k,k)$ 都非零，所以它不紧。这里所取的是 heart 中的可对偶对象。

</div>

## 综合题 32

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-32)

<div data-mb-solution="ct-comprehensive-32-answer" data-mb-for="ct-comprehensive-32">

1. tt-category 是带精确对称幺半结构的小幂等完备三角范畴。Thick tensor ideal 是对直和项、三角和张量任意对象封闭的 thick subcategory。Prime tensor ideal 满足 $x\otimes y\in\mathfrak p$ 蕴含 $x\in\mathfrak p$ 或 $y\in\mathfrak p$。
2. $\operatorname{Spc}(T)$ 是 prime thick tensor ideals 的集合，
   $$
   \operatorname{supp}(x)=\{\mathfrak p\mid x\notin\mathfrak p\}.
   $$
   由 prime 条件，$x\otimes y\notin\mathfrak p$ 当且仅当 $x,y\notin\mathfrak p$，故
   $$
   \operatorname{supp}(x\otimes y)=\operatorname{supp}(x)\cap\operatorname{supp}(y).
   $$
3. Balmer 分类定理将根厚张量理想 $I$ 对应到 Thomason 子集 $\bigcup_{x\in I}\operatorname{supp}(x)$。逆向取由给定子集包含其支撑的所有对象。
4. 对交换环 $R$，
   $$
   \operatorname{Spc}(\operatorname{Perf}(R))\cong\operatorname{Spec}R.
   $$
   Perfect complex 的支撑对应局部化后非零的素理想。
5. 有限 $p$-局部谱的素厚张量理想为 $\mathcal C_{p,n}=\{X\mid K(n-1)_*X=0\}$（$1\le n<\infty$），以及零理想 $\mathcal C_{p,\infty}$。$\mathcal C_{p,n}$ 对应色高度类型至少为 $n$，因而形成随 $n$ 递减的理想链。

</div>

## 综合题 33

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-33)

<div data-mb-solution="ct-comprehensive-33-answer" data-mb-for="ct-comprehensive-33">

1. $THH(C)$ 是小稳定幂等完备 $\infty$-范畴 $C$ 的谱值 Hochschild trace，即恒等 bimodule 在 Morita $(\infty,2)$-范畴中的 trace。
2. 循环 bar 构造给出 $\mathbb T=S^1$ 作用。Cyclotomic 结构还包括对每个素数 $p$ 的 $\mathbb T$-等变 Frobenius 映射 $X\to X^{tC_p}$，其中目标的剩余 $\mathbb T/C_p$ 作用通过 $[z]\mapsto z^p$ 识别。
3. 整系数公式对所有素数取乘积：
   $$
   TC(X)\simeq\operatorname{fib}\left(X^{h\mathbb T}
   \xrightarrow{(\varphi_p^{h\mathbb T}-\operatorname{can}_p)_p}
   \prod_p(X^{tC_p})^{h(\mathbb T/C_p)}\right).
   $$
   若底层谱下有界，则 $TC(X)^\wedge_p$ 是 $TC^-(X)^\wedge_p$ 到 $TP(X)^\wedge_p$ 上两个比较映射之差的纤维。
4. Cyclotomic trace 是自然变换 $K(C)\to TC(C)$。对连通 $E_1$-环谱映射，若 $\pi_0$ 上满且核幂零，Dundas–Goodwillie–McCarthy 定理给出相对连通 $K$-理论与相对 $TC$ 的整系数等价。
5. 非连通 $K$-理论与 $THH$ 满足本书的局部化不变量公理，可经相应的非交换 motives 因子化。$TC$ 具有 Morita 不变性并保持精确序列，一般缺少保持滤过余极限的性质。Cyclotomic trace 在代数 $K$-理论与 $TC$ 之间自然，其与 $TC\to THH$ 的复合给出 Dennis trace。

</div>

## 综合题 34

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-34)

<div data-mb-solution="ct-comprehensive-34-answer" data-mb-for="ct-comprehensive-34">

1. $F:C\to D$ 为 $n$-excisive，若它把 strongly homotopy cocartesian $(n+1)$-cubes 送到 homotopy cartesian $(n+1)$-cubes。$P_nF$ 是从 $F$ 到 $n$-excisive functor 的 universal approximation。
2. $D_nF=\operatorname{fib}(P_nF\to P_{n-1}F)$。$H$ 为 $n$-homogeneous，若 $H$ 是 $n$-excisive 且 $P_{n-1}H\simeq0$。
3. 取由两个楔和投影给出的同伦推出方块
   $$
   \begin{array}{ccc}
   X\vee Y &\longrightarrow& X\\
   \downarrow &&\downarrow\\
   Y &\longrightarrow& 0 .
   \end{array}
   $$
   它在每个带基点测试对象上的映射空间满足推出的泛性质，见答案 39.9。$F$ 将此方块送到拉回，且 $F(0)\simeq0$，所以比较 $F(X\vee Y)\to F(X)\times F(Y)$ 为等价，其纤维 $\operatorname{cr}_2F(X,Y)$ 为零。
4. 对从带基点空间到谱的约化 finitary 函子，
   $$
   D_nF(X)\simeq\bigl(\partial_nF\wedge(\Sigma^\infty X)^{\wedge n}\bigr)_{h\Sigma_n}.
   $$
   若目标为带基点空间，再对右侧取 $\Omega^\infty$。
5. 对均约化的 $F,G$，当外层 $F$ 保持滤过余极限时，复合的导数是 $B(\partial_*F,\partial_*\operatorname{id}_{\mathcal C},\partial_*G)$，其中 $\mathcal C$ 为中间范畴。恒等函子的导数由导数复合的相干结构得到 operad，两个函子的导数成为相应的模。中间范畴为谱时，这个 operad 为复合积的单位，才简化为普通复合积。

</div>

## 综合题 35

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-35)

<div data-mb-solution="ct-comprehensive-35-answer" data-mb-for="ct-comprehensive-35">

1. 从 $\mathcal P(\operatorname{Sm}_S)=\operatorname{Fun}(\operatorname{Sm}_S^{op},\mathcal S)$ 出发，先作 Nisnevich sheaf 化，再把所有 $X\times\mathbb A^1\to X$ 局部化，得到 $\mathbf H(S)$。
2. 预层范畴 presentable；Nisnevich sheaf 化和 $\mathbb A^1$-局部化都是 accessible localization，所以 $\mathbf H(S)$ presentable。局部对象正是满足 $F(X)\simeq F(X\times\mathbb A^1)$ 的 Nisnevich sheaves。
3. Tate sphere 为 $T=\mathbb A^1/(\mathbb A^1\setminus0)\simeq S^1\wedge\mathbb G_m$。稳定 motivic homotopy category 为 $\mathbf{SH}(S)=\operatorname{Sp}_T(\mathbf H_*(S))$。
4. 对开闭分解 $j:U\hookrightarrow X$、$i:Z\hookrightarrow X$，localization triangle 为
   $$
   j_!j^*E\to E\to i_*i^*E.
   $$
   当 $Z$ 和 $X$ 都在基底上光滑且 $Z\hookrightarrow X$ 是闭嵌入时，homotopy purity 给出
   $$
   X/(X\setminus Z)\simeq\operatorname{Th}(N_{Z/X}).
   $$
5. 若 $\mathbf{SH}(S)$ 由 smooth schemes 的悬挂谱和 Tate twists 紧生成，则对象 $X$ 为零可由所有生成子及其平移到 $X$ 的映射空间为零检测；态射是否为等价可转化为其纤维是否为零。某个 realization functor 是否保守还需要额外证明其核为零，不能仅由 compact generation 推出。

</div>

## 综合题 36

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-36)

<div data-mb-solution="ct-comprehensive-36-answer" data-mb-for="ct-comprehensive-36">

1. 子对象纤维化是
   $$
   \operatorname{Sub}_{\mathcal C}:\mathcal C^{op}\to\mathbf{Pos},
   $$
   把 $X$ 送到 $\operatorname{Sub}(X)$，把 $f:X\to Y$ 送到 pullback $f^*$；这解释谓词沿替换的重索引。
2. 对 $U\hookrightarrow X$，令 $\exists_f(U)$ 为 $U\to X\xrightarrow{f}Y$ 的像。则 $\exists_f(U)\le V$ 当且仅当 $U\le f^*V$，故 $\exists_f\dashv f^*$。
3. $\Sigma_f(U\to X)=U\to X\xrightarrow{f}Y$，切片中拉回的泛性质给出 $\Sigma_f\dashv f^*$。若基范畴局部笛卡尔闭，$\Pi_f$ 是 $f^*$ 的右伴随，解释依赖函数类型。
4. Comprehension category 中 $\Gamma$ 为上下文，纤维 $\mathcal T_\Gamma$ 的对象为 $\Gamma$ 中类型，$\Gamma.A\to\Gamma$ 为上下文扩张，项为其 section。
5. 路径的类型运输给出规范映射 $\operatorname{idtoequiv}_{A,B}:\operatorname{Id}_{\mathcal U}(A,B)\to\operatorname{Equiv}(A,B)$。Univalence 要求这条特定映射为等价。对给定类型等价应用其逆，得到可用于依赖运输的 universe 中路径。

</div>

## 综合题 37

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-37)

<div data-mb-solution="ct-comprehensive-37-answer" data-mb-for="ct-comprehensive-37">

1. $\operatorname{Disk}_n$ 以有限个标准 framed $\mathbb R^n$ 的不交并为对象，以带 framing 相容同伦的光滑开嵌入为态射。$E_n$-代数是对称幺半函子 $\operatorname{Disk}_n\to C$。
2. 因子化同调为
   $$
   \int_MA\simeq\operatorname*{colim}_{(U\hookrightarrow M)\in\operatorname{Disk}_{n/M}}A(U).
   $$
3. $\operatorname{id}_{\mathbb R^n}$ 是 overcategory 的终对象，故 $\int_{\mathbb R^n}A\simeq A$。对称幺半性给出
   $$
   \int_{M\sqcup N}A\simeq\int_MA\otimes\int_NA.
   $$
4. 若 $M=M_-\cup_{N\times\mathbb R}M_+$，则
   $$
   \int_MA\simeq
   \left(\int_{M_-}A\right)\otimes_{\int_{N\times\mathbb R}A}
   \left(\int_{M_+}A\right).
   $$
   因而流形分解转化为相对张量积计算。
5. 循环 bar 是共轭作用群胚的 nerve，见例 42.A。$C_3$ 的共轭作用平凡，故集合值圆周同调是三点，空间值圆周同调是三份 $BC_3$ 的不交并。用非阿贝尔 Poincaré 对偶时，$C_3$ 是 grouplike 的 $E_1$-空间，$S^1$ 紧，所以紧支撑条件自动满足，得到 $\operatorname{Map}(S^1,BC_3)$。

</div>

## 综合题 38

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-38)

<div data-mb-solution="ct-comprehensive-38-answer" data-mb-for="ct-comprehensive-38">

1. $\operatorname{ProFin}$ 的对象为 profinite sets，覆盖为有限 jointly surjective families。Condensed set 是该站点上的 set-valued sheaf。
2. 离散集合 $A$ 送到 $\underline A(S)=\operatorname{Map}_{cts}(S,A_{disc})$。自然变换 $\underline A\to\underline B$ 由点 $*$ 上的函数 $A\to B$ 唯一决定，故全忠实。
3. Grothendieck 阿贝尔结构给出生成元与正合的滤过余极限。在本章的凝聚站点上，由极端不连通紧空间给出的自由对象还是紧投射生成族，可用这些测试对象计算值与导出函子。
4. Solidification 是反射性对称幺半局部化 $(-)^{\mathrm{solid}}$；solid tensor product 为 $M\otimes^{\mathrm{solid}} N=(M\otimes N)^{\mathrm{solid}}$；solid $A$-module 是 solid 对象范畴中的 $A$-module。
5. $D_{\mathrm{solid}}(\mathbb Z)$ 是 $D(\operatorname{Cond}(\mathbf{Ab}))$ 的可达、对称幺半反射局部化。一个复形落在它的本质像中，当且仅当每个同调群都是 solid。由稳定可表现的对称幺半局部化取得张量结构，相对张量积逐变量保持小余极限。

</div>

## 综合题 39

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-39)

<div data-mb-solution="ct-comprehensive-39-answer" data-mb-for="ct-comprehensive-39">

1. $\mathcal C_T^{\operatorname{syn}}$ 的对象为 cartesian 公式化上下文 $\{\vec x\mid\varphi\}$，态射为 $T$ 中可证全域且单值的 cartesian 关系，按可证等价取商。泛性质为
   $$
   \operatorname{Lex}(\mathcal C_T^{\operatorname{syn}},\mathcal E)\simeq\operatorname{Mod}_T(\mathcal E)
   $$
   对有限极限范畴 $\mathcal E$ 自然成立。
2. 分类 topos $\mathcal E_T$ 表示模型 2-函子：
   $$
   \operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq\operatorname{Mod}_T(\mathcal F).
   $$
3. 比较等价 $\Phi_\mathcal F$ 将到 $\mathcal E_T$ 的几何态射送到 $\mathcal E_T'$，记其拟逆为 $\Psi_\mathcal F$。在两个分类 topos 各自处取恒等态射的像，得 $f=\Phi_{\mathcal E_T}(\operatorname{id})$ 和 $g=\Psi_{\mathcal E'_T}(\operatorname{id})$。预合成的相容性给 $fg\cong\Phi_{\mathcal E'_T}(g)\cong\operatorname{id}$ 和 $gf\cong\Psi_{\mathcal E_T}(f)\cong\operatorname{id}$，从而得到等价。
4. 泛模型 $U_T$ 是恒等几何态射对应的模型。任意模型 $M\in\operatorname{Mod}_T(\mathcal F)$ 对应 $f:\mathcal F\to\mathcal E_T$，且 $M\simeq f^*U_T$。
5. 在有限极限基底上，tripos 的 Heyting 纤维带量词伴随，满足拉回的 Beck–Chevalley。对每个 $X$ 有弱幂对象 $P_X$，其通用成员谓词沿 $\operatorname{id}_X\times\chi$ 的拉回覆盖所有 $X\times A$ 上的谓词，分类映射 $\chi:A\to P_X$ 只求存在。泛谓词是 $X=1$ 的情形。Tripos-to-topos 用部分等价关系及功能性关系构成初等 topos。

</div>

## 综合题 40

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-40)

<div data-mb-solution="ct-comprehensive-40-answer" data-mb-for="ct-comprehensive-40">

1. 关系 $R:X\nrightarrow Y$ 是子对象 $R\hookrightarrow X\times Y$。复合为
   $$
   S\circ R=\exists_{\pi_{XZ}}\bigl(\pi_{XY}^*R\wedge\pi_{YZ}^*S\bigr).
   $$
2. 在 $\mathbf{Set}$ 中，该公式选出所有 $(x,z)$，使存在 $y$ 满足 $xRy$ 且 $ySz$，即通常关系复合。
3. $\Gamma_f$ 由 $y=f(x)$ 给出，$\Gamma_g$ 由 $z=g(y)$ 给出；复合存在唯一 $y=f(x)$，故条件等价于 $z=gf(x)$，即 $\Gamma_{gf}$。
4. 给定 Barr 正合的目标 $\mathcal E$，从正则范畴 $\mathcal C$ 出发，沿正则单位预合成得到 $\operatorname{Ex}(\mathcal C_{\mathrm{ex/reg}},\mathcal E)\simeq\operatorname{Reg}(\mathcal C,\mathcal E)$。从有限极限范畴出发，沿保有限极限的单位得到 $\operatorname{Ex}(\mathcal C_{\mathrm{ex/lex}},\mathcal E)\simeq\operatorname{Lex}(\mathcal C,\mathcal E)$。若 $\mathcal C$ 已 Barr 正合，其恒等函子满足前一泛性质，由唯一性有 $\mathcal C_{\mathrm{ex/reg}}\simeq\mathcal C$。
5. Allegory 把对象作为类型、1-态射作为关系，并以内置反向、交和复合公理抽象 regular 逻辑中的合取、存在量词和关系反转。

</div>

## 综合题 41

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-41)

<div data-mb-solution="ct-comprehensive-41-answer" data-mb-for="ct-comprehensive-41">

1. Cohesive 伴随串为
   $$
   \Pi\dashv\operatorname{Disc}\dashv\Gamma\dashv\operatorname{Codisc}.
   $$
2. 三个模态为
   $$
   \int=\operatorname{Disc}\Pi,\qquad
   \flat=\operatorname{Disc}\Gamma,\qquad
   \sharp=\operatorname{Codisc}\Gamma.
   $$
3. 若 $\operatorname{Disc}$ 全忠实，则 $\Gamma\operatorname{Disc}\simeq\operatorname{id}$，所以
   $$
   \flat^2=\operatorname{Disc}\Gamma\operatorname{Disc}\Gamma\simeq\operatorname{Disc}\Gamma=\flat.
   $$
4. 对 $A\to\Gamma$ 的两个截面 $x,y$，恒等类型为 $\Gamma\times_{A\times_\Gamma A} A$，由 $(x,y)$ 沿相对对角线拉回。$L$ 保持计算相对积和恒等类型的两个拉回，因此所得对象是 $L\Gamma$ 上 $Lx,Ly$ 的恒等类型。若保留原上下文，则再沿 $\Gamma\to L\Gamma$ 拉回。
5. 对常值分类对象，
   $$
   \operatorname{Map}_{\mathcal H}(X,\operatorname{Disc}B^nA)
   \simeq
   \operatorname{Map}_{\mathcal S}(\Pi X,B^nA).
   $$
   取 $\pi_0$ 得到形状上的上同调。本例 $\Pi X\simeq BC_2$，而 $K(\mathbb Z,1)$ 是单对象群胚 $B\mathbb Z$ 的分类空间。映射的连通分支是群同态 $C_2\to\mathbb Z$ 的共轭类。有限阶元素只能送到 $0$，故上同调集合为单点。

</div>

## 综合题 42

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-42)

<div data-mb-solution="ct-comprehensive-42-answer" data-mb-for="ct-comprehensive-42">

1. 锥形层化空间在 $p$ 层的一点附近有层化开邻域 $V\times C(L)$，其中 $V$ 沿本层，锥顶标为 $p$，其余按 $P_{>p}$ 层化。宽泛的 exit path 的层标随时间非降。
2. $\operatorname{Exit}(X)$ 按最大非零重心坐标下标层化单纯形，再取沿一条非降层标链保持层标的连续映射 $|\Delta^n|\to X$。单层时该条件自动满足，故得到奇异单纯集，表示基本 $\infty$-群胚。
3. 对各层局部弱可缩的锥形层化空间，取可表现的系数 $C$，并要求各层超限制在 $C$ 值超层上联合保守，例如取 $C=\mathcal S$。定理 47.11 给出
   $$
   \operatorname{Cons}^{\mathrm{hyp}}_P(X;C)\simeq\operatorname{Fun}(\operatorname{Exit}(X),C).
   $$
   相应的全局及各层的层范畴已超完备时，左侧可直接取通常的可构造层。
4. 粘合数据为 $F_U$、$F_Z$ 和 $F_Z\to i^*j_*F_U$。穿孔圆盘收缩到圆周，所以闭点的粘合目标是 $M$ 对 $T$ 的同伦不动点 $\operatorname{fib}(T-\operatorname{id}_M)$。对闭点茎 $N$，余茎为 $N\to\operatorname{fib}(T-\operatorname{id}_M)$ 的纤维。
5. 在锥形光滑口径下，沿层化基本模型组成的 disk 范畴包含作左 Kan 延拓。只取光滑 $n$ 维基本模型并采用普通 framed 同调的切向结构时，这个包含恢复 $\operatorname{Disk}_n$ 的包含，所得左 Kan 延拓就是普通因子化同调。

</div>

## 综合题 43

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-43)

<div data-mb-solution="ct-comprehensive-43-answer" data-mb-for="ct-comprehensive-43">

1. $\operatorname{Alg}_n(C)$ 的对象为 $E_n$-代数，1-态射为 $E_{n-1}$-双模，更高态射由低阶双模递归给出。
2. $n=1$ 时对象为结合代数，1-态射为双模，复合为相对张量积 $M\otimes_BN$。对普通代数保留任意双模同态作为 2-态射，得到普通 Morita 双范畴。
3. $M_n(k)$ 与 $k$ Morita 等价，故 $HH_0(M_n(k))\cong HH_0(k)=k$。在矩阵空间中，非对角单位 $E_{ij}=[E_{ii},E_{ij}]$ 与对角差 $E_{ii}-E_{jj}=[E_{ij},E_{ji}]$ 张成迹为零的子空间。迹消去所有交换子，并在 $E_{11}$ 上取 $1$，所以它诱导交换子商到 $k$ 的同构。单位矩阵在商中映为 $n\cdot1$，特征整除 $n$ 时为零。
4. 在定理 48.9 的系数条件下，对 $E_1$-代数 $A$，有
   $$
   \operatorname{Tr}(\operatorname{id}_A)\simeq HH(A)\simeq\int_{S^1}A.
   $$
5. 余代数型对偶为 $\operatorname{Bar}^n(A)$。在 $k$-模中，代数型对偶为 $\underline{\operatorname{Hom}}_k(\operatorname{Bar}^n(A),k)$。单位 $k$ 的各层 bar 都等价于 $k$，取线性对偶仍得 $k$。

</div>

## 综合题 44

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-44)

<div data-mb-solution="ct-comprehensive-44-answer" data-mb-for="ct-comprehensive-44">

1. 预 derivator 是严格 2-函子 $\mathbb D:\mathbf{Cat}^{op}\to\mathbf{CAT}$，这里 $\operatorname{op}$ 反转函子的方向。Derivator 还要求指标范畴的不交并送到积、点值联合保守、限制有左右伴随且满足点态公式。
2. 对 $u:I\to J$，限制为 $u^*:\mathbb D(J)\to\mathbb D(I)$。其左、右伴随
   $$
   u_!\dashv u^*\dashv u_*
   $$
   分别为同伦左、右 Kan 延拓。
3. 唯一函子 $I\to *$ 的限制给出常值图形，故左伴随求相干图形的余极限。这里同伦推出为 $\operatorname{cofib}(A\to0)\simeq A[1]$，在同调次数 $1$ 有 $\mathbb Z$。在 $hD(\mathbb Z)$ 中直接取推出时，两条腿均通向零对象。对任意 $Z$，从两份 $0$ 到 $Z$ 的两个唯一箭头自动相容，故普通推出是 $0$。
4. 稳定范畴中的同伦推出也是同伦拉回。直接算得 $0\times^h_{A[1]}0\simeq\operatorname{fib}(0\to A[1])\simeq A$，正恢复原图的尖。
5. 定义 $\mathbb D_C(I)=h\operatorname{Fun}(N(I),C)$。因 $N(*)=\Delta^0$ 且 $\operatorname{Fun}(\Delta^0,C)\simeq C$，得 $\mathbb D_C(*)\simeq hC$。

</div>

## 综合题 45

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-45)

<div data-mb-solution="ct-comprehensive-45-answer" data-mb-for="ct-comprehensive-45">

1. Groupoid-valued prestack 是伪函子 $F:\mathcal C^{op}\to\mathbf{Grpd}$。Stack 要求 $F(U)\to\operatorname{Desc}(F,U_\bullet)$ 对每个覆盖为等价。
2. 下降数据由局部对象 $x_i$、重叠同构 $\phi_{ij}$ 和三重交的相容条件组成。栈条件给出一个全局对象及其限制与指定数据的同构。固定这些识别后，两个全局实现之间有唯一与识别相容的同构。
3. $G$-torsor 是局部同构于 $G$ 正则作用的 sheaf；$BG(U)$ 是 $U$ 上 $G$-torsors 的 groupoid。
4. $H^1(U,G)$ 是 $G$-扭子的同构类，基点为平凡扭子。对阿贝尔群层 $A$，$H^2(U,A)$ 分类带固定标志的 $A$-gerbe。零类对应中性 gerbe，也就是在 $U$ 上有全局对象的情形。选择这样的对象后，gerbe 识别为其自同构群 $A$ 的扭子栈。
5. 群胚的 nerve 是 1 截断空间。群胚的 2-范畴中的自然变换可逆，逐点取 nerve 把伪函子与它的相容同构变成空间值图形。覆盖的下降等价也逐点转换，所以群胚值栈对应空间值栈的 1 截断对象，见定理 50.15。

</div>

## 综合题 46

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-46)

<div data-mb-solution="ct-comprehensive-46-answer" data-mb-for="ct-comprehensive-46">

1. $\operatorname{Desc}(p)$ 的对象是 $X\to E$ 配 $\pi_1^*X\simeq\pi_2^*X$ 并满足 cocycle 的数据。
2. $p$ 是有效下降态射，若为拉回对象赋予典范下降数据的比较函子 $\operatorname{cmp}_p:\mathcal C_{/B}\to\operatorname{Desc}(p)$ 是等价。拉回 $p^*$ 本身的目标是 $\mathcal C_{/E}$。
3. 由 $\Sigma_p\dashv p^*$ 得到单子 $T=p^*\Sigma_p$。一个 $T$-作用在核偶的两端之间传输纤维对象，单位律规定对角线上是恒等，乘法律给出三重纤维积上的复合条件。交换两端得到逆传输，故代数范畴就是下降数据范畴。于是 $p^*$ 单子性恰好给出
   $$
   \mathcal C_{/B}\simeq\operatorname{Alg}_T(\mathcal C_{/E})\simeq\operatorname{Desc}(p),
   $$
   即有效下降。在 Barr 正合范畴中，有效下降态射恰是正则满态射，见定理 51.6。
4. 单位自然性方块是拉回的扩张称为平凡覆盖。若某个单子扩张将它拉回成平凡覆盖，则原扩张为覆盖。单子性在指定扩张类组成的切片上检验。正规扩张是被自身分裂的单子扩张。
5. 对有限 Galois 扩张 $L/K$，$L\otimes_KL\cong\prod_{\sigma\in G}L$。Descent 同构等价于每个 $\sigma$ 的半线性自同构，cocycle 等价于群作用律。

</div>

## 综合题 47

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-47)

<div data-mb-solution="ct-comprehensive-47-answer" data-mb-for="ct-comprehensive-47">

1. 在局部笛卡尔闭的范畴中，映射串 $I\xleftarrow{s}E\xrightarrow{p}B\xrightarrow{t}J$ 定义
   $$
   P=\Sigma_t\Pi_ps^*:\mathcal C_{/I}\to\mathcal C_{/J}.
   $$
   在集合中取 $I=J=1$，两种形状的输入位置分别是空集和一个有序两点集。$\Pi_p$ 收集每个形状的标号，$\Sigma_t$ 把两种形状的标号作不交并，得到 $1\sqcup X^2$。
2. 零元形状送到两个零元形状的配对。二元形状的比较映射把 $((u,v),(u',v'))$ 送到 $((u,u'),(v,v'))$。目标纤维积要求两个标号有同一形状，故这条映射逐形状给出双射。两边都有 $1+4\cdot9=37$ 个元素。
3. 定义 species $F:\mathbf{FinBij}\to\mathbf{Set}$，在基数 $0,2$ 时取单点，其余取空。解析函子取
   $$
   \widehat F(X)=\sum_{n\ge0}F[n]\times_{\Sigma_n}X^n.
   $$
   二元形状的换位同时交换两个输入位置，轨道即大小为二的多重集。因此 $\widehat F=Q$。
4. 源有 $1+\binom{7}{2}=22$ 个元素。目标的二元部分由一对多重集组成，有 $3\cdot6$ 种，加上零元形状共 $19$ 种。若一侧标号有重复，配对方式唯一。若两侧标号都互异，便有两种配对。例如 $[0,1]$ 与 $[a,b]$ 有 $\{(0,a),(1,b)\}$ 和 $\{(0,b),(1,a)\}$ 两个原像。这样的目标点恰有三个，对应从 $V$ 选两个不同标号。
5. 函子 $X\mapsto1+X$ 的代数由集合 $A$、点 $a\in A$ 和后继函数 $s:A\to A$ 组成。保持这两种结构的态射 $\mathbb N\to A$ 必须把 $n$ 送到 $s^n(a)$，此式也确实给出代数态射。由存在唯一性，$\mathbb N$ 是初代数。

</div>

## 综合题 48

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-48)

<div data-mb-solution="ct-comprehensive-48-answer" data-mb-for="ct-comprehensive-48">

1. $\infty$-cosmos 是带映射 quasi-categories、equivalences、isofibrations、cotensors 和相关 pullbacks 的 simplicially enriched category。
2. $\mathcal K_2$ 与 $\mathcal K$ 同对象，Hom category 为
   $$
   \mathcal K_2(A,B)=h\operatorname{map}_{\mathcal K}(A,B).
   $$
3. Equivalence 是在 $\mathcal K_2$ 中为等价的态射；isofibration 是公理指定的 fibration-like maps；adjunction 是 $\mathcal K_2$ 中的伴随。
4. 若 $f\dashv u$ 且 $c$ 表示 $D$ 的 colimit，则
   $$
   \mathcal K_2(fc,y)\cong\mathcal K_2(c,uy)\cong\lim\mathcal K_2(D-,uy)\cong\lim\mathcal K_2(fD-,y).
   $$
   故 $fc$ 表示 $fD$ 的 colimit。
5. 因为伴随、极限、Kan 延拓、modules 等只用 $\infty$-cosmos 结构表述，等价模型之间可运输这些定理，从而避免依赖单一模型。

</div>

## 综合题 49

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-49)

<div data-mb-solution="ct-comprehensive-49-answer" data-mb-for="ct-comprehensive-49">

1. $f\perp g$ 指任意以 $f$ 为左边、$g$ 为右边的交换方块有唯一对角填充。${}^\perp\mathcal S$ 是左正交于 $\mathcal S$ 的态射类，$\mathcal S^\perp$ 是右正交于 $\mathcal S$ 的态射类。
2. 正交因子化系统 $(\mathcal E,\mathcal M)$ 要求每个态射分解为 $me$，且 $\mathcal E={}^\perp\mathcal M$、$\mathcal M=\mathcal E^\perp$。两个分解 $me=m'e'$ 之间由 $e\perp m'$ 与 $e'\perp m$ 得到互逆比较态射，唯一填充保证唯一。
3. 任意函数分解为满射到 image 再单射入陪域。满射-单射方块中，用满射选原像定义填充，单射保证良定义和唯一。
4. $X$ 为 $\mathcal S$-局部当且仅当对每个 $s:A\to B$，$\mathcal C(B,X)\to\mathcal C(A,X)$ 为双射；这等价于 $s\perp(X\to1)$。
5. 弱因子化系统还要求两类由存在提升性互相刻画。对正交因子化系统，任取有左提升性的 $f=m e$，提升给 $s$ 满足 $sf=e$、$ms=\operatorname{id}$。$e\perp m$ 的唯一性迫使 $sm=\operatorname{id}$，故 $f$ 属于左类。对偶论证给出右类，原有分解仍然适用。

</div>

## 综合题 50

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-50)

<div data-mb-solution="ct-comprehensive-50-answer" data-mb-for="ct-comprehensive-50">

1. Sketch 是小范畴配指定锥和余锥；模型是把指定锥送到极限锥、指定余锥送到余极限余锥的函子。
2. 若没有指定锥或余锥，模型条件为空，因此模型范畴为 $\operatorname{Fun}(\mathcal S,\mathcal C)$。
3. 有限积理论是带有限积的小范畴，模型为保持有限积的函子。群对象由 $m,e,i$ 和群公理交换图组成，全部只需有限积表达。
4. Doctrine 指定理论与保持结构的函子。对同一个底层理论，额外要求模型函子保存指定结构会增加模型条件。
5. 小范畴有对象、态射、源靶、恒等和复合。复合定义域为拉回 $M\times_OM$，结合与单位是有限极限图上的等式，故由有限极限 sketch 表示。其 $\mathbf{Set}_{\mathcal U}$-模型及自然变换是 $\mathcal U$-小范畴及函子，按定理 55.12 局部有限可表现。

</div>

## 综合题 51

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-51)

<div data-mb-solution="ct-comprehensive-51-answer" data-mb-for="ct-comprehensive-51">

1. 恒等和两条常值函数都是幂等，交换 $0,1$ 的函数平方为恒等，故除此三条再无幂等。若分裂对象仍为 $X$，则 $rs=\operatorname{id}_X$ 迫使 $r,s$ 为互逆的双射，所以 $sr$ 只能是恒等。在 $\mathbf{Set}$ 中可取 $Y=\{0\}$，$r$ 为到 $Y$ 的唯一函数，$s$ 为包含。
2. 若 $e=sr=s'r'$ 且 $rs=\operatorname{id}_Y$、$r's'=\operatorname{id}_{Y'}$，则 $u=r's$、$v=rs'$。代入分裂等式得到 $vu=\operatorname{id}_Y$、$uv=\operatorname{id}_{Y'}$、$ur=r'$ 和 $s'u=s$。最后，任何满足 $ur=r'$ 的 $u$ 都等于 $urs=r's$，故相容的同构唯一。
3. 态射 $f:(X,d)\to(X,d')$ 满足 $f=d'fd$，故取值落在 $\operatorname{im}(d')$ 且由在 $\operatorname{im}(d)$ 上的限制决定。给定两个像集间任一函数，先经 $d$ 投到源像，再应用该函数并包含回 $X$，便得到唯一的 $f$。限制保持复合与恒等，所以是全忠实函子。对象分成两类，两条常值幂等给出同构的一点集，恒等幂等给出两点集。
4. 若 $p$ 为 $(X,d)$ 上的幂等，有 $p^2=p$ 且 $dp=pd=p$。因此可用同一条底层函数 $p$ 作为去往 $(X,p)$ 及返回的两条态射。一个复合是该对象的恒等 $p$，另一个是在 $(X,d)$ 上待分裂的幂等。
5. 在 $\mathcal C$ 中余等化 $\operatorname{id}_X,e$ 的候选都为常值函数。任取候选 $q$，两条在 $q(X)$ 上相等、在另一点上不同的函数与 $q$ 复合后给出同一个常值函数。这个常值函数余等化原来的两条边，却有两种分解。在 $\operatorname{Kar}(\mathcal C)$ 中取 $q=e:(X,\operatorname{id})\to(X,e)$、$s=e:(X,e)\to(X,\operatorname{id})$、$t=\operatorname{id}_X$。$q\operatorname{id}_X=qe$、$qs=\operatorname{id}_{(X,e)}$、$\operatorname{id}_Xt=\operatorname{id}_X$、$et=sq$。所有函子都保持这些分裂等式，故这个余等化子是绝对余极限。

</div>

## 综合题 52

[返回题目](COMPREHENSIVE_EXERCISES.md#综合题-52)

<div data-mb-solution="ct-comprehensive-52-answer" data-mb-for="ct-comprehensive-52">

1. $U:\mathcal I\to\mathcal J$ 共尾指每个 $j/U$ 非空且连通。若 $L\dashv U$，单位 $\eta_j:j\to ULj$ 给出 $j/U$ 的始对象；故 $j/U$ 非空连通，$U$ 共尾。
2. 点态公式给
   $$
   (\operatorname{Lan}_KF)(d)\cong\operatorname{colim}_{K/d}F\pi.
   $$
   若 $V_d:\mathcal I_d\to K/d$ 共尾，则第三章共尾性定理给
   $$
   \operatorname{colim}_{K/d}F\pi\cong\operatorname{colim}_{\mathcal I_d}F\pi V_d.
   $$
3. 反射子范畴是全子范畴 $I:\mathcal A\hookrightarrow\mathcal C$ 且 $L\dashv I$。若 $C=\operatorname{colim}ID$，则
   $$
   \mathcal A(LC,A)\cong\mathcal C(C,IA)
   \cong\lim_j\mathcal C(IDj,IA)
   \cong\lim_j\mathcal A(Dj,A),
   $$
   所以 $LC$ 为 $\mathcal A$ 中余极限。
4. Kleisli 范畴 $\mathcal C_T$ 有 Hom $\mathcal C(X,TY)$。函子 $J:\mathcal C\to\mathcal C_T$ 由单位给出，$G_T(Y)=TY$，$G_T(f)=\mu_YTf$。自然等式
   $$
   \mathcal C_T(JX,Y)=\mathcal C(X,TY)=\mathcal C(X,G_TY)
   $$
   给 $J\dashv G_T$，诱导单子为 $G_TJ=T$，乘法为 $\mu$。
5. 自由代数为 $F^TX=(TX,\mu_X)$，遗忘函子为 $U^T$，伴随双射
   $$
   \mathcal C^T(F^TX,(A,a))\cong\mathcal C(X,A)
   $$
   把代数同态 $h$ 送到 $h\eta_X$，逆把 $k$ 送到 $aTk$。由该双射，
   $$
   \mathcal C^T(F^TX,F^TY)\cong\mathcal C(X,TY)=\mathcal C_T(X,Y),
   $$
   所以 $\mathcal C_T\to\mathcal C^T$ 全忠实，且对象落在自由代数上。

</div>
