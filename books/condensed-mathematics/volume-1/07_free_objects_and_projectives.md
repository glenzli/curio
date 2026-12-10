# 第七章：自由对象与投射生成元

第六章已经证明，对极不连通空间 $E$，取值函子 $A\mapsto A(E)$ 保持短正合列。
要把这一观察纳入同调代数，需要找出表示该函子的凝聚阿贝尔群。自由对象的伴随性与
Yoneda 引理给出答案：$\mathbb Z[\underline E]$ 满足
$\operatorname{Hom}(\mathbb Z[\underline E],A)\cong A(E)$，于是取值正合恰好
等价于它的投射性。

要给任意凝聚阿贝尔群构造投射分解，先把它在各个极不连通测试对象上的截面
变成线性生成映射，再对这些映射的直和取核。第 7.6 节将这一过程写成微分的定义。

## 7.1 自由阿贝尔群函子

普通集合范畴中，有自由阿贝尔群函子

$$
\mathbb Z[-]:\mathbf{Set}\to\mathbf{Ab},
$$

它左伴随于忘却函子

$$
U:\mathbf{Ab}\to\mathbf{Set}.
$$

也就是说，对集合 $X$ 和阿贝尔群 $A$，有自然双射

$$
\operatorname{Hom}_{\mathbf{Ab}}(\mathbb Z[X],A)
\cong
\operatorname{Hom}_{\mathbf{Set}}(X,U(A)).
$$

凝聚阿贝尔群中的自由对象是这个伴随的 sheaf 版本。

## 7.2 构造自由凝聚阿贝尔群

设 $X\in\mathbf{CondSet}$。先定义预层

$$
P_X:\mathbf{CHaus}^{\operatorname{op}}\to\mathbf{Ab}
$$

为

$$
P_X(S)=\mathbb Z[X(S)].
$$

沿 $g:S'\to S$ 的限制把基元 $[x]$ 送到 $[g^*x]$，再作整数线性延拓。
即使 $X$ 是层，$P_X$ 也可能只是预层。例如 $X=\underline *$ 时，所有取值
都为 $\mathbb Z$。特别地，空空间上的非零取值违背了层的空覆盖条件。

**定义 7.1.** 由凝聚集合 $X$ 生成的自由凝聚阿贝尔群定义为 $P_X$ 的 sheafification：

$$
\mathbb Z[X]=a(P_X),
$$

其中

$$
a:\operatorname{PSh}(\mathbf{CHaus};\mathbf{Ab})
\to
\mathbf{CondAb}
$$

是 sheafification 函子。

**命题 7.2.** 函子

$$
\mathbb Z[-]:\mathbf{CondSet}\to\mathbf{CondAb}
$$

左伴随于忘却函子

$$
U:\mathbf{CondAb}\to\mathbf{CondSet}.
$$

也就是说，有自然双射

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[X],A)
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(X,U(A)).
$$

**证明.** 由 sheafification 的泛性质，

$$
\operatorname{Hom}_{\mathbf{CondAb}}(a(P_X),A)
\cong
\operatorname{Hom}_{\operatorname{PSh}(\mathbf{CHaus};\mathbf{Ab})}(P_X,A).
$$

右侧的态射由每个测试对象上生成元 $[x]$ 的像确定。若这些像与限制相容，
沿限制交换的等式便在生成元上成立，于是在线性延拓后仍成立。故右侧等价于给出自然变换

$$
X\to U(A).
$$

即

$$
\operatorname{Hom}_{\mathbf{CondSet}}(X,U(A)).
$$

自然性由各层伴随和 sheafification 泛性质给出。证毕。

## 7.3 可表对象生成的自由对象

设 $S\in\mathbf{CHaus}$，记 $\underline S=h_S$。由 Yoneda 引理和命题 7.2，有：

**命题 7.3.** 对任意 $A\in\mathbf{CondAb}$，有自然同构

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)
\cong
A(S).
$$

**证明.**

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline S],A)
\cong
\operatorname{Hom}_{\mathbf{CondSet}}(\underline S,U(A))
\cong
U(A)(S)
=A(S),
$$

其中第二个同构是 Yoneda 引理。证毕。

这个同构把线性态射送到它在 $S$ 上对生成元 $[\operatorname{id}_S]$ 的取值，
所以保持加法。构造这类线性态射时，可以先粘合局部截面。

### 奇偶支覆盖的线性截面

**例 7.3A。** 取[第六章开头](06_extremally_disconnected_spaces.md)的奇偶支覆盖，
写 $P=S_{\rm e}\sqcup S_{\rm o}$、$q:P\to S$。两支在 $S$ 中共享
$\infty$，在 $P$ 中分别有点 $\infty_{\rm e},\infty_{\rm o}$。
第六章已证明 $q$ 没有连续截面。下面构造 $\mathbb Z[\underline q]$ 的线性截面。

为简洁记 $F(T)=\mathbb Z[\underline T]$。两支进入 $P$ 的包含
$j_{\rm e},j_{\rm o}$ 各给一个 Dirac 截面 $[j_{\rm e}]\in F(P)(S_{\rm e})$、
$[j_{\rm o}]\in F(P)(S_{\rm o})$。记 $\delta_{\rm e},\delta_{\rm o}$ 为
$F(P)(*)$ 中两个极限点的 Dirac 元素。以下式中的 $\delta$ 表示从单点拉回的常截面。

$$
\begin{aligned}
a_{\rm e}&=[j_{\rm e}]-\delta_{\rm e}+\delta_{\rm o},\\
a_{\rm o}&=[j_{\rm o}].
\end{aligned}
$$

两个截面在交叠 $\{\infty\}$ 上的值均为 $\delta_{\rm o}$，所以粘合成
$a\in F(P)(S)$。命题 7.3 把 $a$ 对应为 $s:F(S)\to F(P)$。应用
$F(q)$ 时，两个极限点的差抵消，$F(q)(a)$ 在各支上的限制就是相应的
Dirac 截面。故 $F(q)(a)$ 是 $\operatorname{id}_S$ 的 Dirac 截面，即
$F(q)\circ s=\operatorname{id}_{F(S)}$。

这里算的是一个指定满射的截面。判断 $F(S)$ 投射，还要对任意满射验证提升。
下一节用取值正合性对极不连通的参数空间做到这一点。

## 7.4 极不连通空间给出投射对象

**定义 7.4.** 阿贝尔范畴 $\mathcal A$ 中对象 $P$ 称为投射对象，如果函子

$$
\operatorname{Hom}_{\mathcal A}(P,-):\mathcal A\to\mathbf{Ab}
$$

是正合函子。

**定理 7.5.** 若 $E$ 是极不连通紧 Hausdorff 空间，则

$$
\mathbb Z[\underline E]
$$

是 $\mathbf{CondAb}$ 中的投射对象。

**证明.** 由命题 7.3，

$$
\operatorname{Hom}_{\mathbf{CondAb}}(\mathbb Z[\underline E],-)
\cong
\operatorname{ev}_E.
$$

第六章定理 6.11 已证明 $\operatorname{ev}_E$ 是正合函子。因此 $\mathbb Z[\underline E]$ 投射。证毕。

## 7.5 足够多的投射对象

**定义 7.6.** 阿贝尔范畴 $\mathcal A$ 有足够多的投射对象，如果对任意对象 $A\in\mathcal A$，存在投射对象 $P$ 和满射

$$
P\to A.
$$

**定理 7.7.** $\mathbf{CondAb}$ 有足够多的投射对象。更具体地，每个 $A\in\mathbf{CondAb}$ 都存在形如

$$
\bigoplus_{\alpha}\mathbb Z[\underline{E_\alpha}]
\to A
$$

的满射，其中每个 $E_\alpha$ 都是极不连通紧 Hausdorff 空间。

**证明.** 对所有二元组 $(E,a)$ 取直和，其中 $E$ 遍历一个代表集合中的极不连通紧 Hausdorff 空间，$a\in A(E)$。由 $a\in A(E)$ 和命题 7.3，对应一个态射

$$
\mathbb Z[\underline E]\to A.
$$

把这些态射相加，得到

$$
\Phi:\bigoplus_{(E,a)}\mathbb Z[\underline E]\to A.
$$

需要证明 $\Phi$ 是满射。按 sheaf 满射的局部判据，取任意 $S\in\mathbf{CHaus}$ 与 $b\in A(S)$。由定理 6.9，存在极不连通覆盖 $q:E\to S$。限制得到

$$
q^*b\in A(E).
$$

可先用同构把 $E$ 换成所选骨架的代表。于是直和中有标记为 $(E,q^*b)$ 的一项，
该项的 $[\operatorname{id}_E]$ 给出一个映到 $q^*b$ 的截面。局部提升判据说明
$\Phi$ 是满射。直和的 Hom 是各项 Hom 的乘积，而 $\mathbf{Ab}$ 中乘积保持满射，
故这个直和也是投射对象。证毕。

**注 7.8.** 直和的指标是 $\coprod_E A(E)$，其中 $E$ 取自 $\mathbf{ED}_\kappa$
的选定骨架。由命题 A.4，骨架的对象集是 $\mathcal U$-小集，故上述不交并仍是
$\mathcal U$-小集。

**推论 7.9（紧投射生成元）.** $\mathbb Z[\underline E]$ 对 $E\in\mathbf{ED}_\kappa$
构成一族紧投射生成元。这里紧性指 $\operatorname{Hom}(\mathbb Z[\underline E],-)$
保持小滤过余极限。

**证明.** 定理 7.5 与定理 7.7 已给出投射性及生成性。由附录 B，凝聚阿贝尔群等价于
$\mathbf{ED}_\kappa$ 上把有限不交并送到乘积的阿贝尔群值预层。有限乘积在
$\mathbf{Ab}$ 中也是有限直和，因而与小余极限交换。因此在每个极不连通测试对象上
计算的小余极限仍满足推论 B.3 的 sheaf 条件，给出凝聚阿贝尔群的余极限。
于是取值 $\operatorname{ev}_E$ 保持小滤过余极限，由命题 7.3 得紧性。证毕。

## 7.6 投射分解

定理 7.7 允许对任意凝聚阿贝尔群 $A$ 构造投射分解。先取满射

$$
P_0\to A,
$$

令 $K_1=\ker(P_0\to A)$。再取满射

$$
P_1\to K_1.
$$

把 $P_1\to K_1$ 与 $K_1\hookrightarrow P_0$ 复合给出微分 $d_1$。记增广
$P_0\to A$ 为 $d_0$。递归地把满射 $P_n\to K_n=\ker d_{n-1}$
与核的包含复合，得到 $d_n:P_n\to P_{n-1}$，因而
$d_{n-1}d_n=0$ 且 $\operatorname{im}d_n=\ker d_{n-1}$。这给出正合增广链复形

$$
\cdots\to P_2\to P_1\to P_0\to A\to 0,
$$

其中每个 $P_i$ 是投射对象。

以后计算同调时，$P_\bullet$ 只含次数 $n\ge0$ 的投射项。增广 $P_0\to A$
给出 $H_0(P_\bullet)\cong A$，正次同调全为零。这是第八章定义 $\operatorname{Ext}$
所用的分解。

## 7.7 取值函子的表示对象

自由凝聚阿贝尔群把 Yoneda 取值公式提升为

$$
\operatorname{Hom}(\mathbb Z[\underline S],A)\cong A(S).
$$

当 $S=E$ 极不连通时，右侧正合，故 $\mathbb Z[\underline E]$ 投射；极不连通覆盖
又使这些对象的直和能够满射到任意 $A$。反复覆盖核便得到投射分解。第八章因而可以
在不假设逐点余核的前提下，用这些表示对象检测正合性并定义
$\operatorname{Ext}$。

## 练习

[查看本章解答](SOLUTIONS.md#第七章)

<div data-mb-exercise="v1-7-1">

**练习 7.1.** 证明命题 7.2 中自然双射的两个方向，并检查它们互逆。

</div>

<div data-mb-exercise="v1-7-2">

**练习 7.2.** 设 $E$ 极不连通。用定理 6.11 直接证明 $\mathbb Z[\underline E]$ 投射。

</div>

<div data-mb-exercise="v1-7-3">

**练习 7.3.** 在定理 7.7 的证明中，详细写出为什么局部提升意味着 $\Phi$ 是 sheaf 意义下的满射。

</div>

<div data-mb-exercise="v1-7-4">

**练习 7.4.** 证明阿贝尔范畴中一个小投射对象族的直和若存在，则仍是投射对象。
说明怎样把各个直和项上的提升组装成一个提升。

</div>

<div data-mb-exercise="v1-7-5">

**练习 7.5.** 沿用例 7.3A 的记号。令 $i:F(*)\to F(P)$ 把单点生成元送到
$\delta_{\rm e}-\delta_{\rm o}$。用两支在 $\infty$ 处的匹配条件证明
$F(q)$ 是 $i$ 的余核，并构造 $i$ 的左逆。由此计算 $F(q)$ 的核。

</div>
