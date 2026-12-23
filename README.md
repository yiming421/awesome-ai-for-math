# Awesome AI for Math

A curated list of new mathematical results developed with AI. Each entry tracks **what the authors claim**, **how AI contributed** and **which part has a formal proof**.

**17 entries** · **5 areas** · **9 report Lean proofs** · Updated 2026-12-22

[Geometry](#geometry) · [Dynamics and analysis](#dynamics-and-analysis) · [Topology and algebra](#topology-and-algebra) · [Combinatorics](#combinatorics) · [Number theory](#number-theory)

[Suggest a paper](CONTRIBUTING.md) · [Download the data](papers.json) · [Research leads](WATCHLIST.md)

## Where to start

How far can a surface bend without stretching? [A flexible sphere](https://hexagonmath.org/2611.00534v1) pairs a geometric construction with a [Lean Challenge](https://github.com/Rogerhu12/continuous-flexibility). For a finite combinatorial proof, explore the [rank-five matroid verifier](https://github.com/zxcipo753/stanley-conjecture-all-rank-five-matroids). To compare a manuscript with a formal statement, follow the [Pisot correspondence guide](https://github.com/smilexiaoyu/formal-papers-2026/blob/485edd9b4e8e6631030c28d267f4d1120a91e65b/other/pisot/README.md).

## Reading the evidence

This first collection focuses on 2026 preprints by researchers in China and their collaborators. Related papers may overlap. We count a multipart series as one entry.

| Label | What the linked sources document |
| --- | --- |
| Paper | A manuscript and an account of AI involvement. Formal coverage is unconfirmed here. |
| Lean | The authors or project team report a formal proof for the stated scope. |
| In progress | A formalization project has a target and work remains. |

The summaries describe claims at the linked versions. Inclusion carries no endorsement of correctness or priority. A proof checker tests a formal statement. Matching that statement to the published claim takes a separate review. We link [independent run records](VERIFICATION.md) when available.

For Hexagon entries, see the manuscript page’s provenance statement for AI use. Hexagon identifiers and arXiv identifiers belong to separate catalogs.

## Geometry

For an $n$-dimensional manifold, write $s_n=n(n+1)/2$. Local embeddings work on a neighborhood of each point. Global embeddings use a single map on the entire manifold.

### [Local Janet–Cartan theorem](https://hexagonmath.org/2610.00378v4)

Wenchang Yang and Yi Wang · **Lean** · [Code](https://github.com/ivwumupy/JanetCartan)

Can smooth metrics reach the same local dimension as analytic ones? For $n\ge5$ the authors claim optimal dimensions $s_n$ for isometric embeddings and $s_n-1$ for conformal ones.

**AI contribution** — The authors report using generative AI to develop, refine and check proofs.

**Scope** — Tianjiao Nie formalized Theorem 1.1 on local isometric embedding. The maintainer reports a separate Challenge run. Its log is pending. The conformal claim lies outside this check.

### [A flexible closed sphere](https://hexagonmath.org/2611.00534v1)

Boyang Hu · **Lean** · [Code](https://github.com/Rogerhu12/continuous-flexibility)

A smooth embedded sphere in three-space bends through a periodic family of isometric embeddings. Its shape changes even as area and enclosed volume stay fixed.

**AI contribution** — GPT-6 Astra Pro helped develop the arguments. Claude Fable 5.2 helped revise them.

**Scope** — Theorem A. The repository pairs FlexibleSphere.exists_closedBending with a Mathlib-only Challenge and supplies comparator.json.

### [Global embedding in the critical dimension](https://hexagonmath.org/2612.01106v1)

Wenchang Yang and Yi Wang · **In progress** · [Code](https://github.com/yang-wc25/global-isometric-embedding-lean)

For $n\ge 2^{256}$ the manuscript claims an embedding into $\mathbb R^{s_n}$ for every smooth boundaryless Riemannian manifold, including noncompact ones.

**AI contribution** — The authors report using generative AI to develop, refine and check proofs.

**Scope** — The Lean target assumes compactness and asks for some universal threshold. Even a proof of that target would leave the explicit bound and noncompact case open.

### [Small images for parallelizable manifolds](https://hexagonmath.org/2610.00690v1)

Wenchang Yang and Yi Wang · **Lean** · [Code](https://github.com/yang-wc25/global-embedding-lean)

For $n\ge3$, a global isometric embedding into dimension $s_n+1$ is claimed to fit inside an arbitrarily small ball.

**AI contribution** — The authors report using generative AI to develop, refine and check proofs.

**Scope** — The repository covers the closed parallelizable case and reports a Comparator run on its main endpoint.

### [A constant gap for closed manifolds](https://hexagonmath.org/2611.00153v1)

Yi Wang and Wenchang Yang · **Paper**

The proposed global bound $s_n+28$ leaves a fixed number of extra coordinates regardless of dimension.

**AI contribution** — The authors report using generative AI to develop, refine and check proofs.

**Scope** — Closed smooth manifolds. No high-dimensional threshold in this statement.

### [Five extra coordinates in high dimension](https://hexagonmath.org/2611.00824v1)

Wenchang Yang and Yi Wang · **Paper**

The proposed bound drops to $s_n+5$ for closed manifolds once $n\ge10^{62}+4$.

**AI contribution** — The authors report using generative AI to develop, refine and check proofs.

**Scope** — The threshold matters when comparing this with the uniform +28 result.

### [Two Hamiltonian fixed points](https://arxiv.org/abs/2609.33626)

Hao Jiao · **Paper** · [AI source](https://www.yaumathai.cn/en/achievements)

A proposed smooth Hamiltonian example on $S^2\times S^2$ has two fixed points, below the predicted three.

**AI contribution** — The Yau Laboratory Alliance credits AI with helping construct the Hamiltonian.

**Scope** — The claim concerns the degenerate Arnold conjecture. The AI attribution comes from the institution.

[Back to top](#awesome-ai-for-math)

## Dynamics and analysis

### [The codimension-one case of Ghys’s conjecture](https://arxiv.org/abs/2609.37695)

Jiesong Zhang · **Lean** · [AI source](https://www.shlab.org.cn/shlab-s2-ghys)

A classification of codimension-one holomorphic Anosov diffeomorphisms would settle the conjecture in complex dimension three.

**AI contribution** — Shanghai AI Lab describes Intern-S2 helping develop proof ideas in collaboration with Disheng Xu and Jiesong Zhang.

**Scope** — The lab reports four main theorems formalized. Higher codimension in general remains outside this entry.

### [Pure discrete spectrum for irreducible Pisot substitutions](https://hexagonmath.org/2612.04443v1)

Chunqing Liu and Chuyu Liu · **Lean** · [Code](https://github.com/google-deepmind/formal-papers/commit/c563da3cfb34c6d5f92a43ef54308b0029b3ff4e)

The paper connects a condition on substitution matrices to pure discrete spectrum for the associated shift and tiling flow.

**AI contribution** — ChatGPT Pro assisted with the proof.

**Scope** — PaperLib records both conclusions of Theorem 1.1.

### [An additive inequality for the hyperbolic metric](https://hexagonmath.org/2612.00715v1)

Quanyu Tang · **Lean**

How do hyperbolic densities change when two simply connected subdomains intersect? The paper gives the additive bound conjectured by He and Tang.

**AI contribution** — ChatGPT helped develop the argument. Codex helped formalize it.

**Scope** — The author reports Palomar Comparator checks using Lean, NanoDa and con-ron for the main theorem.

[Back to top](#awesome-ai-for-math)

## Topology and algebra

### [Property (T) for mapping class groups](https://hexagonmath.org/2612.01223v1)

Wenchang Yang · **Paper**

For orientable surfaces of positive genus with marked points, the proposed classification puts the cutoff for Kazhdan’s property (T) and vanishing virtual first Betti number at genus five.

**AI contribution** — The author reports using generative AI to develop, refine and check proofs.

**Scope** — The genus-four construction below overlaps this classification.

### [Ivanov’s conjecture in genus four](https://hexagonmath.org/2612.00945v1)

Wenchang Yang · **Paper**

The proposed counterexample is a finite-index normal subgroup of the genus-four mapping class group with first Betti number at least 162.

**AI contribution** — The author set the direction. AI assistants helped develop the proof and exact-arithmetic scripts.

**Scope** — The reported Python checks concern identities and relations within the construction.

### [Real matrix spaces of high minimum rank](https://hexagonmath.org/2612.01101v1)

Wenchang Yang and Yi Wang · **Paper**

How large can a real matrix space be if every nonzero member has corank below a fixed cutoff? The proposed bounds use the 2-adic valuation of a determinantal degree.

**AI contribution** — The authors report using generative AI to develop, refine and check proofs.

**Scope** — The bounds depend on parity. This is a related linear algebra problem with its own hypotheses.

[Back to top](#awesome-ai-for-math)

## Combinatorics

### [Stanley’s pure O-sequence conjecture in rank five](https://hexagonmath.org/2612.01255v1)

Qian Peng and Peiwei Wu · **Lean** · [Code](https://github.com/zxcipo753/stanley-conjecture-all-rank-five-matroids)

The authors claim that the h-vector of every finite rank-five matroid is a pure O-sequence, linking matroid independence to counting monomials by degree.

**AI contribution** — Antigravity helped explore proofs, write verification scripts and formalize the result.

**Scope** — The repository includes the main theorem and a standalone verifier. The rank restriction is essential.

[Back to top](#awesome-ai-for-math)

## Number theory

### [Automorphic realization over global function fields](https://hexagonmath.org/2611.00398v1)

Boyang Hu · **Paper**

The three papers seek a converse to V. Lafforgue’s parametrization. Under the stated group and characteristic restrictions, each semisimple elliptic parameter would arise from a cusp form over the original field.

**AI contribution** — GPT-6 Astra Pro helped develop the arguments. The author describes revisions with Claude and model-assisted review.

**Scope** — Part I depends on existence results in [Part II](https://hexagonmath.org/2611.00399v1) and [Part III](https://hexagonmath.org/2611.00402v1).

### [Corrádi–Kátai under GRH](https://hexagonmath.org/2612.01196v2)

Yongkang Li, Yuchang Liu, Zhengwang Luo and Xidan Song · **Lean** · [Code](https://github.com/Goldbach-Proofs/binary-goldbach-chowla)

The binary conjecture predicts cancellation in the reflected Liouville correlation. The authors present a Lean deduction under GRH for Dirichlet L-functions.

**AI contribution** — Community contributors supervised AI coding agents during formalization.

**Scope** — **Conditional on GRH.** The separate proof effort for that assumption is outside this entry.

### [Goldbach exceptional sets at an exact endpoint](https://hexagonmath.org/2612.00686v1)

Yafu Wang · **Lean** · [Code](https://github.com/wangyafu/goldbach-endpoint-29-225)

The manuscript studies how many even integers lack a two-prime representation and gives additive energy bounds for growing orders.

**AI contribution** — The author reports using GPT-6.2 Sol and Gemini 4 Neon in research and formalization.

**Scope** — The end-to-end Lean claim is at $t=29/225$. The stronger $3087/25000$ argument has a different verification boundary.

[Back to top](#awesome-ai-for-math)
