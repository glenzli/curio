# 第六章：Kan 延拓

沿 $K:\mathcal C\to\mathcal D$ 延拓 $F:\mathcal C\to\mathcal E$ 时，可以先问 $F$ 的哪些值能够通过箭头 $Kc\to d$ 用于定义新对象 $d$ 处的值。这些箭头及其相容关系组成逗号范畴。若相应的余极限存在，就能用它计算左 Kan 延拓。右 Kan 延拓把箭头方向反过来。本章先写出全局泛性质，最后用第五章的预层重建计算一个完整的例子。

设 $\mathcal C$ 为 $\mathcal U$-小，$\mathcal D,\mathcal E$ 在 $\mathcal V$ 层小且局部 $\mathcal U$-小。于是 $K/d$ 与 $d/K$ 为 $\mathcal U$-小。Kan 泛性质把以 $\mathcal D$ 和以 $\mathcal C$ 为源的自然变换集作比较。两边的双射在 $\mathbf{Set}_{\mathcal V}$ 中读取，其中以 $\mathcal C$ 为源的一侧已经是 $\mathcal U$-小的。若放宽 $\mathcal C$ 的小性，须另核查逗号范畴的大小与相应极限或余极限的存在。

## 6.1 逗号范畴

**定义 6.1.** 设 $K:\mathcal C\to\mathcal D$ 为函子，$d\in\mathcal D$。逗号范畴 $K/d$ 定义如下：

- 对象是二元组 $(c,\alpha:Kc\to d)$。
- 从 $(c,\alpha)$ 到 $(c',\alpha')$ 的态射是 $u:c\to c'$，使得
  $$
  \alpha'\circ K(u)=\alpha.
  $$

忘掉结构箭头给出投影函子

$$
\pi_d:K/d\to\mathcal C,\qquad(c,\alpha)\mapsto c.
$$

对偶地，$d/K$ 的对象是 $(c,\beta:d\to Kc)$；从
$(c,\beta)$ 到 $(c',\beta')$ 的态射是 $u:c\to c'$，满足

$$
K(u)\circ\beta=\beta'.
$$

相应投影记为

$$
\rho_d:d/K\to\mathcal C.
$$

## 6.2 Kan 延拓的泛性质

**定义 6.2.** 设 $K:\mathcal C\to\mathcal D$ 与 $F:\mathcal C\to\mathcal E$。$F$ 沿 $K$ 的左 Kan 延拓（left Kan extension）是函子

$$
\operatorname{Lan}_K F:\mathcal D\to\mathcal E
$$

和自然变换

$$
\eta:F\Rightarrow(\operatorname{Lan}_K F)\circ K
$$

使得对任意 $H:\mathcal D\to\mathcal E$，映射

$$
\Lambda_H:
\operatorname{Nat}(\operatorname{Lan}_K F,H)
\longrightarrow
\operatorname{Nat}(F,H K),
\qquad
\theta\longmapsto(\theta K)\circ\eta
$$

是双射，并且对 $H$ 自然。特别地，$\eta$ 是
$\operatorname{id}_{\operatorname{Lan}_K F}$ 在该双射下的像。

**定义 6.3.** 右 Kan 延拓（right Kan extension）
$\operatorname{Ran}_K F$ 是函子 $\mathcal D\to\mathcal E$ 和自然变换

$$
\varepsilon:(\operatorname{Ran}_K F)K\Rightarrow F
$$

使得对任意 $H:\mathcal D\to\mathcal E$，映射

$$
\mathrm{P}_H:
\operatorname{Nat}(H,\operatorname{Ran}_K F)
\longrightarrow
\operatorname{Nat}(HK,F),
\qquad
\theta\longmapsto\varepsilon\circ(\theta K)
$$

是双射，并且对 $H$ 自然。

**命题 6.4（结构化唯一性与函子性）.**

1. 固定 $F$ 后，任意两个左 Kan 延拓之间存在唯一与结构映射
   $\eta$ 相容的自然同构；任意两个右 Kan 延拓之间存在唯一与
   $\varepsilon$ 相容的自然同构。
2. 为每个 $F:\mathcal C\to\mathcal E$ 选定左 Kan 延拓后，泛性质唯一决定它在自然变换上的作用，使 $\operatorname{Lan}_K$ 成为预复合函子

$$
K^*:\operatorname{Fun}(\mathcal D,\mathcal E)\to\operatorname{Fun}(\mathcal C,\mathcal E)
$$

   的左伴随。对偶地，选定右 Kan 延拓给出 $K^*$ 的右伴随 $\operatorname{Ran}_K$。

**证明.** 左延拓的结构映射 $\eta:F\Rightarrow K^*L$ 正是从 $F$ 到 $K^*$ 的泛箭头。若 $(L',\eta')$ 是另一选择，则代入 $\eta'$ 给出唯一 $\alpha:L\Rightarrow L'$，满足 $(\alpha K)\eta=\eta'$。交换两者得到 $\beta:L'\Rightarrow L$，满足 $(\beta K)\eta'=\eta$。两个复合各自与相应的恒等变换满足同一个泛分解条件，故由唯一性互为逆。

为每个 $F$ 选定左延拓后，由命题 4.6，这族泛箭头给出 $\operatorname{Lan}_K\dashv K^*$。特别地，对 $\sigma:F\Rightarrow F'$，$\operatorname{Lan}_K(\sigma)$ 是唯一满足下式的自然变换。

$$
\bigl(\operatorname{Lan}_K(\sigma)K\bigr)\eta_F=\eta_{F'}\sigma.
$$

把两个函子范畴同时取反，右延拓的结构映射 $\varepsilon:K^*R\Rightarrow F$ 也给出泛箭头，于是得到固定 $F$ 时的右延拓唯一性与选定右延拓后的伴随 $K^*\dashv\operatorname{Ran}_K$。对同一个 $\sigma$，翻回后的条件为

$$
\varepsilon_{F'}\bigl(\operatorname{Ran}_K(\sigma)K\bigr)=\sigma\varepsilon_F.
$$

这两条作用公式将 $\sigma$ 与结构映射的复合转置到延拓函子之间。$\square$

## 6.3 点态公式

**定理 6.5（左 Kan 延拓的点态公式）.** 若对每个
$d\in\mathcal D$，$\mathcal U$-小图形

$$
F\pi_d:K/d\to\mathcal E
$$

的余极限存在，则左 Kan 延拓存在，并逐点由公式

$$
(\operatorname{Lan}_K F)(d)\cong
\operatorname{colim}_{K/d}(F\pi_d)
$$

给出。要求 $\mathcal E$ 有所有形状 $K/d$ 的余极限是一个常用充分条件，但定理实际只需要上述特定图形的余极限。

**证明.** 定义 $L:\mathcal D\to\mathcal E$ 如下。对 $d\in\mathcal D$，令

$$
L(d)=\operatorname{colim}_{(c,\alpha:Kc\to d)\in K/d}F(c).
$$

记余极限结构映射为

$$
\iota^d_{(c,\alpha)}:F(c)\to L(d).
$$

若 $v:d\to d'$，则后复合给出函子

$$
v_*:K/d\to K/d',\qquad (c,\alpha)\mapsto(c,v\alpha).
$$

族 $\iota^{d'}_{(c,v\alpha)}:F(c)\to L(d')$ 是图形
$F\pi_d$ 的余锥，故余极限泛性质诱导唯一态射
$L(v):L(d)\to L(d')$ 满足

$$
L(v)\iota^d_{(c,\alpha)}
=\iota^{d'}_{(c,v\alpha)}.
$$

当 $v=\operatorname{id}_d$ 时，$L(v)$ 与
$\operatorname{id}_{L(d)}$ 在每个 $\iota^d_{(c,\alpha)}$ 上复合相同，故相等。若
$d\xrightarrow{v}d'\xrightarrow{w}d''$，则
$L(w)L(v)$ 与 $L(wv)$ 在每个结构映射上都给出
$\iota^{d''}_{(c,wv\alpha)}$，故也相等。因此 $L$ 是函子。

对每个 $c\in\mathcal C$，对象 $(c,\operatorname{id}_{Kc})\in K/Kc$ 的余极限结构映射给出

$$
\eta_c:F(c)\to L(Kc).
$$

这些态射对 $c$ 自然：若 $u:c\to c'$，则在 $K/Kc'$ 中有态射

$$
(c,Ku)\to(c',\operatorname{id}_{Kc'}),
$$

而余锥相容性正给出 $L(Ku)\eta_c=\eta_{c'}F(u)$。故 $\eta:F\Rightarrow LK$。

现在给定 $H:\mathcal D\to\mathcal E$。若 $\theta:L\Rightarrow H$，复合

$$
F\xrightarrow{\eta}LK\xrightarrow{\theta K}HK
$$

给出自然变换 $F\Rightarrow HK$。反过来，设 $\beta:F\Rightarrow HK$。对每个 $d$ 和每个 $(c,\alpha:Kc\to d)$，定义

$$
F(c)\xrightarrow{\beta_c}H(Kc)\xrightarrow{H(\alpha)}H(d).
$$

这些态射对 $K/d$ 中态射相容：若 $u:(c,\alpha)\to(c',\alpha')$，即 $\alpha'K(u)=\alpha$，则

$$
H(\alpha')H(Ku)\beta_c
=H(\alpha'K u)\beta_c
=H(\alpha)\beta_c
=H(\alpha')\beta_{c'}F(u),
$$

其中最后一步用 $\beta$ 自然性。由余极限泛性质，得到唯一

$$
\bar\beta_d:L(d)\to H(d).
$$

这些 $\bar\beta_d$ 对 $d$ 自然：对 $v:d\to d'$，两条 $L(d)\to H(d')$ 的复合在每个结构映射 $F(c)\to L(d)$ 上都等于

$$
H(v\alpha)\beta_c,
$$

故相等。于是 $\bar\beta:L\Rightarrow H$。

还需验证两个方向互逆。若从 $\beta:F\Rightarrow HK$ 构造
$\bar\beta$，则在 $c\in\mathcal C$ 上，

$$
\bigl((\bar\beta K)\eta\bigr)_c
=\bar\beta_{Kc}\iota^{Kc}_{(c,\operatorname{id}_{Kc})}
=H(\operatorname{id}_{Kc})\beta_c
=\beta_c.
$$

反过来，从 $\theta:L\Rightarrow H$ 得到
$\beta=(\theta K)\eta$，再构造 $\bar\beta$。对每个
$(c,\alpha:Kc\to d)$，有

$$
\begin{aligned}
\bar\beta_d\iota^d_{(c,\alpha)}
&=H(\alpha)\beta_c\\
&=H(\alpha)\theta_{Kc}\eta_c\\
&=\theta_dL(\alpha)\eta_c\\
&=\theta_d\iota^d_{(c,\alpha)}.
\end{aligned}
$$

第三行用 $\theta$ 对 $\alpha$ 的自然性，第四行用 $L(\alpha)$ 的定义。
余极限结构映射联合检测从 $L(d)$ 出发的态射，所以
$\bar\beta_d=\theta_d$。两种构造互逆。若
$\gamma:H\Rightarrow H'$，上述分量公式表明由 $\gamma K\circ\beta$
构造的态射是 $\gamma\circ\bar\beta$，故双射对 $H$ 自然。于是
$(L,\eta)$ 满足定义 6.2。$\square$

**定理 6.6（右 Kan 延拓的点态公式）.** 若对每个
$d\in\mathcal D$，$\mathcal U$-小图形

$$
F\rho_d:d/K\to\mathcal E
$$

的极限存在，则右 Kan 延拓存在，并逐点由公式

$$
(\operatorname{Ran}_K F)(d)\cong
\lim_{d/K}(F\rho_d)
$$

给出。要求 $\mathcal E$ 有所有形状 $d/K$ 的极限只是一个常用充分条件。

**证明.** 在反范畴中，给定 $\beta:d\to Kc$ 等价于给定 $K^{\operatorname{op}}c\to d$。箭头倒向说明 $K^{\operatorname{op}}/d$ 就是 $(d/K)^{\operatorname{op}}$，其遗忘投影对应 $\rho_d$。因此对 $K^{\operatorname{op}},F^{\operatorname{op}}$ 应用定理 6.5，便把其中的点态余极限转回 $d/K$ 上的极限，得到 $R=\operatorname{Ran}_K F$。左延拓的结构箭头也反转为余单位 $RK\Rightarrow F$，而左延拓的泛双射翻回后为 $\operatorname{Nat}(H,R)\cong\operatorname{Nat}(HK,F)$。

为实际计算，记 $R(d)$ 的投影为 $p_{d,c,\beta}:R(d)\to F(c)$，其中 $\beta:d\to Kc$。对 $v:d\to d'$，预复合 $v$ 给出 $d'/K\to d/K$。因此 $R(v):R(d)\to R(d')$ 由下式唯一决定。

$$
p_{d',c,\beta'}\circ R(v)=p_{d,c,\beta'v}
\qquad(\beta':d'\to Kc).
$$

余单位在 $c$ 处是 $p_{Kc,c,\operatorname{id}_{Kc}}$。给定 $\alpha:HK\Rightarrow F$，对应的 $\bar\alpha:H\Rightarrow R$ 由投影公式

$$
p_{d,c,\beta}\circ\bar\alpha_d=\alpha_c\circ H(\beta)
$$

唯一确定。右端构成锥，因为若 $K(u)\beta=\beta'$，则 $F(u)\alpha_c H(\beta)=\alpha_{c'}H(\beta')$。$R(v)$ 的投影公式又保证这些 $\bar\alpha_d$ 自然。取 $\beta=\operatorname{id}_{Kc}$ 可从 $\bar\alpha$ 恢复 $\alpha_c$。反过来，对任意 $\theta:H\Rightarrow R$，从余单位和 $\theta K$ 得到的 $\alpha$ 满足
$\alpha_c H(\beta)=p_{Kc,c,\operatorname{id}_{Kc}}R(\beta)\theta_d=p_{d,c,\beta}\theta_d$，所以恢复 $\theta_d$。$\square$

## 6.4 特殊情形

**例子 6.7.** 若 $K:\mathcal C\to *$ 是到终范畴的唯一函子，给出 $H:*\to\mathcal E$ 等价于给出对象 $X\in\mathcal E$，而 $HK$ 为常值于 $X$ 的函子。定义 6.2 的双射此时给出余锥泛性质，所以左 Kan 延拓存在当且仅当 $\operatorname{colim}_{\mathcal C}F$ 存在，且其在 $*$ 上的值是该余极限。右 Kan 延拓同理给出 $\lim_{\mathcal C}F$。

**命题 6.8.** 若 $K:\mathcal C\to\mathcal D$ 完全忠实，且 $\operatorname{Lan}_K F$ 由定理 6.5 的点态公式给出，则单位

$$
F\to(\operatorname{Lan}_K F)K
$$

是自然同构。

**证明.** 对 $c\in\mathcal C$，逗号范畴 $K/Kc$ 有终对象 $(c,\operatorname{id}_{Kc})$。事实上，若 $(c',\alpha:Kc'\to Kc)$ 是对象，由 $K$ 完全忠实，存在唯一 $u:c'\to c$ 使 $K(u)=\alpha$，这正是到 $(c,\operatorname{id}_{Kc})$ 的唯一态射。因此余极限

$$
(\operatorname{Lan}_K F)(Kc)
\cong\operatorname{colim}_{K/Kc}F\pi_{Kc}
$$

由终对象处的值给出，故同构于 $F(c)$。在该同构下，单位分量 $F(c)\to(\operatorname{Lan}_K F)(Kc)$ 正是终对象对应的余极限结构映射，因此是同构。$\square$

**命题 6.9.** 若 $K:\mathcal C\to\mathcal D$ 完全忠实，且 $\operatorname{Ran}_K F$ 由定理 6.6 的点态公式给出，则余单位

$$
(\operatorname{Ran}_K F)K\to F
$$

是自然同构。

**证明.** 对 $c\in\mathcal C$，逗号范畴 $Kc/K$ 有始对象 $(c,\operatorname{id}_{Kc})$。事实上，若 $(c',\beta:Kc\to Kc')$ 是对象，由 $K$ 完全忠实，存在唯一 $u:c\to c'$ 使 $K(u)=\beta$，这正是从 $(c,\operatorname{id}_{Kc})$ 到 $(c',\beta)$ 的唯一态射。因此极限

$$
(\operatorname{Ran}_K F)(Kc)
\cong\lim_{Kc/K}F\rho_{Kc}
$$

由始对象处的值给出，故同构于 $F(c)$。在该同构下，余单位分量正是始对象对应的极限投影，因此是同构。$\square$

## 6.5 点态公式的稳定性

**命题 6.10.** 设 $\operatorname{Lan}_K F$ 由定理 6.5 的点态公式给出。若函子 $H:\mathcal E\to\mathcal E'$ 保持所有形状 $K/d$ 的余极限，则有自然同构

$$
H(\operatorname{Lan}_K F)\cong \operatorname{Lan}_K(HF).
$$

**证明.** 对每个 $d\in\mathcal D$，

$$
H((\operatorname{Lan}_K F)(d))
\cong
H\left(\operatorname{colim}_{K/d}F\pi_d\right)
\cong
\operatorname{colim}_{K/d}HF\pi_d.
$$

右边正是 $\operatorname{Lan}_K(HF)$ 的点态公式。对 $d$ 的自然性来自定理 6.5 中由余极限唯一性定义的函子结构；$H$ 保持这些余极限使相同结构映射在 $H$ 后仍满足同一泛性质。$\square$

**命题 6.11（共尾缩小点态公式）.** 设对每个 $d\in\mathcal D$ 给定共尾函子

$$
V_d:\mathcal I_d\to K/d.
$$

若各缩小后的图形具有余极限，则点态左 Kan 延拓存在，且

$$
(\operatorname{Lan}_K F)(d)
\cong
\operatorname{colim}_{i\in\mathcal I_d}F(\pi V_d(i)),
$$

其中 $\pi:K/d\to\mathcal C$ 是遗忘函子。右 Kan 延拓有始函子的对偶版本。

**证明.** 由定理 3.16，缩小后的图形的余极限也给出 $K/d$ 上图形的余极限。代入定理 6.5 的点态公式得到

$$
(\operatorname{Lan}_K F)(d)
\cong \operatorname{colim}_{K/d}F\pi
\cong
\operatorname{colim}_{\mathcal I_d}F\pi V_d.
$$

右 Kan 延拓的陈述把余极限、共尾函子替换为极限、始函子。$\square$

## 6.6 例子与存在性边界

**命题 6.12.** 若 $K:\mathcal C\to\mathcal D$ 有右伴随 $R:\mathcal D\to\mathcal C$，则点态左 Kan 延拓存在，且有自然同构

$$
(\operatorname{Lan}_K F)(d)\cong F(Rd).
$$

对偶地，若 $K$ 有左伴随 $L:\mathcal D\to\mathcal C$，则点态右 Kan 延拓存在，且

$$
(\operatorname{Ran}_K F)(d)\cong F(Ld).
$$

**证明.** 设 $K\dashv R$，余单位为 $\varepsilon:KR\Rightarrow\operatorname{id}_{\mathcal D}$。对每个 $d$，对象

$$
(Rd,\varepsilon_d:KRd\to d)
$$

是 $K/d$ 的终对象。若 $(c,\alpha:Kc\to d)$ 是 $K/d$ 的对象，则伴随给出唯一 $\bar\alpha:c\to Rd$，满足 $\varepsilon_dK(\bar\alpha)=\alpha$，这正是到 $(Rd,\varepsilon_d)$ 的唯一态射。因而所需的余极限存在，由定理 6.5 和例子 3.18 得

$$
(\operatorname{Lan}_K F)(d)\cong\operatorname{colim}_{K/d}F\pi_d\cong F(Rd).
$$

对态射 $v:d\to d'$，逗号范畴之间后复合 $v$ 把 $(Rd,\varepsilon_d)$ 送到 $(Rd,v\varepsilon_d)$。从该对象到 $(Rd',\varepsilon_{d'})$ 的唯一态射由 $R(v)$ 给出，这是余单位的自然性。因此点态左 Kan 延拓在 $v$ 上的态射正对应 $F(R(v))$。右 Kan 延拓情形对偶：若 $L\dashv K$，则 $(Ld,\eta_d:d\to KLd)$ 是 $d/K$ 的始对象，极限由始对象处的值给出。$\square$

**例子 6.13（离散子范畴延拓）.** 设 $i:\{0,1\}\hookrightarrow [1]$ 将二对象离散范畴包含到箭头范畴 $0\to1$，并给出 $F(0)=A,F(1)=B$。这是一个非全的包含。在有二元余积的范畴 $\mathcal E$ 中，点态公式给

$$
(\operatorname{Lan}_iF)(0)\cong A,\qquad
(\operatorname{Lan}_iF)(1)\cong A\sqcup B.
$$

原因是 $i/0$ 只有对象 $0\to0$，而 $i/1$ 有两个对象 $0\to1$ 和 $1\to1$，且无非恒等态射。因此左 Kan 延拓把“只在端点给值”的资料自由扩展为箭头

$$
A\to A\sqcup B.
$$

**例子 6.14（存在性边界）.** 令 $K:\varnothing\to *$ 为唯一函子，令 $F:\varnothing\to\mathcal E$ 为空图形。由例子 6.7，若 $\operatorname{Lan}_K F$ 存在，则其在 $*$ 处须为

$$
\operatorname{colim}_{\varnothing}F,
$$

即 $\mathcal E$ 的始对象。因此当 $\mathcal E$ 没有始对象时，该左 Kan 延拓不存在。点态公式不是纯形式记号；它要求目标范畴有相应余极限。

## 6.7 从预层密度到 Kan 延拓

**例子 6.15（沿 Yoneda 嵌入恢复预层）.** 设 $\mathcal C$ 小，$y:\mathcal C\to\widehat{\mathcal C}$ 是 Yoneda 嵌入。取 $K=F=y$，目标为 $\widehat{\mathcal C}$。在一个预层 $P$ 上，逗号范畴 $y/P$ 的对象是 $(c,\alpha:yc\to P)$。沿 Yoneda 双射把 $\alpha$ 换成 $x=\alpha_c(\operatorname{id}_c)$。一个箭头 $f:(c,\alpha)\to(c',\alpha')$ 要求 $\alpha'\circ y(f)=\alpha$，换成元素后正是 $P(f)(x')=x$。这把 $y/P$ 识别为第五章的元素范畴。

点态公式 6.5 因而取 $(c,x)\mapsto yc$ 的余极限，而将余锥送到 $P$ 的箭头恰是定理 5.3 的密度同构。若 $\sigma:P\to Q$，逗号范畴上的函子用 $\sigma$ 后复合，即把 $(c,x)$ 送到 $(c,\sigma_c(x))$。这是定理 5.3 中用于验证自然性的同一个函子，所以

$$
\operatorname{Lan}_y y\cong\operatorname{id}_{\widehat{\mathcal C}}.
$$

此同构与延拓的单位相容。在 $P=yc$ 时，单位来自 $(c,\operatorname{id}_{yc})$ 的结构映射，随后沿密度同构回到 $yc$，所得复合是 $\operatorname{id}_{yc}$。

对 $\mathcal C=[1]$ 和例子 2.16 的 $P$，$y/P$ 的两条非恒等箭头分别对应第二章算出的两次限制。点态公式复用[第五章](05_representables_density_generators.md)已算出的 $(y1\sqcup_{y0}y1)\sqcup y0$。两份 $y1$ 通过共用的 $y0$ 取推出，来自 $b$ 的另一份 $y0$ 独立加入余积。

现在沿同一个 $y$ 延拓集合值函子 $F:[1]\to\mathbf{Set}_{\mathcal U}$。取 $F(0)=\{p,q\}$、$F(1)=\{r,t\}$，令 $F(s)$ 把 $p,q$ 都送到 $r$。逗号范畴 $y/P$ 仍是从 $(0,a)$ 指向 $(1,u),(1,v)$ 的两条箭头，外加孤立对象 $(0,b)$。集合范畴有小余极限，故定理 6.5 给出 $L=\operatorname{Lan}_y F$，且

$$
L(P)\cong\bigl(F(1)_u\sqcup_{F(0)_a}F(1)_v\bigr)\sqcup F(0)_b,
$$

其中下标标明副本。推出的两条腿都把 $p,q$ 送到各自副本中的 $r$，所以两条关系都只要求识别 $r_u$ 与 $r_v$。记这个共同的等价类为 $[r]$。另外两个元素 $t_u,t_v$ 各自保留，孤立项再加入 $p_b,q_b$，故 $L(P)$ 有五个元素。对 $P\to Q$ 计算 $L$ 在箭头上的作用时，先用这个映射重标逗号范畴中的对象，再在 $L(Q)$ 中找相应的余极限类。

## 练习

[查看本章题解](SOLUTIONS.md#第六章)

<div data-mb-exercise="ct-6-1">

**练习 6.1.** 验证 $K/d$ 的复合和恒等态射确实给出范畴。

</div>

<div data-mb-exercise="ct-6-2">

**练习 6.2.** 对包含函子 $i:\mathcal A\hookrightarrow\mathcal C$，解释 $\operatorname{Lan}_i F$ 如何看作从子范畴延拓函子。

</div>

<div data-mb-exercise="ct-6-3">

**练习 6.3.** 证明若 $K=\operatorname{id}_{\mathcal C}$，则 $\operatorname{Lan}_K F\cong F$ 且 $\operatorname{Ran}_K F\cong F$。

</div>

<div data-mb-exercise="ct-6-4">

**练习 6.4.** 沿用第 6.7 节的集合值延拓 $L$ 和预层 $P$。取练习 5.3 的 $Q$，即 $Q(s)$ 把 $u$ 送到 $a$、$v$ 送到 $b$。令 $\sigma:P\to Q$ 在 $0$ 处为恒等，在 $1$ 处把 $u,v$ 都送到 $u$。验证 $\sigma$ 自然，计算 $L(Q)$，并逐项写出 $L(\sigma):L(P)\to L(Q)$ 的值。

</div>

<div data-mb-exercise="ct-6-5">

**练习 6.5.** 令 $P$ 为例子 2.16 的预层，$\sigma:P\to P$ 固定 $a,b$ 并交换 $u,v$。写出 $\sigma$ 诱导的函子 $y/P\to y/P$ 在对象与非恒等态射上的作用。在例子 6.15 的同构下，计算 $(\operatorname{Lan}_y y)(\sigma)$ 在 $0$、$1$ 处的分量。

</div>

<div data-mb-exercise="ct-6-6">

**练习 6.6.** 检查定理 6.6 中 $R(v)$ 的定义确实给出函子 $R:\mathcal D\to\mathcal E$。

</div>

<div data-mb-exercise="ct-6-7">

**练习 6.7.** 证明命题 6.9 中 $Kc/K$ 的始对象刻画。

</div>

<div data-mb-exercise="ct-6-8">

**练习 6.8.** 对偶化命题 6.10，写出右 Kan 延拓在保极限函子下的稳定性。

</div>

<div data-mb-exercise="ct-6-9">

**练习 6.9.** 令 $K:\mathcal C\to *$ 为唯一函子。用点态公式重新证明 Kan 延拓恢复极限和余极限。

</div>

<div data-mb-exercise="ct-6-10">

**练习 6.10.** 设 $V:\mathcal I\to K/d$ 共尾。把命题 6.11 的同构写成余锥泛性质的双射，而不是只引用定理 3.16。

</div>

<div data-mb-exercise="ct-6-11">

**练习 6.11.** 证明命题 6.12 中 $(Rd,\varepsilon_d)$ 是 $K/d$ 的终对象。

</div>

<div data-mb-exercise="ct-6-12">

**练习 6.12.** 对例子 6.13，计算右 Kan 延拓 $\operatorname{Ran}_iF$ 在 $0$ 和 $1$ 处的值，假设 $\mathcal E$ 有二元积。

</div>

<div data-mb-exercise="ct-6-13">

**练习 6.13.** 给出一个右 Kan 延拓不存在的例子，使用没有终对象的目标范畴。

</div>
