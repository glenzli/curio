# 附录 C：Bousfield localization 与解析化的形式定理

## C.0 目标

本附录从一组余纤维出发描述局部对象。映射空间记为 $\operatorname{Map}$，映射谱记为
$\operatorname{map}$。在凝聚模的导出范畴中，后者由全局导出 Hom 复形计算。

## C.1 由一族对象定义的局部对象

设 $\mathcal C$ 是可展示稳定 $\infty$-范畴，$\mathcal K$ 是其中的一组对象。

**定义 C.1.1.** 对象 $X\in\mathcal C$ 称为 $\mathcal K$-局部，如果对所有 $K\in\mathcal K$，

$$
\operatorname{map}_{\mathcal C}(K,X)\simeq 0.
$$

用映射空间表述时，要求 $\operatorname{Map}_{\mathcal C}(K[n],X)$ 对每个整数
$n$ 都可缩。记 $\mathcal C_{\mathcal K\text{-loc}}\subset\mathcal C$ 为这些
局部对象构成的全子范畴。

**命题 C.1.2.** $\mathcal C_{\mathcal K\text{-loc}}$ 对小极限、shift 和扩张封闭。

**证明.** 对固定 $K$，$\operatorname{map}(K,-)$ 保持极限，并且正合。零谱的图式
取极限仍为零谱，零谱的移位仍为零谱，谱的余纤维列有两项为零时第三项也为零。
因此三种操作都保持局部性。证毕。

**定理 C.1.3（稳定 Bousfield 局部化）.** 在上述假设下，包含函子

$$
i:\mathcal C_{\mathcal K\text{-loc}}\hookrightarrow\mathcal C
$$

有左伴随

$$
L_{\mathcal K}:\mathcal C\to\mathcal C_{\mathcal K\text{-loc}}.
$$

并且单位映射 $X\to iL_{\mathcal K}X$ 的 cofiber 属于由 $\mathcal K$ 生成的 localizing subcategory。

**证明.** 对 $0\to K[n]$ 的态射族应用附录 K 的输入定理 K.2。命题 K.3 给出
正合性，命题 K.5 计算核。单位被 $L_{\mathcal K}$ 送成等价，其余纤维因此属于该核。
证毕。

## C.2 局部等价与局部化核

**定义 C.2.1.** 态射 $f:X\to Y$ 称为 $\mathcal K$-局部等价，如果对每个 $\mathcal K$-局部对象 $Z$，诱导映射

$$
\operatorname{Map}(Y,Z)\to\operatorname{Map}(X,Z)
$$

为等价。

**命题 C.2.2.** 态射 $f:X\to Y$ 是 $\mathcal K$-局部等价，当且仅当 $L_{\mathcal K}f$ 是等价。

**证明.** 若 $L_{\mathcal K}f$ 是等价，则对任意局部对象 $Z$，

$$
\operatorname{Map}(Y,Z)\simeq
\operatorname{Map}(L_{\mathcal K}Y,Z)
\to
\operatorname{Map}(L_{\mathcal K}X,Z)
\simeq
\operatorname{Map}(X,Z)
$$

是等价。反过来，若 $f$ 局部等价，同一比较给出局部子范畴中对每个 $Z$ 的映射空间
等价，故 Yoneda 引理推出 $L_{\mathcal K}f$ 为等价。证毕。

**命题 C.2.3.** 若 $f:X\to Y$ 的 cofiber 属于由 $\mathcal K$ 生成的 localizing subcategory，则 $f$ 是 $\mathcal K$-局部等价。

**证明.** 由命题 K.5，$C=\operatorname{cofib}(f)$ 属于 $L_{\mathcal K}$ 的核。
正合性给出 $\operatorname{cofib}(L_{\mathcal K}f)\simeq L_{\mathcal K}C\simeq0$。
应用命题 C.2.2。证毕。

## C.3 幺半结构的下降

设 $\mathcal C$ 是可展示稳定对称幺半范畴，张量积分别保持小余极限。

**定义 C.3.1.** localizing subcategory $\mathcal N\subset\mathcal C$ 称为张量理想，如果对任意 $N\in\mathcal N$ 和任意 $X\in\mathcal C$，

$$
N\otimes X\in\mathcal N.
$$

**定理 C.3.2（幺半 Bousfield localization）.** 若 $\mathcal N=\langle\mathcal K\rangle_{\operatorname{loc}}$ 是张量理想，则局部范畴 $\mathcal C_{\mathcal K\text{-loc}}$ 上存在对称幺半结构，使得 localization

$$
L_{\mathcal K}:\mathcal C\to\mathcal C_{\mathcal K\text{-loc}}
$$

成为对称幺半函子。具体地，

$$
X\otimes_{\operatorname{loc}}Y
=
L_{\mathcal K}(iX\otimes iY).
$$

**证明.** 对 $\{0\to K[n]:K\in\mathcal K,\ n\in\mathbb Z\}$ 应用定理 K.7。证毕。

这一定理是 solid 张量积和 analytic 张量积的抽象来源。真正困难的是验证相应的核 $\mathcal N$ 是张量理想。

## C.4 solid 派生范畴的形式定义

令

$$
\mathcal C=D(\mathbf{CondAb}).
$$

固定本书的测试宇宙。对其中每个 profinite 集合 $S$，有 Dirac 映射

$$
\mathbb Z[\underline S]\to\mathbb Z^\square[S].
$$

记其 cone 为

$$
K_S=\operatorname{Cone}(\mathbb Z[\underline S]\to\mathbb Z^\square[S]).
$$

**定义 C.4.1.** 派生 solid 范畴定义为

$$
D_\square(\mathbb Z)
=
D(\mathbf{CondAb})_{\{K_S\}\text{-loc}}.
$$

也就是说，$C\in D(\mathbf{CondAb})$ 属于 $D_\square(\mathbb Z)$ 当且仅当对所有 profinite $S$，

$$
R\operatorname{Hom}(K_S,C)\simeq0.
$$

**输入定理 C.4.2（Scholze）.** 上述局部化的核为张量理想。由定理 C.1.3 和
C.3.2，$D_\square(\mathbb Z)$ 带有对称幺半结构

$$
M\otimes_{\mathbb Z}^{L,\square}N
=
L^\square(M\otimes_{\mathbb Z}^LN).
$$

**本书证明的部分.** 一旦接受输入定理 C.4.2，第二卷中 solid 环、solid 模和相对 solid 张量积只是对称幺半范畴中的代数对象、模对象和相对张量积。

## C.5 analytic ring 的形式定义

设 $A$ 是凝聚交换环，$\mathcal M$ 是在一组 profinite 或极不连通测试对象上
给出的测度对象赋值。对每个测试对象 $S$，有 Dirac 映射

$$
A[\underline S]\to\mathcal M[S].
$$

记

$$
K_S^{\mathcal M}
=
\operatorname{Cone}(A[\underline S]\to\mathcal M[S]).
$$

**定义 C.5.1（本书使用的解析对象判别）.** $C\in D(A)$ 称为 $(A,\mathcal M)$-解析，如果对所有测试对象 $S$，

$$
R\operatorname{Hom}_A(K_S^{\mathcal M},C)\simeq0.
$$

记解析对象全子范畴为

$$
D(A,\mathcal M)\subset D(A).
$$

**命题 C.5.2.** 对这组 Dirac 态射，定理 C.1.3 给出反射。若 $(A,\mathcal M)$
满足第三章的解析环公理，定理 3.5 将它识别为解析化
$L_{(A,\mathcal M)}:D(A)\to D(A,\mathcal M)$，并给出张量比较

$$
M\otimes_{(A,\mathcal M)}^LN
\simeq L_{(A,\mathcal M)}(M\otimes_A^LN).
$$

**证明。** 以各 Dirac 态射的余纤维为输入，定理 C.1.3 构造反射。满足解析环公理时，
其局部对象正是定理 3.5 的完备模，因此两个左伴随由唯一性识别，张量公式随该定理得到。

## C.6 解析化的泛性质

**命题 C.6.1.** 设 $(A,\mathcal M)$ 是 analytic ring。对任意 $M\in D(A)$ 和任意解析对象 $C\in D(A,\mathcal M)$，有自然等价

$$
R\operatorname{Hom}_{D(A,\mathcal M)}
(L_{(A,\mathcal M)}M,C)
\simeq
R\operatorname{Hom}_{D(A)}(M,C).
$$

**证明.** 这是左伴随 $L_{(A,\mathcal M)}$ 与包含函子 $i:D(A,\mathcal M)\hookrightarrow D(A)$ 的伴随定义。由于 $i$ 全忠实，左侧可等同于 $D(A)$ 中的

$$
R\operatorname{Hom}_{D(A)}(iL_{(A,\mathcal M)}M,iC).
$$

伴随给出它与 $R\operatorname{Hom}_{D(A)}(M,iC)$ 的自然等价。证毕。

**推论 C.6.2.** 若 $M\to N$ 是 analytic localization 等价，则对任意解析对象 $C$，

$$
R\operatorname{Hom}_A(N,C)\to R\operatorname{Hom}_A(M,C)
$$

是等价。

**证明.** analytic localization 等价表示 $L_{(A,\mathcal M)}M\to L_{(A,\mathcal M)}N$ 是等价。代入命题 C.6.1。证毕。

## C.7 liquid 的位置

把 C.5 应用于第五章的解析环 $(\underline{\mathbb R},\mathcal M_{<p})$，得到
$p$-liquid 的派生范畴。次数零对象的延拓判别见定义 5.2，经典空间的实例从
第五章第 5.3 节开始。

## C.8 本附录小结

计算自由模的解析化时，还要知道测度模 $\mathcal M[S]$ 已经局部。第四章命题 4.6
用这一条件从 $A[\underline S]\to\mathcal M[S]$ 推出
$L_{(A,\mathcal M)}A[\underline S]\simeq\mathcal M[S]$。
