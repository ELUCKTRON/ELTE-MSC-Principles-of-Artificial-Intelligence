# 12 - NLP with RNNs

> Summary of lecture 12 of Principles of Artificial Intelligence. Not official material.

## Why recurrent networks
Bag-of-words and averaged embeddings throw away word order. A *recurrent neural network* (RNN) reads a sequence one element at a time and carries a hidden state $h_t$ that summarises everything seen so far, so order matters and inputs can have any length.

> **Formula (simple RNN).** $h_t = \tanh(V h_{t-1} + U x_t + b_h)$, $\quad o_t = \sigma(W h_t + b_o)$. The same weights $U, V, W$ are reused at every time step.

"Unfolding" the RNN over time turns it into a deep feed-forward network with one layer per time step and shared weights; gradients flow back through all steps.

> **Pitfall (vanishing gradients).** Through many repeated multiplications the gradient shrinks (or explodes), so a plain RNN struggles to remember things from far back. Gated units fix this.

## Gated units: GRU and LSTM
> **Formula (GRU).** Update gate $z_t=\sigma(W_z x_t + U_z h_{t-1} + b_z)$; reset gate $r_t=\sigma(W_r x_t + U_r h_{t-1} + b_r)$; candidate $\tilde h_t=\tanh(W_h x_t + U_h (r_t\odot h_{t-1}) + b_h)$; new state $h_t=(1-z_t)\odot h_{t-1} + z_t\odot\tilde h_t$.

The update gate decides how much of the old state to keep versus replace; the reset gate decides how much of the past is used when proposing the candidate. When $z_t\approx 0$ the state is copied through unchanged, which lets information (and gradients) survive many steps.

> **Formula (LSTM).** Gates $f_t$ (forget), $i_t$ (input), $o_t$ (output), each a sigmoid of $x_t$ and the previous cell state $c_{t-1}$. Cell state $c_t = f_t\odot c_{t-1} + i_t\odot\tanh(W_c x_t + b_c)$; output $h_t = o_t\odot\tanh(c_t)$.

This is the lecture's version (gates that look at the cell state are called *peephole* gates). The more common LSTM uses $h_{t-1}$ in the three gates and also inside the $\tanh$.

The LSTM keeps a separate *cell state* $c_t$, updated additively: forget part of it, add new content. A GRU merges cell and hidden state and has fewer parameters; both perform similarly in practice.

## Task: character-level text generation
Train a model on a large plain-text corpus (a collection of plays) to predict the *next character* given the previous ones; then use it to write new text.

### Preparing the data
1. Vocabulary = the set of distinct characters (about 65). Build `char2idx` and `idx2char` lookups and convert the text to integers.
2. Cut the integer stream into chunks of `seq_length + 1` = 101 characters (`tf.data.Dataset.from_tensor_slices`, then `.batch(..., drop_remainder=True)`).
3. For each chunk, input = all but the last character, target = all but the first (the same text shifted by one).
4. Shuffle with a buffer and group into batches of 64.

> **Example.** With sequence length 4 and the text "Hello": input "Hell", target "ello". At step 0 the model sees "H" and should output "e"; at step 1 it sees "e" plus its state and should output "l".

### The model
```
Embedding(vocab_size, 256)               # char id -> vector
GRU(1024, return_sequences=True, stateful=True)
Dense(vocab_size)                        # logits for next char
```
- `return_sequences=True`: output a prediction at *every* time step, not just the last.
- `stateful=True`: keep the hidden state between consecutive batches; therefore the batch size is fixed once the model is built.
- Output shape: (batch, sequence length, vocabulary size).

### Training
It is ordinary classification at every position. The loss is `sparse_categorical_crossentropy` with `from_logits=True` (targets are integer ids, outputs are raw scores). Optimiser Adam; a `ModelCheckpoint` callback saves weights each epoch. A custom loop is also possible: `GradientTape` around the forward pass and loss, then `optimizer.apply_gradients`, resetting the RNN state at the start of each epoch.

### Generating
1. Rebuild the model with batch size 1 and load the latest checkpoint.
2. Feed a start string, reset the state.
3. Take the logits of the last step, divide by a *temperature*, *sample* a character from the resulting distribution.
4. Feed that character back as the next input (the state carries the context) and repeat.

> **Rule (temperature).** Logits divided by $T$ before softmax: low $T$ gives safe, repetitive text; high $T$ gives more surprising, error-prone text.

> **Mistake.** Always taking the most likely character (argmax). The model then easily falls into loops repeating the same phrase; sampling avoids this.

> **Example (temperature).** Logits $(2, 1)$: at $T=1$ the probabilities are about $(0.73, 0.27)$; at $T=0.5$ (logits $`(4,2)`$) about $(0.88, 0.12)$ - sharper.

**What it learns.** After a few epochs the output looks like a play: speaker names in capitals, line breaks, mostly real words - although it started without knowing words exist. The sentences do not make sense yet. Improvements: train longer, stack another RNN layer, tune the temperature.

## In one minute
- RNNs process sequences step by step with a hidden state and shared weights.
- Plain RNNs suffer from vanishing gradients; GRU and LSTM use gates to keep information over long spans.
- GRU: update and reset gates; LSTM: forget, input and output gates plus a cell state.
- Char-level language model: input = text chunk, target = the same chunk shifted by one character.
- Model: Embedding, GRU (return sequences), Dense logits; loss: sparse categorical cross-entropy from logits.
- Generate by sampling with a temperature and feeding each output back in.
