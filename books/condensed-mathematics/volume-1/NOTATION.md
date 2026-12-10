# 符号约定

## 集合论与范畴

- 固定不可数强极限基数 $\kappa$ 与 Grothendieck universes
  $\mathcal U\in\mathcal V$，详见附录 A。测试空间底层集合基数小于
  $\kappa$，sheaf 值为 $\mathcal U$-小对象，相关范畴在 $\mathcal V$ 中讨论。
- $\mathbf{Set}$：集合范畴。
- $\mathbf{Ab}$：阿贝尔群范畴。
- $\mathbf{Top}$：拓扑空间范畴。
- $\mathbf{CHaus}_\kappa$：$\kappa$-小紧 Hausdorff 空间的选定骨架；
  无下标 $\mathbf{CHaus}$ 表示同一固定层级。
- $\mathbf{ProFin}_\kappa$：$\kappa$-小 profinite 集合骨架；无下标时同上。
- $\mathbf{ED}_\kappa$：$\kappa$-小极不连通紧 Hausdorff 空间骨架；无下标时同上。
- 对范畴 $\mathcal C$，记
  $$
  \widehat{\mathcal C}=\operatorname{Fun}(\mathcal C^{\operatorname{op}},\mathbf{Set})
  $$
  为 $\mathcal C$ 上的集合值预层范畴。
- Yoneda 嵌入记为
  $$
  y:\mathcal C\to \widehat{\mathcal C},\qquad
  U\mapsto h_U=\operatorname{Hom}_{\mathcal C}(-,U).
  $$

## 站点与 sheaf

- 若 $J$ 是 $\mathcal C$ 上的 Grothendieck 拓扑，记
  $$
  \operatorname{Sh}(\mathcal C,J)
  $$
  为 sheaf 范畴。
- 在凝聚站点上，基本覆盖族 $\{U_i\to U\}_{i\in I}$ 的 $I$ 有限且允许
  $I=\varnothing$。空族只覆盖空对象，并强制
  $F(\varnothing)=*$（阿贝尔群值时为零群）。
- 对覆盖族的 sheaf 条件常写为等化子：
  $$
  F(U)\longrightarrow \prod_i F(U_i)
  \rightrightarrows
  \prod_{i,j}F(U_i\times_U U_j).
  $$

## 凝聚对象

- $\mathbf{CondSet}=\mathbf{CondSet}_\kappa$：本书固定层级的凝聚集合范畴。
- $\mathbf{CondAb}=\mathbf{CondAb}_\kappa$：本书固定层级的凝聚阿贝尔群范畴。
- $\mathbf{Solid}$：固体阿贝尔群范畴。
- 对拓扑空间 $T$，其关联凝聚集合记为
  $$
  \underline T(S)=\operatorname{Cont}(S,T),
  \qquad S\in \mathbf{CHaus}.
  $$
- 对集合 $A$，若赋予离散拓扑，则 $\underline A$ 表示对应离散拓扑空间的凝聚集合。

## 同调代数

- $\operatorname{Hom}_{\mathbf{CondAb}}(A,B)$ 和
  $\operatorname{Ext}^n_{\mathbf{CondAb}}(A,B)$ 取值于普通阿贝尔群。
  $R\underline{\operatorname{Hom}}$ 表示内部派生 Hom，取值于凝聚阿贝尔群的导出范畴。
- $\operatorname{Tor}^R_i(M,N)$ 是凝聚 $R$-模。用同调次数表示时，
  它是 $H_i(P_\bullet\otimes_RN)$。把 $P_i$ 放在上同调次数 $-i$，
  就得到 $H^{-i}(M\otimes_R^LN)$。

## Solid 与解析符号

- 对 profinite 集合 $S$，
  $$
  \mathbb Z^\square[S]=\varprojlim_i\mathbb Z[\underline{S_i}],
  \qquad S=\varprojlim_iS_i,\ S_i\text{ finite}.
  $$
- $\mathbb Z^\square$ 表示 $\underline{\mathbb Z}$ 的固化。
- $M^\square$ 表示凝聚阿贝尔群 $M$ 的固化。
- 对有限生成离散 $\mathbb Z$-代数 $A$，$A^\square=(A,A)^\square$
  表示以 $A$ 为积分子环的解析环。相对解析环写作
  $(A,A_{\mathbb Z}^+)^\square$，其中 $A_{\mathbb Z}^+$ 是 $\mathbb Z$
  的像在 $A$ 中的整闭包。
- $\otimes^\square$ 表示固体张量积。
- $\otimes^{L,\square}$ 表示派生固体张量积。

## 证明用语

- “覆盖”默认指有限联合满射覆盖，除非所在站点另有说明。
- “满射”在 $\mathbf{CHaus}$ 中指底层集合上的满射连续映射。
- “满射”在凝聚群或凝聚模范畴中指余核为零，等价于覆盖上的局部提升。
- “商映射”指拓扑意义上的 quotient map。
