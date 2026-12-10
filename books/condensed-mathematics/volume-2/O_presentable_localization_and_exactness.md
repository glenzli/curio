# 附录 O：可展示稳定局部化与正合性

## O.0 目标

本附录从一个反射局部化出发，先计算伴随的单位，再说明稳定性如何控制局部等价
与内部 Hom。由集合给出局部化时，取全部整数移位就能保证局部子范畴稳定，
见命题 K.3。

## O.1 反射局部化数据

设 $\mathcal C$ 是可展示稳定 $\infty$-范畴，$\mathcal C_{\mathrm{loc}}\subset\mathcal C$ 是全子范畴。设包含函子

$$
i:\mathcal C_{\mathrm{loc}}\hookrightarrow\mathcal C
$$

有左伴随

$$
L:\mathcal C\to\mathcal C_{\mathrm{loc}}.
$$

把 $L$ 与 $i$ 的复合仍记为

$$
L:\mathcal C\to\mathcal C.
$$

单位映射记为

$$
\eta_X:X\to LX.
$$

**定义 O.1.** $X\in\mathcal C$ 称为 $L$-local，若 $\eta_X$ 是等价。$N\in\mathcal C$ 称为 $L$-acyclic，若 $LN\simeq0$。

## O.2 幂等性与映射空间判别

**命题 O.2（幂等性）.** 对任意 $X\in\mathcal C$，自然映射

$$
L\eta_X: LX\to L^2X
$$

与

$$
\eta_{LX}:LX\to L^2X
$$

均为等价。

**证明.** 值在局部子范畴，余单位 $\epsilon_{LX}:L^2X\to LX$ 是等价。
伴随三角恒等式说明 $L\eta_X$ 与 $\eta_{LX}$ 都是 $\epsilon_{LX}$ 的逆，
其中 $\eta_{LX}$ 沿全忠实的包含函子识别。因此这两个映射均为等价，并且彼此同伦。证毕。

**命题 O.3（local objects 的映射判别）.** 对 $Y\in\mathcal C_{\mathrm{loc}}$，单位 $\eta_X:X\to LX$ 诱导等价

$$
\operatorname{Map}_{\mathcal C}(LX,Y)
\xrightarrow{\sim}
\operatorname{Map}_{\mathcal C}(X,Y).
$$

**证明.** 这是伴随

$$
\operatorname{Map}_{\mathcal C_{\mathrm{loc}}}(LX,Y)
\simeq
\operatorname{Map}_{\mathcal C}(X,iY)
$$

的定义。因 $i$ 全忠实，左侧等于 $\mathcal C$ 中的映射空间。证毕。

**命题 O.4（acyclic 与 local 正交）.** 若 $N$ acyclic、$Y$ local，则

$$
\operatorname{Map}_{\mathcal C}(N,Y)\simeq *.
$$

**证明.** 由 O.3，

$$
\operatorname{Map}(N,Y)\simeq\operatorname{Map}(LN,Y)\simeq\operatorname{Map}(0,Y)\simeq *.
$$

证毕。

## O.3 正合性与 kernel

**定义 O.5.** 若目标 $\mathcal C_{\mathrm{loc}}$ 是稳定范畴，则称 $L$
为稳定正合局部化。这里反射 $L:\mathcal C\to\mathcal C_{\mathrm{loc}}$
作为左伴随保持有限余极限，因而也保持有限极限。其右伴随 $i$ 同样正合，
故复合 $iL$ 正合。

**命题 O.6（kernel 是 localizing subcategory）.** 若 $L$ 是稳定正合局部化，则

$$
\ker L=\{N\mid LN\simeq0\}
$$

是 localizing subcategory：它对 shift、cofiber 和小余极限封闭。

**证明.** shift 与 cofiber 由 $L$ 正合得到：

$$
L(N[1])\simeq (LN)[1],
$$

且对 fiber/cofiber sequence

$$
N'\to N\to N''
$$

应用 $L$ 仍得 fiber/cofiber sequence。若其中两个对象被 $L$ 送到零，则第三个
也被送到零。这里在目标范畴计算余极限，反射作为左伴随保持它们。证毕。

**命题 O.7（单位 cofiber 属于 kernel）.** 若 $L$ 正合，则

$$
C_X=\operatorname{cofib}(X\xrightarrow{\eta_X}LX)
$$

属于 $\ker L$。

**证明.** 对 cofiber sequence

$$
X\to LX\to C_X
$$

应用 $L$，由 O.2 得

$$
LX\xrightarrow{\sim}L^2X\to LC_X.
$$

故 $LC_X\simeq0$。证毕。

## O.4 局部等价

**定义 O.8.** 态射 $f:X\to Y$ 称为 $L$-equivalence，若 $Lf$ 为等价。

**命题 O.9.** 若 $L$ 正合，则 $f:X\to Y$ 是 $L$-equivalence，当且仅当 $\operatorname{cofib}(f)\in\ker L$。

**证明.** 对 cofiber sequence

$$
X\to Y\to C
$$

应用正合函子 $L$。在稳定范畴中，$Lf$ 为等价当且仅当其 cofiber $LC$ 为零。证毕。

**命题 O.10（local objects 反映局部等价）.** $f:X\to Y$ 是 $L$-equivalence，当且仅当对所有 local $Z$，映射

$$
\operatorname{Map}(Y,Z)\to\operatorname{Map}(X,Z)
$$

为等价。

**证明.** 由 O.3，题中的映射等价于在局部子范畴中沿 $Lf$ 的预合成。
这个预合成对于每个局部对象都是等价，当且仅当 $Lf$ 为等价，见 Yoneda 引理。证毕。

反过来，若对象 $Z$ 对每个局部等价都诱导上述映射空间等价，取
$f=\eta_Z:Z\to LZ$，便可将 $\mathrm{id}_Z$ 提升为 $LZ\to Z$。
因此 $Z$ 是 $LZ$ 的 retract。由单位的自然性，局部对象对 retract 封闭，
故 $Z$ 局部。

## O.5 幺半下降的最小假设

设 $\mathcal C$ 是闭对称幺半可展示稳定范畴，张量积分别保持小余极限。

**定义 O.11.** $\ker L$ 称为张量理想，若

$$
N\in\ker L,\ X\in\mathcal C
\quad\Longrightarrow\quad
N\otimes X\in\ker L.
$$

**定理 O.12（张量下降）.** 若 $L$ 是稳定正合局部化且 $\ker L$ 为张量理想，则局部子范畴有闭对称幺半结构，使

$$
X\otimes_LY=L(X\otimes Y)
$$

并使 $L$ 成为对称幺半函子。对局部对象 $X,Y$，内部 Hom 由原范畴的
$\underline{\operatorname{Hom}}(X,Y)$ 给出。

**证明.** 按定理 K.7 的论证，张量理想性保证局部等价与任意对象张量后仍为
局部等价，给出所需的幺半结构。内部 Hom 的局部性和张量-Hom 伴随由命题 L.1
与推论 L.2 给出。证毕。

**边界 O.13.** 命题 K.5 计算由集合生成的局部化的核。对 solid 和 analytic
实例，还要验证给定测度模与局部范畴的比较和相应张量理想性，见附录 V、W、X。

## 练习

1. 写出 O.2 中的两个等价与余单位的三角恒等式。
2. 对 cofiber sequence 应用 O.6，写出三项都在 $\ker L$ 的判断。
3. 证明 O.10 的反向步骤中如何使用 Yoneda。
4. 说明 O.12 为什么必须要求 $\ker L$ 是张量理想。
