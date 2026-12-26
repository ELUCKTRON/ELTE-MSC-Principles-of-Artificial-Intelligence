# 08 - Introduction to Neural Networks

> Summary of lecture 08 of Principles of Artificial Intelligence. Not official material.

## The learning setup
In supervised learning (here: classification) we want a function learned *from data* instead of programmed by hand. A neural network computes that function; its parameters are the *weights*.

> **Definition (learning problem).** Given training pairs $`(\mathbf{x}_i, y_i)`$, find $f$ with $f(\mathbf{x}) \approx y$. Write $`\hat y_i = f(\mathbf{x}_i)`$. Tune the weights $\boldsymbol\theta$ so that $\hat y_i \approx y_i$ for most $i$, by minimising a loss $J(\boldsymbol\theta)$.

- **Training examples:** inputs together with the expected outputs; used to fit the weights.
- **Test examples:** unseen data used only to measure how well the model generalises.
- **Layers:** an input layer, one or more hidden layers and an output layer.
- **Output:** for classification, a vector of class probabilities; predict the class with the largest one.

Interactive tools like the TensorFlow Playground let you watch a small network learn decision boundaries.

## One layer as a matrix
A layer multiplies its input vector by a weight matrix, adds a bias vector and applies a non-linear *activation* element-wise.

> **Formula (dense layer).** $\mathbf{a} = h(W\mathbf{x} + \mathbf{b})$, e.g. $h$ = sigmoid. Stacking layers feeds each output $\mathbf{a}$ into the next layer.

> **Formula (activations).** Sigmoid: $\sigma(x) = \frac{1}{1+e^{-x}}$, squashes into $(0,1)$. ReLU: $\max(0,x)$, cheap and the usual choice for hidden layers.

Why non-linear: without $h$, a stack of layers collapses into one matrix product and could only model linear functions.

## Loss: binary cross-entropy
For two classes with labels $`y_i\in\{0,1\}`$ and predictions $\hat y_i\in[0,1]$:

$$J(\boldsymbol\theta) = -\frac{1}{N}\sum_{i=1}^{N}\Big[y_i\log\hat y_i + (1-y_i)\log(1-\hat y_i)\Big]$$

Only one of the two terms is active per example. Since $-\log x$ explodes as $x\to 0$, a confident wrong prediction is punished heavily, while a confident correct one costs almost nothing.

> **Example.** True label 1. Predicting 0.9 costs $-\log 0.9 \approx 0.105$; predicting 0.1 costs $-\log 0.1 \approx 2.30$.

## Gradient descent
> **Rule (gradient descent).** $`\boldsymbol\theta_{n+1} = \boldsymbol\theta_n - \eta\,\nabla J(\boldsymbol\theta_n)`$: step against the gradient, with learning rate $\eta$.

*Stochastic* gradient descent estimates the gradient on a small random batch instead of the whole data set, which is much cheaper per step.

> **Example.** $J(\theta)=\theta^2$, $\theta_0=3$, $\eta=0.1$: gradient $2\theta=6$, so $\theta_1 = 3-0.6 = 2.4$, then $2.4-0.48=1.92$, shrinking towards the minimum at 0.

> **Mistake.** A learning rate that is too large overshoots and can diverge; one that is too small makes training crawl.

## Neural networks in practice
Training runs on GPUs or TPUs. Modern language models have hundreds of millions to hundreds of billions of parameters and are trained on hundreds of billions of tokens, at costs only a few organisations can pay - so most people *fine-tune* pretrained models instead of training from scratch.

## NumPy toolkit for ML
The notebook part reviews the array tools used later.

- **Arrays and shape:** `np.array`, `.shape`, `.ndim`, `.dtype`, `.astype`. Rows come first (row-major); `a[0]` is the first row.
- **Element-wise vs matrix product:** `a * b` multiplies element by element; `a @ b` (or `.dot`) is the dot/matrix product; `.T` transposes.
- **Creating arrays:** `zeros`, `ones`, `eye`, `empty`, `arange`, `linspace`, `logspace`, `random.standard_normal`, `reshape`.
- **Tensors:** arrays with more than two axes, e.g. an RGB image has shape (height, width, channels).
- **Indexing and slicing:** `a[1:3, 1:]` submatrix, `a[:, 0]` column, `a[::-1]` reversed, negative indices from the end.
- **Boolean masks:** `a[a > 10]` keeps matching elements; `np.where(cond)` gives their indices.
- **New axes and joining:** `a[:, None]` makes a column; `concatenate`, `vstack`, `hstack`.
- **Broadcasting:** shapes are stretched automatically when compatible, e.g. (4,) with (2,4), or (5,1) with (4,) giving (5,4).
- **Reductions:** `sum`, `mean`, `std`, `min` with `axis=0` (down columns) or `axis=1` (along rows); `sort`, `argsort`, `linalg.norm`.

```
a = np.arange(6).reshape(2, 3)   # [[0 1 2], [3 4 5]]
a.sum(axis=0)                    # [3 5 7]   column sums
a * np.array([1, 10, 100])       # broadcast over rows
```

> **Pitfall.** `a[1]` is 1-D (shape (3,)) but `a[1:2]` is 2-D (shape (1,3)); the same `@` then gives a scalar in one case and a 1x1 matrix in the other.

**Sparse matrices** (`scipy.sparse`): text features such as bag-of-words vectors are almost all zeros, so store only the non-zeros. Use the CSR format for row access, and use the `scipy.sparse` versions of functions (`sps.hstack`, `sps.linalg.norm`) - the NumPy versions do not handle sparse input properly.

**Plotting** with matplotlib: `plt.plot(x, y)`, grids of subplots via `plt.subplots`, titles and axis labels, and a log scale (`set_yscale("log")`) for exponential data.

## In one minute
- A neural network is a parametrised function fitted to training pairs and judged on unseen test data.
- A layer computes $h(W\mathbf{x}+\mathbf{b})$; sigmoid and ReLU are the standard activations.
- Binary cross-entropy heavily punishes confident wrong predictions.
- Gradient descent: $\boldsymbol\theta \leftarrow \boldsymbol\theta - \eta\nabla J$; SGD uses mini-batches.
- Big models need GPUs/TPUs and huge data, so fine-tuning is the norm.
- NumPy: shapes, `*` vs `@`, slicing, boolean masks, broadcasting, axis-wise reductions; SciPy sparse for mostly-zero data.
