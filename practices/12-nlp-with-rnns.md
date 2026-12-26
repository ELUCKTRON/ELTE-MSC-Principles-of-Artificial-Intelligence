# 12 - NLP with RNNs: Song Lyrics

> Summary of exercise sheet 12 of Principles of Artificial Intelligence. Not official material.

## What the sheet covers
Two open-ended notebooks on a song-lyrics dataset (one CSV of artists with their genre, one CSV of lyrics with a link to the artist):
1. **Genre classification:** join the two tables so each lyric gets a genre, then build a classifier - the rest is left to the student.
2. **Lyrics generation:** a trigram baseline is given; the neural, word-level version is prepared up to the training pairs and must be finished with a recurrent network.

## Joining the data (classification notebook)
- Read the artist CSV into a dict *artist link* $\to$ *genre*, normalising the link (strip slashes).
- Read the lyrics CSV into a dict *lyrics text* $\to$ *artist link*.
- Compose: keep only lyrics whose link appears in the artist dict, giving *lyrics* $\to$ *genre*; `zip(*items)` splits it into a text list and a label list.

> **Pitfall.** Keys must be normalised the same way on both sides, or the join silently drops most rows. Check the lengths after joining.

## How to finish the classifier
Reuse the pipeline from sheet 11: `Tokenizer` with a capped vocabulary, `pad_sequences` (lyrics are long, so pick a length such as the 90th percentile rather than the maximum), integer codes and one-hot labels, train/test split. Model: `Embedding`, then a recurrent layer (`GRU` or `LSTM`) whose last hidden state summarises the song, then `Dense(C, softmax)`. Because genres are imbalanced, compare against "always predict the majority genre".

## Recurrent networks
> **Definition (RNN).** A recurrent layer reads a sequence one step at a time and keeps a hidden state $h_t = \phi(W_x x_t + W_h h_{t-1} + b)$, so the output can depend on word order and on earlier words.

> **Note (GRU/LSTM).** Plain RNNs forget quickly because gradients shrink over many steps. GRU and LSTM add gates that decide what to keep and what to overwrite, so they handle longer contexts.

## Generation baseline: trigram model
1. Tokenize every lyric with `nltk.word_tokenize`, flatten, lower-case, keep alphabetic tokens.
2. Count trigrams as condition $(w_1, w_2)$ $\to$ next word $w_3$; maximum-likelihood probabilities:

> **Formula.** $P(w_3 \mid w_1, w_2) = \dfrac{\text{count}(w_1, w_2, w_3)}{\text{count}(w_1, w_2)}$.

**Generate:** start from a word pair, sample the next word, shift the window by one, repeat; stop if the current pair never occurred in training.

> **Warning.** A trigram model only sees two words of context and cannot handle unseen pairs; it tends to copy fragments of training songs.

## Generation with a neural network
**Training pairs (given):** fit a `Tokenizer` on the lyrics, convert each song to word indices, then slide over it with step 5: input = up to the previous 100 words, target = the next word.

**To finish:**
1. Pad the inputs to length 100.
2. Model: `Embedding(V, d)` $\to$ `GRU(units)` $\to$ `Dense(V, softmax)`, where $V$ is the vocabulary size (+1 for the padding index 0).
3. Loss: `sparse_categorical_crossentropy` - the targets are integer word ids, and one-hot vectors of length $V$ would waste memory.
4. Generate: feed a seed text, take the predicted distribution, **sample** the next word (optionally with a temperature), append it, drop the oldest word if the window is full, repeat.

> **Formula (temperature).** $p_i \propto \exp(\log p_i / T)$: $T < 1$ makes output safer and more repetitive, $T > 1$ more varied and noisier.

> **Mistake.** Always taking `argmax` makes the generator loop on the same few frequent words.

## Worked example
Training text: "la la la love la la". Trigram counts for the condition (la, la): next word la once, love once (the last pair has no next word, so it is not counted as a condition), so $P(\text{la} \mid \text{la}, \text{la}) = P(\text{love} \mid \text{la}, \text{la}) = 1/2$. With window 3 and step 1, the training pairs with a full window would be `[la, la, la] -> love`, `[la, la, love] -> la`, `[la, love, la] -> la`.

## Methods
- Dictionary joins to attach labels from a second table.
- Tokenize, pad, one-hot or integer labels; train/test split.
- Embedding + GRU/LSTM + softmax for sequence classification.
- Trigram language model with maximum-likelihood estimates and sampling.
- Sliding-window next-word pairs, sparse categorical cross-entropy and temperature sampling for neural text generation.
