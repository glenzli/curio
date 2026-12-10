# 附录 E：sheaf 模、内部 Hom 与派生张量

## E.0 目标

本附录在有纤维积的小站点 $(\mathcal C,J)$ 上工作，记
$\mathcal E=\operatorname{Sh}(\mathcal C,J)$。正文使用的例子是
$\mathcal E=\mathbf{CondSet}$。从模态射在切片上的取值构造内部 Hom，再由其
张量伴随证明右正合性。

## E.1 环对象与模对象

**定义 E.1.** $\mathcal E$ 中的环对象 $R$ 是一个阿贝尔群对象，配备乘法和单位

$$
R\times R\to R,\qquad 1\to R
$$

满足结合律、分配律和单位律。若乘法交换，则称为交换环对象。

**定义 E.2.** $R$-模对象是阿贝尔群对象 $M$，配备作用

$$
R\times M\to M
$$

满足通常的模公理。所有 $R$-模构成范畴

$$
R\text{-}\mathbf{Mod}(\mathcal E).
$$

当 $\mathcal E=\mathbf{CondSet}$ 且 $R$ 是凝聚环时，这就是正文中的凝聚 $R$-模范畴。

## E.2 阿贝尔性与局部正合性

**定理 E.3.** $R\text{-}\mathbf{Mod}(\mathcal E)$ 是 Grothendieck 阿贝尔范畴。特别地，它有所有小极限和小余极限、filtered colimits 正合，并有生成元。

**证明.** 命题 H.11 从预层模和层化构造该范畴。核及小极限逐对象计算，
因为它们直接满足层条件。余核和小余极限先在预层模中计算再层化。
证明还说明底层阿贝尔群层反映短正合列。生成元由表示各测试对象取值的自由层模
取直和得到。[模范畴构造](H_exact_sheafification_and_derived_tools.md#h4-sheaf-模与投射平坦分解)
证毕。

**命题 E.4.** 一个 $R$-模态射

$$
M\to N
$$

是单射、满射或同构，当且仅当在站点的覆盖意义下局部满足相应性质。
在凝聚站点的情形，可以在极不连通测试对象上取值检测这三种性质。

**证明.** 单射等价于逐对象的核为零。对满射，预层余核中 $n\in N(U)$ 的类
在余核层中为零，当且仅当该类在某个覆盖上为零，见引理 H.5。这正是局部提升。
同构同时要求这两个条件。在凝聚站点上可取极不连通覆盖，并利用分裂把局部提升
变成在极不连通对象上的全局提升。分离性沿这类覆盖检测核。证毕。

## E.3 张量积

设 $R$ 是交换环对象。

**定义 E.5.** 对 $R$-模 $M,N$，其张量积

$$
M\otimes_R N
$$

定义为表示如下双线性映射函子的对象：

$$
\operatorname{Hom}_{R}(M\otimes_R N,P)
\cong
\operatorname{Bilin}_R(M,N;P).
$$

等价地，它是预层

$$
U\mapsto M(U)\otimes_{R(U)}N(U)
$$

的适当 sheaf 化，并取满足 sheaf 意义双线性泛性质的对象。

**命题 E.6.** 函子

$$
M\otimes_R-:R\text{-}\mathbf{Mod}(\mathcal E)\to R\text{-}\mathbf{Mod}(\mathcal E)
$$

是左伴随，因此保持所有余极限。特别地，它右正合。

**证明.** 下节命题 E.8 构造右伴随 $\mathcal Hom_R(M,-)$。左伴随保持余核，
于是这个加性函子右正合。证毕。

## E.4 内部 Hom

**定义 E.7.** 对 $R$-模 $M,N$，内部 Hom 预层定义为

$$
U\mapsto
\operatorname{Hom}_{R|_U}(M|_U,N|_U),
$$

这里 $R|_U,M|_U,N|_U$ 是在切片站点 $\mathcal C/U$ 上的限制。
沿 $V\to U$ 的限制进一步限制到 $\mathcal C/V$。每个 $R(U)$ 的元素通过
在切片对象 $W\to U$ 上限制来作用于相应的模态射。

**命题 E.8.** 对任意 $M,N,P$，有自然伴随同构

$$
\operatorname{Hom}_R(P\otimes_R M,N)
\cong
\operatorname{Hom}_R(P,\mathcal Hom_R(M,N)).
$$

因此 $R\text{-}\mathbf{Mod}(\mathcal E)$ 是闭对称幺半范畴。

**证明.** 先检查 $\mathcal Hom_R(M,N)$ 是层。给定覆盖 $\{U_i\to U\}$ 和相容的
局部模态射，任取 $V\to U$ 与 $m\in M(V)$。在每个 $V\times_UU_i$ 上作用于
限制后的 $m$，所得 $N$-截面彼此相容，因而唯一粘合。对 $m$ 的线性和对 $V$
的自然性都可用粘合唯一性检验。这样得到从 $M|_U$ 到 $N|_U$ 的唯一模态射。

给定 $\alpha:P\otimes_R M\to N$，对每个 $U$ 和 $s\in P(U)$ 得到 $R|_U$-线性映射

$$
M|_U\to N|_U,\qquad m\in M(V)\longmapsto\alpha_V(s|_V\otimes m)
\quad(V\to U).
$$

这定义了 $P\to\mathcal Hom_R(M,N)$。反向地，给定 $\beta:P\to\mathcal Hom_R(M,N)$，用 evaluation

$$
\mathcal Hom_R(M,N)\otimes_R M\to N
$$

复合 $\beta\otimes\operatorname{id}_M$ 得到 $P\otimes_RM\to N$。两种构造互逆，且与限制映射相容。证毕。

## E.5 平坦对象与左导出张量

**定义 E.9.** $R$-模 $F$ 称为平坦，如果

$$
F\otimes_R- 
$$

是正合函子。

**命题 E.10.** 若 $X$ 是集合值 sheaf，则自由 $R$-模 $R[X]$ 平坦。

**证明.** 令 $P(U)=R(U)^{(X(U))}$ 为以 $X(U)$ 为基的自由 $R(U)$-模。
逐对象的自由模泛性质表明，$P$ 的 sheafification 正是 $R[X]$。
张量积与 sheafification 相容，所以 $R[X]\otimes_R M$ 是预层

$$
U\longmapsto P(U)\otimes_{R(U)}M(U)
\cong M(U)^{(X(U))}
$$

的 sheafification。这里用到双线性映射的局部粘合。取任意 sheaf $N$，
给定自然的 $R(U)$-双线性映射族 $P(U)\times M(U)\to N(U)$。把第一变量的
sheaf 截面局部写成 $P$ 的截面。两个局部表示在交叠上经细化相等，所以它们的
双线性像唯一粘合。这就得到扩张后的双线性映射及所需的张量泛性质，
参见 [Stacks Lemma 18.26.1](https://stacks.math.columbia.edu/tag/0GMW)。

若 $M\to N$ 是单射，则每个 $M(U)\to N(U)$ 单射，取直和后仍单射。
正合 sheafification 保持此单射。因此 $R[X]\otimes_R-$ 保持单射，再用右正合性
得平坦性。证毕。

**推论 E.10A（平坦分解）.** 每个 $R$-模都有由自由 $R$-模组成的分解，且投射
$R$-模平坦。任意有界上平坦复形都是 K-flat。

**证明.** 对 $M$ 取其底层集合值 sheaf $X$，则
$R[X]\to M$ 在每个 $U$ 上将生成元 $[m]$ 送到 $m$，故为满射。
对核反复作此构造得到自由分解。若 $M$ 投射，该满射分裂，$M$ 是平坦对象的直和
因子，故也平坦。

对一个有界平坦复形 $F^\bullet$，用保留次数 $n\ge a$ 的子复形
逐次降低 $a$，每一步的商是置于单个次数的平坦模。
这些短正合列逐次分裂，和无同调复形张量后仍给出短正合列。由于单个平坦模保持
无同调性，长正合列给出有界复形的 K-flat 性。有界上平坦复形是这些有界子复形的
滤过并。张量与总复形中的直和保持余极限，而滤过余极限正合，所以整个复形也
K-flat。证毕。

**定理 E.11.** 导出范畴

$$
D(R)
$$

上存在左导出张量积

$$
-\otimes_R^L-.
$$

它可通过 K-flat 分解计算，并满足

$$
H^0(M\otimes_R^L N)=M\otimes_R N
$$

当 $M,N$ 均置于次数 $0$ 时成立。

**证明.** 附录 H 命题 H.11 说明 $R\text{-}\mathbf{Mod}(\mathcal E)$ 是 Grothendieck 阿贝尔范畴。由附录 H 输入定理 H.13，每个复形有 K-flat 替换。对 $M^\bullet,N^\bullet$，取 K-flat 替换 $P^\bullet\to M^\bullet$，定义

$$
M^\bullet\otimes_R^LN^\bullet=P^\bullet\otimes_RN^\bullet.
$$

附录 H 命题 H.15 及其后的态射构造证明 $-\otimes_R^L-$ 在导出范畴上
给出双函子。若 $M,N$ 集中在次数 $0$，由推论 E.10A 可用非正次数的
自由分解计算。其第零上同调是 $P^{-1}\otimes_RN\to P^0\otimes_RN$ 的余核，
由右正合性等于 $M\otimes_R N$。证毕。

## E.6 Tor 群

**定义 E.12.** 对 $R$-模 $M,N$，定义

$$
\operatorname{Tor}_i^R(M,N)=H^{-i}(M\otimes_R^L N).
$$

若取同调次数约定，也可写为 $H_i$。本书采用上同调次数，因此负次数对应正的 Tor 指标。

**命题 E.13.** 若 $F$ 平坦，则

$$
\operatorname{Tor}_i^R(F,N)=0,\qquad i>0.
$$

**证明.** 平坦性说明 $F\otimes_R-$ 已经正合，因此无需分解 $F$ 即可计算导出张量。高同调为零。证毕。

## E.7 对正文的应用

1. 第九章的凝聚环和张量积使用定义 E.5。
2. 第十章的凝聚模范畴使用定理 E.3。
3. 第十一章的派生张量积使用定理 E.11。
4. 第十二章以后的 solid 和 analytic 张量积是在上述张量积之后再做 solidification 或 analytic localization。

## 练习

**练习 E.1.** 在预层模范畴中证明张量积的双线性泛性质。

**练习 E.2.** 证明 sheaf 化后的张量积仍满足 sheaf 范畴中的双线性泛性质。

**练习 E.3.** 设 $R$ 是凝聚环。证明 $R\otimes_R M\simeq M$。

**练习 E.4.** 证明若 $F$ 平坦，则短正合列

$$
0\to M'\to M\to M''\to0
$$

经 $F\otimes_R-$ 后仍正合。
