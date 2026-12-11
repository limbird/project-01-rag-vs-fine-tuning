# Project 01 — RAG vs Fine-Tuning for Financial Question Answering

<p align="center">
  <img src="assets/project-banner.png" alt="RAG vs Fine-Tuning — Financial Question Answering" width="100%">
</p>

<p align="center">
  <strong>An Applied AI Research Experiment</strong><br>
  Comparing Prompt Engineering, Retrieval-Augmented Generation (RAG), and QLoRA Fine-Tuning on a Shared Financial QA Benchmark.
</p>

<p align="center">
  <strong>Md Selim Azad</strong><br>
  Applied AI Researcher | LLM Engineering | Financial AI & Capital Markets
</p>

<p align="center">
  <a href="#research-overview">Research Overview</a> •
  <a href="#experimental-results">Results</a> •
  <a href="#methodology">Methodology</a> •
  <a href="#reproduction-guide">Reproduction</a> •
  <a href="#research-limitations">Limitations</a>
</p>

---

## 1. Research Overview

This project investigates how different AI adaptation and knowledge-access approaches perform on financial question-answering tasks.

The experiment compares three approaches using a shared evaluation benchmark:

- **Prompt Engineering** — Direct question answering using a locally hosted language model.
- **Retrieval-Augmented Generation (RAG)** — Context-aware question answering using semantic retrieval.
- **QLoRA Fine-Tuning** — Domain-specific model adaptation using parameter-efficient fine-tuning.

### Research Question

> Does fine-tuning outperform RAG for financial question answering?

### Research Objectives

1. Compare Prompt Engineering, RAG, and QLoRA Fine-Tuning.
2. Evaluate all three approaches using the same 20 financial questions.
3. Measure answer-quality proxy, inference latency, and estimated API cost.
4. Record fine-tuning training metrics and preserve the trained LoRA adapter.
5. Identify experimental performance differences and methodological limitations.

---

## 2. Executive Summary

The experiment evaluates three approaches using a 20-question financial QA evaluation set.

### Key Experimental Results

| Approach | Mean Accuracy Proxy | Mean Latency |
|---|---:|---:|
| Prompt Engineering | 66.17% | 148.55 s* |
| RAG | **73.42%** | **2.11 s** |
| QLoRA Fine-Tuning | 49.42% | 2.83 s |

<p align="center">
  <img src="assets/accuracy-comparison.png" alt="Comparison of financial QA accuracy proxy across three approaches" width="90%">
</p>

### Principal Finding

RAG achieved the highest expected-point lexical coverage proxy (73.42%) among the three approaches in this experiment.

QLoRA Fine-Tuning did not outperform RAG on this particular benchmark.

**Important:** These findings apply only to the experimental setup and evaluation dataset used in this project. They do not establish that RAG is universally superior to fine-tuning.

### Latency Observation

*The Prompt Engineering mean includes Q10, which recorded 2,898.23 seconds. The other 19 questions averaged 3.83 seconds. The cause of this latency outlier was not established.*

---

## 3. Evaluation Framework

### Benchmark Configuration

| Evaluation Component | Configuration |
|---|---|
| Financial QA questions | 20 |
| Fine-tuning examples | 60 |
| Evaluation approaches | 3 |
| Answer-quality metric | Expected-point lexical coverage |
| Performance metric | Mean inference latency |
| Cost metric | Estimated API cost |
| Training evaluation | Training loss and runtime |

### Accuracy Proxy: Evaluation Definition

The project uses expected-point lexical coverage to estimate answer quality.

The metric measures the proportion of predefined reference answer points identified as normalized text within a generated answer.

It is an experimental evaluation proxy, not expert-graded semantic accuracy.

Consequently:
- Valid paraphrases may not receive full credit.
- Incorrect reasoning may not be reliably detected.
- High lexical coverage does not necessarily mean a factually correct answer.

---

## 4. Methodology

### Technical Architecture

The experiment follows three separate evaluation paths:

**A. Prompt Engineering**

Financial Question → Prompt Construction → Local LLM → Generated Answer → Evaluation

**B. Retrieval-Augmented Generation**

Financial Question → Embedding Generation → Similarity Search → Top-3 Retrieved Passages → LLM → Generated Answer → Evaluation

**C. QLoRA Fine-Tuning**

Training Dataset → Base Model → 4-bit Quantization → LoRA Training → Fine-Tuned Adapter → Evaluation

### Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Local LLM Runtime | Ollama |
| Prompt/RAG Model | qwen2.5:0.5b |
| Fine-Tuning Base Model | Qwen/Qwen2.5-0.5B-Instruct |
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |
| Retrieval | NumPy Cosine Similarity |
| Fine-Tuning | QLoRA |
| Fine-Tuning Framework | Hugging Face Transformers & PEFT |
| Quantization | 4-bit NF4 |
| Development Environment | Google Colab |
| GPU | NVIDIA Tesla T4 |

### Fine-Tuning Configuration

| Parameter | Value |
|---|---|
| LoRA Rank (r) | 8 |
| LoRA Alpha | 16 |
| Dropout | 0.05 |
| Target Modules | q_proj, k_proj, v_proj, o_proj |
| Quantization | 4-bit NF4 |
| Training Examples | 60 |

### Model Comparability

Prompt Engineering and RAG used the Ollama `qwen2.5:0.5b` model tag, whereas fine-tuning used the Hugging Face `Qwen/Qwen2.5-0.5B-Instruct` checkpoint.

Identical checkpoint files, tokenizers, quantization settings, and inference stacks were not established across all approaches.

Therefore, observed performance differences cannot be attributed solely to the adaptation method.

---

## 5. Fine-Tuning Training Results

The following metrics were recorded during the QLoRA training experiment.

| Training Metric | Recorded Value |
|---|---:|
| Training Loss | 3.4533 |
| Training Runtime | 25.38 seconds |
| Trainer Runtime | 24.72 seconds |
| Recorded Epoch | 2.2667 |
| Training Samples / Second | 7.281 |
| Mean Accuracy Proxy | 49.42% |
| Mean Inference Latency | 2.83 seconds |

### Training Completion Note

The notebook was configured for three epochs, while the recorded training metrics show 2.2667 epochs.

This discrepancy remains unresolved and is disclosed as an experimental limitation.

### Trained Adapter

The project preserves the trained LoRA adapter as a separate artifact.

**Adapter archive:**

`artifacts/adapter/finetuned_adapter.zip`

The adapter is not a standalone language model. It requires a compatible base checkpoint for inference.

---

## 6. Repository Structure

The repository is organized to separate source code, research data, experimental outputs, documentation, and trained model artifacts.

```text
project-01-rag-vs-fine-tuning/
│
├── assets/
│   ├── project-banner.png
│   └── accuracy-comparison.png
│
├── artifacts/
│   └── adapter/
│       └── finetuned_adapter.zip
│
├── data/
│   ├── financial_knowledge.txt
│   ├── evaluation/
│   └── training/
│
├── docs/
│   ├── EXPERIMENT_LOG.md
│   ├── research_report.pdf
│   └── research_report_editable.docx
│
├── notebooks/
│   └── Project_01_Fine_Tuning.ipynb
│
├── results/
│   ├── prompt_results.csv
│   ├── rag_results.csv
│   ├── finetuning_results.csv
│   ├── finetuning_per_question_metrics.csv
│   ├── finetuning_summary.json
│   └── training_metrics.json
│
├── src/
│   └── rag/
│       ├── evaluation.py
│       ├── rag_engine.py
│       ├── run_research.py
│       └── requirements.txt
│
├── .gitignore
├── CITATION.cff
├── LICENSE
├── GITHUB_UPLOAD_GUIDE.md
└── README.md
```

---

## 7. Reproduction Guide

The experiments are divided into two execution environments.

### A. Prompt Engineering & RAG

**Environment:** Windows / PyCharm / Local Ollama

#### Prerequisites

- Python 3.11 or 3.12 recommended
- Ollama installed
- `qwen2.5:0.5b` model downloaded

#### Step 1 — Clone Repository

```bash
git clone https://github.com/limbird/project-01-rag-vs-fine-tuning.git

cd project-01-rag-vs-fine-tuning
```

#### Step 2 — Create Virtual Environment

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

#### Step 3 — Install Dependencies

```bash
python -m pip install --upgrade pip

python -m pip install -r src/rag/requirements.txt
```

#### Step 4 — Download Ollama Model

```bash
ollama pull qwen2.5:0.5b

ollama list
```

#### Step 5 — Run Prompt Engineering

```bash
cd src/rag

python run_research.py --mode prompt
```

#### Step 6 — Run RAG Experiment

```bash
python run_research.py --mode rag
```

The first RAG execution downloads the embedding model.

Experimental outputs are written to the project's results directory, according to the script's configured output paths.

### B. QLoRA Fine-Tuning

**Environment:** Google Colab

#### Execution Steps

1. Open `notebooks/Project_01_Fine_Tuning.ipynb`.
2. Open the notebook in Google Colab.
3. Select an available GPU runtime.
4. Run the notebook cells in sequence.
5. Upload the training/evaluation ZIP when requested.
6. Execute the QLoRA training process.
7. Run the evaluation cells.
8. Download the trained adapter and evaluation metrics.

**Recorded hardware:** NVIDIA Tesla T4.

**Recorded dependency:** `bitsandbytes==0.50.2`.

Colab's preinstalled PyTorch and CUDA versions can change. Check compatibility before reproducing the original training environment.

---

## 8. Experimental Results & Research Interpretation

### Comparative Findings

The observed results indicate that:

- RAG produced the highest answer-quality proxy.
- Prompt Engineering achieved a higher score than QLoRA Fine-Tuning.
- RAG recorded the lowest mean inference latency.
- Fine-tuning successfully produced a LoRA adapter, but its evaluation score was lower in this experiment.

### Estimated Cost

The recorded API cost was USD 0.00.

This figure excludes electricity, hardware depreciation, Colab compute or subscription charges, and engineering time.

### Research Interpretation

The results suggest that retrieval-based knowledge access can be an effective approach for this particular financial QA benchmark.

However, the experiment is not sufficiently controlled to establish a general performance advantage for one adaptation technique.

---

## 9. Research Limitations

The following limitations are explicitly acknowledged:

1. The evaluation dataset contains only 20 financial questions.
2. Lexical coverage is not equivalent to semantic accuracy or expert evaluation.
3. Identical model checkpoints and inference configurations were not established.
4. Repeated experimental trials were not performed.
5. Confidence intervals and statistical significance tests were not calculated.
6. The cause of the Q10 latency anomaly remains unknown.
7. The recorded training epoch differs from the configured target.
8. No blinded expert review of every generated answer was performed.
9. Recorded API cost does not represent the total operational cost.

These limitations should be considered when interpreting the experimental findings.

---

## 10. Future Research Directions

The next research phase can improve experimental reliability through:

- **Controlled Model Comparison:** Use the exact same base checkpoint wherever technically possible.
- **Expanded Benchmark:** Increase the number and diversity of financial QA questions.
- **Expert Evaluation:** Introduce blinded human assessment using a predefined scoring rubric.
- **Repeated Trials:** Report median performance, variance, and confidence intervals.
- **Retrieval Evaluation:** Measure retrieval precision, recall, and citation grounding.
- **Latency Investigation:** Investigate the Q10 outlier and verify training completion.
- **Robustness Testing:** Evaluate financial reasoning, numerical accuracy, and multi-step questions.

---

## 11. Research Documents & Project Resources

| Resource | Location |
|---|---|
| Full Research Report (PDF) | [`docs/research_report.pdf`](docs/research_report.pdf) |
| Editable Research Report | [`docs/research_report_editable.docx`](docs/research_report_editable.docx) |
| Fine-Tuning Notebook | [`notebooks/Project_01_Fine_Tuning.ipynb`](notebooks/Project_01_Fine_Tuning.ipynb) |
| Experiment Log | [`docs/EXPERIMENT_LOG.md`](docs/EXPERIMENT_LOG.md) |
| Prompt Results | [`results/prompt_results.csv`](results/prompt_results.csv) |
| RAG Results | [`results/rag_results.csv`](results/rag_results.csv) |
| Fine-Tuning Results | [`results/finetuning_results.csv`](results/finetuning_results.csv) |
| Per-Question Metrics | [`results/finetuning_per_question_metrics.csv`](results/finetuning_per_question_metrics.csv) |
| Training Metrics | [`results/training_metrics.json`](results/training_metrics.json) |
| Fine-Tuning Summary | [`results/finetuning_summary.json`](results/finetuning_summary.json) |
| Trained LoRA Adapter | [`artifacts/adapter/`](artifacts/adapter/) |

---

## 12. Model & Data Licensing

The Qwen base model is not bundled with this repository. It is downloaded from Hugging Face when the Colab notebook executes.

- Review the [Qwen2.5-0.5B-Instruct Model Card](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct).
- Review applicable third-party model and library licenses.
- The financial QA dataset is a small educational and research benchmark.
- Never upload API keys, credentials, passwords, or private datasets.

This project is intended for research and educational purposes. Its outputs are not investment advice and should not be used as the sole basis for financial or investment decisions.

---

## 13. Citation

If you reference or build upon this research, please cite:

**Azad, Md Selim (2026).** *RAG vs Fine-Tuning for Financial Question Answering.* Project 01 — Applied AI Research.

See [`CITATION.cff`](CITATION.cff).

---

## 14. License

This project's source code is released under the MIT License.

See [`LICENSE`](LICENSE) for details.

Dataset and research materials are described separately. Third-party models, datasets, and libraries remain subject to their respective licenses and terms.

---

<p align="center">
  <strong>Md Selim Azad</strong><br>
  Applied AI Research | LLM Engineering | Financial AI & Capital Markets
  <br><br>
  <em>Project 01 — Applied AI Research Series</em>
</p>
