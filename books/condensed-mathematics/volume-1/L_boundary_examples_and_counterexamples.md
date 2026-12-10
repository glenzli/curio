# 附录 L：边界例子与反例

## L.0 目标

严格教材不只需要定义和定理，也需要说明假设为什么不能删。本附录收集第一卷基础理论中最容易误用的边界例子：

1. sheaf 满射不等于逐对象满射。
2. separated presheaf 不一定是 sheaf。
3. 缺少覆盖密度时，限制可能丢失胶合所需的交叠。
4. 普通张量积不保持无限乘积。
5. 拓扑阿贝尔群范畴不是凝聚阿贝尔群范畴的替代品。

这些例子用于防止把凝聚数学退化成点集拓扑或普通代数的直觉类比。

## L.1 Sheaf 满射不是逐对象满射

令 $X=S^1$，考虑拓扑空间 $X$ 上的 sheaf：

$$
\mathcal C^0_\mathbb R(U)=\{U\to\mathbb R\text{ 连续函数}\},
$$

$$
\mathcal C^0_{S^1}(U)=\{U\to S^1\text{ 连续函数}\}.
$$

指数映射给出 sheaf 态射

$$
\exp(2\pi i-):\mathcal C^0_\mathbb R\to\mathcal C^0_{S^1}.
$$

**命题 L.1.** 该态射是开集站点上的 sheaf 满射，而在整开集 $X$ 上取值未满。

**证明.** 对任意开集 $U$ 和连续映射 $g:U\to S^1$，每个点 $u\in U$ 有邻域 $V$，使 $g|_V$ 落在 $S^1$ 的一个去掉一点的弧中。该弧有连续 argument 分支，因此 $g|_V=\exp(2\pi if_V)$。这说明态射局部满，即为 sheaf 满射。

取整开集上的截面 $g=\operatorname{id}_{S^1}$。若有连续提升 $f:S^1\to\mathbb R$，
则 $t\mapsto f(\exp(2\pi it))-t$ 在 $[0,1]$ 上连续且取整数值，因而恒定。
由于 $\exp(2\pi i\cdot 0)=\exp(2\pi i\cdot1)$，它在两端的值却相差 $1$，矛盾。证毕。

这里的取值指开集站点上的 $X$，第三章定义的凝聚全局截面则是在单点上取值。
同一个指数映射在凝聚站点上的局部提升需使用闭弧覆盖，见[练习 4.4 的解答](SOLUTIONS.md#紧参数与局部提升)。

## L.2 Separated presheaf 不一定是 sheaf

令 $X$ 是非连通拓扑空间，例如 $X=U\sqcup V$，其中 $U,V$ 非空开闭。定义 presheaf $F$：

$$
F(W)=\{\text{常值函数 }W\to\mathbb Z\}.
$$

限制映射为普通函数限制。

**命题 L.2.** $F$ 是 separated presheaf，但不是 sheaf。

**证明.** 若两个常值函数在覆盖上限制相同，则它们在每个点取值相同，因此原函数相同。这给出 separated 性。

但在覆盖 $X=U\cup V$ 上，可取 $s_U=0\in F(U)$、$s_V=1\in F(V)$。由于 $U\cap V=\varnothing$，交叠相容条件为空。若 $F$ 是 sheaf，应有 $s\in F(X)$ 粘合它们。但 $F(X)$ 只允许常值函数，不能同时在 $U$ 上为 $0$、在 $V$ 上为 $1$。故不是 sheaf。证毕。

**意义.** sheaf 条件包含唯一性和存在性；只检查 separated 性不够。

## L.3 基子站点比较的失败模式

**例 L.3（交叠无法由子站点覆盖）.** 在离散空间 $X=\{a,b,c\}$ 的开集站点中，
取 $U=\{a,b\}$ 与 $V=\{b,c\}$。令 $\mathcal B$ 为只含 $X,U,V$ 的全子范畴。
$\{U,V\}$ 覆盖 $X$，而交叠 $\{b\}$ 没有来自 $\mathcal B$ 中对象的覆盖。
在 $\mathcal B$ 中，能同时映入 $U$ 和 $V$ 的对象不存在。

**结论 L.4.** 本例中，对所有到离散集合 $\{0,1\}$ 的连续函数组成的 sheaf $F$，
有覆盖等化子

$$
F(X)\to F(U)\times F(V)\rightrightarrows F(U\cap V)
$$

而 $F|_{\mathcal B}$ 在只沿 $\mathcal B$ 中箭头检查匹配时不满足 $\{U,V\}$ 的
覆盖粘合条件。

**证明.** 在 $U$ 上取常值 $0$，在 $V$ 上取常值 $1$。由于 $\mathcal B$ 中
没有可同时映入二者的对象，这对局部函数通过了子范畴内的匹配检验。但任何 $X$ 上
的粘合函数都须在 $b$ 同时取 $0$ 与 $1$，所以粘合不存在。证毕。

在附录 B 的覆盖密度假设下，每个交叠都有来自 $\mathcal D$ 中对象的覆盖，
所以匹配条件能在这些对象上逐项检验。

## L.4 普通张量积不保持无限乘积

考虑自然映射

$$
\left(\prod_{n\ge1}\mathbb Z\right)\otimes_\mathbb Z\mathbb Q
\to
\prod_{n\ge1}\mathbb Q.
$$

**命题 L.5.** 该映射不是满射。

**证明.** 左侧任一元素可写成有限和

$$
\sum_{k=1}^r a^{(k)}\otimes q_k,
\qquad
a^{(k)}\in\prod_n\mathbb Z,\ q_k\in\mathbb Q.
$$

取整数 $N>0$，使所有 $Nq_k\in\mathbb Z$。则该元素在 $\prod_n\mathbb Q$ 中的每个坐标都属于 $\frac1N\mathbb Z$。

但序列

$$
\left(1,\frac12,\frac13,\ldots\right)\in\prod_{n\ge1}\mathbb Q
$$

不属于任何固定的 $\frac1N\mathbb Z$ 的逐坐标乘积，因为取 $n>N$ 且 $n\nmid N$ 时 $1/n\notin\frac1N\mathbb Z$。故它不在像中。证毕。

**意义.** solid 张量积不能从普通张量积的有限维直觉推出；无限乘积正是 solid 理论必须修正的地方。

## L.5 拓扑阿贝尔群不是阿贝尔范畴替代品

设 $\mathbf{TopAb}$ 为拓扑阿贝尔群范畴。令 $\mathbb R_{\mathrm{disc}}$ 表示带离散拓扑的加法群，$\mathbb R_{\mathrm{std}}$ 表示带通常拓扑的加法群。恒等群同态

$$
u:\mathbb R_{\mathrm{disc}}\to\mathbb R_{\mathrm{std}}
$$

连续，因为源空间离散。

**命题 L.6.** 若把 cokernel、image、coimage 都带上拓扑范畴中的自然拓扑，$\mathbf{TopAb}$ 中的正合性行为不满足普通阿贝尔范畴的稳定性质。

**证明.** 态射 $u$ 的 kernel 为 $0$。因此 coimage 是

$$
\operatorname{coim}(u)=\mathbb R_{\mathrm{disc}}/0=\mathbb R_{\mathrm{disc}}.
$$

态射 $u$ 的代数像是全体 $\mathbb R$，带 codomain 的子空间拓扑，因此

$$
\operatorname{im}(u)=\mathbb R_{\mathrm{std}}.
$$

canonical map

$$
\operatorname{coim}(u)\to\operatorname{im}(u)
$$

就是恒等双射

$$
\mathbb R_{\mathrm{disc}}\to\mathbb R_{\mathrm{std}}.
$$

它连续，但不是同胚，因为反向映射 $\mathbb R_{\mathrm{std}}\to\mathbb R_{\mathrm{disc}}$ 不连续：例如单点集 $\{0\}$ 在离散拓扑中开，但在通常拓扑中不开。于是 image 与 coimage 的 canonical map 不是同构。阿贝尔范畴要求每个态射的 coimage 到 image 为同构，因此 $\mathbf{TopAb}$ 不是阿贝尔范畴。证毕。

**边界说明.** 本命题只用于说明风险；第一卷主体不依赖 $\mathbf{TopAb}$ 的反例分类。若要系统研究拓扑阿贝尔群，应另设 quasi-abelian 或 exact category 框架。

## L.6 练习

**练习 L.1.** 设连续映射 $g:S^1\to S^1$ 的绕数 $m$ 非零。证明 $g$ 没有全局连续的
argument，即不存在连续映射 $f:S^1\to\mathbb R$ 使 $\exp(2\pi if)=g$。

**练习 L.2.** 修改 L.2 的例子，构造一个 presheaf 满足粘合存在性但不满足唯一性。

**练习 L.3.** 举一个包含空集且对二元交封闭的开集基 $\mathcal B$。在该基上写出匹配
条件，并说明如何用基上的层重建任意开集上的截面。

**练习 L.4.** 在命题 L.5 中，把 $\mathbb Q$ 替换为 $\mathbb Z[1/p]$，判断对应映射是否满射。
