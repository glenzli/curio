# 附录 B：站点比较定理

给定全子范畴 $\mathcal D\subset\mathcal C$，要从 $\mathcal D$ 上的 sheaf 重建
$\mathcal C$ 上的 sheaf，必须能在子范畴中检验覆盖的交叠。即使交叠对象本身在
$\mathcal D$ 之外，也可用 $\mathcal D$ 中对象覆盖它。这个版本同时适用于 profinite
与极不连通测试空间。

## B.1 基子站点

设 $\mathcal C$ 是有纤维积的小范畴，配备第一章的 Grothendieck 预拓扑。
令 $\mathcal D\subset\mathcal C$ 为全子范畴，假设每个 $U\in\mathcal C$ 都有一个覆盖
$\{D_i\to U\}_i$，其中 $D_i\in\mathcal D$。称这样的族为 $\mathcal D$-覆盖。
任一 $\mathcal C$-覆盖 $\{U_a\to U\}_a$ 都有 $\mathcal D$-细化。对每个 $a$
选取 $U_a$ 的 $\mathcal D$-覆盖，再将所有覆盖箭头与 $U_a\to U$ 复合即可。

在 $\mathcal D$ 上，一个 sieve 是一族以同一对象 $D$ 为靶的箭头，且对预合成封闭。
若 sieve 含有一个 $\mathcal D$-覆盖，就称它为覆盖 sieve。这给出诱导拓扑
$J|_{\mathcal D}$。最大 sieve 含有恒等覆盖。沿 $D'\to D$ 拉回覆盖 sieve 时，
可在 $\mathcal C$ 中拉回所含覆盖，再用 $\mathcal D$-覆盖细化每个拉回对象。
传递性由复合覆盖给出。等价地，若一个 $\mathcal D$-sieve 在 $\mathcal C$ 中
生成覆盖 sieve，就取其中一个 $\mathcal C$-覆盖并作 $\mathcal D$-细化。
细化箭头必经原 sieve 中的箭头因子化，由全子范畴条件可知它们属于原 sieve。

## B.2 在子范畴中检验交叠

设 $G$ 是 $\mathcal D$ 上的预层。对 $\mathcal D$-覆盖
$\{p_i:D_i\to U\}_i$，称 $g_i\in G(D_i)$ 为匹配族，如果对任意
$D'\in\mathcal D$ 以及满足 $p_i u=p_j v$ 的
$u:D'\to D_i$、$v:D'\to D_j$，都有

$$
G(u)(g_i)=G(v)(g_j).
$$

若 $U\in\mathcal D$，这一条件恰好使 $g_i$ 沿所有经 $D_i$ 因子化的箭头
定义出生成 sieve 上的相容数据。因而 $G$ 是诱导拓扑的 sheaf，当且仅当每个
$\mathcal D$-覆盖上的匹配族有唯一粘合。为验证这个判据足以处理任意覆盖 sieve，
选取 sieve 内的一个覆盖族并粘合。对 sieve 中的任意箭头，拉回所选覆盖后作
$\mathcal D$-细化。粘合截面和原数据在该细化上相同，唯一性遂给出它们在箭头源上的相等。

当 $D_i\times_U D_j$ 属于 $\mathcal D$ 时，匹配条件可直接在该纤维积上检查。
当交叠不在 $\mathcal D$ 中时，对 sheaf $G$ 也可选交叠的一个
$\mathcal D$-覆盖来检查。任意 $D'\to D_i\times_U D_j$ 都能拉回这个覆盖并进一步
$\mathcal D$-细化，再由 $G$ 的分离性推出 $D'$ 上的相等。

## B.3 从基上延拓 sheaf

令 $G$ 是 $\mathcal D$ 上的 sheaf，定义

$$
\widetilde G(U)=\varprojlim_{(D\xrightarrow{a}U)\in(\mathcal D/U)^{\operatorname{op}}}G(D).
$$

这里 $\mathcal D/U$ 的对象是 $a:D\to U$，其中 $D\in\mathcal D$，从
$a':D'\to U$ 到 $a$ 的态射为满足 $ab=a'$ 的 $b:D'\to D$。
极限中的元素是在所有 $a:D\to U$ 上选取 $x_a\in G(D)$，满足
$x_{a b}=G(b)(x_a)$ 对 $\mathcal D$ 中每个 $b:D'\to D$ 成立。
对 $f:V\to U$，限制把 $(x_a)_a$ 送到 $(x_{f c})_{c:D\to V}$。
恒等与复合律由此成立，故 $\widetilde G$ 是 $\mathcal C$ 上的预层。

## B.4 由任一覆盖计算延拓

给定 $\mathcal D$-覆盖 $\{p_i:D_i\to U\}_i$。限制把 $\widetilde G(U)$ 中元素
送到匹配族 $g_i=x_{p_i}$。反过来，给定匹配族，对每个 $a:D\to U$ 拉回
$D_i\times_U D\to D$。选取各拉回对象的 $\mathcal D$-覆盖，复合后得到
$\mathcal D$-覆盖 $\{q_l:D_l'\to D\}_l$。每个 $D_l'$ 还带有到一个 $D_i$ 的
映射 $r_l$，令该处的截面为 $G(r_l)(g_i)$。对两块的任一 $\mathcal D$-交叠测试，
两条到 $U$ 的复合一致，故这些截面匹配。由 $G$ 的 sheaf 条件，它们唯一粘合
为 $x_a\in G(D)$。

任意两个细化选择在共同的 $\mathcal D$-细化上给出相同截面，共同细化由在
$\mathcal C$ 中取两覆盖的纤维积并再作 $\mathcal D$-覆盖得到。分离性于是给出
同一个 $x_a$。沿 $b:D'\to D$ 拉回这些局部数据并作同样的细化，得到
$x_{a b}=G(b)(x_a)$。当 $a=p_i$ 时，在全部局部测试上，原截面 $g_i$ 与构造所用
的局部截面一致，所以 $x_{p_i}=g_i$。若一开始已有相容族 $x_a$，
其在各个 $D_l'$ 上的限制正是上述局部截面，由唯一性恢复原来的 $x_a$。
两构造互逆，因此延拓的值可由任一 $\mathcal D$-覆盖上的匹配族计算。

## B.5 延拓满足 sheaf 条件

取 $\mathcal C$-覆盖 $\{U_a\to U\}_a$ 及其上的匹配族
$s_a\in\widetilde G(U_a)$。给每个 $U_a$ 选一个 $\mathcal D$-覆盖
$\{D_{a\alpha}\to U_a\}_\alpha$，组合成 $U$ 的 $\mathcal D$-覆盖。
截面 $s_a$ 在各 $D_{a\alpha}$ 上的分量形成匹配族。确实，对任一
$\mathcal D$-对象上的两条交叠测试箭头，可将它们合成一条到 $U_a\times_U U_b$
的箭头。由 $s_a,s_b$ 在这个交叠上的相等，两分量在测试对象上相等。
B.4 的双射遂给出唯一 $s\in\widetilde G(U)$，而 $s|_{U_a}=s_a$ 可在所选
$\mathcal D$-覆盖上逐项检查。这既证明存在性也证明唯一性，故 $\widetilde G$ 是 sheaf。

## B.6 限制与延拓互逆

**定理 B.1（站点比较）.** 在 B.1 的条件下，限制函子

$$
\rho:\operatorname{Sh}(\mathcal C,J)\longrightarrow
\operatorname{Sh}(\mathcal D,J|_{\mathcal D})
$$

是范畴等价，拟逆为 $G\mapsto\widetilde G$。

**证明.** 设 $F$ 是 $\mathcal C$ 上的 sheaf。对 $\mathcal D$-覆盖上的
匹配族，可用交叠对象的 $\mathcal D$-覆盖验证在每个交叠对象上的相等。
$F$ 的 sheaf 条件于是给出唯一粘合，故 $F|_{\mathcal D}$ 是诱导拓扑的 sheaf。
同一论证对任意 $U\in\mathcal C$ 表明 $F(U)$ 就是其任一
$\mathcal D$-覆盖上的匹配族集合。按 B.4，自然限制映射
$F(U)\to\widetilde{(F|_{\mathcal D})}(U)$ 是双射。

另一方面，对 $D\in\mathcal D$，相容族在 $(D,\operatorname{id}_D)$ 上的取值
给出 $\widetilde G(D)\cong G(D)$，逆映射由沿所有 $\mathcal D$-箭头限制作成。
两同构的构造与限制映射以及 sheaf 态射相容，所以给出自然同构。证毕。

**推论 B.2.** 若两个全子范畴 $\mathcal D_1,\mathcal D_2\subset\mathcal C$ 都满足
B.1 的覆盖条件，则分别配备诱导拓扑后，其 sheaf 范畴等价。

**证明.** 分别对两个包含函子应用定理 B.1。证毕。

同一构造适用于阿贝尔群值 sheaf。极限在 $\mathbf{Ab}$ 中取，所构造的自然同构
在每个测试对象上都由限制映射诱导，所以保留群运算。

## B.7 用于凝聚集合

在第一卷附录 A 的固定截断内，命题 A.3 给出每个紧 Hausdorff 空间的极不连通覆盖。
极不连通紧 Hausdorff 空间是 profinite 空间，所以 $\mathbf{ED}_\kappa$ 与
$\mathbf{ProFin}_\kappa$ 均满足 B.1 的覆盖条件。因此限制给出等价

$$
\operatorname{Sh}(\mathbf{CHaus}_\kappa,J_{\operatorname{surj}})
\simeq \operatorname{Sh}(\mathbf{ProFin}_\kappa,J_{\operatorname{surj}})
\simeq \operatorname{Sh}(\mathbf{ED}_\kappa,J|_{\mathbf{ED}_\kappa}).
$$

profinite 空间在紧 Hausdorff 底上取纤维积仍是 profinite（引理 5.5），所以该站点
上的匹配可用通常的纤维积等化子表达。

**推论 B.3（极不连通站点的 sheaf 条件）.** 极不连通站点上的集合值或阿贝尔群值
预层 $G$ 为 sheaf，当且仅当 $G$ 把有限不交并送到乘积。空不交并对应终对象。

**证明.** 若 $\{E_i\to E\}_i$ 是极不连通对象间的有限联合满射族，命题 6.7 给
$q:\coprod_i E_i\to E$ 一个截面 $\sigma$。子空间
$E_i'=\sigma^{-1}(E_i)$ 开闭且极不连通：开闭子空间内开集的闭包等于它在原空间中
的闭包。各 $E_i'$ 组成 $E$ 的有限开闭分割，且经 $\sigma$ 给出的
$E_i'\to E_i$ 表明分割覆盖细化原覆盖。因此有限开闭分割覆盖形成诱导拓扑的覆盖基。
对一个分割覆盖，不同块交于空空间，同一块与自身的交叠就是原块。
空覆盖要求 $G(\varnothing)$ 是终对象，其余分割覆盖的匹配条件便等价于
$G(E)\cong\prod_iG(E_i')$。证毕。

## 练习

**练习 B.1.** 复核 B.4 中沿两组覆盖构造的局部截面在共同细化上如何变成相同的截面。

**练习 B.2.** 在偏序范畴开集站点的情形下，把定理 B.1 解释为“sheaf 由开集基上的取值决定”。

**练习 B.3.** 检查 $\mathbf{ProFin}$ 对 $\mathbf{CHaus}$ 的基条件中，纤维积为什么仍可由 profinite 空间覆盖。
