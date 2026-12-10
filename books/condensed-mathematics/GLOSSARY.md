# 术语索引

作者：Dr. Stochastic Parrot

## A

**acyclic covering**

相对于层 $\mathcal F$，若一个开覆盖的每个非空有限交都满足
$H^q(U_{i_0}\cap\cdots\cap U_{i_r},\mathcal F)=0$（$q>0$），就可用该覆盖的
Čech 复形计算 $\mathcal F$ 的上同调。[Čech 到导出上同调](volume-3/I_cech_hypercohomology_and_spectral_sequences.md)

**analytic ring**

凝聚环 $A$ 连同指定测度对象 $\mathcal M[S]$ 和 Dirac 映射。
解析公理要求对各项为测度对象直和的非负同调复形，沿 Dirac 映射比较的内部导出 Hom
是等价。完备模和导出解析张量的构造使用这一公理。
[解析环公理](volume-2/03_analytic_rings_formal_conditions.md#32-analytic-公理)

**analyticization**

从普通 $A$-模导出范畴到完备模范畴 $D(A,\mathcal M)$ 的反射局部化。
[解析化函子](volume-2/04_analyticization_and_bousfield_localization.md)

## B

**Bousfield localization**

指定一族态射并将其倒置所得的局部化。在稳定版本中，可用映射谱对这些态射的
余纤维取正交来刻画局部对象。被局部化函子送到零的对象组成其核。
[稳定局部化](volume-2/C_bousfield_localization_formalism.md)

## C

**Cartan A/B**

设 $X$ 为 Stein 空间，$\mathcal F$ 是相干解析层。定理 A 给出全局截面的芽生成
每一个茎。定理 B 给出 $H^q(X,\mathcal F)=0$（$q>0$）。
[Stein 空间与 Cartan 定理](volume-3/V_stein_cartan_and_coherent_sheaf_tools.md)

**Čech nerve**

由覆盖 $U\to X$ 产生的单纯对象，其第 $n$ 层为 $(n+1)$ 重纤维积
$U^{\times_X(n+1)}$。对覆盖族则枚举各层的下标元组，允许重复下标。
[Čech nerve 与 totalization](volume-2/G_cech_descent_and_totalization.md)

**coherent sheaf**

局部有限生成且有限秩自由模到它的局部态射具有局部有限生成的核。在相干环层上，
局部有限表示已保证这一核条件。复空间的结构层相干性来自 Oka 定理。
[相干层与局部分解](volume-3/02_coherent_sheaves_and_derived_categories.md) · [Stacks Project，Lemma 17.12.2](https://stacks.math.columbia.edu/tag/01BW)

**compact Hausdorff site**

对象为固定大小约定内的紧 Hausdorff 空间，覆盖由有限联合满射族给出。
[紧 Hausdorff 测试站点](volume-1/02_compact_hausdorff_and_profinite.md)

**condensed set**

紧 Hausdorff 测试站点上的集合值层，也可由同一大小约定下的 profinite 或
极不连通测试站点描述。[凝聚集合](volume-1/03_condensed_sets.md) · [站点比较](volume-1/05_comparison_of_test_sites.md)

**condensed abelian group**

紧 Hausdorff 测试站点上的阿贝尔群值层。
[凝聚阿贝尔群](volume-1/04_condensed_abelian_groups.md)

## D

**Dirac-to-measure cone**

自由模 $A[\underline S]\to\mathcal M[S]$ 的导出余纤维。对它取正交可检测
Dirac 延拓性质。[Dirac 余纤维判别](volume-2/03_analytic_rings_formal_conditions.md)

**Dolbeault complex**

复流形上带全纯向量丛系数的光滑 $(0,q)$-形式与微分 $\bar\partial$ 组成的复形。
它解消全纯截面层，在仿紧流形上可用全局形式计算上同调。处理一般相干层时，
在所用解消上作相应的导出计算。[Dolbeault 复形](volume-3/03_dolbeault_complexes_and_liquid_modules.md)

**dualizing complex**

在 Grothendieck–Serre 对偶中代表对偶化函子的复形。在光滑纯 $n$ 维情形，
常用归一化为 $\omega_X[n]$。奇异空间上的对偶应指定所用的对偶化复形。
[对偶化复形](volume-3/AD_dualizing_complex_and_general_serre_duality.md)

## E

**extremally disconnected space**

每个开集的闭包都开。在紧 Hausdorff 空间中，这个性质等价于关于满射投射。
[极不连通空间与提升](volume-1/06_extremally_disconnected_spaces.md)

## F

**fine sheaf**

可用从属于局部有限覆盖的单位分解作层自同态分解的层。在仿紧 Hausdorff 空间上，
细层可作为计算全局截面导出函子的无高阶上同调项。
[细层与 Dolbeault 解消](volume-3/N_fine_sheaves_and_dolbeault_resolution_details.md)

**Fréchet-liquid comparison**

经典 Fréchet 空间的凝聚化进入 liquid 范畴。要把这一逐项构造用于复形的上同调，
还要检验相关像与商的拓扑以及参数族的连续提升。
[Fréchet 复形与闭值域](volume-2/P_liquid_frechet_complexes_and_closed_range.md)

## G

**GAGA**

proper 有限型复概形的代数相干层经解析化后，与解析空间上的相干层相比较。
经典 GAGA 给相干层及其上同调的比较，导出版本须说明所用的复形范畴。
[GAGA](volume-3/06_gaga.md)

**Gleason cover**

从极不连通紧 Hausdorff 空间出发的不可约连续满射，即源的任何真闭子集都无法
映满目标。正则开集代数的 Stone 空间给出构造，任意两个这样的覆盖在目标上有
唯一同胚。[不可约性与唯一性](volume-1/J_regular_open_and_gleason_cover_details.md#j4-极不连通性与不可约性) · [Stacks Project，Lemma 5.26.9](https://stacks.math.columbia.edu/tag/090D)

**Grothendieck–Riemann–Roch**

Chern 特征经 Todd 类修正后与适当的 proper 推前相容。书中分别使用代数的
Chow 群版本与复流形的 Hodge 上同调版本，须按各自假设选择。
[Riemann–Roch](volume-3/07_hirzebruch_riemann_roch.md)

## H

**Hodge–Fredholm theorem**

在紧无边界流形上，带度量的椭圆复形以上同调的唯一调和代表给出有限维性。
相应的闭值域和 Green 算子还用于复形的拓扑比较。
[椭圆复形与 Hodge 定理](volume-3/Z_elliptic_complexes_and_hodge_theorem.md)

**hyperdescent**

对每个 hypercover，原对象上的值等价于整条下降图的 totalization。
Čech 下降只检验覆盖给出的 Čech nerve。[谱值 Čech 与超下降](volume-4/08_catalogue_and_open_problems.md#81-从等化子到-hyperdescent)

## L

**liquid vector space**

给定 $0<p\le1$，若每个 profinite $S$ 上的凝聚集合态射 $\underline S\to U(V)$
唯一延拓为凝聚阿贝尔群态射 $\mathcal M_{<p}[S]\to V$，则 $V$ 为 $p$-liquid。
这里 $U$ 忘掉群结构。
这种对象有自然的凝聚实向量空间结构。[Liquid 向量空间](volume-2/05_liquid_vector_spaces.md)

**localizing subcategory**

稳定范畴中对移位、余纤维与小余极限封闭的全子范畴。
[可展示稳定局部化](volume-2/O_presentable_localization_and_exactness.md)

## N

**Nöbeling theorem**

若 $S$ profinite，则连续映到离散整数的函数群 $C(S,\mathbb Z)$ 是自由阿贝尔群。
[Nöbeling 定理的证明模块](volume-1/P_nobeling_proof_modules.md)

## P

**perfect complex**

在导出范畴中局部由有界的有限秩自由模复形表示的对象。
奇异空间上的相干层可以有无界的 Tor 振幅，因此相干性与完美性分别检验。
[完美复形的定义](volume-3/02_coherent_sheaves_and_derived_categories.md) · [奇异闭点的反例](volume-3/AC_grauert_direct_image_and_finiteness.md#ac4-derived-direct-image-形式)

**pro-étale topology**

Bhatt–Scholze 的站点以 $X$ 上 weakly étale 的概形为对象，以 fpqc 覆盖为覆盖。
带仿射过渡态射的 étale 逆极限给局部模型。
[pro-étale 与凝聚站点](volume-4/07_pro_etale_and_condensed.md)

**pyknotic object**

在紧 Hausdorff 空间站点上取值于指定范畴并满足超下降的层。取值为空间时称为
pyknotic space。固定相同的大小约定后，离散空间值情形给出凝聚集合。
[Pyknotic 对象与凝聚同伦](volume-4/E_current_directions_pyknotic_and_homotopy.md)

## R

**regular open algebra**

由 $U=\operatorname{int}\overline U$ 的开集组成的完备 Boolean 代数。
一族正则开集的上确界由先取并、再取闭包内部给出。
[正则开集代数](volume-1/J_regular_open_and_gleason_cover_details.md)

**rational localization**

给定满足有理域条件的分子 $f_i$ 和分母 $g$，以分母非零及 $|f_i|\le |g|$
选取 Huber pair 的有理区域，并构造该区域的坐标。在本书的离散版本中，
底环为 $A[1/g]$，有界子环取 $A^+[f_i/g]$ 在其中
的整闭包。[离散 Huber pair 的有理局部化](volume-2/06_discrete_huber_pairs_and_analytic_rings.md)

## S

**Serre duality**

设 $X$ 是紧光滑 $n$ 维复流形，$\mathcal F$ 是相干层。Serre 对偶把
$H^i(X,\mathcal F)$ 的线性对偶识别为
$\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)$。一般对偶公式中应使用适当的
对偶化复形。[Serre 对偶](volume-3/05_serre_duality.md) · [一般对偶化复形](volume-3/AD_dualizing_complex_and_general_serre_duality.md)

**solid abelian group**

对每个 profinite $S$，从 $\mathbb Z^\square[S]$ 到该凝聚群的态射，经 Dirac
映射限制后，恰好给出 $S$ 上的全部截面。
[Solid 阿贝尔群的定义](volume-1/12_solid_abelian_groups.md)

**solidification**

到 solid 对象满子范畴的反射左伴随。有阿贝尔群版本和导出版本，后者作用在复形上。
[Solid 派生范畴](volume-2/01_solid_derived_categories.md)

**spectra-valued sheaf**

对覆盖的 Čech 图满足 totalization 条件的谱值预层。进一步对所有 hypercover
满足这个条件，得到超完备谱值层。
[谱值下降的两种条件](volume-4/08_catalogue_and_open_problems.md#81-从等化子到-hyperdescent)

**Stein space**

全纯函数分离点，紧集的全纯凸包仍紧，且每点附近可用有限个全局全纯函数作局部嵌入。
[Stein 空间与相干层](volume-3/V_stein_cartan_and_coherent_sheaf_tools.md)

## T

**Todd class**

Riemann–Roch 中修正 Chern 特征与推前之间关系的特征类。
[特征类与 Riemann–Roch](volume-3/P_characteristic_classes_and_riemann_roch_algebra.md)

## W

**Weierstrass division**

收敛幂级数在指定变量上可被 distinguished polynomial 除，余式为该变量的较低次多项式。
[Weierstrass 除法与 Oka 相干性](volume-3/AF_weierstrass_oka_coherence_local_algebra.md)
