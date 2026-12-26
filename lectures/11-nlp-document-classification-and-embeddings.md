# 11 - NLP: Document Classification and Embeddings

> Summary of lecture 11 of Principles of Artificial Intelligence. Not official material.

## Multi-class document classification with a dense network
Task: assign each newsgroup post to one of 20 topics. Pipeline: lowercase, stem, build TF-IDF features (5000 words), split into train/test, then train a small Keras network.

> **Definition (one-hot / categorical labels).** Class $k$ out of $K$ becomes a vector of length $K$ with a 1 at position $k$ and 0 elsewhere (`to_categorical`). Needed for the categorical cross-entropy loss.

> **Formula (softmax).** $`\sigma(\mathbf z)_i = \dfrac{e^{z_i}}{\sum_{j=1}^{K} e^{z_j}}`$ turns $K$ raw scores into probabilities that are positive and sum to 1.

> **Formula (categorical cross-entropy).** $H(\mathbf y,\hat{\mathbf y}) = -\sum_{i=1}^{K} y_i \log \hat y_i$. With one-hot $\mathbf y$ this is just $-\log$ of the probability given to the correct class.

> **Example.** Scores $(2,1,0)$: $e^2, e^1, e^0 \approx 7.39, 2.72, 1$, sum 11.11, so softmax $\approx(0.67, 0.24, 0.09)$. If class 1 is correct, the loss is $-\log 0.67\approx 0.40$.

Architecture: `Dense(20, relu)` then `Dense(20 classes, softmax)`, optimiser Adam, loss `categorical_crossentropy`. Training accuracy ends far above test accuracy: the model overfits.

Two drawbacks of TF-IDF input: the sparse matrix has to be made dense for the network, and every word is an unrelated dimension, so "car" and "automobile" share nothing.

## Word embeddings
> **Definition (word embedding).** A dense vector (often 300-dimensional) for each vocabulary word, arranged so that words used in similar contexts get similar vectors.

### Text to integer sequences
- `Tokenizer(num_words=5000)`: `fit_on_texts` builds a word index sorted by frequency; `texts_to_sequences` turns each document into a list of word ids (only the most frequent words kept).
- `pad_sequences(..., maxlen=1000)`: pads short sequences with zeros and cuts long ones so every input has the same length.

> **Example.** Word index {the:1, dog:2, barks:3}; "the dog barks" becomes [1, 2, 3]; padded to length 5: [0, 0, 1, 2, 3] (zeros in front by default).

### Network with a learned embedding
```
Embedding(5000, 20)          # word id -> 20-dim vector, learned
GlobalAveragePooling1D()     # average over all positions
Dense(100, activation="relu")
Dense(20, activation="softmax")
```
The `Embedding` layer is a lookup table, i.e. a trainable matrix with one row per word. Averaging over the sequence gives one fixed-size vector per document, whatever its length. Train with a validation split to watch for overfitting.

## spaCy: a ready-made NLP pipeline
Loading a pretrained English model (`spacy.load`) and calling it on a text returns a `Doc` already annotated with:

| Feature | Access | Meaning |
|---|---|---|
| Tokenisation | iterate over `doc` | split text into tokens |
| Sentence segmentation | `doc.sents` | split into sentences |
| Part of speech | `token.pos_` | noun, verb, adjective ... |
| Dependency parse | `displacy.render(style="dep")` | grammatical head of each word |
| Named entities | `doc.ents` | organisations, people, products ... |
| Lemma | `token.lemma_` | dictionary form ("jumped" to "jump") |
| Word vector | `token.vector` | 300-dim embedding |

> **Formula (cosine similarity).** $`\cos(\mathbf x,\mathbf y)=\dfrac{\mathbf x\cdot\mathbf y}{\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert}`$, between $-1$ and $1$; it compares directions and ignores vector length.

Related words (e.g. two animals) have higher cosine similarity than unrelated ones. spaCy's `.similarity` does the same for tokens, sentences and whole documents (it averages word vectors for longer spans).

> **Pitfall.** Document similarity from averaged vectors measures shared *topic words*, not meaning: two sentences about a dog get a high score even if they say opposite things.

## Using pretrained embeddings in Keras
1. Tokenise and pad the corpus as above; split into train, validation and test sets.
2. Build an embedding matrix of shape (5000, 300): row $i$ is spaCy's vector for the word with id $i$ (zeros if unknown).
3. Use it to initialise the embedding layer and freeze it:

```
Embedding(5000, 300, embeddings_initializer=Constant(embeddings),
          input_length=1000, trainable=False)
```
followed by the same pooling and dense layers.

> **Tip.** Frozen pretrained vectors bring knowledge from a huge corpus, help when the labelled data set is small, and greatly reduce the number of trainable parameters. Setting `trainable=True` would fine-tune them instead.

> **Mistake.** Building the embedding matrix with ids that do not match the tokenizer: row $i$ must belong to the word that `word_index` maps to $i$ (id 0 is reserved for padding).

## In one minute
- Multi-class: one-hot labels, softmax output, categorical cross-entropy loss.
- TF-IDF + dense net works but is sparse, high-dimensional and overfits.
- Word embeddings: dense vectors where similar words lie close together.
- Keras text pipeline: `Tokenizer`, `texts_to_sequences`, `pad_sequences`, `Embedding`, `GlobalAveragePooling1D`.
- spaCy gives tokens, sentences, POS tags, dependencies, entities, lemmas and vectors in one call.
- Compare vectors with cosine similarity; pretrained vectors can be loaded into a frozen `Embedding` layer.
