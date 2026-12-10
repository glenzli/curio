# 第五十六章：幂等分裂、Karoubi 包络与绝对余极限

一个单对象范畴可以有满足 $e^2=e$ 的箭头，却找不到分裂它的对象。Karoubi 包络保留原有态射，只添入这个幂等所需的收缩子。本章从最小的二元素幺半群算出新对象的 Hom 集，再用同一个例子检验分裂与绝对余极限的关系。分别写出新增对象的恒等态射和收缩的两个方向，可以核对这些箭头对应原幺半群里的哪些元素。

## 56.1 幂等与分裂

**定义 56.1.** 范畴 $\mathcal C$ 中态射 $e:X\to X$ 称为幂等，若

$$
e^2=e.
$$

**定义 56.2.** 幂等 $e:X\to X$ 称为分裂，若存在对象 $Y$ 和态射

$$
r:X\to Y,\qquad s:Y\to X
$$

使 $rs=\operatorname{id}_Y$ 且 $sr=e$。

取幺半群 $\{1,e\}$，其中 $1$ 是单位，$e$ 吸收，即 $1e=e1=e^2=e$。它给出只有对象 $X$ 的范畴 $\mathcal C$。若 $e$ 在其中分裂，必须有 $rs=1$。由于含 $e$ 的任何两因子乘积都为 $e$，这迫使 $r=s=1$，无法满足 $sr=e$。

**命题 56.3.** 给定同一幂等态射的两个分裂，恰有一个与两侧分裂态射相容的同构。

**证明.** 设 $e=sr=s'r'$ 是两个分裂，且 $rs=\operatorname{id}_Y$、$r's'=\operatorname{id}_{Y'}$。定义

$$
u= r's:Y\to Y',\qquad v=rs':Y'\to Y.
$$

则

$$
vu=rs'r's= r e s = r s r s = \operatorname{id}_Y,
$$

同理 $uv=\operatorname{id}_{Y'}$。又 $ur=r'e=r'$ 且 $s'u=es=s$。满足 $ur=r'$ 的同构必有 $u=urs=r's$，故相容同构唯一。$\square$

## 56.2 Karoubi 包络

**定义 56.4.** 范畴 $\mathcal C$ 的 Karoubi 包络 $\operatorname{Kar}(\mathcal C)$ 的对象为对 $(X,e)$，其中 $e:X\to X$ 为幂等。态射

$$
f:(X,e)\to(Y,d)
$$

是 $\mathcal C$ 中态射 $f:X\to Y$，满足

$$
f= d f e.
$$

对象 $(X,e)$ 的恒等态射是 $e$，而不是 $\operatorname{id}_X$；确有 $e=eee$，并且对任意满足 $f=dfe$ 的态射，$df=f=fe$。

**命题 56.5.** $\operatorname{Kar}(\mathcal C)$ 中每个幂等都分裂。

**证明.** 设 $p:(X,e)\to(X,e)$ 为 $\operatorname{Kar}(\mathcal C)$ 中幂等。则在 $\mathcal C$ 中 $p^2=p$ 且 $p=epe$，继而 $ep=p=pe$。对象 $(X,p)$ 存在于 $\operatorname{Kar}(\mathcal C)$，条件 $p^2=p=ep=pe$ 也保证下列两个箭头满足 56.4 的态射条件。

$$
r:(X,e)\to(X,p),\quad r=p,\qquad
s:(X,p)\to(X,e),\quad s=p
$$

它们满足 $rs=p$ 在 $(X,p)$ 上为恒等，且 $sr=p$ 为原幂等。因此 $p$ 分裂。$\square$

**二元素幺半群的计算.** 对 56.2 后的 $\mathcal C$，包络有两个对象 $(X,1)$ 与 $(X,e)$。原对象的自态射仍是 $\{1,e\}$。只要源或靶是 $(X,e)$，条件 $f=dfe$ 中至少有一个吸收因子，所以该 Hom 集只含箭头 $e$。因此新增对象既初又终，是零对象。取 $r=e:(X,1)\to(X,e)$、$s=e:(X,e)\to(X,1)$，则 $rs=e$ 是新对象的恒等，而 $sr=e$ 是旧对象的非恒等幂等。

**命题 56.6.** 嵌入 $i:\mathcal C\to\operatorname{Kar}(\mathcal C)$ 把 $X$ 送到 $(X,\operatorname{id}_X)$，且全忠实。

**证明.** 从 $(X,\operatorname{id})$ 到 $(Y,\operatorname{id})$ 的态射是 $f:X\to Y$ 满足

$$
f=\operatorname{id}_Y f\operatorname{id}_X,
$$

这是空条件。因此 Hom 集完全相同，$i$ 全忠实。$\square$

## 56.3 幂等完备范畴

**定义 56.7.** 范畴 $\mathcal C$ 称为幂等完备，若其中每个幂等都分裂。

**命题 56.8.** 若 $\mathcal C$ 幂等完备，则 $i:\mathcal C\to\operatorname{Kar}(\mathcal C)$ 为等价。

**证明.** 命题 56.6 给全忠实。任意对象 $(X,e)$ 中 $e$ 在 $\mathcal C$ 中分裂为 $X\xrightarrow rY\xrightarrow sX$。在 $\operatorname{Kar}(\mathcal C)$ 中，$(X,e)$ 与 $(Y,\operatorname{id}_Y)$ 由 $r,s$ 给出同构。因此 $i$ 本质满，故为等价。$\square$

## 56.4 绝对余极限

**定义 56.9.** 范畴 $\mathcal C$ 中图形 $D:J\to\mathcal C$ 的余极限称为绝对余极限，若对任意函子 $F:\mathcal C\to\mathcal D$，$F$ 都保持该余极限。

**命题 56.10.** 分裂 coequalizer 是绝对余极限。

**证明.** 分裂 coequalizer 的数据可写为

$$
A\mathrel{\substack{\xrightarrow{f}\\[-2pt]\xrightarrow[g]{}}}B
\xrightarrow{q}Q,
\qquad
s:Q\to B,\quad t:B\to A,
$$

满足

$$
qf=qg,\qquad qs=\operatorname{id}_Q,\qquad
ft=\operatorname{id}_B,\qquad gt=sq.
$$

若 $h:B\to Z$ 满足 $hf=hg$，则 $h= hft=hgt=hsq$，故它经 $q$ 分解为 $hs$。若 $kq=h$，则 $k=kqs=hs$，说明分解唯一。任意函子都保持这些等式，所以同一论证表明它保持这个余等化子。$\square$

对幂等 $e:X\to X$，取 $f=\operatorname{id}_X$、$g=e$。若 $e=sr$ 且 $rs=\operatorname{id}_Y$，则 $q=r$、$t=\operatorname{id}_X$ 满足上面的四个式子。因此分裂对象是 $\operatorname{id}_X,e$ 的绝对余等化子。反过来，若 $r:X\to Y$ 是这两箭头的余等化子，则 $e$ 本身等化两箭头，故唯一给出 $s:Y\to X$ 使 $sr=e$。由 $rsr=re=r$ 及余等化子是上满，得到 $rs=\operatorname{id}_Y$，即分裂。

## 56.5 Cauchy 完备性

**定义 56.11.** 普通范畴 $\mathcal C$ 称为 Cauchy complete，若每个幂等态射都分裂。该条件也可用绝对权重刻画，见定理 56.12。

**外部输入定理 56.12.** 设富集基底 $\mathcal V$ 是完备、余完备的局部小对称闭幺半范畴，$\mathcal A$ 是小 $\mathcal V$-范畴。Cauchy 完备化是 $\mathcal A$ 对绝对加权余极限的自由完备化。绝对权重的意思是所有相应的加权余极限一旦存在，就由任意 $\mathcal V$-函子保持。取 $\mathcal V=\mathbf{Set}$ 时给出 Karoubi 包络，富范畴中的 Cauchy 预层与分配子表述见[第二十四章](24_profunctors_cauchy_completion_and_correspondences.md)。[Kelly–Schmitt，*Notes on enriched categories with colimits of some class*，Theorem 6.22 与 §7](https://arxiv.org/abs/math/0509102)

**命题 56.13.** 在使 $\mathcal C$ 为小范畴的宇宙中工作。若 $\mathcal D$ 幂等完备，则预合成 $i:\mathcal C\to\operatorname{Kar}(\mathcal C)$ 给出范畴等价

$$
\operatorname{Fun}(\operatorname{Kar}(\mathcal C),\mathcal D)
\xrightarrow{\ \simeq\ }
\operatorname{Fun}(\mathcal C,\mathcal D).
$$

因此 Karoubi 包络是幂等完备化。

**证明.** 给定 $F:\mathcal C\to\mathcal D$，对每个 $(X,e)$ 选取分裂 $FX\xrightarrow{r_e}Y_e\xrightarrow{s_e}FX$，满足 $s_er_e=F(e)$、$r_es_e=\operatorname{id}_{Y_e}$。对恒等幂等选恒等分裂。扩张取 $(X,e)\mapsto Y_e$，在 $f:(X,e)\to(X',e')$ 上取 $r_{e'}F(f)s_e$。关系 $f=e'fe$ 保证它保持复合，而 $(X,e)$ 的恒等态射是 $e$，由 $r_eF(e)s_e=\operatorname{id}_{Y_e}$ 可知恒等也被保持。

给定 $F,G$ 之间的自然变换 $\alpha$，按各自所选分裂的记号，扩张在 $(X,e)$ 上的分量为 $r_e^G\alpha_Xs_e^F$。自然性来自 $\alpha$ 的自然性及分裂等式。任意两个已有扩张之间的自然变换，也必由其在 $\mathcal C$ 上的分量通过此式给出，因为 $(X,e)$ 是 $i(X)$ 的收缩子。故限制函子全忠实且本质满。结合命题 56.5，这给出所述幂等完备化。$\square$

**命题 56.14.** Karoubi 包络是幂等的：

$$
\operatorname{Kar}(\operatorname{Kar}(\mathcal C))\simeq\operatorname{Kar}(\mathcal C).
$$

**证明.** 由命题 56.5，$\operatorname{Kar}(\mathcal C)$ 已幂等完备。再由命题 56.8，把幂等完备范畴嵌入其 Karoubi 包络是等价。取该范畴为 $\operatorname{Kar}(\mathcal C)$ 即得结论。$\square$

## 56.6 分裂幂等与绝对余极限

在二元素幺半群中，原幂等 $e$ 是新增零对象的恒等态射，也是分裂箭头在原对象上的复合。余等化子的计算给出同一件事的泛性质，因而这个余等化子可由任意函子运输。

## 练习

[查看本章题解](SOLUTIONS.md#第五十六章)

<div data-mb-exercise="ct-56-1">

**练习 56.1.** 定义幂等态射。

</div>

<div data-mb-exercise="ct-56-2">

**练习 56.2.** 定义幂等分裂。

</div>

<div data-mb-exercise="ct-56-3">

**练习 56.3.** 证明分裂对象唯一到唯一同构。

</div>

<div data-mb-exercise="ct-56-4">

**练习 56.4.** 定义 Karoubi 包络。

</div>

<div data-mb-exercise="ct-56-5">

**练习 56.5.** 证明 $\operatorname{Kar}(\mathcal C)$ 中幂等分裂。

</div>

<div data-mb-exercise="ct-56-6">

**练习 56.6.** 证明 $\mathcal C\to\operatorname{Kar}(\mathcal C)$ 全忠实。

</div>

<div data-mb-exercise="ct-56-7">

**练习 56.7.** 定义幂等完备范畴。

</div>

<div data-mb-exercise="ct-56-8">

**练习 56.8.** 证明若 $\mathcal C$ 幂等完备，则 $\mathcal C\simeq\operatorname{Kar}(\mathcal C)$。

</div>

<div data-mb-exercise="ct-56-9">

**练习 56.9.** 定义绝对余极限。

</div>

<div data-mb-exercise="ct-56-10">

**练习 56.10.** 说明分裂余等化子为何是绝对余极限。对本章的二元素幺半群范畴，比较 $\operatorname{id}_X,e$ 在原范畴与 Karoubi 包络中是否有余等化子，并写出包络中的分裂数据。

</div>

<div data-mb-exercise="ct-56-11">

**练习 56.11.** 定义 Cauchy complete。

</div>

<div data-mb-exercise="ct-56-12">

**练习 56.12.** 说明 Karoubi 包络的泛性质。

</div>

<div data-mb-exercise="ct-56-13">

**练习 56.13.** 证明 $\operatorname{Kar}(\operatorname{Kar}(\mathcal C))\simeq\operatorname{Kar}(\mathcal C)$。

</div>
