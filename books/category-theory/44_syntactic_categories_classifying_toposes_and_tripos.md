# 第四十四章：语法范畴、分类 Topos 与 Tripos

公理 $\top\vdash_x P(x)\vee Q(x)$ 要求任意模型中的两个子对象 $P,Q$ 并成整个 sort。在语法范畴中，这个条件指定了一族覆盖箭头。带上这样的覆盖后，语法范畴的层范畴就能分类模型。沿着这个例子进入分类 topos 时，可以先认清覆盖在模型中要求的条件，再问怎样从泛模型得到一个具体模型。

## 44.1 有限极限理论与语法范畴

**定义 44.1.** 一个有限极限理论由 sorts、带类型的函数与关系符号，以及 cartesian 相继式组成。其上下文是有限列

$$
x_1:A_1,\dots,x_n:A_n.
$$

Cartesian 公式从原子公式及等式出发，允许有限合取，也允许在前序公理下可证见证唯一的存在量化。这里的唯一性指同一上下文中的两个见证必须相等，见证的存在可以由公理另行断言。[Caramello，《Topos-theoretic preliminaries》，定义 4.5(e)](https://preprints.ihes.fr/storage/ToposTheoreticPreliminariesOliviaCaramelloRev.pdf)。

**定义 44.2.** 理论 $T$ 的有限极限语法范畴 $\mathcal C_T^{\operatorname{syn}}$ 的对象为上下文中的公式

$$
\{\vec x:\vec A\mid \varphi(\vec x)\},
$$

从 $\{\vec x\mid\varphi\}$ 到 $\{\vec y\mid\psi\}$ 的态射由 cartesian 公式 $\theta(\vec x,\vec y)$ 给出，要求 $T$ 证明 $\theta$ 蕴含 $\varphi\wedge\psi$，每个满足 $\varphi$ 的 $\vec x$ 有一个满足 $\theta$ 的 $\vec y$，且该 $\vec y$ 唯一。态射按可证等价取商。与由 $\eta(\vec y,\vec z)$ 给出的态射复合时，用 $\exists\vec y\,(\theta\wedge\eta)$ 消去中间变量。函数式条件保证这个见证唯一。

**外部输入定理 44.3.** 对任意有限极限理论 $T$，语法范畴 $\mathcal C_T^{\operatorname{syn}}$ 有有限极限，并且 $T$ 在任意有限极限范畴 $\mathcal E$ 中的模型自然等价于保持有限极限的函子

$$
\operatorname{Lex}(\mathcal C_T^{\operatorname{syn}},\mathcal E).
$$

[Caramello，《Topos-theoretic preliminaries》，定理 6.3(i)、6.10](https://preprints.ihes.fr/storage/ToposTheoreticPreliminariesOliviaCaramelloRev.pdf)。

**命题 44.4.** 若 $T$ 是只有一个 sort、没有额外运算或方程的空有限积理论，其有限积语法范畴等价于有限集范畴的对偶骨架。

**证明.** 唯一 sort 记为 $A$；上下文只记录有限个 $A$-变量。上下文 $n$ 可视为有限集合 $\{1,\dots,n\}$。从 $n$ 到 $m$ 的项代换给出 $m$ 个由 $n$ 个变量选出的投影，因此等价于函数 $m\to n$。故语法范畴的 Hom 为

$$
\mathcal C_T^{\operatorname{syn}}(n,m)\cong\mathbf{FinSet}(m,n),
$$

这正是有限集范畴的对偶。$\square$

## 44.2 Regular 与 coherent 语法范畴

**定义 44.5.** Regular 公式从原子公式出发，用有限合取及存在量词生成。此处存在量化可以有多个见证。Regular 语法范畴仍以函数式关系为态射，在同一上下文内用可证蕴含给子对象排序。

**定义 44.6.** Coherent 逻辑在 regular 逻辑上加入有限析取，包括表示 $\bot$ 的空析取。Coherent category 是每个子对象偏序有有限并且拉回保持这些并的 regular category。

**命题 44.7.** Coherent category 中，有限析取由子对象有限并解释。

**证明.** 对同一对象 $X$ 上公式 $\varphi,\psi$ 的解释为子对象 $U,V\hookrightarrow X$。Coherent category 中 $\operatorname{Sub}(X)$ 有有限并，定义

$$
\llbracket\varphi\vee\psi\rrbracket=U\vee V.
$$

Pullback 保持有限并保证该解释与替换相容；有限并的泛性质保证它满足析取消去的序关系条件。$\square$

## 44.3 分类 Topos

**定义 44.8.** 沿用定义 41.23 的几何理论，固定一个宇宙，其中签名、公式中析取的指标集及公理族都是小的。Grothendieck topos $\mathcal E_T$ 称为几何理论 $T$ 的分类 topos，若对任意 Grothendieck topos $\mathcal F$ 有等价

$$
\operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq \operatorname{Mod}_T(\mathcal F),
$$

其中左侧的箭头是逆像函子之间的自然变换，右侧的箭头是 $\mathcal F$ 内的模型同态。这些等价对 $\mathcal F$ 伪自然，沿几何态射的重索引由逆像拉回模型给出。

**命题 44.9.** 分类 topos 若存在，则在等价意义下唯一。

**证明.** 若 $\mathcal E_T$ 与 $\mathcal E'_T$ 都分类 $T$，则对所有 $\mathcal F$ 有自然等价

$$
\operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq
\operatorname{Mod}_T(\mathcal F)\simeq
\operatorname{Geom}(\mathcal F,\mathcal E'_T).
$$

记合成等价为 $\Phi$，取伪自然拟逆 $\Psi$。在 $\mathcal F=\mathcal E_T$ 处应用 $\Phi$ 于恒等态射，得 $f:\mathcal E_T\to\mathcal E'_T$。在 $\mathcal F=\mathcal E'_T$ 处应用 $\Psi$ 于恒等态射，得 $g:\mathcal E'_T\to\mathcal E_T$。沿 $g$ 的重索引相容性给出 $\Phi_{\mathcal E'_T}(g)\cong f g$，而 $\Phi\Psi$ 的拟逆等价把左边识别为 $\operatorname{id}_{\mathcal E'_T}$。沿 $f$ 对 $\Psi$ 作同样的预合成计算，得到 $\Psi_{\mathcal E_T}(f)\cong g f\cong\operatorname{id}_{\mathcal E_T}$。这两份可逆自然变换给出几何态射的等价。$\square$

**外部输入定理 44.10.** 每个小几何理论 $T$ 都有分类 Grothendieck topos，可取其几何语法站点的层范畴。语法范畴取几何公式及其可证函数式关系。给定到 $\{\vec x\mid\varphi\}$ 的小族态射，若各箭头由 $\theta_i(\vec y_i,\vec x)$ 表示，这一族生成覆盖筛的条件是 $T$ 证明

$$
\varphi\ \vdash_{\vec x}\ \bigvee_i\exists\vec y_i\,\theta_i(\vec y_i,\vec x).
$$

对 coherent 理论也可以改用 coherent 语法范畴，取满足同一条件的有限族生成的拓扑。这里使用相应语法范畴的小代表，几何公式可按可证等价化成 regular 公式的析取。[Caramello，《Topos-theoretic preliminaries》，定义 6.1、6.7 与定理 7.8(iv)–(v)](https://preprints.ihes.fr/storage/ToposTheoreticPreliminariesOliviaCaramelloRev.pdf)。

例如，章首理论中这两个单态射 $\{x\mid P(x)\}\hookrightarrow\{x\mid\top\}$ 与 $\{x\mid Q(x)\}\hookrightarrow\{x\mid\top\}$ 构成覆盖族。第一条箭头的图是 $P(y)\wedge(y=x)$，其像公式 $\exists y\,(P(y)\wedge y=x)$ 等价于 $P(x)$。对 $Q$ 作同样计算，覆盖条件正是该公理。

## 44.4 模型、泛模型与保守性

**定义 44.11.** 分类 topos $\mathcal E_T$ 中对应恒等几何态射

$$
\operatorname{id}_{\mathcal E_T}:\mathcal E_T\to\mathcal E_T
$$

的模型称为 $T$ 的泛模型，记作 $U_T$。

**命题 44.12.** 任意 $\mathcal F$ 中的 $T$-模型 $M$ 都同构于沿某个几何态射 $f:\mathcal F\to\mathcal E_T$ 拉回的泛模型。给定识别 $f^*U_T\cong M$ 后，$f$ 在保持该识别的唯一同构意义下唯一。

**证明.** 分类性质给出自然等价

$$
\operatorname{Geom}(\mathcal F,\mathcal E_T)\simeq\operatorname{Mod}_T(\mathcal F).
$$

本质满性给出表示 $M$ 的几何态射。自然性说明分类等价把 $f$ 送到 $f^*U_T$，全忠实性给出保持所选模型同构的唯一同构。$\square$

## 44.5 Tripos 与谓词纤维化

**定义 44.13.** 本节采用有限极限基底上的 tripos。它是反变函子

$$
P:\mathcal C^{op}\to\mathbf{Heyt}
$$

其中 $\mathcal C$ 有有限极限，$\mathbf{Heyt}$ 是 Heyting 代数及其同态组成的范畴。重索引 $f^*$ 有左右伴随 $\exists_f\dashv f^*\dashv\forall_f$，两量词满足拉回的 Beck–Chevalley 条件。还要求有弱幂对象：对每个 $X$ 有对象 $P_X$ 与谓词 $\varepsilon_X\in P(X\times P_X)$，使每个 $\varphi\in P(X\times A)$ 都可沿某个 $\operatorname{id}_X\times \chi$ 拉回 $\varepsilon_X$ 得到，其中 $\chi:A\to P_X$。在 $X=1$ 时得到下一条的泛谓词。

**定义 44.14.** 泛谓词（generic predicate）是对象 $\Omega\in\mathcal C$ 上的谓词 $\mathsf{tr}\in P(\Omega)$，使任意 $A$ 上任意谓词 $\varphi\in P(A)$ 都等于 $\chi_\varphi^*\mathsf{tr}$，其中 $\chi_\varphi:A\to\Omega$ 只要求存在。若 $\mathsf{tr}$ 是 $P(\Omega)$ 的顶元，则每次重索引只会得到相应纤维的顶元。

**命题 44.15.** Elementary topos 的子对象纤维化给出 tripos 的基本例子。

**证明.** 设 $\mathcal E$ 为 elementary topos。取

$$
P(X)=\operatorname{Sub}_{\mathcal E}(X).
$$

对 $X$ 取 $P_X=\Omega^X$，沿评价 $X\times\Omega^X\to\Omega$ 拉回真值单态 $1\hookrightarrow\Omega$ 得到 $\varepsilon_X$。若 $\varphi$ 的分类映射为 $X\times A\to\Omega$，转置即得所需的 $A\to\Omega^X$。

由定理 41.9，elementary topos 是 regular 且局部 Cartesian closed。存在量词及其 Beck–Chevalley 见命题 41.5。右伴随 $\Pi_f$ 保持终对象和单态射，故限制为子对象上的 $\forall_f$。在命题 41.5 的拉回方块中，沿两条路径得到 $f^*\Sigma_v\cong\Sigma_u f'^*$，两边都将 $T\to Y'$ 送到 $X\times_Y T\to X$。取右伴随得 $v^*\Pi_f\cong\Pi_{f'}u^*$，所以全称量词也满足 Beck–Chevalley。

拉回保持有限交，并保持余积和像所给的有限并。对子对象 $m:U\hookrightarrow X$，$U\Rightarrow V=\forall_m(m^*V)$，故全称量词的 Beck–Chevalley 也给出蕴含在拉回下的稳定性。$\square$

## 44.6 Tripos-to-topos

**外部输入定理 44.16（Tripos-to-topos）.** 对定义 44.13 的 tripos $P:\mathcal C^{op}\to\mathbf{Heyt}$，其 partial equivalence relations 及功能性关系的等价类组成 elementary topos $\mathcal E_P$。[Frey，《A Universal Characterisation of the Tripos-to-Topos Construction》，定理 3.2](https://www2.mathematik.tu-darmstadt.de/~streicher/THESES/frey.pdf)。

**命题 44.17.** 若 tripos 来自 topos 的子对象纤维化，则 tripos-to-topos 构造恢复原 topos 至等价。

**证明.** 内部部分等价关系 $R$ 在支撑子对象 $R(x,x)$ 上成为等价关系，由 topos 的正合性可取有效商。将功能性关系沿两个支撑到各自商的投影取像，所得关系在商对象上全值且单值，因而是唯一态射的图。反过来，沿商映射拉回该图得到原来的饱和关系，故商函子全忠实。任意对象取对角关系即为自身的商，故此函子也本质满。$\square$

**命题 44.18.** 若几何 sequents 在泛模型 $U_T$ 中成立，则它们在任意 Grothendieck topos 值 $T$-模型中成立。

**证明.** 由命题 44.12，任意模型 $M$ 都同构于某个几何态射 $f:\mathcal F\to\mathcal E_T$ 的逆像 $f^*U_T$。命题 41.24 说明 $f^*$ 保持相继式的有效性，故该相继式在 $M$ 中成立。$\square$

## 44.7 理论、模型与泛模型

命题 44.17 从内部关系取有效商，定理 44.10 从语法覆盖取层。下一章将用关系复合刻画前一种商所需的 regular 与 exact 结构。

## 练习

[查看本章题解](SOLUTIONS.md#第四十四章)

<div data-mb-exercise="ct-44-1">

**练习 44.1.** 定义有限极限理论的语法范畴。

</div>

<div data-mb-exercise="ct-44-2">

**练习 44.2.** 说明空有限积理论的语法范畴为何与有限集对偶相关。

</div>

<div data-mb-exercise="ct-44-3">

**练习 44.3.** 定义 regular 逻辑。

</div>

<div data-mb-exercise="ct-44-4">

**练习 44.4.** 定义 coherent category。

</div>

<div data-mb-exercise="ct-44-5">

**练习 44.5.** 在 $\mathbf{Set}$ 中取 $X=\{a,b,c,d\}$、$P=\{a,b\}$、$Q=\{b,c\}$。求 $P\vee Q$，并判断 $P,Q$ 的包含映射是否覆盖 $X$。沿包含 $i:\{b,d\}\hookrightarrow X$ 拉回，比较 $i^*(P\vee Q)$ 与 $i^*P\vee i^*Q$。

</div>

<div data-mb-exercise="ct-44-6">

**练习 44.6.** 定义分类 topos。

</div>

<div data-mb-exercise="ct-44-7">

**练习 44.7.** 证明分类 topos 的唯一性。

</div>

<div data-mb-exercise="ct-44-8">

**练习 44.8.** 定义泛模型。

</div>

<div data-mb-exercise="ct-44-9">

**练习 44.9.** 说明任意模型如何由泛模型拉回。

</div>

<div data-mb-exercise="ct-44-10">

**练习 44.10.** 定义 tripos。

</div>

<div data-mb-exercise="ct-44-11">

**练习 44.11.** 定义 generic predicate。

</div>

<div data-mb-exercise="ct-44-12">

**练习 44.12.** 说明 topos 的子对象纤维化为何给出 tripos。

</div>

<div data-mb-exercise="ct-44-13">

**练习 44.13.** 陈述 tripos-to-topos 构造。

</div>

<div data-mb-exercise="ct-44-14">

**练习 44.14.** 解释 tripos-to-topos 如何恢复来自 topos 的 tripos。

</div>

<div data-mb-exercise="ct-44-15">

**练习 44.15.** 证明泛模型中成立的几何 sequent 在所有 topos 值模型中成立。

</div>
