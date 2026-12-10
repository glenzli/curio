# Appendix B: A Dictionary Between Classical and Condensed Geometry

A symbol can act in different categories in the two languages. Here are the conditions for the comparisons used most often.

## B.1 Function Spaces

| Classical object | Construction and hypotheses |
| --- | --- |
| Topological vector space $V$ | The condensed vector space $S\mapsto\operatorname{Cont}(S,V)$ |
| Banach or Fréchet space | Under the $p$-liquid input from Volume II, its condensation carries the corresponding module structure |
| Spaces of holomorphic functions or sections of smooth forms | Equip them with the topology of uniform convergence on compact sets, or of convergence of derivatives of all orders, and use the Fréchet realization |

## B.2 Sheaves and Derived Categories

| Classical object | Construction and hypotheses |
| --- | --- |
| Coherent analytic sheaf $\mathcal F$ | Realized as a coherent object in degree zero in the local model of Clausen–Scholze |
| Bounded coherent complex | $C_X$ is the derived liquid quasi-coherent category. Specify the subcategory when comparing coherent objects. $D_{\mathrm{pc}}(X)$ requires only pseudo-coherence, which permits free resolutions that are unbounded in one direction |
| Classical $R\Gamma(X,\mathcal F)$ and analytic pushforward | Their identification requires comparison between the chosen coherent realization and derived global sections |
| Dolbeault resolution | After termwise condensation, identify condensed cohomology using profinite parameter lifting for the relevant quotient maps |

## B.3 Duality and Pushforward

| Classical object | Condensed or analytic formulation |
| --- | --- |
| Proper pushforward $Rf_*$ | The support comparison of Clausen–Scholze gives $f_!\simeq f_*$ for proper maps. Verify preservation when restricting to coherent subcategories |
| Cohomology with compact support | Let $f:X\to *$ and compute $f_!$ in the specified six-functor model |
| Canonical bundle $\omega_X$ | If $X$ is smooth of dimension $n$, then $f^!\mathbf 1\simeq\omega_X[n]$. In the singular case identify the relevant dualizing complex |
| Serre trace | Identify the dualizing object and check its normalization, then take the counit of $f_!\dashv f^!$ |
| Projection formula | $f_!(f^*M\otimes N)\simeq M\otimes f_!N$ |

## B.4 Classical Theorems in Condensed Form

| Classical theorem | Condensed or analytic formulation |
| --- | --- |
| Finiteness of coherent cohomology | For pushforward to a point, pseudo-coherence gives finiteness in each degree. Cohomological boundedness is also needed for perfection |
| Serre duality | The duality formula for $f_!$ and $f^!$ |
| GAGA | Comparison of algebraic and analytic coherent derived categories |
| Riemann–Roch | Compatibility of the trace, Chern character, and Todd class |

See [Sources](SOURCES.md) for references and the scope of each theorem.
