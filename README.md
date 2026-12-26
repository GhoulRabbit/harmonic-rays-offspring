# Offspring averages and harmonic dimension on Galton–Watson trees

Zirun Nie · Qiuzhen College, Tsinghua University · Version 2.0, 26 December 2026

[Paper](paper.pdf) · [XeLaTeX source](paper.tex) · [Coefficient check](check_walk.py) · [First edition](https://github.com/GhoulRabbit/harmonic-rays-offspring/tree/v1.0)

## Offspring along the walk

We prove Lin’s conjecture and both parts of Question 2. Mean offspring increases strictly along the harmonic ray on (0,m) and along the biased walk on [1,m). We also obtain the critical deficit for infinite third moment.

[Version 1](https://github.com/GhoulRabbit/harmonic-rays-offspring/tree/v1.0) established the comparison with the harmonic ray, the monotonicity along that ray, and the dimension results. Version 2 adds the monotonicity of the mean along the walk. The walk proof controls the change of the stationary distribution using two constraints on the escape probability. It does not assume a second moment for the offspring distribution.

## Reproduction

Run `python check_walk.py` using Python 3. It expands the two polynomials in the proof of Lemma 4.3 in integer arithmetic. The lower and upper regions have 7,062 and 6,445 nonzero coefficients, respectively, all positive. The other steps of the proof are analytical. Compile paper.tex with XeLaTeX, Times New Roman and TeX Gyre Termes Math.

## Problem and version links

[Lin, conjecture following Theorem 2 and both parts of Question 2](https://arxiv.org/pdf/1707.01811#page=3) · [Paper page](https://ghoulrabbit.github.io/harmonic-rays-offspring/) · [Version 2.0](https://github.com/GhoulRabbit/harmonic-rays-offspring/tree/v2.0) · [Citation](CITATION.cff)

How do mean offspring numbers along a harmonic ray and a biased walk compare on a Galton–Watson tree? Do they increase with the bias toward the root? For every nonconstant leafless law of finite mean m, the ray sees strictly more offspring than the walk for 0 < λ < m. This comparison and the ray monotonicity hold in strict likelihood-ratio order. For the walk, the mean increases strictly on [1,m), even for infinite offspring variance. We determine the dimension deficit at criticality for infinite third moment, give a counterexample to convergence of the derivative to zero, and obtain an equivalent for infinite mean under a finite logarithmic moment.

在每个顶点至少有一个孩子、子代数有波动且均值 m 有限时，游走最终选定的射线经过的顶点平均有更多孩子。偏向根的权重 λ 增大时，射线上的平均子代数在 (0,m) 严格增加，沿整个游走的平均子代数在 [1,m) 严格增加。第二版补上了后一项，覆盖子代方差无穷的情形。

Zirun Nie. Offspring averages and harmonic dimension on Galton–Watson trees. Preprint, version 2.0, 26 December 2026. https://github.com/GhoulRabbit/harmonic-rays-offspring/tree/v2.0
