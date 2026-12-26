# 09 - Neural Networks in TensorFlow

> Summary of exercise sheet 09 of Principles of Artificial Intelligence. Not official material.

## What the sheets cover
Two notebooks on binary text classification:
1. **Basics:** turn short texts into bag-of-words vectors, build a small dense network in Keras, train it and see overfitting; first on startup pitch descriptions (deal or no deal), then on movie reviews (positive or negative).
2. **Custom training:** write the same kind of network by hand with `tf.Variable`, a forward pass, a loss and a mini-batch gradient-descent loop using `tf.GradientTape`. The exercise is to add a **second hidden layer** to the hand-written network.

## From text to vectors
> **Definition (bag of words).** A document becomes a vector with one entry per vocabulary word, holding how often the word occurs. Word order is lost.

`CountVectorizer(stop_words='english', min_df=2, max_df=0.95, max_features=5000)` drops very common English words, words in fewer than 2 documents and words in more than 95% of them, and keeps the 5000 most frequent. The result is a sparse matrix; Keras dense layers need `.toarray()` and `float32`.

> **Pitfall.** Data sorted by class (all negative reviews, then all positive) must be **shuffled** before splitting, or the test set contains only one class. `train_test_split(..., shuffle=True)` does it.

## A neuron and a layer
> **Formula (one layer).** $\mathbf{a} = \sigma(W\mathbf{x} + \mathbf{b})$: $W$ has one row of weights per neuron, $\mathbf{b}$ is the bias vector, $\sigma$ the activation applied element-wise. Stacking layers means feeding $\mathbf{a}$ into the next one.

- **Sigmoid** $\sigma(z) = 1/(1+e^{-z})$ squashes to $(0,1)$ - used on the output for a probability.
- **ReLU** $\max(0, z)$ - the usual hidden-layer activation; cheap and does not saturate for $z > 0$.
- Without the bias, an all-zero input always gives the same output $\sigma(0)$.

> **Formula (binary cross-entropy).** $L = -\frac{1}{N}\sum_{i=1}^{N} \big[y_i \log \hat y_i + (1-y_i)\log(1-\hat y_i)\big]$. A confident wrong prediction ($\hat y \to 0$ while $y = 1$) costs $-\log \hat y \to \infty$.

## Keras version
- `Sequential([Dense(20, relu), Dense(20, relu), Dense(1, sigmoid)])`
- `compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])`
- `fit(X_train, y_train, epochs=10, validation_split=0.1)`, then `evaluate(X_test, y_test)`.

> **Warning (overfitting).** Training accuracy near 100% with much lower test accuracy means the network memorised the training texts. A validation split during `fit` reveals it early; smaller networks, fewer epochs or more data help.

## Hand-written version
1. Create weights as `tf.Variable` with small random values, shapes `(neurons, features)` for $W$ and `(neurons, 1)` for $\mathbf{b}$.
2. **Forward pass:** $z = W_1 X + b_1$, ReLU, ..., output $z$ (logits, no sigmoid). Examples are **columns**, so the input batch is transposed.
3. **Loss:** `sigmoid_cross_entropy_with_logits` averaged over the batch - it applies the sigmoid internally in a numerically stable way.
4. **Mini-batches:** shuffle, cut into batches of 32.
5. **Update:** inside `with tf.GradientTape() as t:` compute the loss; `t.gradient(loss, params)` gives all gradients; apply $`w \leftarrow w - \eta \, \partial L / \partial w`$ with `assign_sub`.
6. **Accuracy:** a logit $< 0$ means predicted class 0, otherwise 1.

> **Rule (gradient descent step).** $w := w - \eta \dfrac{\partial L}{\partial w}$, with learning rate $\eta$ (0.3 here).

**Adding a hidden layer (the exercise):** create one more pair $W_{11}$ of shape (20, 20) and $b_{11}$ of shape (20, 1), insert $z = W_{11} a + b_{11}$ followed by ReLU into the forward pass, and add both variables to the gradient list and the update step.

> **Pitfall.** A new variable that is not in the list passed to `t.gradient` is never trained - it stays random.

## Worked example
$`W = \begin{pmatrix} 1 & 0 \\ -1 & 2 \end{pmatrix}`$, $\mathbf{x} = (1, 1)^T$, $\mathbf{b} = (0, -3)^T$: $W\mathbf{x} + \mathbf{b} = (1, -2)^T$; ReLU gives $(1, 0)^T$. An output neuron with weights $(2, 5)$ and bias $-1$ gives logit $2 \cdot 1 + 5 \cdot 0 - 1 = 1$, so $\hat y = \sigma(1) \approx 0.73$ - class 1. If the label is 1, the loss is $-\log 0.73 \approx 0.31$.

## Methods
- Bag-of-words features with `CountVectorizer`; sparse to dense conversion.
- Shuffled train/test split, validation split to watch overfitting.
- Dense ReLU layers, sigmoid output, binary cross-entropy, Adam (Keras).
- Manual forward pass with `tf.matmul`, logits loss, `GradientTape`, `assign_sub` updates on mini-batches.
- Extending a hand-written network by one layer.
