# 凝聚数学讲义

作者：Glen Li 和 GPT 6.2 Sol

把拓扑空间 $X$ 送到它在紧 Hausdorff 测试空间 $S$ 上的连续映射集合
$\operatorname{Cont}(S,X)$，就能用参数族及其限制研究 $X$。有限联合满射给出粘合规则。
当这些参数族取值于阿贝尔群时，可以在凝聚阿贝尔群范畴中使用正合列、投射分解和
导出张量。进入分析与几何后，还需要指定哪些测度可用于定义完备模。这是 solid 与
liquid 在本书中的共同问题。

## 四卷各自回答的问题

| 分卷 | 正文中的问题 |
| --- | --- |
| [卷一　凝聚数学基础](volume-1/README.md) | 怎样粘合连续参数族？为什么极不连通空间能检测满射、给出投射对象？如何由此计算 Ext 与 Tor？ |
| [卷二　Solid、Analytic 与 Liquid 结构](volume-2/README.md) | 有限 Dirac 组合怎样扩充为测度？哪些模对这些测度完备？如何定义相应的张量、解析换底与局部化？ |
| [卷三　复几何与相干对偶](volume-3/README.md) | 如何计算相干上同调、构造 Serre 配对，并比较代数与解析的结果？这些计算怎样进入 Riemann–Roch？ |
| [卷四　形式化、计算与例子](volume-4/README.md) | 如何亲自算出匹配条件、循环群的导出运算和非 Dirac 测度？改用谱值或 pro-étale 语言时，哪些计算仍适用？ |

## 先修与课程顺序

开读卷一需了解紧 Hausdorff 空间、函子和有限极限。第八章起会用到阿贝尔群的
正合列与复形。卷二的派生范畴和稳定范畴记号在使用处列出。选读卷三需有复流形、
全纯向量丛和层上同调的基础，GAGA、Riemann–Roch 两章还用到概形、相干层与特征类。
选读卷四第七、八章前分别准备 étale 态射和谱。

| 课程单元 | 正文顺序 | 随堂计算 |
| --- | --- | --- |
| 测试空间与凝聚集合 | 卷一序章至第五章 | 从收敛列读出拓扑，用有限覆盖检查匹配族。[初读卷一](volume-1/README.md#正文阅读路线) |
| 投射生成元与导出运算 | 卷一第六至十一章 | 用极不连通测试对象做提升，再用乘法的两项分解计算 Ext 与 Tor。[卷四第三章](volume-4/03_ext_tor_computation_templates.md) |
| 测度、完备模与解析化 | 卷一第十二至十四章，接卷二第一至五章 | 比较普通与 solid 张量，验证一个 Fréchet 参数族能否提升。[卷二阅读路线](volume-2/README.md#阅读路线) |
| 几何与同伦选读 | 非阿基米德几何读卷二第六、七章。复几何按卷三章次阅读。谱值与 pro-étale 可在卷四选读。 | [卷三的射影直线算例](volume-3/README.md#贯穿计算mathbb-p1-上的-mathcal-o-3) · [卷四计算路线](volume-4/README.md#计算与形式化) |

以本目录的书籍清单打开 Markdown Book，可按卷连续阅读，在每道编号正文习题和解答
之间直接跳转。章末也有分卷题解入口，供普通 Markdown 阅读器使用。

## 按问题选读

已有层论背景的读者可从显式层条件进入投射对象，再看离散源的 Ext 公式和单点取值
会丢失扩张类的例子。
[显式层条件](volume-1/03_condensed_sets.md#把覆盖族合成一个满射) ·
[Ext 比较](volume-1/08_exactness_and_first_ext.md#85-与普通阿贝尔群的差异)

- **非阿基米德几何。** 从卷一的整值测度例子进入卷二的 solid 模与解析环，再读
  离散 Huber pair、有理下降和 $f_!$。可在卷四先算一个有理开集，看看改变的是
  底层环还是有界元素子环。[卷二第六章](volume-2/06_discrete_huber_pairs_and_analytic_rings.md) · [卷四第五章](volume-4/05_analytic_ring_examples.md)
- **泛函分析与复几何。** 在卷二先看 Fréchet 空间之间的连续满射如何提升连续
  参数族。到了卷三，用同一提升命题分别处理微分到其像、闭形式到上同调的满射。
  可跟着 $\mathcal O_{\mathbb P^1}(-3)$ 的 Čech 代表构造光滑形式，再计算
  凝聚上同调、对偶配对与 Euler 特征数。
  [Fréchet 参数提升](volume-2/05_liquid_vector_spaces.md#55-exactness-的局部提升边界) · [从 Laurent 代表到凝聚上同调](volume-3/04_finiteness_of_coherent_cohomology.md#从-laurent-代表到凝聚上同调) · [卷三贯穿计算](volume-3/README.md#贯穿计算mathbb-p1-上的-mathcal-o-3)
- **计算与同伦。** 卷四先算有限覆盖与循环凝聚群。进入凝聚谱时，可先算两点到
  一点的覆盖，看看同伦等化子与整个 Čech 图的极限有何差别。凝聚基本群从
  pro-étale 与 pyknotic 的比较进入。[卷四阅读顺序](volume-4/README.md) · [两点覆盖的算例](volume-4/08_catalogue_and_open_problems.md#81-从等化子到-hyperdescent)

## 证明和习题

正文给出基础证明及外部输入的形式推论。Gleason 投射性及不可约覆盖的构造可直接
从卷一的证明查起。Nöbeling、核心解析结构定理和经典复几何的外部输入在使用处注明
假设与来源。定理索引可跳转到所在章或附录，每章的习题与解答可以往返查阅。
[定理索引](THEOREM_INDEX.md) · [外部定理与出处](INPUT_THEOREM_REGISTER.md)

[术语表](GLOSSARY.md) · [四卷习题和附录题解](SOLUTIONS.md) ·
[主线与附录的分工](MAINLINE_ARCHITECTURE.md)
