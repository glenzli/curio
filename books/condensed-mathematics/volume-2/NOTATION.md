# 第二卷符号约定

本卷沿用第一卷 [NOTATION.md](../volume-1/NOTATION.md)。

## 固定符号

- $\mathbf{CondAb}$：凝聚阿贝尔群范畴。
- $\mathbf{Solid}$：固体阿贝尔群范畴。
- $D(\mathbf{CondAb})$：固定 $\kappa$-层级凝聚阿贝尔群的无界导出稳定
  $\infty$-范畴；三角范畴陈述指其同伦范畴。
- $D_{\square}(\mathbb Z)$：solid 复形构成的派生范畴。
- $D_{\square}(B)$：交换代数对象 $B\in D_\square(\mathbb Z)$ 的稳定模范畴。
- $\mathbb Z^\square[S]$：profinite 集合 $S$ 上的自由 solid 阿贝尔群。
- $M^\square$：solidification。
- $L^\square$：solidification 的导出函子。
- $\otimes^{L,\square}$：派生 solid 张量积。
- $(A,\mathcal M)$：解析环。
- $(A,\mathcal M)\text{-}\mathbf{Mod}$：解析模范畴。
- $K_S^{\mathcal M}$：$\operatorname{Cone}(A[\underline S]\to\mathcal M[S])$。
- $L_{(A,\mathcal M)}$：解析化函子。
- $\mathcal M_p[S]$、$\mathcal M_{<p}[S]$：liquid 理论中的 $p$-型测度对象。
- $\mathbf{Liquid}_p$：满足 $\mathcal M_{<p}[S]$ 唯一延拓条件的凝聚阿贝尔群
  满子范畴，固定 $0<p\le1$。
- $\mathcal L_p(E)$：仅表示经典拓扑向量空间的关联凝聚模
  $\underline E(S)=\operatorname{Cont}(S,E)$ 已被证明属于
  $\mathbf{Liquid}_p$；不是额外 realization 对象。
- $(A,A^+)$：离散 Huber pair。
- $A^\square=(A,A)^\square$：有限生成 $\mathbb Z$-代数 $A$ 的解析环，
  其有界子环为 $A$。
- $(A,A_{\mathbb Z}^+)^\square$：相对 $\mathbb Z$ 的解析环，$A_{\mathbb Z}^+$
  是 $\mathbb Z$ 在 $A$ 中像的整闭包。
- $\operatorname{Spa}(A,A^+)$：Huber pair 的 valuation 空间。
- $f_!$：紧支撑推前。
- $f^!$：$f_!$ 的右伴随。
- $\omega_f=f^!\mathbf1_Y$：第七章的相对对偶对象，$\mathbf1_Y$ 是目标范畴的张量单位。

## 约定

- “输入定理”表示本卷使用但不在当前位置完整证明的正式定理。
- “第一卷”总是指 [凝聚数学讲义：第一卷](../volume-1/README.md)。
- 若某个公式需要集合论大小条件，默认沿用第一卷附录 A 的 universe 约定。
- 无下标测试对象 $S$ 属于 $\mathbf{ProFin}_\kappa$ 或
  $\mathbf{ED}_\kappa$；“所有集合 $I$”在固定层级正文中表示 $|I|<\kappa$。
- $R\operatorname{Hom}$ 表示取值于普通导出阿贝尔群的导出 Hom；
  $R\underline{\operatorname{Hom}}$ 表示内部凝聚导出 Hom。
- 附录 K 中 $\operatorname{Map}_{\mathcal C}$ 表示映射空间，
  $\operatorname{map}_{\mathcal C}$ 表示映射谱。全移位的映射空间判别等价于
  映射谱判别。
- $\operatorname{Cone}$ 在稳定增强中按 cofiber 解释，避免把三角范畴中的非函子性
  cone 当作已选定对象。
- “凝聚有效”指连续满射满足第五章定义 5.8 的 profinite 参数族局部提升。
  Fréchet 空间间的连续线性满射由推论 5.11 满足这一条件。“凝聚严格”用于
  同时满足像与商两项提升条件的复形，见命题 P.9。
