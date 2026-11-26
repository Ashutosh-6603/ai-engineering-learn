# 🗺️ ROADMAP — Python for AI: Beginner → Mastery

Progress is measured in **concepts** and **milestones**, not days. Work through the concepts in order at your own pace. A concept is about one session (~45–90 min). Some take two.
Rough total effort at a steady pace: Phase 0 ≈ 20–30h · Phase 1 ≈ 60–80h · Phase 2 ≈ 60–80h · Phase 3 ≈ 120–150h · Phase 4 ≈ 150–200h · Phase 5 = ongoing.

---

## Phase 0 — Quick Start (end-to-end taste)

- [x] 0.1 Setup the modern way: `uv` (install Python, `uv init`, `uv add`, `uv run`), VS Code + Ruff, Jupyter, Google Colab. Plus what `pip`/`venv` are, since most tutorials use them
- [ ] 0.2 Variables, types, strings, f-strings, lists, dicts, tuples, sets
- [ ] 0.3 Control flow, functions with type hints, `*args/**kwargs`, comprehensions
- [ ] 0.4 Classes & objects, modules, imports
- [ ] 0.5 Files, JSON, error handling, reading tracebacks
- [ ] 0.6 NumPy & pandas essentials
- [ ] 0.7 What ML is: model, features, labels, loss, overfitting, splits, metrics
- [ ] 0.8 PyTorch tensors, GPU, a tiny training loop
- [ ] 0.9 Transformers intuition: tokens, embeddings, attention, model types
- [ ] 0.10 Hugging Face Hub: model cards, licenses, gated models, login
- [ ] 0.11 `pipeline()`: sentiment, summarization, generation, zero-shot
- [ ] 0.12 `AutoTokenizer` + `AutoModel`: what `pipeline` hides
- [ ] 0.13 `datasets`: load, map, filter, split, your own CSV/JSON
- [ ] 0.14 Generation settings & chat templates
- [ ] 0.15 Fine-tune a classifier with `Trainer`; evaluate, save, `push_to_hub`
- [ ] 0.16 GPU memory reality: batch size, fp16/bf16, gradient accumulation
- [ ] 0.17 LoRA/QLoRA with PEFT + TRL `SFTTrainer`
- [ ] 0.18 Input guardrails: validation, prompt injection, PII redaction
- [ ] 0.19 Output guardrails: safety classifiers, validated JSON with `pydantic`
- [ ] 0.20 Serve a model with FastAPI or Gradio
- [ ] 🏁 **Milestone 0:** a LoRA fine-tuned model on your own data, with input/output guardrails, served through an API

## Phase 1 — Foundations

- [ ] 1.1 Iterators & generators
- [ ] 1.2 Decorators & context managers
- [ ] 1.3 Advanced typing (generics, `Protocol`, `TypedDict`), dataclasses, pydantic
- [ ] 1.4 `async`/`await` in Python (vs the JS event loop)
- [ ] 1.5 Project structure & packaging: `src/` layout, `pyproject.toml`, lockfiles, `uv build`
- [ ] 1.6 Testing with `pytest`, type-checking with `mypy`/`pyright`, pre-commit hooks
- [ ] 1.7 Math: vectors, matrices, dot products
- [ ] 1.8 Math: probability, distributions, softmax, cross-entropy
- [ ] 1.9 Math: derivatives, gradients, chain rule, gradient descent
- [ ] 1.10 scikit-learn: regression & classification
- [ ] 1.11 Decision trees, random forests, gradient boosting
- [ ] 1.12 Cross-validation, metrics, bias vs variance
- [ ] 1.13 Data cleaning & feature engineering
- [ ] 1.14 Visualizing data & training curves (matplotlib)
- [ ] 1.15 PyTorch `Dataset` & `DataLoader`
- [ ] 1.16 `nn.Module`, custom training loops, optimizers, LR schedulers
- [ ] 1.17 Debugging models: shape errors, NaNs, overfitting a single batch
- [ ] 🏁 **Milestone 1:** an end-to-end Kaggle-style project (clean → train → evaluate → explain) with no tutorial

## Phase 2 — How Transformers Really Work

- [ ] 2.1 Backprop by hand: build a tiny autograd engine
- [ ] 2.2 Bigram language model from scratch
- [ ] 2.3 MLP language model & embeddings
- [ ] 2.4 Initialization, LayerNorm/BatchNorm, residual connections
- [ ] 2.5 Self-attention from scratch
- [ ] 2.6 Multi-head attention & positional encoding
- [ ] 2.7 Full transformer block → mini-GPT
- [ ] 2.8 Tokenizers: BPE from scratch
- [ ] 2.9 Sampling strategies & the KV-cache
- [ ] 2.10 BERT vs GPT vs T5 in depth
- [ ] 2.11 Hugging Face LLM Course: the remaining chapters
- [ ] 2.12 Evaluation basics: perplexity, benchmarks, data contamination
- [ ] 🏁 **Milestone 2:** your own mini-GPT trained on a text dataset, and you can explain every line

## Phase 3 — Applied LLM Engineering

- [ ] 3.1 Data curation for fine-tuning (quality > quantity)
- [ ] 3.2 Supervised fine-tuning (SFT) in depth
- [ ] 3.3 LoRA/QLoRA hyperparameters & merging adapters
- [ ] 3.4 Preference tuning: DPO (plus an RLHF overview)
- [ ] 3.5 Embeddings & semantic search
- [ ] 3.6 Chunking strategies & vector databases
- [ ] 3.7 Reranking & hybrid search
- [ ] 3.8 A full RAG pipeline & its failure modes
- [ ] 3.9 Building eval datasets
- [ ] 3.10 LLM-as-judge & automated evals
- [ ] 3.11 Regression testing prompts & models
- [ ] 3.12 OWASP Top 10 for LLM Applications
- [ ] 3.13 Prompt-injection & jailbreak defense in depth
- [ ] 3.14 Red-teaming your own app
- [ ] 3.15 Quantization: GGUF, AWQ, GPTQ
- [ ] 3.16 Serving: vLLM/TGI; Ollama/llama.cpp locally
- [ ] 3.17 Latency, throughput & cost optimization
- [ ] 3.18 Production API layer: auth, rate limiting, streaming
- [ ] 3.19 Tool calling & agents
- [ ] 3.20 Agent failure modes & guardrails for agents
- [ ] 🏁 **Milestone 3:** a deployed app with a fine-tuned model, RAG, guardrails and an automated eval suite

## Phase 4 — Specialize & Productionize

- [ ] 4.1 Experiment tracking (W&B or MLflow)
- [ ] 4.2 Data & model versioning (DVC, Hub revisions)
- [ ] 4.3 CI/CD for ML
- [ ] 4.4 Monitoring, drift & feedback loops
- [ ] 4.5 Docker for GPU workloads & cloud GPUs
- [ ] 4.6 Choose a specialty (AI security / multimodal / agents / other) and plan its track with the tutor
- [ ] 4.7+ Specialty concepts _(the tutor adds these here once chosen)_
- [ ] 4.P1 Portfolio project 1
- [ ] 4.P2 Portfolio project 2
- [ ] 4.P3 Portfolio project 3 (optional)
- [ ] 4.OSS A small open-source contribution (`transformers`, `peft`, `trl`, …)
- [ ] 🏁 **Milestone 4:** 2–3 polished public projects, models published on the Hub, one merged OSS contribution

## Phase 5 — Mastery

- [ ] 5.1 How to read an ML paper efficiently
- [ ] 5.2 Paper-reproduction workflow
- [ ] 5.3 Distributed training: DDP, FSDP, DeepSpeed
- [ ] 5.4 Training efficiency: mixed precision, FlashAttention, profiling
- [ ] 5.5 Evaluation science: what benchmarks really measure
- [ ] 5.6 Ongoing habits: one paper a week, one reproduction a month, teach what you learn
- [ ] 🏁 **Milestone 5:** you can choose the right approach for a new problem, defend it, and help others do the same
