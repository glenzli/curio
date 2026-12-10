# 附录 B：经典语言与凝聚语言对照

同一个符号在这两套语言中可能作用于不同范畴。以下列出常用比较的条件。

## B.1 函数空间

| 经典对象 | 构造及条件 |
| --- | --- |
| 拓扑向量空间 $V$ | 凝聚向量空间 $S\mapsto\operatorname{Cont}(S,V)$ |
| Banach/Fréchet 空间 | 在第二卷的 $p$-liquid 输入下，其凝聚化带有对应的模结构 |
| 全纯函数、光滑形式的截面空间 | 先给出紧集上一致收敛或各阶导数拓扑，再应用 Fréchet 实现 |

## B.2 层与导出范畴

| 经典对象 | 构造及条件 |
| --- | --- |
| 相干解析层 $\mathcal F$ | 在 Clausen–Scholze 的局部模型中实现为零次相干对象 |
| 有界相干复形 | $C_X$ 是导出 liquid 拟相干范畴，比较相干对象时应指明所取的子范畴。$D_{\mathrm{pc}}(X)$ 只要求伪相干性，允许自由分解在一个方向上无限延伸 |
| 经典 $R\Gamma(X,\mathcal F)$ 与解析推前 | 识别两者需要所选相干实现与导出全局截面的比较 |
| Dolbeault resolution | 逐项凝聚化后，用相关商映射的 profinite 参数提升识别凝聚上同调 |

## B.3 对偶和推前

| 经典对象 | 凝聚/解析语言 |
| --- | --- |
| proper pushforward $Rf_*$ | Clausen–Scholze 的支撑比较在 proper 映射上给出 $f_!\simeq f_*$。用于相干子范畴时再检验保持性 |
| 紧支撑上同调 | 取 $f:X\to *$，在指定的六函子模型中计算 $f_!$ |
| 典范丛 $\omega_X$ | 光滑 $n$ 维时 $f^!\mathbf 1\simeq\omega_X[n]$。奇异情形须识别相应的对偶复形 |
| Serre trace | 识别对偶对象并核准归一化后，由 $f_!\dashv f^!$ 的余单位给出 |
| projection formula | $f_!(f^*M\otimes N)\simeq M\otimes f_!N$ |

## B.4 经典定理的翻译

| 经典定理 | 凝聚/解析表述 |
| --- | --- |
| 相干上同调有限性 | 对到点的推前，伪相干性给出各次有限性。加上上同调有界才可推出 perfect 性 |
| Serre duality | $f_!$ 与 $f^!$ 的对偶公式 |
| GAGA | algebraic 与 analytic 相干导出范畴比较 |
| Riemann-Roch | trace、Chern character 与 Todd class 的兼容性 |

来源及各定理的适用范围见[资料源](SOURCES.md)。
