# 13 - Unsupervised Learning

> Summary of lecture 13 of Principles of Artificial Intelligence. Not official material.

## Where it fits
Supervised learning fits a function to *labelled* data (classification: discrete labels; regression: numbers). Unsupervised learning gets data *without labels* and looks for structure in it. Other paradigms: semi-supervised learning (few labels, many unlabelled items), reinforcement learning (rewards from an environment), and evolutionary methods such as neuroevolution.

This lecture covers three tools: clustering, dimensionality reduction and autoencoders.

## Clustering
> **Definition (clustering).** Split items into groups (*clusters*) so that items within a group are as similar as possible and items in different groups are as different as possible. Items are usually points in $\mathbb{R}^n$ or nodes of a graph.

Applications: customer segmentation, grouping documents (bag of words) by topic or grouping search results, inducing word senses from contexts, finding servers that are busy at the same times.

| Kind | Meaning |
|---|---|
| Hard | each item belongs to exactly one cluster |
| Soft | each item has a weight (degree of membership) for every cluster |
| Overlapping | an item may be in several clusters, but membership is yes/no |
| Hierarchical | clusters form a tree; members of a child cluster also belong to its parent |

Clusters also appear by themselves in learned representations: plotting word embeddings in 2-D (t-SNE) shows words with similar meaning lying together.

## k-means (hard clustering)
> **Definition (k-means problem).** Given $k$, choose clusters $S_1,\dots,S_k$ with centroids $\mu_i$ (cluster means) minimising $\sum_{i=1}^{k}\sum_{x\in S_i}\lVert x-\mu_i\rVert^2$, which equals minimising $\sum_i \frac{1}{2|S_i|}\sum_{x,y\in S_i}\lVert x-y\rVert^2$ (within-cluster pairwise distances).

The exact problem is NP-hard, so we use a heuristic that only reaches a *local* optimum.

> **Method (Lloyd's algorithm).** Initialise $k$ centroids (pick $k$ random points, or assign points to random clusters and take their means). Repeat until nothing changes: (1) assign each point to its nearest centroid; (2) recompute each centroid as the mean of its points.

> **Example (1-D).** Points 1, 2, 9, 10, 11 with $k=2$, start centroids 1 and 2. Assign: {1} and {2, 9, 10, 11}; means 1 and 8. Assign: {1, 2} and {9, 10, 11}; means 1.5 and 10. Assign again: unchanged, so stop.

> **Pitfall.** (a) $k$ too small merges real groups; $k$ too large splits them. (b) A bad start gives a poor local optimum - run several random initialisations and keep the best. (c) k-means assumes compact, roughly round clusters around a centre; elongated, ring-shaped or nested clusters are cut wrongly.

Uses shown in examples: colour quantisation of images (cluster pixel colours) and document clustering.

## Topic models (soft clustering)
A topic model asks which topics a document is about and which words make up each topic. A document is a weighted mix of topics; a topic is a weighted set of words.

> **Definition (Latent Semantic Analysis).** Take the word-document matrix $X$ and approximate it by a truncated SVD $X\approx U S V^{\top}$ keeping only the largest few singular values. $U$ relates words to topics, $S$ gives each topic's strength, $V^{\top}$ relates topics to documents.

Variants with extra regularisation (e.g. group sparsity) give cleaner topics, such as {aircraft, air, flight} or {vowel, voice, consonant}. Coherent word groups can even be used to generate "odd one out" puzzles.

## Dimensionality reduction
Real data often lie near a low-dimensional surface inside a high-dimensional space (like a rolled-up sheet, or images of one letter at different rotation angles). Reasons to reduce dimensions: visualisation, noise removal, faster and easier learning, spotting new relationships in a plot, or needing a dense compact representation.

### Covariance and correlation
> **Formula (covariance).** $\mathop{\mathrm{cov}}(X,Y)=E[(X-E X)(Y-E Y)] = E[XY]-E[X]E[Y]$. Positive: $X$ and $Y$ tend to be above (or below) their means together.

> **Formula (Pearson correlation).** $\rho_{X,Y}=\dfrac{\mathop{\mathrm{cov}}(X,Y)}{\sigma_X\sigma_Y}\in[-1,1]$; the sample version is $r=\dfrac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum_i(x_i-\bar x)^2}\sqrt{\sum_i(y_i-\bar y)^2}}$.

> **Mistake.** Reading correlation as "how related" in general. It only captures *linear* relationships: very different data sets (a line, a curve, an outlier) can share the same correlation (about 0.82 in the classic example), and a perfect non-linear dependence can have correlation 0. Always plot the data.

> **Definition (covariance matrix).** For a random vector $X$, $\Sigma_{ij}=\mathop{\mathrm{cov}}(X_i,X_j)$. The diagonal holds the variances; the matrix is symmetric.

### Principal component analysis (PCA)
PCA rotates the coordinate system to orthogonal axes ordered by variance: the first *principal component* is the direction along which the projected data vary most, the second the next-most among directions orthogonal to the first, and so on. Coordinates in the new system are uncorrelated. Reduce dimension by dropping the low-variance axes.

> **Formula (first component).** $w_{(1)}=\arg\max_{\lVert w\rVert=1}\lVert Xw\rVert^2=\arg\max_{w}\dfrac{w^{\top}X^{\top}Xw}{w^{\top}w}$. This Rayleigh quotient is maximised by the eigenvector of $X^{\top}X$ with the largest eigenvalue; likewise for the later components.

> **Method (PCA).** (1) Centre the data (subtract the mean of each feature). (2) Compute $Q=X^{\top}X$ (proportional to the covariance matrix). (3) Find its eigenvalues and eigenvectors. (4) Eigenvectors = principal components, sorted by eigenvalue (= variance). (5) Keep the top $k$ and project: $T = XW_k$.

> **Rule (PCA via SVD).** If $X=U\Sigma W^{\top}$ then $X^{\top}X=W\Sigma^{\top}\Sigma W^{\top}$, so the columns of $W$ are the principal components and the singular values are the square roots of the eigenvalues.

> **Example.** Centred points $(-1,-1),(0,0),(1,1)$: all variance lies along $(1,1)/\sqrt2$, which is the first component; projecting onto it keeps all information in one coordinate ($-\sqrt2, 0, \sqrt2$).

> **Pitfall.** PCA is linear: it cannot unroll curved structures. It is also sensitive to feature scales - standardise features first, otherwise the feature with the largest units dominates.

## Autoencoders
> **Definition (autoencoder).** A network trained to reproduce its input through a narrow hidden layer: encoder $h=\sigma(Wx+b)$, decoder $x'=\sigma'(W'h+b')$, loss $L(x,x')=\lVert x-x'\rVert^2$. The hidden layer is a learned compressed representation.

A simple linear autoencoder ends up spanning the same subspace as PCA; non-linear and deeper ones go beyond it. Variants: *denoising* (reconstruct clean input from a corrupted one), *sparse* (force a sparse hidden code), *variational* (VAE; probabilistic, approximates the posterior and can generate new samples). Autoencoders were also used to pretrain deep networks layer by layer.

## In one minute
- Unsupervised learning finds structure in unlabelled data.
- Clustering can be hard, soft, overlapping or hierarchical.
- k-means alternates "assign to nearest centroid" and "recompute means"; local optimum only - choose $k$ carefully and restart several times.
- Topic models (e.g. LSA = truncated SVD of the word-document matrix) are soft clustering of documents and words.
- Correlation measures only linear dependence; plot the data.
- PCA: eigenvectors of $X^{\top}X$ on centred data, ordered by variance; computed via SVD; linear and scale-sensitive.
- Autoencoders learn compressed codes by reconstructing their input.
