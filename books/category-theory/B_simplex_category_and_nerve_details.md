# 附录 B：单纯形范畴与 nerve 细节

可以用面与退化生成元计算 $\Delta$ 中的保序映射。附录先给出规范分解，再检查普通范畴的 nerve 中一个内角数据何时决定其长边。

## B.1 生成元

**定义 B.1.** 写 $[n]=\{0,\ldots,n\}$，把复合 $gf$ 读作先 $f$ 后 $g$。对 $n\ge 1$ 和 $0\le i\le n$，面映射

$$
\delta^i:[n-1]\to[n]
$$

是漏掉 $i$ 的保序单射。对 $n\ge 0$ 和 $0\le i\le n$，退化映射

$$
\sigma^i:[n+1]\to[n]
$$

是把 $i$ 与 $i+1$ 都送到 $i$ 的保序满射。

**命题 B.2.** $\Delta$ 中任意保序映射都有唯一的规范分解

$$
\delta^{a_r}\cdots\delta^{a_1}\sigma^{b_1}\cdots\sigma^{b_s},
\qquad a_1<\cdots<a_r,\quad b_1<\cdots<b_s.
$$

面映射和退化映射各自允许为空串。

**证明.** 设 $\alpha:[m]\to[n]$ 保序。令 $\operatorname{im}(\alpha)=\{r_0<\cdots<r_p\}$。存在唯一保序满射

$$
q:[m]\to[p]
$$

满足 $\alpha(i)=r_{q(i)}$，并存在唯一保序单射

$$
i:[p]\to[n],\qquad a\mapsto r_a
$$

使 $\alpha=i q$。取 $a_1<\cdots<a_r$ 为目标中漏掉的元素。从右到左复合面映射时，每一步加入的缺位指标都大于之前的缺位指标，故 $\delta^{a_r}\cdots\delta^{a_1}$ 恰漏掉这些元素。取 $b_1<\cdots<b_s$ 为满足 $q(b_k)=q(b_k+1)$ 的位置。从右到左先合并最大指标处的相邻对，较小指标保持原编号，故 $\sigma^{b_1}\cdots\sigma^{b_s}$ 恰识别这些相邻对。保序单射由其像确定，保序满射由它识别的相邻对确定，因此两串都唯一。$\square$

## B.2 单纯恒等式

**命题 B.3.** 在各复合有定义的指标范围内，面和退化映射满足

$$
\delta^j\delta^i=\delta^i\delta^{j-1}\qquad (i<j),
$$

$$
\sigma^j\sigma^i=\sigma^i\sigma^{j+1}\qquad (i\le j),
$$

以及

$$
\sigma^j\delta^i=
\begin{cases}
\delta^i\sigma^{j-1},& i<j,\\
\operatorname{id},& i=j\text{ or }i=j+1,\\
\delta^{i-1}\sigma^j,& i>j+1.
\end{cases}
$$

**证明.** 第一式两边均为保序单射，漏掉的元素恰为 $i,j$。第二式两边均为保序满射，在源中恰合并指标为 $i$ 和 $j+1$ 的两对相邻元素。若两对共享一个元素，其三个元素合并到同一点。

混合公式中，先从目标删掉位置 $i$，再将原位置 $j,j+1$ 合并。若 $i<j$，合并位置在缩短后的表中为 $j-1,j$，结果的像缺掉位置 $i$。若 $i=j$ 或 $i=j+1$，删掉的元素恰在被合并的一对中，结果保序且双射。若 $i>j+1$，合并位置仍为 $j,j+1$，像缺掉位置 $i-1$。这些数据分别确定了三种情形的右侧映射。$\square$

## B.3 nerve 的内角唯一填充

**定理 B.4.** 对普通范畴 $\mathcal C$，$N(\mathcal C)$ 对所有内角 $\Lambda_i^n\to N(\mathcal C)$ 有唯一填充 $\Delta^n\to N(\mathcal C)$。

**证明.** 一个 $n$-单纯形 $\Delta^n\to N(\mathcal C)$ 等价于函子 $[n]\to\mathcal C$。这又等价于对象 $X_0,\dots,X_n$ 与态射 $f_{ab}:X_a\to X_b$，$0\le a\le b\le n$，满足

$$
f_{aa}=\operatorname{id}_{X_a},\qquad
f_{bc}\circ f_{ab}=f_{ac}.
$$

给定内角 $\Lambda_i^n\to N(\mathcal C)$，它给出除第 $i$ 个面外所有 $(n-1)$-面上的这类数据。特别地，它包含所有相邻边 $f_{a,a+1}$。定义所有长边为复合

$$
f_{ab}=f_{b-1,b}\circ\cdots\circ f_{a,a+1}.
$$

普通范畴的结合律保证这些复合定义一个函子 $[n]\to\mathcal C$。还须核对它与给定内角在每个已给面上一致。若 $n=2$，内角恰由两条相邻边组成。若 $n\ge 4$，每个三角形至少缺去两个顶点，所以至少位于一个已给面中。对每条长边 $a\to b$，由三角形 $(a,b-1,b)$ 的相容性按 $b-a$ 归纳，得到给定的 $f_{ab}$ 正是上述复合。

若 $n=3$，三角形 $(0,1,2)$、$(1,2,3)$ 都已给出，因此 $f_{02}=f_{12}f_{01}$ 且 $f_{13}=f_{23}f_{12}$。若 $i=1$，三角形 $(0,1,3)$ 给出 $f_{03}=f_{13}f_{01}$。若 $i=2$，三角形 $(0,2,3)$ 给出 $f_{03}=f_{23}f_{02}$。两种计算都得到相邻边的复合。

因此构造出的函子在内角的顶点和边上与给定数据一致。每个已给面的数据是一个函子，其余单纯形由该面上的顶点、边与复合决定，故构造确实延拓了内角。

任意填充在相邻边上必须等于给定内角数据，而函子 $[n]\to\mathcal C$ 的所有长边由相邻边的复合唯一决定。因此填充唯一。$\square$

第十七章把内角的可填充性用作拟范畴的定义。此处的长边校验说明，在普通范畴的 nerve 里，已经给出的边如何由严格复合确定。

## 练习

[查看本章题解](SOLUTIONS.md#附录-b)

<div data-mb-exercise="ct-b-1">

**练习 B.1.** 对 $[2]\to[4]$ 的一个保序映射写出满射-单射分解。

</div>

<div data-mb-exercise="ct-b-2">

**练习 B.2.** 逐点验证公式 $\delta^j\delta^i=\delta^i\delta^{j-1}$。

</div>

<div data-mb-exercise="ct-b-3">

**练习 B.3.** 对 $n=3,i=1$ 手工画出 $\Lambda_1^3$ 的缺失面。

</div>
