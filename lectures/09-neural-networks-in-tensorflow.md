# 09 - Neural Networks in TensorFlow

> Summary of lecture 09 of Principles of Artificial Intelligence. Not official material.

## From text to numbers: bag of words
A neural network needs fixed-length numeric vectors. The simplest text encoding counts words.

> **Definition (bag of words).** Each document becomes a vector with one entry per vocabulary word, holding how often that word occurs. Word order is lost.

In scikit-learn, `CountVectorizer` builds the vocabulary and the count matrix. Useful options: `stop_words='english'` (drop filler words), `max_df=0.95` (drop words found in almost every document), `min_df=2` (drop words found in only one document), `max_features=5000` (keep the most frequent words). `TfidfVectorizer` instead weights counts by how rare a word is across documents.

The result is a *sparse* matrix; the simple networks here need dense arrays, so it is converted with `.toarray()` and cast to `float32`. (Word embeddings later avoid this.)

> **Example (two data sets).** (1) Business pitch descriptions, labelled with whether a deal was made. (2) Movie reviews labelled positive/negative, with labels mapped to 1/0. Split into training and test parts, e.g. the first 1800 of 2000 reviews for training.

> **Pitfall.** If the data are sorted by class (all negative reviews first), a plain "first $k$ rows" split gives a skewed training set. Shuffle (e.g. `np.random.permutation`) before splitting, or use `train_test_split(..., shuffle=True)`.

## The building blocks again
- One neuron: weight vector $\mathbf{w}$, output $h(\mathbf{w}\cdot\mathbf{x}+b)$.
- One layer: weight matrix $W$ (one row per neuron), output $h(W\mathbf{x}+\mathbf{b})$. The bias lets the layer output something non-zero even for a zero input.
- Activations: sigmoid for a probability output, ReLU in hidden layers.
- Loss for two classes: binary cross-entropy. Optimiser: a variant of gradient descent (here Adam).
- TensorFlow represents the computation as a *graph* through which tensors flow; gradients are computed automatically along it.

> **Example (one layer by hand).** $`W=\begin{pmatrix}1&0\\ 0&2\end{pmatrix}`$, $\mathbf{x}=(1,1)$, $\mathbf{b}=(-1,0)$: $W\mathbf{x}+\mathbf{b}=(0,2)$, after ReLU $(0,2)$, after sigmoid about $(0.5, 0.88)$.

## Keras: the high-level way
```
model = tf.keras.models.Sequential([
    tf.keras.layers.Dense(20, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer="adam", loss="binary_crossentropy",
              metrics=["accuracy"])
model.fit(X_train, y_train, epochs=10, validation_split=0.1)
model.evaluate(X_test, y_test)
```
- `Sequential`: layers applied one after another; `Dense` = fully connected layer.
- `compile`: choose optimiser, loss and metrics.
- `fit`: train for some *epochs* (full passes over the data); `validation_split` holds back part of the training data to watch generalisation during training.
- `evaluate`: loss and accuracy on the test set.

> **Definition (overfitting).** The model memorises the training data: training accuracy keeps rising (near 100%) while validation/test accuracy stalls or falls. A big gap between the two is the warning sign.

> **Mistake.** Judging a model by its training accuracy. On the small pitch data set the network fits the training set almost perfectly but is much weaker on the test set.

## Doing it by hand in TensorFlow
The second notebook builds the same two-layer network from raw tensors.

- **Tensors** behave like NumPy arrays and are evaluated immediately (eager mode): `tf.ones`, `tf.add`, `tf.matmul`.
- **Variables** hold the trainable weights: $W_1$ (20 x 5000), $b_1$, $W_2$ (1 x 20), $b_2$, initialised with small random values.
- **Forward pass:** $`\mathbf{z}_1 = W_1X + \mathbf{b}_1`$, $`\mathbf{a}_1=\text{ReLU}(\mathbf{z}_1)`$, $`z_2 = W_2\mathbf{a}_1 + b_2`$. The final sigmoid is left out because the loss `sigmoid_cross_entropy_with_logits` applies it internally (numerically safer). Output $z_2>0$ means class 1.
- **Mini-batches:** shuffle, then cut the training set into chunks of e.g. 32 examples.
- **Training loop:** for each epoch and mini-batch, record the forward pass inside `tf.GradientTape()`, ask the tape for the gradients of the loss with respect to all variables, and update each with `assign_sub(learning_rate * grad)`.

> **Rule (weight update).** For every weight: $`w := w - \eta\,\frac{\partial J}{\partial w}`$, here with $\eta=0.3$ and batch size 32.

> **Pitfall.** Orientation of the data. With $W_1$ of shape (neurons, features), each example must be a *column*, so the batch is passed transposed (`X.T`) and the labels reshaped to a row (`y[None, :]`).

> **Tip.** Leftover examples that do not fill a final mini-batch can simply be dropped in a quick experiment.

## In one minute
- Text becomes vectors via bag of words (`CountVectorizer`, optionally TF-IDF), filtered by stop words and document frequency.
- Shuffle before splitting into train and test.
- Keras: `Sequential` of `Dense` layers, then `compile`, `fit`, `evaluate`.
- Watch validation accuracy: a large train/test gap means overfitting.
- Low level: variables for weights, a forward-pass function, a loss on logits, `GradientTape` for gradients, manual SGD updates per mini-batch.
