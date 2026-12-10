# 附录 G：凝聚谱、pyknotic 接口与同伦方向

本附录证明谱值层范畴的稳定性、Eilenberg–Mac Lane 嵌入和零对象检测。循环群的
映射谱与相对张量在[第八章](08_catalogue_and_open_problems.md)计算。

## G.1 空间值与谱值 sheaf

设 $\mathcal C$ 为固定 universe 下的紧 Hausdorff 站点，$\operatorname{Sp}$ 为谱的
稳定 $\infty$-范畴。层与超完备层分别按 Čech 图与 hypercover 图检验下降，
沿用第八章定义 8.1.1。

**命题 G.2（谱值层的稳定性）。** 谱值层范畴和超完备谱值层范畴都是稳定
$\infty$-范畴。

**证明.** 预 sheaf 范畴

$$
\operatorname{Fun}(\mathcal C^{op},\operatorname{Sp})
$$

逐对象稳定。固定一条 Čech 图或 hypercover 图，取值与 totalization 均保持极限，
所以满足其下降条件的对象对纤维封闭。零谱满足下降，悬挂和环路都是谱的自等价，
因而保持这些极限。相应全子范畴包含零，在环境稳定范畴中对纤维和悬挂封闭，所以
自身稳定。证毕。

## G.2 Eilenberg-Mac Lane 嵌入

阿贝尔群值 sheaf $A$ 是谱值 hypersheaf 范畴 heart 中的 Eilenberg--Mac Lane
对象 $HA$。其 homotopy sheaves 只有 $\pi_0(HA)=A$ 非零。一般不能把它的导出
截面逐对象定义为 $H(A(S))$：若 $S$ 有高阶 sheaf cohomology，则
$R\Gamma(S,HA)$ 还带有负次数 homotopy groups。

**命题 G.3.** $H:\mathbf{CondAb}\to
\operatorname{Shv}^{\wedge}(\mathcal C,\operatorname{Sp})$ 全忠实到 Eilenberg--Mac
Lane 对象。

**证明.** Eilenberg–Mac Lane 对应把凝聚阿贝尔群识别为该 $t$-结构的 heart。
在 heart 上，$\pi_0$ 识别态射与阿贝尔群值层的态射。若 $i>0$，则
$\Sigma^iHA$ 至少是 $i$-connective，而 $HB$ 是 $0$-coconnective，因此
$\pi_i\operatorname{Map}(HA,HB)=[\Sigma^iHA,HB]=0$。映射空间为离散空间，
其点由上述 heart 的态射给出，故 $H$ 全忠实。证毕。

**边界 G.4.** 全忠实性比较的是映射空间。更高 Ext 所对应的负次同伦群在阿贝尔群
的稳定导出范畴计算。第八章的循环群算例直接在 $H\underline{\mathbb Z}$-模中比较
线性映射谱，并用 $\mathrm{Sq}^2$ 给出忘却线性后新增的稳定映射。

## G.3 在站点比较中确定系数

在固定同一站点与 universe 时，命题 G.3 的零次对象与附录 E 的离散 pyknotic
阿贝尔群相对应。几何应用所用的 pro-étale 比较见
[第七章](07_pro_etale_and_condensed.md)。

## G.4 凝聚谱中的 exactness

超完备条件按[第八章定义 8.1.1](08_catalogue_and_open_problems.md)在各 hypercover
上检验全 totalization。

**推论 G.7.** 若超完备谱值层 $E$ 的每个同伦层

$$
\pi_n(E)
$$

为零，则 $E\simeq0$。

**证明.** 由第八章推论 8.1.4，在固定的超完备凝聚站点上只需检测
$E|_{\mathbf{ED}}$。对每个 $P\in\mathbf{ED}$，有
$(\pi_nE)(P)\cong\pi_n(E(P))$，因为该模型的截断逐对象计算。条件给出
$E(P)\simeq0$ 对所有 $P$ 成立，故 $E\simeq0$。证毕。

## G.5 与 solid/analytic 的接口

**外部输入 G.8（凝聚模的幺半局部化）.** 对第二卷采用的解析环 $(A,\mathcal M)$，
完备模范畴是 $D(A)$ 的反射子范畴，完备化给出对称幺半左伴随。完备条件由
$A[\underline S]\to\mathcal M[S]$ 的全局导出 Hom 检测。用第八章命题 8.4.1 写成
对各 Dirac 余纤维的正交条件后，由第二卷的稳定局部化定理可得核的生成描述。
解析环输入见 Scholze《Lectures on Condensed Mathematics》Definition 7.4、
Proposition 7.5。solid 和 $p$-liquid 例分别见 Corollary 6.1 与 Theorem 7.11。

**边界 G.9.** G.8 中的张量在指定凝聚系数环的模范畴取。若另选球谱系数或另给一个
spectral measure theory，需要先指定环、模与测试态射，再验证核的张量理想性以及所用
几何运算的下降条件。

## G.6 形式化优先级

若要把本套讲义迁移到 proof assistant，优先级应为：

1. 集合值 sheaf 与阿贝尔群值 sheaf；
2. Stone/profinite 基础与站点比较；
3. 投射分解、Ext/Tor；
4. 谱值 sheaf 的稳定性；
5. Bousfield localization 抽象定理；
6. solid/analytic 生成 cone 和张量理想输入。

前四项可作为独立形式化项目；后两项依赖更多高阶范畴库。

## 练习

[查看附录 G 解答](SOLUTIONS.md#附录-g)

1. 写出谱值 sheaf 条件与阿贝尔群值 sheaf 等化子条件的差异。
2. 证明谱值 sheaf 范畴对 fiber 封闭。
3. 设 $E$ 是固定测试层级上的超完备凝聚谱。证明若每个同伦层 $\pi_n(E)$
   都为零，则 $E\simeq0$。
4. 按 G.8–G.9 的思路，在谱值层中给一族 Dirac 映射构造幺半局部化时，
   应怎样指定系数与测试映射、构造反射、检验张量下降？
