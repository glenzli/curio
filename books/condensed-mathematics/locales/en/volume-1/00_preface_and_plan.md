# Preface — Why Condensed Mathematics?

Give the additive group of real numbers the discrete topology and the usual topology in turn. The sequence $(1/n)_{n\ge 1}$ converges to $0$ in the usual topology and fails to converge in the discrete topology. Can a single continuous map record the difference? The isolated points in a parameter space record the terms of the sequence, and a nonisolated point records its limit. Once a continuous family is restricted to the members of a cover, we must check that the restrictions agree on overlaps. This leads to the sheaf condition for condensed sets.

## 0.1 Recording convergence with a compact parameter space

Let $S=\mathbb N_{\ge1}\cup\{\infty\}$. The integer points are isolated. A neighborhood of $\infty$ contains $\infty$ and all but finitely many positive integers. This space is compact Hausdorff. The member of an open cover containing $\infty$ leaves only finitely many points to cover, and $\{n\}$ and $S\setminus\{n\}$ separate $n$ and $\infty$.

Define $a:S\to\mathbb R$ by $a(n)=1/n$ and $a(\infty)=0$. Its continuity into the usual real line uses exactly the convergence $1/n\to0$. With a discrete target, the preimage of $\{0\}$ is $\{\infty\}$, which is not open in $S$. Testing on a single point gives the same underlying set $\mathbb R$ in both cases. Continuous families on $S$ already distinguish the two topologies.

## 0.2 Testing lifts on a cover

The identity function from the discrete real group to the usual real group, $j:\mathbb R_{\rm disc}\to\mathbb R$, is a continuous group homomorphism. Since its underlying function is a bijection, it has both cancellation properties and is both monic and epic in the category of topological abelian groups. Its inverse is discontinuous. Thus this category lacks the property of abelian categories that every monic epimorphism is an isomorphism.

For the continuous family $a$ above, ask whether there is a finite jointly surjective family $q_i:S_i\to S$ of maps from compact Hausdorff spaces such that every $a\circ q_i$ lifts continuously along $j$. If there were lifts $a_i:S_i\to\mathbb R_{\rm disc}$, compactness would force every $a_i$ to have finite image. Joint surjectivity would then make $a(S)=\bigcup_i j(a_i(S_i))$ finite, contradicting $a(n)=1/n$.

Condensed mathematics represents $T$ by the contravariant functor $S\mapsto\operatorname{Cont}(S,T)$ on compact Hausdorff test spaces. Restriction is precomposition. Our covers are finite jointly surjective families. Chapters 1 and 2 express covers and matching conditions using equalizers. Chapter 3 uses them to define condensed sets. Chapter 4 returns to $j$ and uses a local lifting criterion to describe its cokernel in condensed abelian groups. A first reading requires basic point-set topology, functors, and finite limits. See the [Volume I contents](README.md) for dependencies and further reading.

## Exercises

[Solutions to this chapter](SOLUTIONS.md#preface)

<div data-mb-exercise="v1-0-1">

**Exercise 0.1.** Given a discrete set $D$, describe all continuous maps $S\to D$ in terms of sequences and specify their values at $\infty$.

</div>

<div data-mb-exercise="v1-0-2">

**Exercise 0.2.** Let $T$ be a topological space. Explain why $S\mapsto \operatorname{Cont}(S,T)$ is contravariant. That is, explain how a continuous map $S'\to S$ induces a map $\operatorname{Cont}(S,T)\to \operatorname{Cont}(S',T)$.

</div>

<div data-mb-exercise="v1-0-3">

**Exercise 0.3.** Let $K$ be compact Hausdorff, and let $b:K\to\mathbb R$ be continuous. Prove that $b$ lifts continuously along $j$ over some finite jointly surjective cover if and only if $b(K)$ is finite.

</div>
