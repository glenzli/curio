# 附录 Y：Rational descent 的证明模块

第六章使用离散 Huber pair 的 rational Čech 下降。这里证明其范畴论步骤。
相交的 rational 开集对应相容的反射局部化，有限覆盖上的局部化联合保守。
这两项性质允许用有限极限从局部对象恢复全局对象。

## Y.1 Čech nerve

设 $X=\bigcup_{i=1}^nU_i$ 是有限 rational 覆盖。其 Čech nerve 的第 $m$ 层为

$$
U_m=\coprod_{i_0,\ldots,i_m} U_{i_0}\cap\cdots\cap U_{i_m}.
$$

解析模范畴按各分支取乘积，得到余单纯稳定范畴

$$
[m]\longmapsto D(U_m)=\prod_{i_0,\ldots,i_m}D(U_{i_0}\cap\cdots\cap U_{i_m}).
$$

**定义 Y.1（下降范畴）.** 令
$\operatorname{Desc}(U_\bullet)=\operatorname{Tot}D(U_\bullet)$。
其对象由各 $U_i$ 上的对象、交叠上的等价及其全部高阶相容数据组成。

**命题 Y.1a（有限交叠的索引）.** 设 $P$ 是覆盖指标集的所有非空子集按包含
排列的偏序集，且 $U_I=\bigcap_{i\in I}U_i$。限制函子与交叠相容时，有
$\operatorname{Desc}(U_\bullet)\simeq\varprojlim_{I\in P}D(U_I)$。

**证明.** 将每个余单纯次数的乘积展开，totalization 是在下列范畴上的极限。
对象是非空有限指标列 $(i_0,\ldots,i_m)$，态射由保序映射在目标列中选出
源列。投到余单纯次数的函子沿保序映射有唯一的指标列回拉，故逐度取乘积是
沿此投影作右 Kan 延拓。取一列中出现的指标集合得到函子到 $P$。给定 $I\in P$，映入
$I$ 的列恰是所有指标均属于 $I$ 的列。任选 $i\in I$，在列首加上 $i$
得到一个自函子。原列包含于新列的尾部，单列 $(i)$ 包含于新列的首位，
分别给出从恒等函子和从常值函子到该自函子的自然变换。该逗号范畴的 nerve
因而可缩。由余初性判据，沿取指标集合的函子限制图表后，极限保持不变。证毕。

## Y.2 全忠实的形式判别

**命题 Y.2（mapping space 下降）.** 若对任意 $M,N\in D(X)$，自然映射

$$
\operatorname{Map}_{D(X)}(M,N)
\longrightarrow
\operatorname{Tot}\operatorname{Map}_{D(U_\bullet)}(M|_{U_\bullet},N|_{U_\bullet})
$$

为等价，则限制函子 $D(X)\to\operatorname{Desc}(U_\bullet)$ 全忠实。

**证明.** 极限范畴中相容对象之间的映射空间，是各分量映射空间的极限。
上式于是逐对检验限制函子的全忠实性。证毕。

## Y.3 本质满的形式判别

**命题 Y.3（对象粘合）.** 若任意相容的局部对象族
$(M_i,\varphi_{ij},\varphi_{ijk},\ldots)$ 都来自某个 $M\in D(X)$，则
限制函子本质满。

**证明.** 相容族是下降范畴的对象，故该条件说明每个对象都在限制函子的本质像中。
证毕。

## Y.4 相容局部化的有限下降

**命题 Y.4（有限交叠粘合）.** 设 $\mathcal C$ 是稳定 $\infty$-范畴，
对每个 $I\in P$ 给定满稳定子范畴 $\mathcal C_I$，其包含有正合左伴随。
把各左伴随后接包含得到 $\mathcal C$ 的局部化自函子 $L_I$。假设

1. $\mathcal C_{I\cup J}=\mathcal C_I\cap\mathcal C_J$，并且有与局部化
   单位相容的 $L_IL_J\simeq L_{I\cup J}$。
2. 若 $L_{\{i\}}M\simeq 0$ 对每个覆盖指标 $i$ 成立，则 $M\simeq0$。

对 $I\subset J$，以 $L_J|_{\mathcal C_I}$ 为限制函子。则

$$
\Phi:\mathcal C\longrightarrow \varprojlim_{I\in P}\mathcal C_I,\qquad
M\longmapsto(L_I M)_{I\in P}
$$

是等价。

**证明.** 取相容族 $(M_I)_{I\in P}$，其中对 $I\subset J$ 给定相容的
等价 $L_JM_I\simeq M_J$。由伴随得到 $\mathcal C$ 中的相容箭头
$M_I\to M_J$。令 $\Psi((M_I))=\varprojlim_I M_I$ 为 $\mathcal C$
中的有限极限。固定 $i$。由正合性和假设 1，

$$
L_{\{i\}}\Psi((M_I))\simeq
\varprojlim_{I\in P}L_{\{i\}}M_I
\simeq \varprojlim_{I\in P}M_{I\cup\{i\}}
\simeq M_{\{i\}}.
$$

中间一步用 $L_IM_I\simeq M_I$。最后一步可以先限制到包含 $i$ 的指标子集。
图表把从任意 $I$ 到 $I\cup\{i\}$ 的箭头映为恒等，因而在这两个偏序上
取锥等价。包含 $i$ 的子偏序有初始对象 $\{i\}$。

由极限投影诱导的 $\Phi\Psi((M_I))\to(M_I)$ 在每个单指标分量为等价。
其他分量由这些分量再局部化得到，所以整个比较为等价。对
$M\to\Psi\Phi M$ 作同样计算，该箭头局部化后在每个单指标分量为等价。
正合性使该箭头纤维的每个局部化为零，假设 2 使纤维在 $\mathcal C$ 中为零。
证毕。

## Y.5 Rational 局部化的几何输入

**输入定理 Y.5（Scholze）.** 固定离散 Huber pair $(A,A^+)$，令
$X=\operatorname{Spa}(A,A^+)$。对 rational 开集 $U$，忘却函子
$D(U)\to D((A,A^+)^\square)$ 全忠实，解析换底是它的正合左伴随。
对 $U,V$，交集对应局部子范畴的交与相互交换的两次局部化。
若有限个 $U_i$ 覆盖 $X$，这些局部化共同检测零对象。

**来源与边界.** 见 S26 Propositions 10.1–10.2 和 Lemma 10.3。
联合检测零对象用到 S26 Lemma 10.4 的 rational 覆盖加细。命题 Y.4 给出
S26 Proposition 10.5 的有限覆盖论证。RC26 Theorem 5.6.8 给出 light 口径下
的相应范畴下降。

## Y.6 下降的后果

**定理 Y.6（离散 Huber pair 的 rational 下降）.** 在 Y.5 的设定下，解析模对象
可沿有限 rational 覆盖粘合，态射空间满足 Y.2 中的 totalization 公式，零对象可以
用局部限制检测。若 $M|_{U_I}$ 在每个有限交叠上都紧，则 $M$ 紧。解析张量积
与限制相容。

**证明.** 局部化相容性和联合保守性给出命题 Y.4 的两项假设，故命题 Y.4
与 Y.1a 给出下降等价。零对象检测是 Y.5 的断言。对紧性，限制保持余极限，
而从 $M$ 出发的映射空间是各交叠上的对应映射空间的有限极限。滤过余极限
与空间的有限极限交换，故 $\operatorname{Map}(M,-)$ 保持滤过余极限。
张量相容性来自解析换底的对称幺半性。证毕。

## 练习

1. 对二开覆盖写出 $\operatorname{Desc}(U_\bullet)$ 的对象数据。
2. 证明 Y.2。
3. 用命题 Y.4 计算二开覆盖情形下由相容族粘合所得的全局对象，并指出联合检测
   零对象用在哪一步。
4. 解释 rational descent 与普通 sheaf descent 的差别。

