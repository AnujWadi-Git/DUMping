> **Why this is on your resume:** "BERT models," NLP coursework, and "across three data types." Understand attention, why BERT is fine-tuned, and how you combine different kinds of data.

## 1. From text to numbers

1. **Tokenization:** split text into **tokens** (pieces of words). `"unhappiness"` → `["un", "##happi", "##ness"]` (subword tokenization). This handles any word, even unseen ones.
2. **Embeddings:** each token ID becomes a vector (a list of numbers) the model can learn from. Similar meanings end up with similar vectors.
3. **Position information** is added, because attention itself doesn't know word order.

## 2. Attention: the key idea

**Problem:** to understand "the bank by the river," the word *bank* needs context from *river*. RNNs pass information step by step, so distant words are hard to connect.

**Self-attention:** every token looks at **every other token at once** and decides how much to pay attention to each. For each token the model computes three vectors:

- **Query (Q):** "what am I looking for?"
- **Key (K):** "what do I contain?"
- **Value (V):** "what do I give if you pick me?"

```text
Attention(Q, K, V) = softmax( Q · Kᵀ / √d ) · V
```

In words: score each token against every other (Q·K), scale, turn the scores into weights with softmax, and take a weighted mix of the values. The result: each token's new vector now contains information from the tokens it attended to.

**Multi-head attention** runs several of these in parallel so the model can track different relationships (grammar, meaning, references).

**Why it beat RNNs:**
1. Every token connects to every other token **directly**, so long-range links are easy.
2. It's **parallelizable** (all positions at once), so training is far faster on GPUs.

Cost: attention compares all pairs, so it grows with the **square** of sequence length.

## 3. The Transformer family

| | Encoder-only | Decoder-only | Encoder-decoder |
|---|---|---|---|
| Example | **BERT** | **GPT, Claude** | T5, original Transformer |
| Sees | Whole sentence both directions | Only previous tokens | Both |
| Good at | Understanding: classification, search, tagging | Generating text | Translation, summarization |

### BERT

- **Bidirectional Encoder Representations from Transformers.** Reads the whole text left and right at once.
- **Pretraining** on huge text with **masked language modeling**: hide 15% of tokens and predict them. This teaches language structure without labels.
- **Fine-tuning:** take the pretrained model, add a small **classification head** on the special `[CLS]` token's output, and train on **your small labeled dataset**. It works with little data because the model already understands language.
- Max input length is **512 tokens**. Longer text must be split.

**Why fine-tune instead of training from scratch?** Training from scratch needs enormous data and compute. Fine-tuning reuses pretrained knowledge, so a few thousand labeled examples is often enough.

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments

name = "bert-base-uncased"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForSequenceClassification.from_pretrained(name, num_labels=2)

def encode(batch):
    return tok(batch["text"], truncation=True, padding="max_length", max_length=128)

train_ds = raw_train.map(encode, batched=True)   # `raw_train` = a Hugging Face Dataset with text + label
val_ds   = raw_val.map(encode, batched=True)

args = TrainingArguments(output_dir="out", num_train_epochs=3,
                         per_device_train_batch_size=16, learning_rate=2e-5)
Trainer(model=model, args=args, train_dataset=train_ds, eval_dataset=val_ds).train()
```

Typical fine-tuning learning rates are tiny (2e-5) so you don't destroy the pretrained knowledge.

## 4. Combining different data types (multimodal fusion)

Harmony used "three data types." Whatever yours were (for example text, audio features, physiological signals), the ways to combine them are:

| Strategy | How | Pros / cons |
|---|---|---|
| **Early fusion** | Join the raw features, then one model | Simple. Needs aligned data, and models can't specialize |
| **Intermediate (feature-level) fusion** | A separate encoder per data type (BERT for text, LSTM for signals) → **concatenate their embeddings** → a small classifier | Most common and flexible |
| **Late fusion** | A separate model per type, then **combine predictions** (average / vote) | Works if one modality is missing. Can't learn cross-modal interactions |

```python
class FusionModel(nn.Module):
    def __init__(self, text_dim, signal_dim, n_classes=2):
        super().__init__()
        self.head = nn.Sequential(
            nn.Linear(text_dim + signal_dim, 128), nn.ReLU(), nn.Dropout(0.3),
            nn.Linear(128, n_classes))
    def forward(self, text_emb, signal_emb):
        return self.head(torch.cat([text_emb, signal_emb], dim=1))   # concatenate, then classify
```

Questions to prepare: **which three types, which fusion strategy did you use and why, how did you handle a missing modality, and did fusion actually beat the best single modality?** (If you didn't compare, say so honestly.)

## 5. Skim: Computer Vision and Reinforcement Learning

**Computer vision:** a **convolution** slides a small filter over an image to detect local patterns (edges → textures → shapes). A **CNN** stacks convolution + pooling layers. **Transfer learning:** start from a model pretrained on ImageNet and fine-tune, the same idea as BERT.

**Reinforcement learning:** an **agent** takes **actions** in an **environment**, gets **rewards**, and learns a **policy** to maximize total reward. **Q-learning** learns the value of each action in each state. **Exploration vs exploitation:** try new things versus use what you know works (for example ε-greedy: with small probability pick a random action).

## Interview traps

- "BERT generates text." No. BERT is an encoder for understanding. GPT-style decoders generate.
- Confusing tokens with words. One word can be several tokens.
- Claiming fusion helped without a single-modality baseline for comparison.

## Check yourself

<details><summary>In one sentence, what is self-attention?</summary>

Each token computes weights over all other tokens in the sequence and builds its new representation as a weighted mix of them.
</details>

<details><summary>Why did transformers replace RNNs for language?</summary>

Direct long-range connections between all tokens and parallel training on GPUs.
</details>

<details><summary>Encoder-only vs decoder-only?</summary>

Encoder-only (BERT) reads text bidirectionally and is used for understanding tasks. Decoder-only (GPT, Claude) predicts the next token and is used for generation.
</details>

<details><summary>Why fine-tune BERT instead of training from scratch?</summary>

Pretraining already taught it language. Fine-tuning adapts it with little labeled data and far less compute.
</details>

<details><summary>Early vs late fusion?</summary>

Early combines inputs or features before one model. Late runs separate models and combines their predictions.
</details>

## Build today (hand-written, AI off)

Fine-tune `bert-base-uncased` for 3 epochs on a small public emotion or sentiment dataset (a few thousand rows) with the Hugging Face `Trainer`, and report accuracy and F1. Then write the `FusionModel` above and feed it random fake embeddings to check shapes. Finally write down, in 5 sentences, your actual Harmony architecture.
