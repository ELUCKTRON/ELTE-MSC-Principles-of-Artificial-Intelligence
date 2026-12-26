# 10 - Machine Learning Experiments

> Summary of exercise sheet 10 of Principles of Artificial Intelligence. Not official material.

## The task
Classify newsgroup posts into 20 topics with a small neural network. Loading the data and building bag-of-words features are given; the exercise asks to:
1. one-hot encode the topic labels;
2. split the data into training and test sets;
3. build, compile and train a Keras model;
4. evaluate it on the test set.

The notebook also imports the scikit-learn tools for the next steps of an experiment - cross-validation (`KFold`, `ShuffleSplit`, `cross_val_score`) and hyperparameter search (`GridSearchCV`, `RandomizedSearchCV`) - which are summarised briefly below.

## Data preparation
- Corpus: 20 Newsgroups via `fetch_20newsgroups`, with headers, footers and quoted replies removed so the model cannot cheat on metadata; the first 10 000 posts are used.
- Features: `CountVectorizer` with English stop words, `min_df=2`, `max_df=0.95` and at most 5000 words. `get_feature_names_out()` maps a column index back to its word - useful to inspect what a vector contains.
- Labels: integers 0-19, one per topic.

> **Definition (one-hot encoding).** Label $k$ out of $C$ classes becomes a length-$`C`$ vector with a 1 at position $k$ and 0 elsewhere. `to_categorical(y, num_classes=C)` does this.

> **Example.** With $C = 4$: label 2 becomes $(0, 0, 1, 0)$.

## Splitting
`train_test_split(X, y, test_size=0.1)` shuffles and keeps 10% for testing. The test set is touched only once, at the end. During training, `validation_split=0.1` carves a further validation part out of the training data to monitor generalisation per epoch. Sparse matrices are converted with `.toarray()` before going into Keras.

> **Pitfall.** Tuning choices (epochs, layer size) while looking at the test score turns the test set into a validation set; the final number is then optimistic.

## Multi-class model
- `Sequential([Dense(20, relu), Dense(20, softmax)])` - the output layer has one neuron per class.
- `compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])`
- `fit(..., epochs=10, validation_split=0.1)`, then `evaluate(X_test, y_test)`.

> **Formula (softmax).** $\hat y_k = \dfrac{e^{z_k}}{\sum_{j=1}^{C} e^{z_j}}$ - non-negative outputs summing to 1, read as class probabilities.

> **Formula (categorical cross-entropy).** $L = -\sum_{k=1}^{C} y_k \log \hat y_k$; with one-hot $y$ this is $-\log$ of the probability given to the true class.

> **Mistake.** Using `categorical_crossentropy` with integer labels, or a sigmoid output for mutually exclusive classes. Integer labels need `sparse_categorical_crossentropy`; one-hot labels need `categorical_crossentropy`.

## Beyond a single split
- **Confusion matrix:** a $C \times C$ table, rows = true class, columns = predicted; off-diagonal cells show which topics get mixed up (e.g. the different computer groups).
- **k-fold cross-validation:** split the data into $k$ parts, train $k$ times each with a different part held out, and report the mean and spread of the scores - more reliable than one split.
- **Hyperparameter search:** grid search tries every combination from a parameter grid; randomized search samples a fixed number of combinations. Each candidate is scored by cross-validation, never on the test set.

## Worked example
Three classes, logits $z = (2, 1, 0)$: $e^z \approx (7.39, 2.72, 1)$, sum $11.11$, so $\hat y \approx (0.67, 0.24, 0.09)$. If the true class is the first, $L = -\log 0.67 \approx 0.40$; if it is the third, $L = -\log 0.09 \approx 2.41$. The prediction is `argmax` $=$ class 0.

## Methods
- Bag-of-words features; inspecting a vector through the vocabulary.
- One-hot labels with `to_categorical`.
- Hold-out test split plus validation split.
- Dense network with softmax output and categorical cross-entropy.
- Evaluation on unseen data; confusion matrix, k-fold cross-validation and grid/random search as the next experiment steps.
