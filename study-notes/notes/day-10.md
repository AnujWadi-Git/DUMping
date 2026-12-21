> **Why this is on your resume:** "Deep Learning" coursework and "LSTM ... models that detect distress" in Harmony. You need to explain how a neural network learns and what an LSTM adds.

## 1. How a neural network learns

**A neuron** computes `output = activation(w1*x1 + w2*x2 + ... + b)`: a weighted sum plus a bias, passed through a non-linear function. **A layer** is many neurons side by side. **A network** stacks layers.

**Why activations?** Without a non-linear function, many layers collapse into one linear function. Common ones: **ReLU** (`max(0, x)`, default for hidden layers), **sigmoid** (squashes to 0–1, for yes/no probability), **softmax** (turns scores into probabilities that sum to 1, for multi-class).

### The learning loop

1. **Forward pass:** feed a batch of inputs through the network → predictions.
2. **Loss:** a number measuring how wrong the predictions are (**MSE** for numbers, **cross-entropy** for classes).
3. **Backpropagation:** use the chain rule to compute the **gradient**: how much each weight contributed to the loss.
4. **Gradient descent step:** nudge every weight a little in the direction that reduces the loss: `w = w − learning_rate × gradient`.
5. Repeat over many batches and epochs.

**What backprop actually computes:** the derivative of the loss with respect to every weight, efficiently, by working backwards through the network and reusing partial results.

Key terms: **learning rate** (step size: too big diverges, too small crawls) · **batch** (examples per step) · **epoch** (one pass through all data) · **Adam** (popular optimizer that adapts step sizes per weight).

**Fighting overfitting:** **dropout** (randomly switch off neurons during training), **weight decay** (L2 regularization), **early stopping** (stop when validation loss stops improving), more data/augmentation.

### The PyTorch loop (this is the whole thing)

```python
import torch, torch.nn as nn

model = nn.Sequential(nn.Linear(10, 32), nn.ReLU(), nn.Dropout(0.2), nn.Linear(32, 2))
loss_fn = nn.CrossEntropyLoss()
opt = torch.optim.Adam(model.parameters(), lr=1e-3)

for epoch in range(20):
    model.train()
    for xb, yb in train_loader:          # batches of (features, labels)
        opt.zero_grad()                  # clear old gradients
        loss = loss_fn(model(xb), yb)    # forward + loss
        loss.backward()                  # backprop: compute gradients
        opt.step()                       # update weights

    model.eval()
    with torch.no_grad():                # check validation, no learning
        val_loss = sum(loss_fn(model(x), y).item() for x, y in val_loader) / len(val_loader)
    print(epoch, val_loss)
```

Five lines inside the batch loop are the heart of deep learning: **zero_grad → forward → loss → backward → step**.

## 2. Sequence models: RNN → LSTM

Some data is a **sequence** where order matters: sensor readings over time, speech, text.

**RNN (recurrent neural network):** processes one step at a time and carries a **hidden state**, a running memory, to the next step.

**The problem: vanishing gradients.** During backprop through many time steps, gradients get multiplied again and again by small numbers and shrink toward zero. The network can't learn that something 50 steps ago matters. Plain RNNs forget.

### LSTM (Long Short-Term Memory)

An LSTM adds a separate **cell state**, a long-term memory "conveyor belt", plus three **gates** (small neural layers with sigmoid outputs between 0 and 1 that act like valves):

| Gate | Question it answers |
|---|---|
| **Forget gate** | What should I erase from long-term memory? |
| **Input gate** | What new information should I write into it? |
| **Output gate** | What part of memory should I expose as the output right now? |

Because the cell state is updated mostly by addition (not repeated multiplication), gradients survive across many steps, so the network can remember over long ranges. **A GRU** is a lighter version with two gates.

```python
class DistressLSTM(nn.Module):
    def __init__(self, n_features, hidden=64, n_classes=2):
        super().__init__()
        self.lstm = nn.LSTM(n_features, hidden, batch_first=True, num_layers=1)
        self.head = nn.Linear(hidden, n_classes)

    def forward(self, x):                  # x: (batch, time_steps, n_features)
        out, (h_n, c_n) = self.lstm(x)
        return self.head(h_n[-1])          # last hidden state summarizes the whole sequence
```

**Sequence classification** = run the LSTM over the sequence, then classify from the **final hidden state**.

**Limits of LSTMs:** they process step by step (slow, hard to parallelize) and still struggle with very long contexts. That's why **Transformers** replaced them for language (Day 11). LSTMs remain reasonable for small sensor/time-series datasets.

## 3. Your Harmony project: what you must be able to say

The notes can't fill this in for you. Write short answers to:

- **Input:** what data went in (which signals), how long was each sequence, and how did you preprocess it (normalization, windowing)?
- **Labels:** where did "distress" labels come from, and how reliable are they?
- **Why LSTM** for this part (temporal patterns in signals) and **why BERT** for the text part?
- **How you evaluated:** which metric, which split, how you avoided leakage (e.g., splitting by *person*, not by random row).
- **Limits:** dataset size, label noise, generalization to real astronauts.

## Interview traps

- Saying "backprop updates the weights." It computes the **gradients**. The optimizer updates the weights.
- Forgetting `optimizer.zero_grad()`: gradients accumulate across batches.
- Splitting sequences from the same person across train and test inflates scores.

## Check yourself

<details><summary>What does backpropagation compute?</summary>

The gradient of the loss with respect to every weight, by applying the chain rule backward through the network.
</details>

<details><summary>Why do we need activation functions?</summary>

They add non-linearity. Without them a deep network is mathematically just one linear transformation.
</details>

<details><summary>What problem do LSTM gates solve?</summary>

Vanishing gradients and short memory in plain RNNs. The gates control what to forget, write and output from a cell state that carries information across many steps.
</details>

<details><summary>Name three ways to reduce overfitting in a neural network.</summary>

Dropout, weight decay, early stopping (also more data or augmentation).
</details>

<details><summary>In the PyTorch loop, what do <code>loss.backward()</code> and <code>opt.step()</code> do?</summary>

`backward()` computes gradients. `step()` uses them to update the weights.
</details>

## Build today (hand-written, AI off)

1. Train a small `nn.Sequential` classifier in PyTorch on a toy dataset (for example `sklearn.datasets.make_moons`) and print train and validation loss per epoch.
2. Generate fake sensor sequences (noisy sine waves; label "distress" when frequency is higher). Train the `DistressLSTM` above on them and report validation accuracy.
