# 第七章：单子、余单子与代数

第四章把字母赋值延拓为自由幺半群同态。现在允许每个字母的值本身是一个字。逐项替换会产生一列字，再把这些字拼成一个字。Kleisli 复合与自由幺半群同态都可以用这两步计算。

列表单子只需用到带空字的有限列表及第四章的伴随。到 Beck 定理时，再用第三章的余等化子，并另行给出所需的分裂条件。

## 7.1 单子的定义

**定义 7.1.** 范畴 $\mathcal C$ 上的单子（monad）是三元组 $(T,\eta,\mu)$，其中

$$
T:\mathcal C\to\mathcal C
$$

是函子，

$$
\eta:\operatorname{id}_{\mathcal C}\Rightarrow T,\qquad
\mu:T^2\Rightarrow T
$$

是自然变换，满足单位律和结合律：

$$
\mu\circ T\eta=\operatorname{id}_T,\qquad
\mu\circ \eta T=\operatorname{id}_T,
$$

以及

$$
\mu\circ T\mu=\mu\circ\mu T:T^3\Rightarrow T.
$$

**例子 7.2.** 沿用例子 4.2 的自由幺半群伴随 $F\dashv U$，取 $T=UF$。$T(S)$ 是 $S$ 上的有限字集合，含空字，$T(u)$ 按 $u$ 逐字改写。单位 $\eta_S$ 把元素送到长度一的字。乘法 $\mu_S:T^2(S)\to T(S)$ 把一列字拼成一个字。例如 $\mu_S([[x,y],[\,],[x]])=[x,y,x]$。逐字改写与包装、拼接都可交换，所以两条结构映射自然。先把每个字母包装成单字母的字，或先把整个字包装成只含一项的列表，再拼接，都得到原字。对嵌套三层的字，两种拼接次序都按外、中、内的索引次序列出字母，故单位律与结合律成立。

## 7.2 伴随产生单子

**命题 7.3.** 若 $F:\mathcal C\rightleftarrows\mathcal D:G$ 且 $F\dashv G$，单位为 $\eta$、余单位为 $\varepsilon$，则

$$
T=GF:\mathcal C\to\mathcal C
$$

带有单位 $\eta:\operatorname{id}_{\mathcal C}\to GF$ 和乘法

$$
\mu=G\varepsilon F:GFGF\to GF
$$

构成单子。

**证明.** 单位律为

$$
G\varepsilon F\circ GF\eta=\operatorname{id}_{GF},
\qquad
G\varepsilon F\circ\eta GF=\operatorname{id}_{GF},
$$

它们分别是伴随三角恒等式在 $F$ 或 $G$ 后的函子像。结合律要求

$$
G\varepsilon F\circ GF(G\varepsilon F)
=
G\varepsilon F\circ G\varepsilon FGF.
$$

这由 $\varepsilon:FG\Rightarrow\operatorname{id}_{\mathcal D}$ 的自然性应用于态射 $\varepsilon_{F X}:FGF X\to F X$ 得到。$\square$

在列表单子中，$\mu_S=U(\varepsilon_{F(S)})$。这里 $F(U(F(S)))$ 的一个字母已经是 $S$ 上的一个字，余单位让每个这样的字母取它自身作值，然后在 $F(S)$ 中相乘。例子 7.2 的三项 $[x,y]$、$[\,]$、$[x]$ 的乘积正是拼接所得的 $[x,y,x]$。

## 7.3 单子代数

**定义 7.4.** 设 $(T,\eta,\mu)$ 是 $\mathcal C$ 上的单子。一个 $T$-代数是对象 $A\in\mathcal C$ 和态射

$$
a:T A\to A
$$

满足

$$
a\circ\eta_A=\operatorname{id}_A,
\qquad
a\circ T(a)=a\circ\mu_A.
$$

若 $(A,a)$ 与 $(B,b)$ 是 $T$-代数，代数同态 $f:(A,a)\to(B,b)$ 是态射 $f:A\to B$，满足

$$
f\circ a=b\circ T(f).
$$

取加法幺半群 $(\mathbb N,+,0)$，令 $a:T\mathbb N\to\mathbb N$ 把列表送到总和，空列表送到 $0$。在 $[[2,3],[\,],[2]]$ 上，$a\circ T(a)$ 先逐块得到 $[5,0,2]$ 再求和，$a\circ\mu_{\mathbb N}$ 先拼成 $[2,3,2]$ 再求和。一般的分块等式来自加法的结合律和单位律，单项列表的和等于该项，故 $a$ 是 $T$-代数。这里的 $a$ 正是例子 4.2 中余单位在该幺半群处的底层函数。

**命题 7.5.** $T$-代数和代数同态构成范畴，记作 $\mathcal C^T$。

**证明.** 恒等态射满足代数同态条件，因为

$$
\operatorname{id}_A\circ a=a=a\circ T(\operatorname{id}_A).
$$

若 $f:(A,a)\to(B,b)$ 和 $g:(B,b)\to(C,c)$ 是代数同态，则

$$
(g f)\circ a
=g\circ(f\circ a)
=g\circ b\circ T(f)
=c\circ T(g)\circ T(f)
=c\circ T(g f).
$$

故复合仍为代数同态。结合律和单位律来自 $\mathcal C$。$\square$

## 7.4 Kleisli 范畴

**定义 7.6.** 单子 $(T,\eta,\mu)$ 的 Kleisli 范畴 $\mathcal C_T$ 定义为：

- 对象与 $\mathcal C$ 相同。
- Hom 集为
  $$
  \mathcal C_T(X,Y)=\mathcal C(X,T Y).
  $$
- 态射 $f:X\to T Y$ 与 $g:Y\to T Z$ 的 Kleisli 复合为
  $$
  X\xrightarrow{f}T Y\xrightarrow{Tg}T^2 Z\xrightarrow{\mu_Z}T Z.
  $$
- $X$ 的恒等态射为 $\eta_X:X\to T X$。

**命题 7.7.** $\mathcal C_T$ 是范畴。

**证明.** 设 $f:X\to TY$ 为 Kleisli 态射。把 $Y$ 的恒等态射后复合到 $f$，得到

$$
\mu_Y\circ T(\eta_Y)\circ f=f
$$

由单子单位律 $\mu\circ T\eta=\operatorname{id}_T$。把 $X$ 的恒等态射预复合到 $f$，得到

$$
\mu_Y\circ T(f)\circ\eta_X.
$$

由 $\eta$ 的自然性，$T(f)\eta_X=\eta_{TY}f$，再由另一单位律 $\mu_Y\eta_{TY}=\operatorname{id}_{TY}$，得到左单位复合等于 $f$。

现在设

$$
f:X\to TY,\qquad g:Y\to TZ,\qquad h:Z\to TW.
$$

先复合 $f$ 与 $g$，再与 $h$，得到

$$
\mu_W\circ T(h)\circ \mu_Z\circ T(g)\circ f.
$$

由 $\mu$ 的自然性应用于 $h:Z\to TW$，

$$
T(h)\circ \mu_Z=\mu_{TW}\circ T^2(h).
$$

所以该复合等于

$$
\mu_W\circ\mu_{TW}\circ T^2(h)\circ T(g)\circ f.
$$

另一种括号先复合 $g$ 与 $h$，再与 $f$，得到

$$
\mu_W\circ T(\mu_W\circ T(h)\circ g)\circ f
=\mu_W\circ T\mu_W\circ T^2(h)\circ T(g)\circ f.
$$

单子结合律在对象 $W$ 处给出

$$
\mu_W\circ\mu_{TW}=\mu_W\circ T\mu_W.
$$

故两种复合相等。$\mathcal C_T$ 的结合律和单位律成立。$\square$

## 7.5 Kleisli 与 Eilenberg-Moore 伴随

**命题 7.8.** 每个单子 $(T,\eta,\mu)$ 都产生一个 Kleisli 伴随

$$
J:\mathcal C\rightleftarrows \mathcal C_T:G_T,\qquad J\dashv G_T,
$$

其中 $J$ 在对象上为恒等，且把 $f:X\to Y$ 送为

$$
X\xrightarrow{f}Y\xrightarrow{\eta_Y}T Y
$$

作为 Kleisli 态射；$G_T$ 把对象 $Y$ 送到 $T Y$，并把 Kleisli 态射 $g:X\to T Y$ 送为

$$
T X\xrightarrow{T g}T^2Y\xrightarrow{\mu_Y}TY.
$$

该伴随产生的单子正是原来的 $T$。

**证明.** $J$ 送 $\operatorname{id}_X$ 到 $\eta_X$。对 $f:X\to Y$、$g:Y\to Z$，Kleisli 复合为

$$
\mu_Z T(\eta_Zg)\eta_Y f
=T(g)\eta_Y f=\eta_Z g f,
$$

先用单子单位律，再用 $\eta$ 的自然性。因此 $J$ 是函子。验证 $G_T$ 时，Kleisli 恒等态射 $\eta_X:X\to TX$ 被送到

$$
T X\xrightarrow{T\eta_X}T^2X\xrightarrow{\mu_X}TX,
$$

由单位律等于 $\operatorname{id}_{TX}$。若 $f:X\to TY$ 与 $g:Y\to TZ$ 是 Kleisli 态射，则 Kleisli 复合为

$$
\mu_ZTg f:X\to TZ.
$$

$G_T$ 作用于该复合得到

$$
\mu_ZT(\mu_ZTg f)
=\mu_ZT\mu_ZT^2gTf.
$$

另一方面，

$$
G_T(g)G_T(f)=\mu_ZTg\,\mu_YTf.
$$

由 $\mu$ 对 $g:Y\to TZ$ 的自然性，

$$
Tg\,\mu_Y=\mu_{TZ}T^2g,
$$

再由结合律 $\mu_Z\mu_{TZ}=\mu_ZT\mu_Z$，两式相等。因此 $G_T$ 是函子。

现在有自然等式

$$
\mathcal C_T(JX,Y)=\mathcal C(X,TY)=\mathcal C(X,G_TY),
$$

沿 $\mathcal C$ 中态射预复合 $J$，按左边的 Kleisli 复合公式化为普通预复合。沿 $\mathcal C_T$ 中态射后复合，按同一公式化为与 $G_T$ 的像后复合。因此该等式给出伴随自然双射。单位由 Kleisli 恒等态射得到，是 $\eta_X$。余单位 $JG_TY\to Y$ 对应于 $\operatorname{id}_{TY}:TY\to TY$。由 $G_TJ(f)=T(f)$ 以及 $G_T$ 对这条余单位的作用为 $\mu_Y$，诱导单子就是 $(T,\eta,\mu)$。$\square$

**命题 7.9.** 遗忘函子

$$
U^T:\mathcal C^T\to\mathcal C,\qquad (A,a)\mapsto A
$$

有左伴随

$$
F^T:\mathcal C\to\mathcal C^T,\qquad X\mapsto(TX,\mu_X).
$$

称 $F^T X$ 为自由 $T$-代数。伴随双射为

$$
\mathcal C^T((TX,\mu_X),(A,a))\cong\mathcal C(X,A).
$$

**证明.** $(TX,\mu_X)$ 的代数公理是单子的单位律与结合律在 $X$ 处的分量。对态射 $f:X\to Y$，令

$$
F^T(f)=T f:TX\to TY.
$$

它是代数同态，因为 $\mu$ 的自然性给出

$$
T f\circ\mu_X=\mu_Y\circ T^2f.
$$

因此 $F^T$ 是函子。

定义映射

$$
\mathcal C^T((TX,\mu_X),(A,a))\to\mathcal C(X,A),
\qquad h\mapsto h\eta_X.
$$

反向地，给定 $k:X\to A$，令

$$
\bar k= a\circ T k:TX\to A.
$$

这是代数同态，因为

$$
\bar k\mu_X
=aT k\mu_X
=a\mu_A T^2k
=aT aT^2k
=aT(aTk)
=aT\bar k,
$$

其中第二步用 $\mu$ 的自然性，第三步用 $T$-代数结合律。两个构造互逆：一方面

$$
\bar k\eta_X=aT k\eta_X=a\eta_Ak=k
$$

由 $\eta$ 的自然性和代数单位律；另一方面，若 $h:(TX,\mu_X)\to(A,a)$ 是代数同态，则

$$
aT(h\eta_X)
=aT h\,T\eta_X
=h\mu_XT\eta_X
=h.
$$

自然性由复合的结合律直接验证。因此 $F^T\dashv U^T$。上述双射把自由代数的恒等态射送到 $\eta_X$。对代数 $(A,a)$，$\operatorname{id}_A$ 反向对应到 $a:T A\to A$，故这是余单位的底层态射。取 $(A,a)=(TX,\mu_X)$ 得出诱导乘法为 $\mu_X$，所以该伴随诱导的也是原单子。$\square$

**命题 7.10.** 存在全忠实函子

$$
\mathcal C_T\to\mathcal C^T
$$

把对象 $X$ 送到自由代数 $(TX,\mu_X)$，把 Kleisli 态射 $f:X\to TY$ 送到代数同态

$$
TX\xrightarrow{T f}T^2Y\xrightarrow{\mu_Y}TY.
$$

**证明.** 命题 7.9 的伴随给出自然双射

$$
\mathcal C^T(F^TX,F^TY)\cong\mathcal C(X,U^TF^TY)=\mathcal C(X,TY).
$$

右边正是 $\mathcal C_T(X,Y)$。在该双射下，$f:X\to TY$ 对应的代数同态正是 $\mu_YT f$。这个同态的底层态射与 $G_T(f)$ 相同，所以恒等与复合由 $G_T$ 保持，且由遗忘函子 $U^T$ 的忠实性反映到代数同态。这样得到的函子在 Hom 集上为双射，故全忠实。$\square$

### 列表替换与自由幺半群

取例子 7.2 的列表单子。令 $X=\{x\}$、$Y=\{u,v\}$、$Z=\{a,b\}$。Kleisli 态射 $f:X\to TY$ 把 $x$ 送到 $[u,v,u]$，态射 $g:Y\to TZ$ 把 $u$ 送到 $[a,b]$、把 $v$ 送到空列表 $[\,]$。先把 $g$ 逐项应用于 $f(x)$，得到 $[[a,b],[\,],[a,b]]$，再用单子乘法拼接，所得复合在 $x$ 处取值 $[a,b,a,b]$。命题 7.10 把 $f,g$ 分别变为由 $X,Y,Z$ 生成的自由幺半群之间的同态。复合这两个同态在生成元 $x$ 上所得的值同样是 $[a,b,a,b]$。

一般的列表单子代数 $a:T A\to A$ 会给每个有限列表赋值。定义空列表的值为单位元 $e=a([\,])$，定义 $p\cdot q=a([p,q])$。代数单位律给出 $a([p])=p$。代数乘法律中，分别取嵌套列表 $[[\,],[p]]$、$[[p],[\,]]$，得到单位律。取 $[[p,q],[r]]$ 和 $[[p],[q,r]]$，两者拼接后均为 $[p,q,r]$，得到 $(p\cdot q)\cdot r=p\cdot(q\cdot r)$。同一条乘法律允许把任意非空列表分成前缀与最后一项，逐步算出其值。反过来，幺半群中把列表送到有序乘积满足这两条代数公理。保持空列表与二元乘积的函数也保持任意有限列表的赋值，因此代数同态正是幺半群同态。

## 7.6 单子性

**定义 7.11.** 对伴随 $F\dashv G$ 产生的单子 $T=GF$，比较函子

$$
K:\mathcal D\to\mathcal C^T
$$

把 $Y\in\mathcal D$ 送到 $T$-代数

$$
(G Y,\, G\varepsilon_Y:GFGY\to GY).
$$

三角恒等式给出该代数的单位律。将 $\varepsilon$ 的自然性应用于 $\varepsilon_Y:FGY\to Y$ 再施加 $G$，得到乘法律。对 $h:Y\to Y'$，$K(h)$ 的底层态射是 $G(h)$，$\varepsilon$ 对 $h$ 的自然性保证它为代数同态。恒等和复合由 $G$ 保持。

若 $K$ 是范畴等价，则称右伴随 $G$ 是单子的（monadic）。

平行对 $f,g:X\rightrightarrows Y$ 的分裂余等化子（split coequalizer）由 $q:Y\to Q$、$s:Q\to Y$ 和 $t:Y\to X$ 给出，满足

$$
q f=q g,\qquad q s=\operatorname{id}_Q,\qquad f t=\operatorname{id}_Y,\qquad g t=s q.
$$

若 $hf=hg$，则 $h=hft=hgt=hsq$，且 $qs=\operatorname{id}_Q$ 保证 $hs$ 是唯一的分解。因此 $q$ 为余等化子。任何函子保持这些等式，也就保持此余等化子。

**外部输入定理 7.12（Beck 单子性定理）.** 设 $G:\mathcal D\to\mathcal C$ 有左伴随。称平行对 $f,g:X\rightrightarrows Y$ 为 $G$-split，若其像 $Gf,Gg$ 在 $\mathcal C$ 中具有分裂余等化子。则 $G$ 是单子的，当且仅当 $G$ 保守（反映同构），而且 $\mathcal D$ 中的每个 $G$-split 平行对都有余等化子，且这些余等化子由 $G$ 保持。

Riehl《Category Theory in Context》定理 5.5.1 将结论表述为在同构意义下创造 $G$-split 平行对的余等化子。上面的存在与保持条件保证可以把指定的余等化子提升至同构。再用保守性，任何一个在 $G$ 下成为该余等化子的余锥，其相对于已知余等化子的比较态射都是同构，因而也是余等化子。

## 7.7 例子与边界条件

**例子 7.13（恒等单子）.** 恒等函子 $\operatorname{id}_{\mathcal C}$ 配单位和乘法都为恒等自然变换，构成单子。其 Eilenberg-Moore 代数是对象 $A$ 配态射 $\operatorname{id}_A:A\to A$，所以 $\mathcal C^{\operatorname{id}}\cong\mathcal C$。其 Kleisli 范畴也等于 $\mathcal C$。

**定义 7.14.** 单子 $(T,\eta,\mu)$ 称为幂等单子（idempotent monad），若乘法

$$
\mu:T^2\to T
$$

是自然同构。对任意单子，$\mu\circ\eta T=\operatorname{id}_T=\mu\circ T\eta$。所以在幂等情形，$\eta T$ 与 $T\eta$ 都是 $\mu$ 的逆。反过来，其中任何一个为同构都推出 $\mu$ 为同构。

幂等单子的代数结构可以只用单位来检验。若 $a:TA\to A$ 是代数结构，则 $a\eta_A=\operatorname{id}_A$。在反方向，由 $\eta$ 对 $a$ 的自然性及 $\eta_{TA}=T(\eta_A)$，有

$$
\eta_A a=T(a)\eta_{TA}=T(a\eta_A)=\operatorname{id}_{TA}.
$$

故 $a$ 只能是 $\eta_A^{-1}$。反过来，若 $\eta_A$ 可逆，则 $T(\eta_A^{-1})=\mu_A$，所以 $\eta_A^{-1}$ 满足代数乘法律。若 $A,B$ 的单位都可逆，$\eta_B f=T(f)\eta_A$ 还给出 $f\eta_A^{-1}=\eta_B^{-1}T(f)$。因此这样的对象之间每个底层态射都是代数同态。

**命题 7.15.** 若 $L:\mathcal C\rightleftarrows\mathcal A:I$ 是反射子范畴，且 $I$ 全忠实，则诱导单子

$$
T=IL:\mathcal C\to\mathcal C
$$

是幂等单子，且其代数范畴经遗忘函子等同于 $\mathcal C$ 中由所有同构于 $I(A)$ 的对象组成的全子范畴。

**证明.** 该伴随的乘法为

$$
ILIL\xrightarrow{I\varepsilon L}IL,
$$

其中 $\varepsilon:LI\to\operatorname{id}_{\mathcal A}$ 是余单位。由命题 4.9 的第二条，$\varepsilon$ 是自然同构，故 $I\varepsilon L$ 也是。三角恒等式给出 $\eta_{IA}=(I\varepsilon_A)^{-1}$。反过来，若 $\eta_X:X\to ILX$ 是同构，则 $X$ 同构于 $I$ 的像中对象。结合定义 7.14 后的判据，诱导单子的代数范畴就是这些对象组成的全子范畴。$\square$

**例子 7.16（同一单子的两个标准伴随）.** 任意单子 $T$ 至少来自两个标准伴随：Kleisli 伴随

$$
J:\mathcal C\rightleftarrows\mathcal C_T:G_T
$$

和 Eilenberg-Moore 伴随

$$
F^T:\mathcal C\rightleftarrows\mathcal C^T:U^T.
$$

二者诱导同一个单子 $T$。命题 7.10 给出 Kleisli 范畴与 $\mathcal C^T$ 中自由代数组成的全子范畴的等价。对列表单子，这个嵌入的本质像是自由幺半群。在一个自由幺半群中，若字 $w$ 满足 $ww=w$，其长度必须为零。含单位元 $1$ 和另一个满足 $z^2=z$ 的元素 $z$ 的二元幺半群给出了本质像之外的列表单子代数。

## 7.8 从伴随到代数范畴

**定义 7.17.** $\mathcal C$ 上的余单子（comonad）是自函子 $S:\mathcal C\to\mathcal C$ 与自然变换 $\epsilon:S\Rightarrow\operatorname{id}_{\mathcal C}$、$\delta:S\Rightarrow S^2$，满足

$$
(S\epsilon)\circ\delta=(\epsilon S)\circ\delta=\operatorname{id}_S,
\qquad
(S\delta)\circ\delta=(\delta S)\circ\delta.
$$

一个 $S$-余代数是对象 $A$ 和态射 $c:A\to SA$，满足 $\epsilon_Ac=\operatorname{id}_A$ 及 $\delta_Ac=S(c)c$。余代数态射 $f:(A,c)\to(B,d)$ 满足 $S(f)c=df$。

余单子来自在 $\mathcal C^{\operatorname{op}}$ 上取定义 7.1 并反向写出所有态射，余代数同理由定义 7.4 得到。对伴随 $F:\mathcal C\rightleftarrows\mathcal D:G$，在 $\mathcal C$ 上得到单子 $GF$。对其反范畴中的伴随应用命题 7.3，便在 $\mathcal D$ 上得到余单子 $FG$，余单位为 $\varepsilon$，余乘法为 $F\eta G$。

## 练习

[查看本章题解](SOLUTIONS.md#第七章)

<div data-mb-exercise="ct-7-1">

**练习 7.1.** 验证自由幺半群单子的单位律和结合律。

</div>

<div data-mb-exercise="ct-7-2">

**练习 7.2.** 证明自由阿贝尔群伴随产生的单子，其代数范畴等价于 $\mathbf{Ab}$。

</div>

<div data-mb-exercise="ct-7-3">

**练习 7.3.** 写出 powerset 单子 $\mathcal P$ 在 $\mathbf{Set}$ 上的单位和乘法。

</div>

<div data-mb-exercise="ct-7-4">

**练习 7.4.** 在第 7.5 节的列表替换中，再取 Kleisli 态射 $h$，把 $a$ 送到 $[c]$、把 $b$ 送到 $[d,c]$。分别先复合 $f,g$ 和先复合 $g,h$，计算两种复合在 $x$ 处的值，并指出各自在哪一步使用了拼接。

</div>

<div data-mb-exercise="ct-7-5">

**练习 7.5.** 对偶定义余单子（comonad）及其余代数。

</div>

<div data-mb-exercise="ct-7-6">

**练习 7.6.** 验证命题 7.8 中 $J:\mathcal C\to\mathcal C_T$ 是函子。

</div>

<div data-mb-exercise="ct-7-7">

**练习 7.7.** 写出 Kleisli 伴随 $J\dashv G_T$ 的余单位，并验证诱导乘法为 $\mu$。

</div>

<div data-mb-exercise="ct-7-8">

**练习 7.8.** 证明命题 7.9 中 $aTk:TX\to A$ 是唯一延拓 $k:X\to A$ 的 $T$-代数同态。

</div>

<div data-mb-exercise="ct-7-9">

**练习 7.9.** 对列表单子，解释自由 $T$-代数和 Kleisli 态射分别是什么。

</div>

<div data-mb-exercise="ct-7-10">

**练习 7.10.** 证明命题 7.10 的函子保持 Kleisli 复合。

</div>

<div data-mb-exercise="ct-7-11">

**练习 7.11.** 证明恒等单子的 Kleisli 范畴和 Eilenberg-Moore 范畴都同构于原范畴。

</div>

<div data-mb-exercise="ct-7-12">

**练习 7.12.** 设 $L\dashv I$ 为反射子范畴。写出诱导幂等单子的单位和乘法。

</div>

<div data-mb-exercise="ct-7-13">

**练习 7.13.** 对阿贝尔化反射 $\mathbf{Grp}\to\mathbf{Ab}$，描述诱导幂等单子在群 $G$ 上的值。

</div>

<div data-mb-exercise="ct-7-14">

**练习 7.14.** 说明为什么同一个单子可由不同伴随诱导，并用 Kleisli 与 Eilenberg-Moore 伴随作例子。

</div>
