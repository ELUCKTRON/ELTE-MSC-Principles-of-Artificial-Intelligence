# 11 - NLP: Document Classification and Embeddings

> Summary of exercise sheet 11 of Principles of Artificial Intelligence. Not official material.

## What the sheet covers
Two notebooks:
1. **Embeddings:** explore pre-trained word vectors (50-dimensional GloVe via `gensim`) and write a function that finds the word that does not fit in a list.
2. **News headlines:** predict the category of a news headline (about 40 classes) with a Keras network that learns its own embedding layer, then classify a fresh headline.

## Word embeddings
> **Definition.** A word embedding maps each word to a dense vector (here 50 numbers) so that words used in similar contexts get nearby vectors.

> **Formula (cosine similarity).** $`\cos(\mathbf{u},\mathbf{v}) = \dfrac{\mathbf{u}\cdot\mathbf{v}}{\lVert\mathbf{u}\rVert\,\lVert\mathbf{v}\rVert}`$; gensim's `distance` is $1 - \cos$.

Useful calls on a loaded model:
- `most_similar(word, topn=5)`: nearest neighbours.
- `distance(w1, w2)`: e.g. two animals are closer than an animal and a piece of furniture.
- `get_vector(word)` and `similar_by_vector(v)`: work with raw vectors.
- **Analogies by arithmetic:** $`v(\text{country}_1) - v(\text{capital}_1) + v(\text{capital}_2)`$ lands near $`\text{country}_2`$.

Instead of downloading, `Word2Vec(sentences=corpus)` can train vectors on any tokenised corpus.

> **Pitfall.** A word that is not in the model's vocabulary raises a `KeyError`; pre-trained GloVe vectors are lower-case.

## Exercise: find the outlier
**Method:** for each word, add up its distance to all words in the list; the word with the **largest total** is the odd one out.

> **Example.** In `['apple', 'pear', 'plum', 'truck']` the three fruits are close to each other, while `truck` is far from all three, so its distance sum is largest and it is returned. Cost: $O(n^2)$ distance calls for $n$ words.

## Exercise: headline classification
### Preprocessing
1. **Tokenize:** `Tokenizer(num_words=5000)`, `fit_on_texts(headlines)` builds a vocabulary ranked by frequency; `texts_to_sequences` turns every headline into a list of word indices (only the 5000 most frequent words survive).
2. **Pad:** find the longest sequence, then `pad_sequences(seqs, maxlen=30)` adds zeros at the front so all inputs have the same length.
3. **Labels:** `pd.Categorical(categories).codes` gives integer codes; `to_categorical` turns them into one-hot vectors.
4. **Split:** `train_test_split(..., test_size=0.1)`.

### Model
| Layer | Role |
|---|---|
| `Embedding(5000, 20)` | learn a 20-dim vector per word index |
| `GlobalAveragePooling1D()` | average the word vectors into one headline vector |
| `Dense(100, relu)` | hidden layer |
| `Dense(C, softmax)` | probability per category |

Compile with Adam and categorical cross-entropy, train with a validation split, check `model.summary()` for shapes and parameter counts.

> **Rule.** Parameters of an embedding layer: vocabulary size $\times$ dimension, here $`5000 \cdot 20 = 100\,000`$.

### Predicting a new headline
Apply **exactly** the same pipeline: the fitted tokenizer's `texts_to_sequences`, then `pad_sequences` with the same `maxlen`, then `predict`; `argmax` gives the class index, `categories.categories[idx]` its name.

> **Mistake.** Fitting a new tokenizer on the test text, or padding to a different length - the indices or shape then no longer match what the model learned.

## Bag of words vs. embeddings
Bag of words gives huge, sparse vectors where synonyms are unrelated. A learned or pre-trained embedding gives short dense vectors where similar words share information, and averaging them is a simple but strong baseline for short texts. Both ignore word order; RNNs (next sheet) do not.

## Methods
- Similarity queries and vector arithmetic on pre-trained embeddings.
- Outlier detection by maximum summed distance.
- Tokenizer, sequence padding, categorical codes and one-hot labels.
- Embedding + global average pooling + dense softmax classifier.
- Reusing the fitted preprocessing for inference.
