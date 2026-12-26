# Offspring along harmonic rays and the dimension of harmonic measure on Galton–Watson trees

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 26 December 2026

[Paper](paper.pdf) · [Source](paper.tex) · [Checksums](SHA256SUMS)

We prove Lin’s conjecture on offspring along the harmonic ray versus the biased walk, in strict likelihood-ratio order, and determine the critical dimension deficit for all finite-mean offspring laws with infinite third moment.

[Shmalo](https://doi.org/10.5281/zenodo.25232949) established strict increase of harmonic dimension. We answer the rate question in Open Problem 2, disprove the proposed vanishing of the derivative in Problem 3, and answer Problem 4. The near-critical concavity question in Problem 2 and the walk component of Lin’s Question 2 remain open in this paper.

## Verification

Compile paper.tex with XeLaTeX until the references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The paper gives mathematical proofs. This version does not include a Lean formalization.

## Problem and version links

[Lin, conjecture following Theorem 2 and the first part of Question 2](https://arxiv.org/pdf/1707.01811#page=3) · [Paper page](https://ghoulrabbit.github.io/harmonic-rays-offspring/) · [Version 1.0](https://github.com/GhoulRabbit/harmonic-rays-offspring/tree/v1.0) · [Citation](CITATION.cff)

On a Galton–Watson tree, how does the offspring distribution along a harmonic ray compare with that along a biased random walk, and how does harmonic dimension behave near criticality? For a nonconstant leafless law with finite mean m, both the ray-to-walk likelihood ratio and the ray likelihood ratio at a larger versus a smaller bias are strictly increasing in the number of children throughout 0 < λ < m. We obtain a sharp equivalent for the dimension deficit if the third moment is infinite, exhibit a power-law family for which the derivative does not tend to zero, and give a relative-error estimate for infinite mean under a finite logarithmic moment.

偏向根的随机游走在树上反复往返，最终选定一条通向无穷远的射线。子代数有波动、至少为一且均值有限时，沿这条射线看到的平均子代数严格高于沿游走看到的值，并随偏置增大而严格上升。论文还给出三阶矩无穷时的临界维数亏损等价式和均值无穷时的增长率。

Zirun Nie. Offspring along harmonic rays and the dimension of harmonic measure on Galton–Watson trees. Preprint, version 1.0, 26 December 2026. https://github.com/GhoulRabbit/harmonic-rays-offspring/tree/v1.0
