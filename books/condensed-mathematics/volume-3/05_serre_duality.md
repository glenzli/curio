# 第五章：从积分配对到 Serre 对偶

第四章在 $H^1(\mathbb P^1,\mathcal O(-3))$ 中留下两个 Laurent 系数。哪些全局截面
能分别读出这两个系数？答案来自典范丛。在复维数 $n$ 的紧复流形上，$(0,i)$ 型
$E$-值形式与 $(0,n-i)$ 型 $E^\vee\otimes\omega_X$-值形式作楔积，可以得到一个
可积分的 $(n,n)$-形式。先用 Stokes 定理使积分下降到上同调，再用 Serre 对偶的
非退化性得到导出公式。在射影直线，这一步可以直接用留数核验。

## 5.1 Dolbeault 链级配对

设 $X$ 是无边界紧复流形，$\dim_\mathbb C X=n$，$E$ 是全纯向量丛，且

$$
\omega_X=\Omega_X^n
$$

为 canonical bundle。置

$$
C^i=\Gamma(X,\mathcal A_X^{0,i}(E)),
\qquad
D^{n-i}
=
\Gamma(X,\mathcal A_X^{0,n-i}(E^\vee\otimes\omega_X)).
$$

收缩 $E$ 与 $E^\vee$ 的系数，再按所写次序作楔积。局部把 $\omega_X$ 的全纯
$n$-形式放在反全纯因子的右侧，即 $\eta\otimes\theta$ 对应 $\eta\wedge\theta$。
由此得到

$$
\langle\alpha,\beta\rangle
=
\int_X\operatorname{ev}(\alpha\wedge\beta).
$$

**命题 5.1（链级相容）.** 若 $\alpha\in C^i$、$\beta\in D^{n-i-1}$，则

$$
\langle\bar\partial\alpha,\beta\rangle
=
(-1)^{i+1}
\langle\alpha,\bar\partial\beta\rangle.
$$

**证明.** Leibniz 规则给出

$$
\bar\partial\operatorname{ev}(\alpha\wedge\beta)
=
\operatorname{ev}(\bar\partial\alpha\wedge\beta)
+
(-1)^i
\operatorname{ev}(\alpha\wedge\bar\partial\beta).
$$

左侧是一个 $\bar\partial$-exact 顶次项。把它看作 de Rham 微分的相应分量后，Stokes
定理和 $\partial X=\varnothing$ 给

$$
\int_X\bar\partial
\operatorname{ev}(\alpha\wedge\beta)=0.
$$

移项即得公式。证毕。

**推论 5.2.** 积分诱导良定义配对

$$
H^i(X,E)
\times
H^{n-i}(X,E^\vee\otimes\omega_X)
\longrightarrow\mathbb C.
$$

**证明.** 第三章把两群识别为 Dolbeault cohomology。若
$\alpha$ 改成 $\alpha+\bar\partial a$ 且 $\beta$ 为 cocycle，则命题 5.1 给

$$
\langle\bar\partial a,\beta\rangle
=
(-1)^i\langle a,\bar\partial\beta\rangle=0.
$$

若 $\beta$ 改成 $\beta+\bar\partial b$ 且 $\alpha$ 为 cocycle，再用命题 5.1 把
$\bar\partial$ 从 $b$ 移到 $\alpha$，便有

$$
\langle\alpha,\bar\partial b\rangle
=(-1)^{i+1}\langle\bar\partial\alpha,b\rangle=0.
$$

故配对只依赖两个上同调类。证毕。

## 5.2 Perfectness 与 derived duality

对复向量空间复形 $D^\bullet$，逐项取代数线性对偶，定义

$$
(D^\vee)^k=\operatorname{Hom}_\mathbb C(D^{-k},\mathbb C),
\qquad
d_{D^\vee}(\varphi)=(-1)^{k+1}\varphi\circ d_D.
$$

线性泛函可从子空间延拓到全空间，所以 $\operatorname{Hom}_\mathbb C(-,\mathbb C)$
是反变正合函子。故 $H^k(D^\vee)\cong H^{-k}(D^\bullet)^\vee$，上述复形计算
$R\operatorname{Hom}_\mathbb C(D^\bullet,\mathbb C)$，也适用于各项可以无限维的光滑
截面复形。

命题 5.1 等价于一个复形态射

$$
\Phi:C^\bullet\longrightarrow(D^\bullet)^\vee[-n],
\qquad
\Phi(\alpha)(\beta)=\langle\alpha,\beta\rangle.
$$

在次数 $i$，移位 $[-n]$ 使目标微分的符号为
$(-1)^n(-1)^{i-n+1}=(-1)^{i+1}$，恰是命题 5.1 中的符号。

**外部输入定理 5.3（向量丛 Serre perfectness）.** 上述上同调配对对每个 $i$ 都是
完美配对。其经典证明可由 Hodge star 与椭圆正则性完成；凝聚/解析版本由
Clausen--Scholze 相干对偶输入给出。附录 AA 展开 Hodge 证明接口，附录 J 登记链级到
导出的完整形式。

**定理 5.4.** 接受输入定理 5.3 后，有自然等价

$$
R\Gamma(X,E)
\simeq
R\operatorname{Hom}_\mathbb C
\bigl(
R\Gamma(X,E^\vee\otimes\omega_X),\mathbb C
\bigr)[-n].
$$

**证明.** [第三章定理 3.8](03_dolbeault_complexes_and_liquid_modules.md#34-fine-resolution-计算-rgamma)
用 $C^\bullet,D^\bullet$ 分别计算 $E$ 和 $E^\vee\otimes\omega_X$ 的导出全局截面。
由对偶的正合性，态射 $\Phi$ 在第 $i$ 个上同调上正是

$$
H^i(X,E)
\longrightarrow
H^{n-i}(X,E^\vee\otimes\omega_X)^\vee.
$$

输入定理 5.3 说明 $\Phi$ 在各次上同调上均为同构，故给出所述导出等价。第四章的
有限性还说明两侧均为完美复形。证毕。

## 5.3 从向量丛到相干层的 Ext 形式

先考虑有全局有限局部自由 resolution 的相干层
$\mathcal F\simeq E^\bullet$。因为有限秩局部自由层对第一变量的
$\mathcal Hom$-导出无须再解析，

$$
R\mathcal Hom_X(\mathcal F,\omega_X)
\simeq
\mathcal Hom_X(E^\bullet,\omega_X).
$$

**定理 5.5（有限 resolution 化约）.** 假设输入定理 5.3 对 resolution 中的向量丛
成立，则

$$
H^i(X,\mathcal F)^\vee
\cong
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X).
$$

**证明.** 先构造适用于任意有界向量丛复形 $P$ 的自然配对。导出截面的杯积和
求值态射给出

$$
R\Gamma(X,P)\otimes^L_{\mathbb C}
 R\Gamma\bigl(X,R\mathcal Hom_X(P,\omega_X)\bigr)
\longrightarrow R\Gamma(X,\omega_X).
$$

在右端复形的次数 $n$ 用 §5.1 的积分映到 $\mathbb C$，得到
$R\Gamma(X,\omega_X)\to\mathbb C[-n]$。Stokes 公式使它在次数 $n$ 的边界上为零。
对单项向量丛 $P$，Dolbeault 复形的楔积实现上述杯积与求值，因此张量–Hom
伴随给出的自然映射就是定理 5.4 使用的映射。

自然映射的两侧均为 $P$ 的精确协变函子，右端两次反变抵消。在一个三角中，若
其中两项的映射为同构，第三项也为同构。按项截断逐个加入 $E^\bullet$ 的向量丛项，
便得到

$$
R\Gamma(X,E^\bullet)
\simeq
R\operatorname{Hom}_\mathbb C
\left(
R\Gamma(X,\mathcal Hom(E^\bullet,\omega_X)),
\mathbb C
\right)[-n].
$$

以 $E^\bullet\simeq\mathcal F$ 和上面的派生 Hom 模型代入，取第 $i$ 个
cohomology，得到

$$
H^i(X,\mathcal F)
\cong
\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)^\vee.
$$

第四章定理 4.4 的同一个谱序列也适用于对偶后的有界向量丛复形，所以两群有限维。
再取双对偶即得所述同构。证毕。

一般相干层未必有全局有限向量丛 resolution，奇异空间上也应把 $\omega_X[n]$ 替换为
dualizing complex。

**外部输入定理 5.6（Grothendieck--Serre duality）.** 对 proper 复解析空间 $X$，存在
$\omega_X^\bullet\in D^b_{\operatorname{coh}}(X)$，使对每个
$\mathcal F\in D^b_{\operatorname{coh}}(X)$ 都有自然等价

$$
R\operatorname{Hom}_\mathbb C(R\Gamma(X,\mathcal F),\mathbb C)
\simeq
R\Gamma\bigl(
X,R\mathcal Hom_X(\mathcal F,\omega_X^\bullet)
\bigr).
$$

若 $X$ 是光滑 $n$ 维复流形，则
$\omega_X^\bullet\simeq\omega_X[n]$。结合第四章的 Grauert 有限性，取 cohomology
便给出相干复形与对偶复形之间的完美配对。附录 AD 给出端点次数和一般相干层的
Ext--Serre 形式。本输入的奇异解析空间情形采用
[Ramis--Ruget 的经典解析对偶](https://www.numdam.org/item/PMIHES_1970__38__77_0/)。

## 5.4 Trace 是伴随的 counit

令 $f:X\to Y$，并记两端的闭对称幺半稳定范畴为 $\mathcal D(X)$ 与
$\mathcal D(Y)$。假设有

$$
f^*\dashv f_*,
\qquad
f_!\dashv f^!,
$$

以及投影公式

$$
f_!(f^*A\otimes F)\simeq A\otimes f_!F.
$$

trace 定义为第二个伴随的 counit

$$
\operatorname{Tr}_f:
f_!f^!\mathbf1\longrightarrow\mathbf1.
$$

**命题 5.7（六函子 Hom 公式）.** 对 $F\in\mathcal D(X)$、$B\in\mathcal D(Y)$，
有自然等价

$$
f_*R\mathcal Hom_X(F,f^!B)
\simeq
R\mathcal Hom_Y(f_!F,B).
$$

**证明.** 对任意 $A\in\mathcal D(Y)$，连续使用两个伴随、闭结构与投影公式：

$$
\begin{aligned}
\operatorname{Map}\bigl(
A,f_*R\mathcal Hom(F,f^!B)
\bigr)
&\simeq
\operatorname{Map}\bigl(
f^*A,R\mathcal Hom(F,f^!B)
\bigr)\\
&\simeq
\operatorname{Map}(f^*A\otimes F,f^!B)\\
&\simeq
\operatorname{Map}(f_!(f^*A\otimes F),B)\\
&\simeq
\operatorname{Map}(A\otimes f_!F,B)\\
&\simeq
\operatorname{Map}\bigl(
A,R\mathcal Hom(f_!F,B)
\bigr).
\end{aligned}
$$

等价关于 $A$ 自然，由 Yoneda 引理得到结论。证毕。

令 $f:X\to *$，其中 $X$ 是紧 $n$ 维复流形。在 Clausen--Scholze 的范畴中，
proper 比较给 $f_!\simeq f_*$，smooth 对偶公式给
$f^!\mathbf1\simeq\omega_X[n]$。取 $B=\mathbf1$，命题 5.7 得到相应的 liquid 对偶。
把它限制到相干对象时，还要使用相干实现与经典 $R\Gamma$、$\omega_X[n]$ 的比较。
相对维数为 $n$ 的 smooth 映射的公式是
$f^!B\simeq f^*B\otimes_X\Omega^n_{X/Y}[n]$。见
[CS26 定理 12.15、13.6](https://arxiv.org/pdf/2605.11731v1#page=124)。

## 5.5 Worked example：$\mathbb P^1$ 上的留数矩阵

取 $d\ge0$。第四章给出

$$
H^0(\mathbb P^1,\mathcal O(d))
=
\bigoplus_{a=0}^d\mathbb C z^a
$$

以及

$$
H^1(\mathbb P^1,\mathcal O(-d-2))
=
\bigoplus_{a=0}^d\mathbb C z^{-a-1}.
$$

在 $z$ 图上用 $dz$ 作典范丛的标架，在 $w$ 图上用 $-dw$。由
$-dw=z^{-2}dz$，其转移函数是 $z^{-2}$，即 $\omega_{\mathbb P^1}\simeq\mathcal O(-2)$。
于是 $\mathcal O(-d-2)\otimes\mathcal O(d)=\omega_{\mathbb P^1}$，相乘后的交集截面
可用 $dz$ 写成 $g(z)\,dz$。用留数归一化 Čech trace，

$$
\operatorname{Tr}[g(z)\,dz]
=
\operatorname{Res}_{z=0}g(z)\,dz
$$

来自 $z$ 图的全纯微分只有非负幂，来自 $w$ 图的微分换成 $dz$ 后只有不大于
$-2$ 的幂。两者的留数都为零，所以该线性泛函在 Čech 余核上良定义。
先相乘再取留数，便得到配对。对基向量，

$$
\operatorname{Res}_{z=0}
z^a z^{-b-1}\,dz
=
\delta_{ab}.
$$

按上面两个求和式中的次序，留数配对矩阵为单位矩阵。

### 积分与留数的归一化

取 $d=1$。在[第四章的计算](04_finiteness_of_coherent_cohomology.md#从-laurent-代表到凝聚上同调)中，
$[\alpha_k]$ 对应 Laurent 类 $[z^{-k}]$（$k=1,2$）。记 $e_0$ 为 $z$ 图中
$\mathcal O(-3)$ 的标架，则 $\beta_j=z^j\,dz\otimes e_0^\vee$（$j=0,1$）
对应 $\mathcal O(1)$ 的截面 $z^j$。收缩线丛系数得到

$$
\operatorname{Tr}([z^{j-k}\,dz])
=\frac{1}{2\pi i}\int_{\mathbb P^1}\beta_j\wedge\alpha_k
=-\frac{1}{2\pi i}\langle\alpha_k,\beta_j\rangle
=\delta_{j,k-1}.
$$

负号来自交换两个总次数为一的形式。行按 $([z^{-2}],[z^{-1}])$ 排列，列按
$(1,z)$ 排列。首行对应两种乘积 $z^{-2}dz,z^{-1}dz$，第二行对应
$z^{-1}dz,dz$。故归一化的留数矩阵为
$\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$。
更高维的单项式计算见[附录 T](T_projective_space_serre_duality.md)。

## 5.6 对偶之后的比较问题

上面的留数只读取两个 Laurent 系数。对于这个例子，下一章可以逐个追踪这些系数如何
经解析化从代数 Čech 复形映到解析 Čech 复形，再陈述 proper 空间上的一般 GAGA 比较。

## 练习

[查看本章解答](SOLUTIONS.md#第五章)

<div data-mb-exercise="v3-5-1">

**练习 5.1.** 逐次检查命题 5.1 的符号，说明 $\alpha$ 的总次数为何产生
$(-1)^i$。

</div>

<div data-mb-exercise="v3-5-2">

**练习 5.2.** 对 $d=2$ 写出例 5.5 的两组基和完整 $3\times3$ 配对矩阵。

</div>

<div data-mb-exercise="v3-5-3">

**练习 5.3.** 在命题 5.7 的证明中标出每一行分别使用
$f^*\dashv f_*$、tensor--Hom 伴随、$f_!\dashv f^!$ 或投影公式。

</div>
