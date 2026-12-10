# 凝聚数学讲义习题解答

作者：Glen Li 和 GPT 6.2 Sol

各卷正文习题按章收在分卷解答中。附录按字母和题号查找，较长的解答可在对应分卷查阅。

## 卷一

[正文习题解答](volume-1/SOLUTIONS.md#正文习题)

### 附录 A-G

- A.1：对两个 $\kappa$-小集合 $X,Y$，令 $\mu=\max(|X|,|Y|,\aleph_0)<\kappa$。
  所有函数的数量至多为 $2^\mu<\kappa$。另一方面，每个基数 $\lambda<\kappa$
  在骨架中都有一个代表，从单点到该代表恰有 $\lambda$ 个态射，所以总态射集的
  基数至少为 $\kappa$。
- A.2：直和的指标集是 $I=\coprod_E A(E)$，其中 $E$ 遍历极不连通测试空间的骨架。
  命题 A.4 使骨架的对象集属于 $\mathcal U$，而每个 $A(E)$ 都按定义属于 $\mathcal U$。
  由 universe 对这种指标并封闭，$I$ 也是 $\mathcal U$-小的。
- A.3：写 $D=|X|$。先由强极限性得 $|\mathcal P(D)|=2^{|D|}<\kappa$。超滤是
  $\mathcal P(D)$ 的子集，再用强极限性得 $|\beta D|\le 2^{2^{|D|}}<\kappa$。
- A.4：乘积由离散范畴作指标，其态射集恰为所有恒等态射。若
  $\kappa=\beth_\omega$，可数乘积的指标已有 $\aleph_0=\operatorname{cf}(\kappa)$
  条态射，超出了 A.5 的严格不等式。反例 A.6 中，延拓所得截面局部经基数
  $<\kappa$ 的对象因子化，不能在可数乘积 $T$ 上给出 $\operatorname{id}_T$。

站点与取值的解答见卷一[附录 B](volume-1/SOLUTIONS.md#附录-b)及[附录 C](volume-1/SOLUTIONS.md#附录-c)。

- D.1：对开集 $A$ 记 $r(A)=\operatorname{int}\overline A$。
  $A\subseteq r(A)\subseteq\overline A$ 给出 $\overline{r(A)}=\overline A$，
  所以 $r(A)$ 是正则开集。两个正则开集的交仍正则，因为
  $r(U\cap V)\subseteq r(U)\cap r(V)=U\cap V$，反向包含来自交集的开性。
  $r(U\cup V)$ 是含 $U,V$ 的最小正则开集。于是交和正则化的并分别是交、并的格运算。
  对分配律，$U\cap r(V\cup W)$ 中的每一点都有任意小的、包含于 $U$ 的邻域与
  $V\cup W$ 相交，故整个开集包含在 $r((U\cap V)\cup(U\cap W))$ 中。
  反向包含由最小上界性质得到。最后 $X\setminus\overline U$ 是正则开集，因为其
  闭包是 $X\setminus U$。它与 $U$ 的交为空，两者之并稠密，故格上的并为 $X$。
- D.2：映射 $s\mapsto\{A\subseteq S:s\in A\}$ 给出同胚。每个超滤子必须在
  有限的单点划分中恰选一块 $\{s\}$，所以按这个公式由 $s$ 唯一确定。
  基本开集 $\widehat{\{s\}}$ 恰是对应的单点，故所得双射是同胚。
- D.3：把 Cantor 集写为 $\{0,1\}^{\mathbb N}$，有限前缀给出有限离散商，
  因而它是 profinite。令 $U$ 为前缀 $0^{2k}1$ 对应的柱集之并，其中 $k\ge0$。
  在全零点的每个前缀邻域中，都有这些柱集，也有首个 $1$ 之前有奇数个 $0$
  的柱集。后者是与 $U$ 不交的开集，因而不与 $\overline U$ 相交。
  全零点属于 $\overline U$，却没有包含在 $\overline U$ 中的邻域。
- D.4：把 retract $Y$ 看作 $X$ 的子空间，记收缩为 $r:X\to Y$。
  若 $U\subseteq Y$ 开，则
  $\overline U^{\,Y}=Y\cap\overline{r^{-1}(U)}^{\,X}$。
  左到右用 $U\subseteq r^{-1}(U)$，反向对 $y\notin\overline U^{\,Y}$ 取一个
  与 $U$ 不交的 $Y$ 中邻域，再沿 $r$ 拉回。因为 $r^{-1}(U)$ 开且 $X$
  极不连通，等式右侧在 $Y$ 中开。

模、整值测度和基本同调代数的解答见卷一[附录 E](volume-1/SOLUTIONS.md#附录-e)、[F](volume-1/SOLUTIONS.md#附录-f)、[G](volume-1/SOLUTIONS.md#附录-g)。

### 附录 H–L

层化与 horseshoe 引理见卷一[附录 H](volume-1/SOLUTIONS.md#附录-h)及[附录 I](volume-1/SOLUTIONS.md#附录-i)的解答。

- J.1：$\neg V=\operatorname{int}(X\setminus V)$，故 $\overline{\neg V}\subset X\setminus V$；反向由 $X\setminus V$ 是 regular closed，即等于 $\overline{\operatorname{int}(X\setminus V)}$。
- J.2：紧 Hausdorff 空间正规。取 $x\in O$，先选开集 $O_1$ 使 $x\in O_1\subset\overline{O_1}\subset O$，再选 $W$ 使 $x\in W\subset\overline W\subset O_1$，则 $\overline{\operatorname{int}\overline W}\subset\overline{O_1}\subset O$。
- J.3：有限离散 $X$ 中所有子集都是 regular open，$\operatorname{RO}(X)=\mathcal P(X)$，$E_X=\operatorname{Stone}(\mathcal P(X))\cong X$，$p$ 为恒等同胚。
- J.4：不交并的闭包逐分支计算，所以两个极不连通空间的不交并仍极不连通。任一分支
  是真闭子集，并已沿 $p$ 映满 $X$，故两份覆盖的不交并可约。
- K.1：separated 性正是说覆盖上限制相同的两个截面相等；单个覆盖 $p:E\to X$ 是覆盖族的一种。
- K.2：有限不交并的紧性来自有限并；Hausdorff 性由不同分量开闭分离、同分量内原 Hausdorff 分离给出。
- K.3：任取 $a\in A(X)$，在命题 A.3 给出的 ED 覆盖 $E\to X$ 上限制为零，
  由附录 K 的引理 K.4 得 $a=0$。因此 $A=0$，任意 $A\to B$ 都是零态射。
- K.4：设 $0\to A\to B\to C\to0$ 是层的短正合列。对
  $0\to A\to B$、$A\to B\to C$ 和 $B\to C\to0$ 分别用定理 K.12。
  取 $E$ 值后，它们依次在 $A(E)$、$B(E)$ 和 $C(E)$ 正合。由于零层在 $E$
  上取零群，这给出阿贝尔群的短正合列。
- L.1：若有连续提升 $f:S^1\to\mathbb R$，则
  $t\mapsto f(\exp(2\pi it))$ 是路径 $t\mapsto g(\exp(2\pi it))$ 在 $[0,1]$
  上的一条实值提升。任意两条提升之差是连续整值函数，因而常值，所以提升的
  端点差都等于绕数 $m$。这条提升的两端取值相同，故 $m=0$，与题设矛盾。
- L.2：在两点离散空间 $X$ 上令 $F(X)=\{0,1\}$，每个真开集取单点，限制唯一。
  若覆盖含整个 $X$，匹配族在这些覆盖项上的值相同，该值给出粘合。
  若覆盖只含真开集，匹配族唯一，任意全局值都给出粘合。由两个单点组成的覆盖因而有两个粘合。
- L.3：取实直线上的开区间（允许无界端点）和空集作基。两个基开集的交仍在基中。
  对基开集的覆盖 $B=\bigcup_iB_i$，匹配条件就是
  $s_i|_{B_i\cap B_j}=s_j|_{B_i\cap B_j}$。由这些覆盖上的唯一粘合得到基上的层，
  再应用卷一的站点比较定理重建全空间上的层。对任意开集 $O$，重建后的截面是一族
  $s_B\in F(B)$，其中 $B$ 遍历包含于 $O$ 的基开集，且沿基开集的包含相容。
  [卷一附录 B 的站点比较](volume-1/B_site_comparison_theorem.md#b6-限制与延拓互逆)
- L.4：对 $\mathbb Z[1/p]$，像中坐标分母只含有限个 $p$ 的幂且有统一上界；序列 $(1,p^{-1},p^{-2},\ldots)$ 不在像中，因此不满。

### 附录 M

- M.1：$\mathbb Z[\underline{\{0,1\}}]\cong\mathbb Z[\underline *]\oplus\mathbb Z[\underline *]$，故 Hom 为 $A(*)\times A(*)$。
- M.2：对 M.4 中 $n=2$ 的分解取 $\operatorname{Hom}(-,A)$。两项都通过对
  $1\in\mathbb Z_{\operatorname{cond}}(*)$ 求值识别为 $A(*)$，预合成乘 $2$
  对应在 $A(*)$ 上乘 $2$。第 $1$ 次上同调是余核 $A(*)/2A(*)$。
- M.3：若 $N$ 没有 $n$-torsion，则 $\ker(n:N\to N)=0$，故 $\operatorname{Tor}_1(\mathbb Z_{\operatorname{cond}}/n,N)=0$。
- M.4：令 $L$ 为派生 solidification。例 M.8 先给出普通派生余纤维
  $\operatorname{cofib}(n:N\to N)$。因 $L$ 保持余纤维，solid 张量的结果是
  $\operatorname{cofib}(n:LN\to LN)$，余纤维在 solid 范畴中取。
  若 $N$ 已经 solid，则两个 $N$ 与它们的普通派生余纤维都属于稳定的 solid
  子范畴，此时例 M.8 的核与余核可直接使用。
  [卷二第 1.3 节的局部对象判据](volume-2/01_solid_derived_categories.md#13-localization-观点)

### 附录 N

- N.1：有限 Boolean 代数同构于有限集合的幂集代数；其超滤子均为主超滤子，因此 Stone 空间为有限离散集合。
- N.2：$\operatorname{Stone}(\mathcal P(S))$ 的点是 $S$ 上的超滤子，基本开闭集由
  $\widehat A=\{\mathfrak u:A\in\mathfrak u\}$ 给出。主超滤子把 $S$ 嵌入为离散
  子空间，而且每个非空 $\widehat A$ 都含有来自 $A$ 的主超滤子，所以像稠密。
  对任意连续映射 $g:S\to K$，其中 $S$ 离散而 $K$ 紧 Hausdorff，将
  $\mathfrak u$ 送到 $g$ 推前的超滤子在 $K$ 中的唯一极限。卷一命题 A.3 关于
  超滤子极限的邻域论证同样证明这个延拓连续，稠密性又给出唯一性。
  这就是 Stone–Čech 紧化的泛性质。若 $S$ 无限，余有限滤子可扩张为超滤子，
  且这种扩张不含单点，因此像是严格子集。
- N.3：若 $f$ 单射，则 $b\ne0$ 蕴含 $f(b)\ne0$，任意非空基本开 $U_b$ 的
  原像 $U_{f(b)}$ 非空，故像稠密。若 $f(b)=f(c)$ 且 $b\ne c$，令
  $a=(b\wedge\neg c)\vee(c\wedge\neg b)$。则 $a\ne0$ 而 $f(a)=0$，
  非空的 $U_a$ 没有原像，故像不稠密。
- N.4：对 $Y$ 的每个有限开闭划分 $\mathcal P$，复合
  $X\xrightarrow f Y\to Y_{\mathcal P}$ 的纤维给出 $X$ 的有限开闭划分
  $\mathcal Q$（略去空纤维），从而诱导 $X_{\mathcal Q}\to Y_{\mathcal P}$。
  源划分随目标商选取。两个表示同一映射的源划分，在共同细化后给出同一映射。
  反之，把相容的有限商数据预合成为 $X\to Y_{\mathcal P}$ 的一家连续映射。
  命题 N.13 将
  $Y$ 识别为这些有限商的逆极限，因此这家映射唯一组装成连续的 $X\to Y$。

### 附录 O

- O.1：由定义 $\bigvee_iU_i=\operatorname{int}\overline{\bigcup_iU_i}$ 含每个 $U_i$；若 $V$ 是 regular open 且含所有 $U_i$，则闭包包含关系给 $\operatorname{int}\overline{\bigcup_iU_i}\subset V$。
- O.2：极不连通时任意 regular open $U$ 满足 $\overline U$ 开闭且 $U=\operatorname{int}\overline U=\overline U$，所以 regular open 即 clopen；由 regular open algebra 完备得 clopen algebra 完备。
- O.3：若 $q:Y\to X$ 满射，两个不同开闭集的对称差含一点，取该点的一个原像
  就能区分两个拉回。若 $q$ 不满，则其像因紧性是闭集，并漏掉一个非空的基本开闭集。
  这个开闭集与空集都拉回为空集，故逆像同态不单射。
- O.4：设 $s\in B(E)$，层满射 $A\to B$ 给有限覆盖 $\{Y_i\to E\}$ 及
  各分支的提升 $a_i\in A(Y_i)$。层在有限不交并上取乘积，使这些 $a_i$ 合成
  $A(Y)$ 的一个元素 $a$，其中 $Y=\coprod_iY_i$。写 $q:Y\to E$ 并取 Gleason
  截面 $\sigma:E\to Y$，则 $a$ 的像是 $q^*s$，故 $\sigma^*a$ 的像为 $s$。

### 附录 P

- P.1：连续 $f:S\to\mathbb Z$ 的像有限；各纤维 $f^{-1}(n)$ clopen，有限 clopen 分解由某个有限离散商同时识别，因此 $f$ 通过该商分解。
- P.2：若 $S_{n+1}\to S_n$ 的 fibers 大小为 $m_x$，则 $Q_n$ 的秩为 $|S_{n+1}|-|S_n|=\sum_x(m_x-1)$。
- P.3：任意有限线性关系只涉及有限多个基元素，这些元素都在某个早期 $F_\alpha$ 中；该阶段已知线性无关，故系数全为零。
- P.4：Nöbeling 给 $C(S,\mathbb Z)\cong\bigoplus_I\mathbb Z$。对每个 profinite
  测试对象 $T$，命题 F.6 把测度截面识别为
  $\operatorname{Hom}(C(S,\mathbb Z),C(T,\mathbb Z))$。在各基元上取值即给
  $\prod_I C(T,\mathbb Z)$，且与 $T$ 上的限制相容，于是得到凝聚群同构
  $\mathbb Z^\square[S]\cong\prod_I\underline{\mathbb Z}$。
  solid 结构定理进一步说明，以极不连通 $S$ 为指标的这族测度对象是紧投射生成元。

## 卷二

[正文习题解答](volume-2/SOLUTIONS.md#正文习题)

### 附录 B

[卷二附录 B 题解](volume-2/SOLUTIONS.md#附录-b)

### 附录 E

[卷二附录 E 题解](volume-2/SOLUTIONS.md#附录-e)

### 附录 F

[卷二附录 F 题解](volume-2/SOLUTIONS.md#附录-f)

### 附录 G

[卷二附录 G 题解](volume-2/SOLUTIONS.md#附录-g)

### 附录 H

[卷二附录 H 题解](volume-2/SOLUTIONS.md#附录-h)

### 附录 I

[卷二附录 I 题解](volume-2/SOLUTIONS.md#附录-i)

### 附录 J

[卷二附录 J 题解](volume-2/SOLUTIONS.md#附录-j)

### 附录 K

[卷二附录 K 题解](volume-2/SOLUTIONS.md#附录-k)

### 附录 L

[卷二附录 L 题解](volume-2/SOLUTIONS.md#附录-l)

### 附录 M

[卷二附录 M 题解](volume-2/SOLUTIONS.md#附录-m)

### 附录 N

[卷二附录 N 题解](volume-2/SOLUTIONS.md#附录-n)

### 附录 O

[卷二附录 O 题解](volume-2/SOLUTIONS.md#附录-o)

### 附录 P

[卷二附录 P 题解](volume-2/SOLUTIONS.md#附录-p)

### 附录 Q-AA

[卷二主定理包、证明模块和定理图谱的题解](volume-2/SOLUTIONS.md#6-solid-主定理包练习)

## 卷三

[正文习题解答](volume-3/SOLUTIONS.md#正文习题)

### 附录 C

- C.1：在固定的多重交上，先删第 $a$ 个指标再删原第 $b$ 个指标（$a<b$）得到符号 $(-1)^{a+b-1}$。反过来删得到 $(-1)^{a+b}$。两项都是同一截面的限制，因此相消，$d^2=0$。
- C.2：设所用覆盖的每个非空有限交 $U_I$ 都是 Stein。$\mathcal F|_{U_I}$ 仍相干，故 Cartan B 给出 $H^q(U_I,\mathcal F|_{U_I})=0$（$q>0$）。这正是定义 C.5；命题 C.8 说明如何取得这种覆盖。
- C.3：先在 $0\to\mathcal O_U\xrightarrow{\mathrm{id}}\mathcal O_U\to0\to0$ 中用二推三得到 $P(0)$。
  再对 $r\ge1$ 用分裂短正合列 $0\to\mathcal O_U^{r-1}\to\mathcal O_U^r\to\mathcal O_U\to0$ 归纳，得到 $P(\mathcal O_U^r)$。
  于是题给短正合列的左边两项都满足 $P$，再次用二推三得 $P(\mathcal F)$。

### 附录 D

- D.1：在 $\mathbb C$ 上 $\bar\partial f=(\partial f/\partial\bar z)d\bar z$，再次作用得到 $d\bar z\wedge d\bar z=0$。
- D.2：紧 Riemann surface 上 $H^0(X,\mathcal O_X)^\vee\cong H^1(X,K_X)$，$H^1(X,\mathcal O_X)^\vee\cong H^0(X,K_X)$。
- D.3：按第五章的约定把全纯顶次形式放在右侧。局部写 $\alpha=a\otimes e$、$\beta=b\otimes e^\vee\otimes\theta$，
  其中 $a,b$ 的反全纯次数为 $i,n-i-1$，$\theta$ 全纯。Leibniz 规则给
  $\bar\partial(a\wedge b\wedge\theta)=\bar\partial a\wedge b\wedge\theta+(-1)^ia\wedge\bar\partial b\wedge\theta$，向量丛情形按分量求和。
  左边是 $(n,n-1)$ 型形式的外微分，因为其 $\partial$ 因型为零。其积分由 Stokes 定理为零，移项得到命题的符号 $(-1)^{i+1}$。

### 附录 E

- E.1：用 $z=X_1/X_0$、$w=1/z$ 和 $e_\infty=z^de_0$。全局截面是满足 $f_0(z)=z^df_\infty(1/z)$ 的截面对。
  左边只含非负次幂，右边只含不超过 $d$ 的次幂。$d\ge0$ 时，$U_0$ 标架下的基为 $1,z,\ldots,z^d$，在 $U_\infty$ 上对应 $w^d,w^{d-1},\ldots,1$。$d<0$ 时无共同幂次，只能取零。
- E.2：因为 $\omega_{\mathbb P^1}=\mathcal O(-2)$，Serre 对偶给出
  $H^1(\mathbb P^1,\mathcal O(d))^\vee\cong H^0(\mathbb P^1,\mathcal O(-d-2))$。
  用 E.1，维数为 $\max(-d-1,0)$。
- E.3：设 $H=c_1(\mathcal O(1))$。由 $H^2=0$ 和 $c_1(T)=2H$，
  $\operatorname{ch}(\mathcal O(d))\operatorname{td}(T)=(1+dH)(1+H)=1+(d+1)H$。
  恒等式 $\int_{\mathbb P^1}H=1$ 给出顶次积分 $d+1$。

### 附录 H

- H.1：在 $U_0$ 上用 $X_0^d$ 平凡化，在 $U_\infty$ 上用 $X_1^d$ 平凡化；交集上 $X_1^d=z^dX_0^d$，故转移函数为 $z^d$。
- H.2：以下在 $U_0$ 标架里记基。$d=1$ 时 $H^0$ 的基是 $1,z$，$H^1=0$；
  $d=0$ 时 $H^0$ 的基是 $1$，$H^1=0$；$d=-1$ 时两者均为零。
  $d=-2$ 与 $d=-3$ 时 $H^0=0$，$H^1$ 的基分别为 $[z^{-1}]$ 和 $[z^{-2}],[z^{-1}]$。
- H.3：若 $d\ge0$，$\chi=d+1$；若 $d=-1$，$\chi=0$；若 $d\le-2$，$\chi=0-(-d-1)=d+1$。
- H.4：取 $( [z^{-2}],[z^{-1}] )$ 及 $(1,z)$ 为有序基。按附录 H 的归一化，配对抽取 $z^k\cdot z^j\,dz$ 中 $z^{-1}dz$ 的系数。
  该系数只在 $k+j=-1$ 时为 $1$，故按这两个基的矩阵是 $\begin{pmatrix}0&1\\1&0\end{pmatrix}$。

### 附录 I

- I.1：总次数仍为 $p+q$。原约定 $D=\delta+(-1)^p d$ 的混合项系数分别为 $(-1)^{p+1}$ 和 $(-1)^p$。
  新约定 $D'=d+(-1)^q\delta$ 的混合项系数为 $(-1)^{q+1}$ 和 $(-1)^q$。两者都用 $d\delta=\delta d$ 抵消混合项。
  在双次数 $(p,q)$ 上令 $T=(-1)^{pq}\operatorname{id}$，直接代入得 $TD=D'T$。
- I.2：增广的左端和次数 $0$ 的正合性就是层的唯一粘合性。良序覆盖指标，并按 $q\ge1$ 归纳。
  取 $\delta a=0$ 的 $q$-上链 $a$，沿良序构造 $(q-1)$-上链 $b$，使 $\delta b=a$。
  假设对小于 $\alpha$ 的指标已构造，令 $W=U_\alpha\cap\bigcup_{i<\alpha}U_i$，由开集 $U_i\cap U_\alpha$ 覆盖。
  在该覆盖上，令 $r_{i_0\ldots i_{q-1}}=a_{i_0\ldots i_{q-1}\alpha}-(-1)^q b_{i_0\ldots i_{q-1}}|$，末项限制到含 $U_\alpha$ 的交。
  由 $\delta a=0$ 和旧指标上的 $\delta b=a$ 得 $\delta r=0$。
  若 $q=1$，$r$ 粘为 $W$ 上的截面，用 flasque 性延拓到 $U_\alpha$，作为 $b_\alpha$。
  若 $q>1$，$\mathcal F|_W$ 仍 flasque，由归纳取 $\delta s=r$，令 $b_{i_0\ldots i_{q-2}\alpha}=s_{i_0\ldots i_{q-2}}$。
  在这两种情形，含 $\alpha$ 的新分量满足 $\delta b=a$。极限步合并已有分量，因为每个指标元组有限。由此覆盖上的每个正次数 cocycle 都是 coboundary。
- I.3：取解析覆盖 $U_0,U_\infty\simeq\mathbb C$，交集为 $\mathbb C^\times$。它们都是 Stein，故 $\mathcal O(d)$ 在其上无高阶上同调。
  用定理 I.5，上同调由两项 Čech 复形计算；在 $U_0$ 标架下微分是 $(f_0,f_\infty)\mapsto z^df_\infty(1/z)-f_0(z)$。
  核由 $0\le k\le d$ 的幂次给出，余核由 $d<k<0$ 的 Laurent 项给出。代数一侧用仿射无环性，可得到同样的核与余核。
- I.4：有限覆盖只给一个长度有限的 Čech 复形。其项仍可能无限维，例如圆盘上有线性无关的 $1,z,z^2,\ldots$。
  Cartan B 保证复形算对上同调，并不估计核与像之商的维数。一般相干层的有限性可用 Grauert；有有限全局向量丛分解时也可由 Hodge 有限性经长正合列传播。

### 附录 J

- J.1：对 $\varphi\in(C^\vee)^k$，两次微分给 $(-1)^{k+1}(-1)^{k+2}\varphi\circ d_C^2=0$。
  关键是目标的移位。$\Phi(x)\in (D^\vee)^{i-n}$，故 $(D^\vee[-n])^i$ 的微分给
  $d(\Phi(x))(y)=(-1)^n(-1)^{i-n+1}\Phi(x)(d_Dy)=(-1)^{i+1}\langle x,d_Dy\rangle$
  （$y\in D^{n-i-1}$）。等式 $\Phi(d_Cx)=d\Phi(x)$ 正好给出 J.1 的相容式。
- J.2：所有上同调都集中在 $0$ 次，$\Phi$ 就是线性映射 $C^0\to(D^0)^\vee$，$x\mapsto(y\mapsto\langle x,y\rangle)$。
  拟同构等价于这张映射为同构，也就是有限维空间的完美配对。
- J.3：对 Riemann surface，得到 $H^0(X,L)^\vee\cong H^1(X,L^{-1}\otimes\omega_X)$ 和 $H^1(X,L)^\vee\cong H^0(X,L^{-1}\otimes\omega_X)$。
- J.4：投影公式用于把 $f_!(f^*A\otimes F)$ 识别为 $A\otimes f_!F$，从而把 $\operatorname{Map}_{\mathcal C}(f_!(f^*A\otimes F),B)$ 改写为 $\operatorname{Map}_{\mathcal C}(A\otimes f_!F,B)$。

### 附录 K

- K.1：若 $G$ 为等价的准逆，则 $G$ 保持零对象、核和余核，因为等价保持这些结构的泛性质。
  短正合列由核和余核刻画，所以 $G$ 正合。这一步也适用于 Q.2。
- K.2：取上同调长正合列 $H^q(A)\to H^q(B)\to H^q(C)\to H^{q+1}(A)$。每项维数等于入射像和出射像的维数之和，故有限长正合列的交错和为零。
  在该列中 $H^q(A),H^q(B),H^q(C)$ 的相对符号分别为 $(-1)^q,-(-1)^q,(-1)^q$。所以 $\chi(A)-\chi(B)+\chi(C)=0$。
- K.3：按 $d=-2,-1,0,1$ 的次序，附录 H 给出的 $(h^0,h^1)$ 分别为 $(0,1),(0,0),(1,0),(2,0)$。
  相应的差为 $-1,0,1,2$。K.9 取 $(1+dH)(1+H)$ 的 $H$ 系数，也是同一组数。
- K.4：命题 K.8 只说明若 RR 已在生成元上成立且可加，则推广到 $K$-群；它没有证明 Chern character、Todd class、trace 相容或 RR 在生成元上成立。

### 附录 L

- L.1：对 $\Delta_q$ 定义域内的 $x$，$\Delta_qx=0$ 蕴含 $0=\|d_qx\|^2+\|d_{q-1}^\ast x\|^2$，故两项都为零。
  反过来，$x\in\ker d_q\cap\ker d_{q-1}^\ast$ 时，两个像都是处于相应定义域的零向量。因此 $x$ 在两个复合算子的定义域内，代入便得 $\Delta_qx=0$。
- L.2：若 $x\in\ker d_q$、$b\in\operatorname{Dom}(d_q^\ast)$，则 $\langle x,d_q^\ast b\rangle=\langle d_qx,b\rangle=0$。
  在 L.3 的正交分解中，$x$ 在 $\operatorname{im}d_q^\ast$ 上的分量因而为零。反过来，$\operatorname{im}d_{q-1}$ 和 $\mathcal H^q$ 都落在 $\ker d_q$ 内，故
  $\ker d_q=\operatorname{im}d_{q-1}\oplus\mathcal H^q$。
- L.3：由 L.8，紧复流形上向量丛 $E_i$ 的上同调有限维。短正合列给出
  $H^q(E_1)\xrightarrow{a}H^q(E_0)\to H^q(\mathcal F)\to H^{q+1}(E_1)\xrightarrow{b}H^{q+1}(E_0)$。
  所以 $0\to\operatorname{coker}a\to H^q(\mathcal F)\to\ker b\to0$ 正合，两端有限维，得到所求。
- L.4：在 $\mathbb R$ 上取一阶椭圆算子 $T=d/dx:H^1(\mathbb R)\to L^2(\mathbb R)$。
  其核为零，因为 $L^2(\mathbb R)$ 中导数为零的常数只能是零。对非零 $\phi\in C_c^\infty(\mathbb R)$，令 $f_R(x)=R^{-1/2}\phi(x/R)$。
  换元得 $\|f_R\|_{L^2}=\|\phi\|_{L^2}$，但 $\|Tf_R\|_{L^2}=R^{-1}\|\phi'\|_{L^2}\to0$。
  若 $T$ 的像闭，$T:H^1\to\operatorname{im}T$ 的逆由有界逆定理连续，因而 $\|f_R\|_{H^1}\le C\|Tf_R\|_{L^2}$，与前式矛盾。

### 附录 M

- M.1：记 $h^n(\mathcal G)=\dim H^n(X,\mathcal G)$。若已知 $\mathcal F,\mathcal F''$ 有限，则
  $H^{n-1}(\mathcal F'')\to H^n(\mathcal F')\to H^n(\mathcal F)$ 精确。中项映出之核是左项的商，像是右项的子空间，所以 $h^n(\mathcal F')\le h^{n-1}(\mathcal F'')+h^n(\mathcal F)$。
  若已知 $\mathcal F',\mathcal F$ 有限，对精确片段 $H^n(\mathcal F)\to H^n(\mathcal F'')\to H^{n+1}(\mathcal F')$ 作同样的核与像分解，得到 $h^n(\mathcal F'')\le h^n(\mathcal F)+h^{n+1}(\mathcal F')$。负次数视为零。
- M.2：取无限维向量空间 $V$，令 $C^0=C^1=V$、$d^0=\operatorname{id}_V$，其余项为零。
  两个非零项都无限维，但 $\ker d^0=0$，且 $H^1=V/d^0(V)=0$。
- M.3：函数 $1,z,z^2,\ldots$ 都属于 $\mathcal O(\Delta)$ 且线性无关，因此 $\mathcal O(\Delta)$ 无限维。
- M.4：用 $F^pH^2/F^{p+1}H^2\simeq E_\infty^{p,2-p}$。给定矩形内只有 $(1,1)$ 和 $(2,0)$，因此这两个位置对应至多两个非零分级片。
  在 $(1,1)$ 处没有可能的入射或出射高阶微分，故 $E_\infty^{1,1}=E_2^{1,1}$。
  在 $(2,0)$ 处，唯一可能的高阶微分是从 $(0,1)$ 入射的 $d_2$，故 $E_\infty^{2,0}=\operatorname{coker}(d_2:E_2^{0,1}\to E_2^{2,0})$。

### 附录 N

- N.1：令 $\psi(t)=e^{-1/t}$（$t>0$），并在 $t\le0$ 时取零。其所有导数都在 $t=0$ 处连续延拓为零。
  取 $\phi_1(x)=\psi(\tfrac12-x)$、$\phi_2(x)=\psi(x+\tfrac12)$。两者的闭支撑分别在 $(-\infty,\tfrac12]$、$[-\tfrac12,\infty)$，各自包含于指定的开集中。
  每个点至少有一项为正，故 $\rho_i=\phi_i/(\phi_1+\phi_2)$ 给出所求单位分解。
- N.2：把每个含 $l$ 的分量限制到 $U_l\cap U_i\cap U_j$，施加 $\theta_l$ 后按 N.4 在 $U_i\cap U_j$ 延零。
  对 $1$-上链 $c$，展开得 $(\delta Kc)_{ij}=\sum_l\theta_l(c_{lj}-c_{li})$，
  以及 $(K\delta c)_{ij}=\sum_l\theta_l(c_{ij}-c_{lj}+c_{li})$。相加后等于 $\sum_l\theta_l(c_{ij})=c_{ij}$。
- N.3：对同一局部有限覆盖，各直和分量分别选取 fine 性给出的自态射组，再逐分量
  作用。有限个闭支撑之并仍闭且包含在覆盖项内。若 $j$ 和 $p$ 是直和因子的包含
  与投影，则用 $p\theta_i j$ 取得相应自态射，支撑与求和条件保持。
- N.4：令 $d:\Gamma(\mathcal G^0)\to\Gamma(\mathcal G^1)$ 为截面微分。定理 N.8 给出的复形只有 $0,1$ 两度，所以得到
  $0\to H^0(X,\mathcal F)\to\Gamma(\mathcal G^0)\xrightarrow{d}\Gamma(\mathcal G^1)\to H^1(X,\mathcal F)\to0$，
  且 $H^q(X,\mathcal F)=0$ 对所有 $q\ge2$ 成立。

### 附录 O

- O.1：对局部截面用自然映射 $\lambda\otimes g\mapsto(e\mapsto\lambda(e)g)$。
  在 $E$ 的局部基下，两边都等于 $\mathcal G^{\oplus r}$，映射由基与其对偶基给出逐分量的恒等映射。因此它是层的同构。
- O.2：若 $u:E^{-1}\to E^0$，则对偶复形在次数 $0,1$ 分别为 $\mathcal Hom(E^0,\omega_X)$、$\mathcal Hom(E^{-1},\omega_X)$。
  微分从 $0$ 次指向 $1$ 次。按 J.2 的约定，$d(\varphi)=(-1)^{0+1}\varphi\circ u=-\varphi\circ u$。
- O.3：上链移位约定给 $H^i(C^\vee[-n])=H^{i-n}(C^\vee)$。线性对偶正合，故后者等于 $H^{n-i}(C)^\vee$。
  取 $C=R\Gamma(X,R\mathcal Hom_X(\mathcal F,\omega_X))$，即得 $\operatorname{Ext}^{n-i}_X(\mathcal F,\omega_X)^\vee$。
- O.4：在附录 J 的六函子设定中，J.8 在点上的公式为
  $f_*R\mathcal Hom(F,f^!\mathbf 1)\simeq R\operatorname{Hom}(f_!F,\mathbf 1)$。
  $f_!$ 位于被取对偶的对象一侧，因为 $f^!$ 与它伴随。内部 Hom 一侧使用普通推前 $f_*$。
  例如 $f:\mathbb R\to *$ 对常值层给出的零次普通截面是 $\mathbb C$，零次紧支截面是 $0$，因为非零常值截面的支撑是整条实线。

### 附录 P

- P.1：若 $c_1(L)=x$、$c_1(M)=y$，则 $c_1(L\otimes M)=x+y$，所以 $\operatorname{ch}(L\otimes M)=e^{x+y}=e^xe^y$。
- P.2：在分裂空间上，若 $E,F$ 的 Chern 根分别为 $x_i,y_j$，则直和的根是两组的并。
  于是 $\operatorname{td}(E\oplus F)=\prod_i(x_i/(1-e^{-x_i}))\prod_j(y_j/(1-e^{-y_j}))$；
  这正是两个 Todd 类的积。分裂原理的拉回在上同调上单射，故原空间上等式成立。
- P.3：由于 $X$ 的复维数为 $1$，乘积的顶次部分为 $c_1(L)+\tfrac12c_1(T_X)$。
  复切线丛的第一 Chern 类等于底层定向实切丛的 Euler 类，所以 $\int_Xc_1(T_X)=\chi_{\mathrm{top}}(X)=2-2g$。
  第一项积分为 $\deg L$，合并得 $\deg L+1-g$。
- P.4：附录 P 假设 Chern 类、splitting principle 和 HRR 输入定理；它只证明这些输入接受后，公式两边的形式代数和低维计算。

### 附录 Q

- Q.1：由 $\sin z=(e^{iz}-e^{-iz})/(2i)$，它是整函数。它在所有 $k\pi$（$k\in\mathbb Z$）为零，却在 $\pi/2$ 取值 $1$，所以不能是多项式。
- Q.2：等价函子的定义给出准逆 $G$。等价保持由泛性质定义的核、余核和零对象，所以 $G$ 保持短正合列，因而正合。见 K.1。
- Q.3：令 $F^kC=C^{\ge k}$，保留次数 $\ge k$ 的项和它们之间原有的微分。
  有短正合列 $0\to F^{k+1}C\to F^kC\to C^k[-k]\to0$。相应三角把 $F^kC$ 写成态射 $C^k[-k-1]\to F^{k+1}C$ 的锥。
  从最高非零次数之上的零复形往下做有限次，到最低次数便得到 $C$。
- Q.4：Q.5 已给出逐度同构。对有界相干复形，取有限个相干层移位的截断三角，
  由 proper 情形下相干层上同调的有界性与有限维性，得到只有有限个非零、且均有限维的上同调群。
  因此交错维数和是两个可比较的整数。无限维的同构只保证两个向量空间相同类型，不能为 Euler characteristic 提供整数项。

### 附录 R

- R.1：取在较小圆盘 $D'$ 的邻域等于 $1$、在 $D$ 内紧支撑的截断函数 $\chi$，令 $u=T(\chi f)$。附录 R 的 Cauchy–Green 公式给 $\bar\partial u=\chi f\,d\bar z$，在 $D'$ 上即为 $f\,d\bar z$。
- R.2：$\gamma_1=a$、$\gamma_2=b$，所以 $H_1\alpha=T_1(\chi_1a)$、$H_2\alpha=T_2(\chi_2b)$ 都是函数。
  R.1 给 $\partial_{\bar z_1}H_1\alpha=\chi_1a$、$\partial_{\bar z_2}H_2\alpha=\chi_2b$。
  限制到各自内层圆盘并楔上 $d\bar z_1$、$d\bar z_2$，正好得到 R.2 的 $a\,d\bar z_1$、$b\,d\bar z_2$。
- R.3：R.1 解出的是 $\chi_j\gamma$。要使它在内层圆盘与原分量 $\gamma$ 相同，需要该处 $\chi_j=1$。
  已消去方向 $k$ 上保留的条件是 $\partial_{\bar z_k}\gamma=0$。若新的截断函数也随 $z_k$ 变化，求导会产生 $(\partial_{\bar z_k}\chi)\gamma$，
  因此除非在所用区域该项为零，后续积分不再保持对 $z_k$ 全纯。仅依赖当前积分变量的截断函数直接消除这项。
- R.4：把 $E$ 值形式写作列向量 $\alpha=(\alpha_1,\ldots,\alpha_r)^{\mathsf T}$，微分矩阵是 $\operatorname{diag}(\bar\partial,\ldots,\bar\partial)$。
  若 $\bar\partial_E\alpha=0$，则在同一足够小的多圆盘上按 R.3 解出 $\bar\partial\beta_j=\alpha_j$。
  列向量 $\beta=(\beta_1,\ldots,\beta_r)^{\mathsf T}$ 于是满足 $\bar\partial_E\beta=\alpha$。

### 附录 S

- S.1：在 $\mathbb P^2$ 上，顶次类对应满足 $a_0,a_1,a_2<0$ 及 $a_0+a_1+a_2=-3$ 的三元组。
  只有 $(-1,-1,-1)$，因此 $[X_0^{-1}X_1^{-1}X_2^{-1}]$ 给出一维上同调的一组基。
- S.2：取 $j\ne0$。若 $j\in I$，令 $h(e_I)=(-1)^{\#\{i\in I:i<j\}}e_{I\setminus\{j\}}$；
  若 $j\notin I$，令 $h(e_I)=0$。添加与删去 $j$ 的两次符号相乘为 $1$，
  其它顶点的增删复合带相反符号，因此 $\delta h+h\delta=\operatorname{id}$。
- S.3：若 $d\ge0$，仅 $H^0$ 有贡献，故 $\chi=\binom{d+3}{3}$。若 $-3\le d\le-1$，各群全为零，右侧的三次多项式也有一个因子为零。
  若 $d\le-4$，只有 $H^3$ 非零，维数为 $\binom{-d-1}{3}$。带上符号 $(-1)^3$，
  $\chi=-\binom{-d-1}{3}=(d+1)(d+2)(d+3)/6$。
- S.4：令 $m_j$ 为 $X_j$ 指数 $-2$、其余两个指数为 $-1$ 的顶次类。
  $X_i m_j$ 中 $(X_0X_1X_2)^{-1}$ 的系数是 $\delta_{ij}$，因为只有 $i=j$ 才把唯一的 $-2$ 指数升为 $-1$。
  按 $X_0,X_1,X_2$ 和 $m_0,m_1,m_2$ 排序，配对矩阵是单位矩阵。

### 附录 T

- T.1：以 $X_0,X_1,X_2$ 为 $H^0(\mathcal O(1))$ 的有序基，以对应 $X_j$ 指数为 $-2$、其余指数为 $-1$ 的单项式 $m_j$ 为 $H^2(\mathcal O(-4))$ 的有序基。
  按 T.2，$\operatorname{Tr}(X_i m_j)=\delta_{ij}$，所以矩阵是 $I_3$。
- T.2：$\omega_{\mathbb P^1}\simeq\mathcal O(-2)$。取 $\gamma=[(X_0X_1)^{-1}]$ 为 $H^1(\mathcal O(-2))$ 的基，取 $1$ 为 $H^0(\mathcal O)$ 的基。
  乘积 $1\cdot\gamma=\gamma$，按 T.2 有 $\operatorname{Tr}(\gamma)=1$，故 $1\mapsto(\gamma\mapsto1)$ 给出所求对偶同构。
- T.3：Euler sequence 给 $\det T_{\mathbb P^1}=\mathcal O(2)$、$\det T_{\mathbb P^2}=\mathcal O(3)$，故 canonical bundle 分别为 $\mathcal O(-2)$、$\mathcal O(-3)$。
- T.4：本附录的配对逐项使用 $\mathcal O(d)$ 的单项式基，计算范围限于这些线丛。
  要由已知向量丛对偶推广到任意有有限向量丛分解的相干层，附录 O 用派生 sheaf Hom 和自然配对做有限复形归纳。
  一般 Serre 对偶还需独立的定理来保证所需的对偶性。

### 附录 U

- U.1：由 $H/(1-e^{-H})\equiv1+H/2+H^2/12\pmod{H^3}$，
  $\operatorname{td}(T)=(1+H/2+H^2/12)^3=1+\tfrac32H+H^2$，其中顶次系数为 $3/12+3/4=1$。
  再乘 $1+dH+\tfrac{d^2}{2}H^2$，得 $H^2$ 系数 $1+\tfrac32d+\tfrac12d^2=(d+1)(d+2)/2$。
- U.2：令 $u=e^H$。用 U.3 的换元，积分等于
  $\operatorname{Res}_{u=1}\frac{u^{d+3}}{(u-1)^4}\,du$。
  它是 $u^{d+3}$ 在 $1$ 处的三阶 Taylor 系数，即 $(d+3)(d+2)(d+1)/3!$。
  即使 $d+3<0$，$u^{d+3}$ 在 $1$ 的邻域仍全纯，计算同样成立。
- U.3：Euler sequence 在 $K$-理论中给 $[T]=(n+1)[\mathcal O(1)]-[\mathcal O]$；Todd class 乘法性把它化为 $\operatorname{td}(\mathcal O(1))^{n+1}$。
- U.4：一般 HRR 需要对任意 proper smooth variety 的 pushforward、Todd class、Chern character 与 trace 相容；本附录只证明 $\mathbb P^n$ 的线丛模型。

### 附录 V

- V.1：在 $U_{i_0}$ 上用 $X_j/X_{i_0}$ 作仿射坐标。要求 $X_{i_1},\ldots,X_{i_p}\ne0$，便得到 $\mathbb C^{n-p}\times(\mathbb C^\times)^p$。
  $\mathbb C^\times$ 是由 $uv=1$ 定义的闭解析子空间，所以是 Stein。用 V.2 的有限乘积性质得到结论。
- V.2：设 $\mathcal F\twoheadrightarrow\mathcal G$，其核 $\mathcal K$ 仍相干。对 $0\to\mathcal K\to\mathcal F\to\mathcal G\to0$ 应用 V.10，
  得到 $\Gamma(U,\mathcal F)\to\Gamma(U,\mathcal G)$ 满射。此处用到的消失正是 $H^1(U,\mathcal K)=0$。
- V.3：取 V.8 所需的无环覆盖，故 $U_1,U_2$ 及 $U_{12}$ 均 Stein，且 $\mathcal F$ 相干。
  V.9 的二项复形从 $\Gamma(U_1,\mathcal F)\oplus\Gamma(U_2,\mathcal F)$ 映到 $\Gamma(U_{12},\mathcal F)$，微分为 $(s_1,s_2)\mapsto s_2|-s_1|$，两项都限制到 $U_{12}$。
  没有 $2$ 次项，故 $H^1$ 是该微分的余核。
- V.4：Cartan A 给每个点处全局截面的芽生成。用有限生成性选出在该点的有限子族，再缩小邻域，使同一子族在邻域生成。
  非紧空间的这些邻域可以没有有限子覆盖。例 V.5A 中 $n\in\mathbb Z$ 上的秩为 $|n|+1$，任给 $r$ 个截面都不能生成秩大于 $r$ 的茎。

### 附录 W

- W.1：在 $R=\mathbb C\{z\}$ 中，每个非零元素都唯一写成一个 $z$ 的幂乘单位，幂次是消失阶。
  任一非零理想由其中最小消失阶的元素生成，因此 $R$ 是局部主理想整环，唯一非零素理想为 $(z)$。
  于是 Krull 维数为 $1$，且 $\dim_\mathbb C(z)/(z^2)=1$，满足 W.1。对有限生成 $R$-模 $M$ 取满射 $R^b\to M$，
  其核是主理想整环上有限秩自由模的子模，故为有限自由模 $R^a$。由此得 $0\to R^a\to R^b\to M\to0$。
- W.2：在含 $p$ 的坐标邻域 $U$ 取 $t(p)=0$，则
  $0\to\mathcal O_U\xrightarrow{\cdot t}\mathcal O_U\xrightarrow{\operatorname{ev}_p}\mathbb C_p|_U\to0$ 正合。
  在 $p$ 处，消失的全纯芽可被 $t$ 整除；在其他点，$t$ 为单位且 skyscraper 的茎为零。
  若在整条曲线上写，第一项是由局部参数生成的可逆理想层 $\mathcal O_X(-p)$。
- W.3：用长度不超过 $n$ 的局部自由 resolution 计算 sheaf Ext；Hom 复形在次数 $>n$ 无项，故 cohomology 为零。
- W.4：W.5 的局部矩阵只是各邻域上的选择。要粘成一个向量丛复形，需要每次的分解项之间有逐项可逆的过渡矩阵，并与微分相容、满足三重交上的 cocycle 条件。
  W.5 并没有给出这些数据。全局构造通常先寻找有限秩向量丛满射到 $\mathcal F$，再对相干核迭代；这要有全局的生成或分解条件。

### 附录 X

- X.1：设分解为 $0\to E^{-2}\to E^{-1}\to E^0\to\mathcal F\to0$，令 $K=\operatorname{im}(E^{-1}\to E^0)$。
  正合性给出 $0\to E^{-2}\to E^{-1}\to K\to0$ 及 $0\to K\to E^0\to\mathcal F\to0$。
  先对第一列用长正合列和 X.1，得所有 $H^q(X,K)$ 有限维；再对第二列做同样推理，得 $H^q(X,\mathcal F)$ 有限维。
- X.2：有限过滤 $0=F_{-1}\subset F_0\subset\cdots\subset F_r=V$ 中每个 $F_i/F_{i-1}$ 有限维；短正合列归纳推出每个 $F_i$ 有限维。
- X.3：X.3 第一步要用全局拟同构 $E^\bullet\simeq\mathcal F$，将 $R\Gamma(\mathcal F)$ 换成 $R\Gamma(E^\bullet)$。
  只有局部分解时，无法在此步骤用全局向量丛的上同调作谱序列的输入，因而 X.1 的有限性无法沿 X.3 传播。
- X.4：Grauert finiteness 不要求全局 resolution；它直接处理任意紧复空间上的相干层。

### 附录 Y

- Y.1：例如已知 $\mathcal F',\mathcal F''$ 的比较。写 $H_a^q(\mathcal G)=H^q(X,\mathcal G)$、$H_h^q(\mathcal G)=H^q(X^{an},\mathcal G^{an})$。
  具体交换图如下，所有向下的箭头都是解析化的比较：
  $\begin{array}{ccccc}
  H_a^{q-1}(\mathcal F'') & {\to H_a^q(\mathcal F')} & {\to H_a^q(\mathcal F)} & {\to H_a^q(\mathcal F'')} & {\to H_a^{q+1}(\mathcal F')}\\
  \downarrow & \downarrow & \downarrow & \downarrow & \downarrow\\
  H_h^{q-1}(\mathcal F'') & {\to H_h^q(\mathcal F')} & {\to H_h^q(\mathcal F)} & {\to H_h^q(\mathcal F'')} & {\to H_h^{q+1}(\mathcal F')}
  \end{array}$。
  水平行是正合片段，四个外侧纵箭头为同构，五引理给中央同构。若要比较的是 $\mathcal F'$ 或 $\mathcal F''$，把五项窗口移到相应的中央项即可。
- Y.2：对相干的 $\mathcal H=\mathcal Hom_X(\mathcal F,\mathcal G)$ 应用 $H^0$ 比较，再用 sheaf Hom 相容：
  $\operatorname{Hom}_X(\mathcal F,\mathcal G)=H^0(X,\mathcal H)\xrightarrow{\sim}H^0(X^{an},\mathcal H^{an})\xrightarrow{\sim}
  \operatorname{Hom}_{X^{an}}(\mathcal F^{an},\mathcal G^{an})$。
  复合是解析化诱导的映射。两个条件给出它对每对对象都是双射。
- Y.3：标准二开覆盖在代数侧由仿射无环性计算，在解析侧由 Stein–Cartan B 计算。
  解析化把 Laurent 多项式送到同一函数的解析 Laurent 级数。在两侧，$H^0$ 的截面基由 $0\le k\le d$ 的 $z^k$ 给出，$H^1$ 的基由 $d<k<0$ 的 $[z^k]$ 给出。
  解析侧多出的无穷项在第四章的消元中分别来自两张图的整函数，因此不增加新的类。比较逐个保持上述基，两侧高于 $1$ 次均为零。
- Y.4：Y.6 的第 4 条使用 properness：经典 GAGA 在该范围内成立。附录 Q 的 $\mathbb A^1$ 表明缺少它时，$H^0$ 比较已可失败。
  第 1 条还需指定解析截面的拓扑及其凝聚化。第 2 条还需在目标 analytic/liquid 派生范畴中构造并检验比较。
  第 3 条还需证明比较函子与张量、内部 Hom 和迹等结构相容。例如张量相容性涉及比较函子的幺半结构。

### 附录 Z

- Z.1：若 $u\in\ker d_q\cap\ker d_{q-1}^\ast$，则两个像均为零，因而落在 $d_q^\ast$ 和 $d_{q-1}$ 的定义域中。
  于是 $u$ 属于 $\Delta_q$ 的定义域，且 $\Delta_q u=d_{q-1}0+d_q^\ast0=0$。
- Z.2：在有限维复形中 $\operatorname{im}d_{q-1}$ 是 $\ker d_q$ 的闭子空间。对它作正交分解，余项为 $\ker d_q\cap(\operatorname{im}d_{q-1})^\perp$。
  由伴随的定义，$(\operatorname{im}d_{q-1})^\perp=\ker d_{q-1}^\ast$，所以余项正是 $\ker\Delta_q$。
  每个商类便有唯一谐和代表，且该空间有限维。
- Z.3：令 $Q:\ker D_q\to\ker D_q/\operatorname{im}D_{q-1}$ 为商映射。若商 Hausdorff，则 $\{0\}$ 闭。
  连续性给出 $Q^{-1}(\{0\})=\operatorname{im}D_{q-1}$ 在 $\ker D_q$ 中闭。
  由于 $D_q$ 是闭算子，$\ker D_q$ 在环境 Hilbert 空间中闭，故此像也在环境中闭。
- Z.4：附录 Z 给向量丛上同调有限性；附录 X 在有全局有限 resolution 时把该有限性传播到相干层。

### 附录 AA

- AA.1：改动任一因子一个 $\bar\partial$-边界时，另一因子闭。Leibniz 规则把差值写成 $\pm\bar\partial\eta$，其中 $\eta$ 是 $(n,n-1)$-形式。由于 $\partial\eta=0$，有 $\bar\partial\eta=d\eta$，其积分由紧无边界情形的 Stokes 定理为零。
- AA.2：固定体积元 $\nu$，取源空间的 Hermitian 正交归一基 $(e_j)$，再取楔积与收缩配对下的互补次数对偶基 $(e^j)$，使 $\langle e_i,e^j\rangle=\delta_{ij}\nu$。若 $v=\sum_j v_je_j$，归一化的 Hodge 对偶为 $\star v=\sum_j\overline{v_j}e^j$。于是配对为 $(\sum_j|v_j|^2)\nu$，对非零 $v$ 非零。
- AA.3：Hodge star 给两侧谐和空间的共轭线性同构，故它们维数相同。配对左核为零给出从一侧到另一侧线性对偶的单射。另一侧有限维，所以它的对偶维数不变，该单射因而为同构。
- AA.4：若有全局有限局部自由分解，可逐项用向量丛对偶，再用有限截断把它拼成 $R\mathcal Hom(\mathcal F,\omega_X[n])$ 的公式。一般相干层可采用 AD.2–AD.3 的归一化对偶复形和导出对偶输入。把所得配对解释为有限维完美配对还需相干上同调有限性。

### 附录 AB

- AB.1：给定从有限自由层出发的矩阵映射，其核的局部截面就是列之间的全纯关系。Oka 相干性使这些关系能在一个开邻域上有限生成。对有有限表示的两个层，可用有限个生成元和已知关系把核的计算归约到这样的映射，得到 AB.3 的封闭性。
- AB.2：长正合列中 $H^1(U,F')=0$，故 $\Gamma(U,F)\to\Gamma(U,F'')$ 满射。
- AB.3：取支撑在 $x$ 的相干商 $\mathcal F/\mathcal I_x\mathcal F$，其全局截面是 $\mathcal F_x/\mathfrak m_x\mathcal F_x$。Cartan B 使这组剩余类有全局提升。提升一组基后，由 Nakayama 引理得到 $\mathcal F_x$ 的生成元。高阶 jet 商也可提升指定的有限阶数据。
- AB.4：对仿紧 Hausdorff 空间，层上同调由 Čech 上同调沿开覆盖细化取余极限得到。一个给定覆盖上的类即使非零，只要在某个细化上变成边界，它在余极限中就代表零。AB.5 恰好给出这个细化步骤。

### 附录 AC

- AC.1：点上的局部环是 $\mathbb C$；相干层就是有限生成 $\mathbb C$-模，即有限维向量空间。
- AC.2：紧 Riemann 曲面到点的结构映射 $f$ 为 proper。对相干层 $\mathcal F$，AC.1 给出点上的相干层 $R^q f_*\mathcal F$，它的唯一取值就是 $H^q(X,\mathcal F)$，由本组第 1 题知其有限维。
- AC.3：若 $\mathcal H^q(\mathcal F)$ 只在 $a\le q\le b$ 非零，且纤维复维数至多 $d$，拓扑 proper 换基与纤维覆盖维数界给 $R^pf_*\mathcal H^q(\mathcal F)=0$ 对 $p>2d$ 成立。这里在纤维上使用层的拓扑逆像。谱序列的总次数 $p+q$ 因而只落在 $[a,b+2d]$。
- AC.4：附录 X 从全局有限局部自由分解传播已知的向量丛有限性。Grauert 对任意相干解析层给出 proper 映射的直接像相干性，所以取靶为点时也涵盖没有所给分解或存在奇异点的紧复空间。

### 附录 AD

- AD.1：曲线中 $n=1$，配对为 $H^0(F)\times\operatorname{Ext}^1(F,\omega)\to\mathbb C$ 和 $H^1(F)\times\operatorname{Hom}(F,\omega)\to\mathbb C$。
- AD.2：局部自由性使 $\mathcal Hom(E,-)=E^\vee\otimes-$ 正合，所以 $R\mathcal Hom(E,\omega_X[n])\simeq(E^\vee\otimes\omega_X)[n]$。取第 $-i$ 次导出全局截面上同调得到 $H^{n-i}(X,E^\vee\otimes\omega_X)$。在共同选定 Serre trace 归一化后，求值再取 trace 正是 AA.3 的配对。
- AD.3：对任意复向量空间，代数对偶都是精确反变函子。因此 $H^{-i}(R\operatorname{Hom}_{\mathbb C}(C,\mathbb C))\cong H^i(C)^\vee$ 无需有限维。Grauert 在得到此同构之后提供有限维性，使评价配对在两侧都识别为对方的线性对偶。
- AD.4：纯维 Cohen–Macaulay 空间上，归一化对偶复形可由移位的典范层给出，该层在非 Gorenstein 时可能不可逆。非 Cohen–Macaulay 时，对偶复形还可能有多个非零上同调层。AD.3 仍可在这些情形使用归一化的对偶复形。

### 附录 AE

- AE.1：令 $Y=*$。点的 Todd 类为 $1$，Chern character 取向量空间类的维数，所以左侧为 $\sum_q(-1)^q\dim H^q(X,E)=\chi(X,E)$。到点的上同调推前是取最高次分量的积分，右侧即 AE.4。
- AE.2：对向量丛短正合列 $0\to E'\to E\to E''\to0$，Whitney 公式给 $\operatorname{ch}(E)=\operatorname{ch}(E')+\operatorname{ch}(E'')$。与固定的 $\operatorname{td}(T_X)$ 相乘后积分仍可加，故尊重 $K^0(X)$ 的短正合列关系。
- AE.3：使用 $Rg_\ast Rf_\ast=R(g\circ f)_\ast$ 和 $g_\ast f_\ast=(g\circ f)_\ast$。
- AE.4：奇异空间上的相干层可能没有有限局部自由分解，proper 推前也可能把完美复形送到有界相干但非完美的复形。用 $G_0$ 记录相干推前，或在已验证完美性保持的范围内用 $K_0(\operatorname{Perf})$。奇异情形的 Todd 修正另需适用的版本，例如 lci 情形的虚切丛。

### 附录 AF

- AF.1：写 $g=\sum_{k\ge0}g_k(z')z_n^k$。对 $f=z_n^d$，商是 $q=\sum_{k\ge d}g_k(z')z_n^{k-d}$，余数是 $r=\sum_{k<d}g_k(z')z_n^k$。于是 $g=qz_n^d+r$，次数界和唯一性都可逐系数核对。
- AF.2：由 AF.2，任意 $g$ 可唯一写成 $qf+r$，其中 $r$ 是次数小于 $d$ 的多项式。模去 $(f)$ 后余数与 $g$ 同类，所以这些幂生成。若次数小于 $d$ 的线性组合已经属于 $(f)$，余数唯一性还给它为零，故这些幂实际上构成一组基。
- AF.3：若 $g$ 的最低非零齐次项是 $g_m$，取 $a$ 使 $g_m(a)\ne0$，把新 $z_n$ 轴沿向量 $a$ 选取。则 $g(ta)$ 的首项是 $g_m(a)t^m$，可对该方向应用预备定理。坐标变化可逆，所以得到的有限生成结论能转回原坐标。
- AF.4：形式幂级数的除法在完备形式环中按系数递推即可。收敛幂级数还需给商和余数共同的正收敛半径，例如 AL.2 的同半径收缩界保证解得的幂级数在选定多圆盘内收敛。

### 附录 AG

- AG.1：二开覆盖中 0-cochain $(b_1,b_2)$ 的 coboundary 为 $b_2|_{12}-b_1|_{12}$。
- AG.2：$2$-cocycle 的分量 $c_{ijk}$ 在三重交叠上，闭性要求 $c_{jkl}-c_{ikl}+c_{ijl}-c_{ijk}=0$ 在四重交叠上成立。要把它化成边界，须在所有二重交叠选 $b_{ij}$，使 $c_{ijk}=b_{jk}-b_{ik}+b_{ij}$。AG.5 只处理二开覆盖的单条交叠数据，未提供这组同时相容的分解。
- AG.3：层上同调由开覆盖的 Čech 上同调沿细化取余极限得到。一个 cocycle 即使在原覆盖上不是边界，只要在某个细化上成为边界，其类即在余极限中为零。该步骤也允许使用共尾的 Stein 开覆盖。
- AG.4：Runge–Cousin 路线用紧集上的一致逼近及相干层版本，把交叠数据经细化分裂。$\bar\partial$ 路线用局部 Dolbeault 正合性和全局解方程的 $L^2$ 或积分核估计。附录 AH 对一般相干层的归约还要求给出全局有限自由分解。

### 附录 AH

- AH.1：$\mathbb C$ 是 Stein。在复维数一时 $(0,2)$-形式为零，所以光滑 Dolbeault 分解把 $H^1(\mathbb C,\mathcal O)$ 识别为 $\Gamma(\mathbb C,\mathcal A^{0,1})$ 对 $\bar\partial\Gamma(\mathbb C,\mathcal A^{0,0})$ 的商。这个商由 AH.4 为零。
- AH.2：若 $0\to\mathcal O^{r_1}\to\mathcal O^{r_0}\to\mathcal F\to0$，则长正合列中有 $H^q(X,\mathcal O^{r_1})\to H^q(X,\mathcal O^{r_0})\to H^q(X,\mathcal F)\to H^{q+1}(X,\mathcal O^{r_1})$。对 $q>0$，夹在 $H^q(X,\mathcal F)$ 两侧的项由 AH.5 为零，故中间项为零。
- AH.3：光滑 Dolbeault 复形要求用光滑余链写出原 cocycle 的原像。取加权最小范数解 $u$ 可同时保证 $\bar\partial u=\alpha$、$\bar\partial_\varphi^*u=0$。于是 $\Box_\varphi u=\bar\partial_\varphi^*\alpha$ 是椭圆方程，右侧光滑，所以 $u$ 光滑，可以用来证明类为零。
- AH.4：AH.6 只处理 Stein 流形上已给定全局有限自由分解的相干层。Cartan B 对 Stein 复空间上的任意相干层都给正次消没，还涵盖奇异空间。

### 附录 AI

- AI.1：当 $n\ge1$ 时，$H^0(\mathbb P^n,\mathcal O(m+d))=S_{m+d}$，其中 $S_k=0$ 对 $k<0$ 成立，故 $\Gamma_*(\mathcal O(d))=S(d)$。若 $n=0$，$\mathbb P^0$ 是一点，每个次数的全局截面均为 $\mathbb C$。在 $S=\mathbb C[X_0]$ 上，乘 $X_0$ 把相邻的两个一维次数同构起来，对应分次模 $\mathbb C[X_0,X_0^{-1}](d)$。
- AI.2：有限长度分次模只有有限个非零次数，故某个幂的每个 $X_i$ 都把它杀掉。在仿射图 $D_+(X_i)$ 上，伴随层的截面是反演 $X_i$ 后的零次部分，因而为零。各图覆盖 $\operatorname{Proj}S$，故伴随层为零。
- AI.3：若表示矩阵为 $(p_{ij})$，其中 $p_{ij}\in S_{b-a}$，则 $\operatorname{Hom}(\mathcal F,\mathcal G)$ 是 $H^0(\mathcal G(a))^{\oplus r}\to H^0(\mathcal G(b))^{\oplus s}$ 的核，映射为 $(s_i)_i\mapsto(\sum_i p_{ij}s_i)_j$。核表示恰好是能从有限自由表示下降到 $\mathcal F$ 的态射。
- AI.4：AI.2 保证高次截断有限生成，供 AI.1 用来构造相干代数层。截断仍给相同的伴随层，因为在 $D_+(X_i)$ 上，一个零次分式可将分子和分母同时乘足够高次的 $X_i$，使分子落入截断的范围。

### 附录 AJ

- AJ.1：若 $X$ 是光滑曲线，则 $f^!\mathbb C=\omega_X[1]$。
- AJ.2：有效 Cartier 除子的 Koszul 分解为 $[\mathcal O_X(-D)\to\mathcal O_X]$，放在次数 $-1,0$。对 $\mathcal O_X$ 取导出 Hom 后，得到次数 $0,1$ 的单射 $\mathcal O_X\to\mathcal O_X(D)$。余核为 $i_*\mathcal O_D(D)$，所以在 $D$ 上 $i^!\mathcal O_X\simeq\mathcal O_D(D)[-1]$。
- AJ.3：对两种局部分解 $(i,p)$ 与 $(i',p')$，必须比较 $i^!p^!$ 和 $i'^!p'^!$。比较须在三种分解之间满足相容性，才能在交叠上粘合并得到只依赖 $f$ 的函子。复合律还保证相应余单位给出的 trace 可以复合。
- AJ.4：取结构映射 $f:X\to *$，令 $G=\mathbb C$。左边是 $R\operatorname{Hom}_{\mathbb C}(R\Gamma(X,F),\mathbb C)$，右边是 $R\Gamma(X,R\mathcal Hom_X(F,f^!\mathbb C))$。用归一化 $f^!\mathbb C=\omega_X^\bullet$，再把伴随余单位识别为 trace，就是 AD.3。

### 附录 AK

- AK.1：令 $\xi=c_1(\mathcal O(1))$。在有理上同调中，$(a,b)\mapsto p^*a+p^*b\,\xi$ 给出 $H^k(X,\mathbb Q)\oplus H^{k-2}(X,\mathbb Q)\cong H^k(\mathbb P^1_X,\mathbb Q)$。这里是平凡射影丛，故 $\xi^2=0$，且沿纤维积分给 $p_*(1)=0$、$p_*(\xi)=1$。
- AK.2：记 $\pi:N\to Z$、$s:Z\to N$。拉回的 $\pi^*N$ 上有典范截面，其零点是零截面。对应 Koszul 分解的第 $k$ 项为 $\pi^*\bigwedge^k N^\vee$，所以 $[s_*\mathcal O_Z]=\sum_k(-1)^k[\pi^*\bigwedge^k N^\vee]=\pi^*\lambda_{-1}(N^\vee)$。对完美类 $a$ 再乘 $\pi^*a$，由投影公式得到 $[Rs_*]a$。
- AK.3：去掉吹起空间中零纤维的严格变换后，非零纤维上的嵌入就是 $Z\hookrightarrow X$，零纤维上的嵌入是 $Z\hookrightarrow C_{Z/X}$ 的零截面。正则嵌入时法锥才由法丛给出，随后可用带支集的变形比较把零截面计算传回原嵌入。
- AK.4：在 $f=p\circ i$ 的分解中，先对 $p$ 和 $Ri_*E$ 用 GRR，再把 $i$ 的 GRR 代入 $p_*$ 的括号内。用 $Rp_*Ri_*\simeq Rf_*$ 以及 $p_*i_*=f_*$，所得公式就是 $f$ 的 GRR。

### 附录 AL

- AL.1：此时 $a=0$，所以 $\Phi=0$；$q=H_d(g)$，$r_0=R_d(g)$。
- AL.2：Cauchy 估计给 $\|g_{m+d}\|_r\le\rho^{-m-d}\|g\|_{r,\rho}$，故 $\|H_d(g)\|_{r,\rho'}\le \rho^{-d}\sum_{m\ge0}(\rho'/\rho)^m\|g\|_{r,\rho}=\rho^{-d}(1-\rho'/\rho)^{-1}\|g\|_{r,\rho}$。
- AL.3：在同一个半径 $\rho'$ 上，Cauchy 估计给 $\|R_d(b)\|\le d\|b\|$。在圆周上用 $H_d(b)=(b-R_d(b))/w^d$ 再用最大模原理，得 $\|H_d\|\le(d+1)(\rho')^{-d}$。于是 $\|\Phi\|\le(d+1)(\rho')^{-d}\sum_i\|a_i\|_r(\rho')^i$，而 $\rho'$ 固定时各 $\|a_i\|_r$ 随 $r\to0$ 趋于零。
- AL.4：关系为 $w e_j-\sum_kT_{kj}e_k=0$。乘以 $w^{m-1}$ 得 $w^me_j=\sum_kT_{kj}w^{m-1}e_k$，对每个多项式项重复即可把 $w$ 移入系数矩阵；这组作用关系可与系数环上的关系合用。

### 附录 AM

- AM.1：$x\perp\operatorname{im}T$ 等价于 $\langle Tu,x\rangle=0$ 对所有 $u\in\operatorname{Dom}T$ 成立。由伴随的定义，这等价于 $x\in\operatorname{Dom}T^*$ 且 $T^*x=0$。对等式取正交补，得到 $\overline{\operatorname{im}T}=(\ker T^*)^\perp$。
- AM.2：若 $T^\ast v=T^\ast v'$，则 $v-v'\in\ker T^\ast$，而 $f\perp\ker T^\ast$，所以 $\langle f,v\rangle=\langle f,v'\rangle$。
- AM.3：完备度量允许选取趋于 $1$ 的紧支截断函数，且梯度的上界趋于零。截断时 $T_q$ 与 $T_{q-1}^*$ 的乘积法则误差都由梯度控制，故截断在两个图范数中收敛。再在紧支部分用 Friedrichs 正则化，就可把紧支光滑形式上的估计传到共同定义域。
- AM.4：平直度量下 $K_X^\vee$ 的曲率为零，$i\partial\bar\partial\varphi=i\,dz\wedge d\bar z=\omega$。AM.2 识别后的形式类型是 $(1,1)$，此时 $[\omega\wedge-,\Lambda]$ 的特征值为 $1$，故积分中的正项恰为 $\|u\|_\varphi^2$，给 $c=1$。

### 附录 AN

- AN.1：$H^0=\ker d$、$H^1=\operatorname{coker}d$。$E^0\xrightarrow{d}E^1\to H^1\to0$ 直接给出 $H^1$ 的有限表示。$H^0$ 由 AN.2 相干，局部选有限个核生成元，再选其有限个关系，得到 $\mathcal O_V^s\to\mathcal O_V^r\to H^0\to0$。不能把 $E^0\xrightarrow d E^1$ 当作核的表示。
- AN.2：秩至少 $r$ 等价于存在一个 $r\times r$ minor 非零，这是开条件；故秩下半连续。
- AN.3：令 $k=\mathbb C(y)$、$C=\operatorname{coker}d^q$。将 AN.6 的第二个短正合列张量 $k$ 时，$\operatorname{Tor}_1^A(C,k)$ 出现在 $B^{q+1}\otimes_A k\to E^{q+1}\otimes_Ak$ 的核。第一个短正合列中，$\operatorname{Tor}_1^A(B^{q+1},k)$ 同样出现在 $Z^q\otimes_Ak\to E^q\otimes_Ak$ 的核。$C$ 平坦时 $B^{q+1}$ 也平坦，因此两项都为零。
- AN.4：有限项的 Banach 复形每项仍可能无限维。取得有限秩自由复形后，还须验证它
  分别计算 $Rf_*\mathcal F$ 与各纤维复形，才能应用相干层对上同调的封闭性和有限矩阵
  的秩半连续性。

### 附录 AO

- AO.1：$A_n=\mathbb C[[t]]/(t^{n+1})$；相容条件是 $\mathcal G_{n+1}\otimes_{A_{n+1}}A_n\cong\mathcal G_n$。
- AO.2：因 $A$ Noetherian，取有限表示 $A^r\to A^s\to M\to0$。由 Artin–Rees 引理，有限模上的完备化正合，故 $\widehat M$ 是 $\widehat A^r\to\widehat A^s$ 的余核。对同一表示张量 $\widehat A$，右正合性给相同余核，比较正是所求自然映射。
- AO.3：层 Hom 在开集 $V$ 上给出 $\mathcal F|_V\to\mathcal G|_V$ 的态射，故取 $V=X$ 即得 $\operatorname{Hom}=H^0\mathcal Hom$。AO.5 的逐层 Hom 比较则用形式相干范畴的全忠实性，因为层 Hom 与单次加厚上的限制未必交换。
- AO.4：AI 用扭转后的高次全局截面构造有限生成分次模，随后取伴随层。AO 的形式方法先构造相容的加厚系统，再在 proper、完备基底的条件下用存在定理代数化。若起点是解析层，还须作解析与代数形式数据的比较，并验证形式数据能恢复解析层。单个真闭子空间的形式邻域不足以得到全局 GAGA。

### 附录 AP

- AP.1：右正合列为 $G_0(Z)\xrightarrow{i_\ast}G_0(X)\xrightarrow{j^\ast}G_0(U)\to0$。
- AP.2：若 $E'\to E\to E''\to E'[1]$ 是三角形，则 $[E]=[E']+[E'']$。在 AP.5 假设下，推前得到同类别中的三角形，故 $[Rf_*E]=[Rf_*E']+[Rf_*E'']$。用 $G_0$ 的上同调交错和表示时，三角形的长正合列在有限次数内逐项抵消，给同一个加法关系。
- AP.3：若 $W\subset Z$ 是整闭子簇，则 $i$ 在 $W$ 上同构到 $X$ 中的闭像 $i(W)$。所以维数保持且函数域次数为 $1$，从而 $i_*[W]=[i(W)]$。对循环组按线性延拓，并由 proper 推前的有理等价相容性下降到 Chow 群。
- AP.4：对光滑复代数簇之间的射影态射，取 $X\xrightarrow{i}\mathbb P_Y^N\xrightarrow{p}Y$。$i$ 正则，$p$ 是射影丛投影。AP.9 先对两因子使用各自的 GRR，再以两种推前的复合等式识别左、右两边。这一归约使用了嵌入的正则性。

### 附录 AQ

- AQ.1：由 AQ.1，$R\Gamma(X,\mathcal F)$ 的上同调有界且各次有限维。对一个表示复形，在每次循环空间内选边界空间的补空间，这些补空间给出带零微分的 $\bigoplus_q H^q(X,\mathcal F)[-q]$ 到原复形的拟同构。左侧是有限自由复向量空间组成的有界复形，故是完美对象。
- AQ.2：对紧 Riemann 曲面，$n=1$ 且 $\omega_X=K_X$。由于线丛 $L$ 局部自由，$R\mathcal Hom(L,K_X[1])\simeq L^{-1}\otimes K_X[1]$。取第 $-i$ 次导出全局截面上同调，AQ.3 给 $H^i(X,L)^\vee\cong H^{1-i}(X,L^{-1}\otimes K_X)$（$i=0,1$）。
- AQ.3：exact equivalence 保持短正合列、acyclic complex 和 quasi-isomorphism；逐项作用在 bounded complexes 上给三角范畴等价，quasi-inverse 由原等价的 quasi-inverse 逐项给出。
- AQ.4：HRR 左边的通常 Euler 特征 $\chi(X,E)=\sum_i(-1)^i\dim H^i(X,E)$ 要求每项维数有限，并且只有有限多个非零项。紧空间上分别用相干有限性与上同调维数界保证这两个条件，所得交错和是一个整数。

### 附录 AR

- AR.1-AR.4：Clausen-Scholze 复几何核心定理图谱的答案见 [volume-3/SOLUTIONS.md](volume-3/SOLUTIONS.md) 第 6 节。

## 卷四

[正文习题解答](volume-4/SOLUTIONS.md#正文习题)

### 附录 E

[卷四附录 E 题解](volume-4/SOLUTIONS.md#附录-e)

### 附录 F

[卷四附录 F 题解](volume-4/SOLUTIONS.md#附录-f)

### 附录 G

[卷四附录 G 题解](volume-4/SOLUTIONS.md#附录-g)
