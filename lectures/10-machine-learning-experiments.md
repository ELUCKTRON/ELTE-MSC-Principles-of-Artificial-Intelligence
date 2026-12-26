# 10 - Machine Learning Experiments

> Summary of lecture 10 of Principles of Artificial Intelligence. Not official material.

## Part 1: Explore the data first
Before training anything, look at the corpus. The running example is a collection of newsgroup posts in 20 topics (headers, footers and quotes removed), each post labelled with its topic.

- **Look at raw examples and labels:** map numeric targets back to topic names.
- **Document lengths:** histogram of lengths in characters and in words. The distribution has a long tail, so cut off extreme values (and empty documents) to see the shape; inspect the longest documents - they are often junk such as encoded data.
- **Tokenise** (e.g. `nltk.word_tokenize`) and lowercase, then count words with `Counter`.

> **Tip (cleaning the vocabulary).** The most common raw tokens are punctuation and function words. Keep only alphabetic tokens (`isalpha`), then remove *stop words* (the, of, and ...). Only then do topic words appear at the top of the frequency list.

> **Definition (concordance).** List each occurrence of a word together with a few words of context on both sides. It answers "why is this odd token so frequent?" - e.g. a single letter that turns out to come from code or encoded data.

## Language models
> **Formula (chain rule).** $`P(w_1,w_2,w_3)=P(w_1)\,P(w_2\mid w_1)\,P(w_3\mid w_1,w_2)`$.

> **Definition (n-gram model).** Approximate each word as depending only on the previous $n-1$ words. Bigram: $`P(w_1,w_2,w_3)\approx P(w_1)\,P(w_2\mid w_1)\,P(w_3\mid w_2)`$. Probabilities are estimated by counting (maximum likelihood).

> **Example.** If "the" is followed by "cat" 3 times out of 30 occurrences, $P(\text{cat}\mid\text{the}) = 3/30 = 0.1$.

**Generating text:** start with a word (bigram) or a word pair (trigram) and repeatedly sample the next word from the conditional distribution. Trigram text is more fluent, but generation stops when a pair never seen in training comes up.

> **Pitfall.** Higher-order n-grams are sparser: many contexts have no counts at all, so the model cannot continue (no smoothing was used here).

## Part 2: Features
- **Bag of words** (`CountVectorizer`): word counts per document, with stop-word removal and `min_df`/`max_df`/`max_features` filters. The result is a sparse matrix; `nonzero()` shows which vocabulary words a document contains.
- **TF-IDF** (`TfidfVectorizer`): scales each count down for words that appear in many documents.

> **Formula (TF-IDF, basic form).** $\text{tfidf}(t,d)=\text{tf}(t,d)\cdot\log\frac{N}{\text{df}(t)}$, with $N$ documents and $\text{df}(t)$ = number of documents containing $t$. Words in every document get weight near 0.

- **Stemming** chops suffixes by rules (Porter stemmer): "houses" becomes "hous"; it cannot handle irregular forms like "went".
- **Lemmatising** maps a word to its dictionary form using a lexicon (WordNet): "mice" becomes "mouse". Both shrink the vocabulary by merging variants. They plug into the vectoriser through a custom `tokenizer`.

## Classifier: linear SVM
> **Definition (linear SVM).** Separates classes with a hyperplane chosen to have the *largest margin* to the nearest training points (the support vectors). For many classes, one hyperplane per class (one-vs-rest).

A linear SVM (`svm.LinearSVC`) is still among the strongest baselines for text classification: high-dimensional sparse text is often close to linearly separable. Use `fit`, `predict`, and `score` (accuracy).

## Evaluating properly
> **Definition (confusion matrix).** Rows = true class, columns = predicted class; entry $(i,j)$ counts test documents of class $i$ predicted as $j$. The diagonal holds the correct ones; large off-diagonal cells show which topics get confused (e.g. related computer or religion groups).

> **Mistake.** Trusting one train/test split. The score changes with the split (shuffled vs not shuffled), so a single number can be lucky or unlucky.

> **Definition (k-fold cross-validation).** Split the data into $k$ parts; train on $k-1$ and test on the remaining one, rotating so each part is the test set once. Report the mean and standard deviation of the $k$ scores. *Shuffle-split* instead draws $k$ random train/test splits.

> **Example.** 10-fold scores averaging 0.70 with std 0.01 are much more trustworthy than one split giving 0.72.

With cross-validation one can compare feature variants fairly: counts vs TF-IDF vs stemmed vs lemmatised TF-IDF.

## Hyperparameter tuning
Hyperparameters are set before training, e.g. the SVM's regularisation strength `C` and its loss (`hinge` or `squared_hinge`).

- **Grid search** (`GridSearchCV`): tries every combination in a grid, scoring each with cross-validation on the training data.
- **Randomised search** (`RandomizedSearchCV`): tries only a fixed number of random combinations - cheaper for big grids.

`cv_results_` lists every setting's score; the best model is finally scored on the held-out test set.

> **Pitfall.** Tuning on the test set. The test data must stay untouched until the very end; tuning uses cross-validation inside the training part only.

## In one minute
- Explore first: sample documents, length histograms, word frequencies, concordances.
- Clean tokens: lowercase, alphabetic only, no stop words; optionally stem or lemmatise.
- n-gram language models estimate next-word probabilities by counting and can generate text.
- Features: bag of words or TF-IDF; classifier: linear SVM (maximum margin).
- Evaluate with a confusion matrix and k-fold cross-validation, not a single split.
- Tune hyperparameters with grid or randomised search; keep the test set for the final score.
