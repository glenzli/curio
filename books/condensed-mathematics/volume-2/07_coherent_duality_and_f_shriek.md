# 第七章：$f_!$、投影公式与相干对偶

对 proper 映射，普通派生推前已经把纤维上的信息带到底空间；对
$\operatorname{Spec}\mathbb Z[T]\to\operatorname{Spec}\mathbb Z$ 这类非 proper
映射，沿仿射直线逃向无穷远的截面却没有被普通推前作为边界数据组织起来。凝聚方法
在 solid/analytic 模范畴中构造紧支撑推前

$$
f_!
$$

，使边界项、标量扩张与投影公式进入同一个派生函子。

第二章提供 solid 模的幺半结构，第三章提供解析模， 第六章提供 Huber pair 的局部化
与下降。我们把 Scholze 对有限型仿射映射构造 $f_!$ 的长定理作为外部输入，随后在
presentable 稳定范畴中完整证明：只要 $f_!$ 可访问且保持余极限，伴随函子定理便给出
右伴随 $f^!$；投影公式再形式推出内部 Hom 相容。由此可清楚区分深层几何构造与书内
完成的范畴后果。

## 7.1 问题背景

把仿射直线写成第六章的有界图表 $|T|\le1$。沿图表到基底的推前，可以先把解析模
沿开嵌入扩张到允许 $|T|>1$ 的图表。下面要构造的 $j_!$ 是限制函子 $j^*$ 的左伴随，
它的定义决定了扩张如何处理新增的边界。

## 7.2 仿射有限型情形

设 $A$ 是有限生成 $\mathbb Z$-代数，并令

$$
f:\operatorname{Spec}A\to\operatorname{Spec}\mathbb Z.
$$

用第六章的约定分别记仿射图表与相对解析图表为

$$
A^\square=(A,A)^\square,
\qquad
(A,A_{\mathbb Z}^+)^\square.
$$

**输入定理 7.1（Scholze）.** 令 $j$ 为
$\operatorname{Spa}(A,A)\to\operatorname{Spa}(A,A_{\mathbb Z}^+)$。
$j^*$ 是由较大图表限制到较小图表的函子。第六章给出其全忠实右伴随
$j_*$，也就是忘却函子。这里的输入给出另一个全忠实函子 $j_!$，
它从小图表出发，满足 $j_!\dashv j^*\dashv j_*$。
沿 $j_!$ 再忘却到基底，得到

$$
f_!:D(A^\square)\xrightarrow{j_!}
D((A,A_{\mathbb Z}^+)^\square)\longrightarrow D(\mathbb Z^\square).
$$

它是保直接和、保紧对象的正合函子，并有投影公式

$$
f_!\left((M\otimes_{\mathbb Z^\square}^LA^\square)
\otimes_{A^\square}^LN\right)
\simeq
M\otimes_{\mathbb Z^\square}^Lf_!N.
$$

这里 $M\in D(\mathbb Z^\square)$，$N\in D(A^\square)$。
右伴随 $f^!:D(\mathbb Z^\square)\to D(A^\square)$ 保持直接和，且
$f^!M\simeq f^*M\otimes_{A^\square}^L f^!\mathbb Z$。来源为
S26 Theorems 8.1–8.2，几何中的开嵌入见 Proposition 9.6。对一般有限型仿射
基底 $\operatorname{Spec}R$，原讲义 Theorem 8.13 在有限 Tor 维数下
给出保紧性和 $f^!$ 的这条张量公式。

## 7.3 边界项

对 $A=\mathbb Z[T]$，映射

$$
\mathbb A^1_{\mathbb Z}\to\operatorname{Spec}\mathbb Z
$$

不是 proper。紧支撑推前应当记录无穷远边界。

第六章把开嵌入 $j$ 识别为相对图表的 $U(T/1)$。在这个开集上，
坐标环仍是 $\mathbb Z[T]$，有界子环已经从 $\mathbb Z$ 变成
$\mathbb Z[T]$。$f_!$ 先沿 $j_!$ 把解析模送入含边界的图表，
再沿相对图表到基底的映射推前。S26 Lecture VIII 给出 $j_!$ 的构造。

**例 7.3（仿射直线的边界项）.** 在 $A=\mathbb Z[T]$ 时，令
$A_\infty=\mathbb Z((T^{-1}))$，按 S26 Lecture VIII 视为带凝聚结构的
Laurent 级数环。S26 Observation 8.12 取单个因子给出

$$
j_! A\simeq\operatorname{fib}(A\longrightarrow A_\infty)
\qquad\text{于 }D((A,\mathbb Z)^\square).
$$

箭头是多项式到 Laurent 级数的包含。两者均放在次数零，忘却到基底后，
纤维由次数 $0,1$ 的两项复形 $A\to A_\infty$ 计算。因此

$$
0\longrightarrow H^0(f_!A)\longrightarrow A\longrightarrow A_\infty
\longrightarrow H^1(f_!A)\longrightarrow0.
$$

中间箭头是单射，所以 $f_!A\simeq(A_\infty/A)[-1]$。这里的商在凝聚
阿贝尔群中取。通常的仿射推前在零次给出整体截面 $\mathbb Z[T]$。

## 7.4 投影公式

投影公式说明 $f_!$ 与张量积相容。设

$$
M\in D(\mathbb Z^\square),
\qquad
N\in D(A^\square).
$$

则

$$
f_!(f^*M\otimes_{A^\square}^LN)
\simeq
M\otimes_{\mathbb Z^\square}^Lf_!N,
$$

其中

$$
f^*M=M\otimes_{\mathbb Z^\square}^LA^\square.
$$

这个公式是相干对偶的核心技术条件。

## 7.5 右伴随 $f^!$

输入定理 7.1 中的正合性和直接和相容性保证 $f_!$ 保持余极限。
也可由可展示范畴的伴随函子定理得到右伴随

$$
f^!.
$$

**命题 7.2.** 假设 $f_!$ 是可展示稳定范畴之间的可访问余极限保持函子，则 $f_!$ 有右伴随。

**证明.** 这是 presentable adjoint functor theorem 的直接应用；见附录 F 推论 F.3。若只使用三角范畴语言，可用附录 F 定理 F.5 的 Brown representability 版本。证毕。

附录 F 还证明：一旦投影公式成立，右伴随 $f^!$ 与内部 Hom 满足

$$
f^!\mathcal Hom(M,Y)
\simeq
\mathcal Hom(f^*M,f^!Y).
$$

附录 F 的推导使用闭张量、伴随和投影公式。定理 7.1 还对这里的仿射映射给出
$f^!M\simeq f^*M\otimes_{A^\square}^Lf^!\mathbb Z$。

## 7.6 相干对偶图景

令 $\mathbf1_Y$ 为底范畴的张量单位，记 $\omega_f=f^!\mathbf1_Y$。
伴随的余单位在 $\mathbf1_Y$ 处给出迹
$f_!\omega_f\to\mathbf1_Y$。若有 proper 比较 $f_!\simeq f_*$，它也给出
$f_*\omega_f\to\mathbf1_Y$。第八章用相对对偶定理识别紧复流形到点的
$\omega_f$，再由同一个伴随推出 Serre 配对。

## 7.7 从紧支撑推前到对偶右伴随

外部输入提供非 proper 情形的 $f_!$ 及投影公式；可展示伴随函子定理则在书内推出
$f_!\dashv f^!$，并由投影公式得到 $f^!$ 与内部 Hom 的相容式。这样，边界贡献并未
被当作普通 $f_*$ 的附注，而是直接进入对偶函子。第八章将把这套形式与 Dolbeault
复形、相干层和 GAGA 比较所需的范畴接口对接；具体复几何定理的深层输入与形式后果
则留给第三卷展开。

## 练习

[查看本章解答](SOLUTIONS.md#第七章)

<div data-mb-exercise="v2-7-1">

**练习 7.1.** 写出 proper 情形的比较。再用例 7.3 比较仿射直线的普通推前和
紧支撑推前在上同调次数上的表现。

</div>

<div data-mb-exercise="v2-7-2">

**练习 7.2.** 验证投影公式中 $f^*M=M\otimes_{\mathbb Z^\square}^LA^\square$ 的类型正确。

</div>

<div data-mb-exercise="v2-7-3">

**练习 7.3.** 在第六章的相对图表中构造一个落在 $|T|\le1$ 外的点。
在单点上写出例 7.3 的边界商 $\mathbb Z((T^{-1}))/\mathbb Z[T]$ 中
每个余类的唯一负幂代表。

</div>

<div data-mb-exercise="v2-7-4">

**练习 7.4.** 查阅第一卷附录 G，计算
$\underline{\mathbb Z/p}\otimes^{L,\square}\underline{\mathbb Z/p}$，用结果
说明若在投影公式中只保留心脏层张量会遗漏什么。

</div>
