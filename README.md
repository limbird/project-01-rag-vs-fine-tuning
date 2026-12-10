# Project 01 — RAG vs Fine-Tuning for Financial Question Answering

**An applied AI research experiment comparing Prompt Engineering, Retrieval-Augmented Generation (RAG), and QLoRA Fine-Tuning on a shared financial question-answering benchmark.**

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue)](https://www.python.org/)
[![Research](https://img.shields.io/badge/Project-Applied%20AI%20Research-17365D)](#)
[![License](https://img.shields.io/badge/Code-MIT-green.svg)](LICENSE)

**Research question:** Does fine-tuning outperform RAG for financial question answering?

**Author:** Md Selim Azad  
**GitHub:** https://github.com/limbird

---

## Executive Summary

This project compares three approaches to financial question answering using the same 20-question evaluation set:

1. **Prompt Engineering** — direct prompting of a local language model.
2. **RAG** — retrieval of relevant financial knowledge passages before generation.
3. **QLoRA Fine-Tuning** — parameter-efficient adaptation of Qwen2.5-0.5B-Instruct using a small financial instruction dataset.

### Observed results

| Approach | Mean accuracy proxy | Mean inference latency |
|---|---:|---:|
| Prompt Engineering | 66.17% | 148.55 s* |
| **RAG** | **73.42%** | **2.11 s** |
| QLoRA Fine-Tuning | 49.42% | 2.83 s |

\*Prompt Engineering's reported mean includes Q10, which took 2,898.23 seconds. Excluding Q10, the other 19 questions averaged 3.83 seconds. The outlier is retained in the raw results and discussed in the report.

**Preliminary finding:** RAG achieved the highest lexical accuracy proxy and lowest recorded mean latency in this particular experiment. Fine-tuning did not outperform RAG on this benchmark. This is a dataset- and setup-specific result, not a universal claim about RAG or fine-tuning.

> **Scoring note:** Accuracy is an expected-point lexical coverage proxy: the fraction of predefined answer points found as normalized text in a generated answer. It is not expert-graded semantic accuracy. It can penalize correct paraphrases and cannot reliably detect incorrect reasoning.

---

## Research Objectives

- Compare prompt engineering, RAG, and fine-tuning on a common financial QA evaluation set.
- Keep the 20 evaluation questions and reference points consistent across methods.
- Measure answer-quality proxy, inference latency, and estimated API cost.
- Record fine-tuning training metrics and preserve the trained adapter.
- Identify the limitations of the experimental setup and avoid overgeneralizing the results.

## Experimental Setup

| Component | Configuration |
|---|---|
| Evaluation set | 20 financial questions |
| Fine-tuning training set | 60 instruction-response examples |
| Prompt / RAG model | Ollama `qwen2.5:0.5b` |
| Fine-tuning base model | `Qwen/Qwen2.5-0.5B-Instruct` |
| RAG embeddings | `sentence-transformers/all-MiniLM-L6-v2` |
| RAG retrieval | NumPy cosine-similarity index; top-3 passages |
| Fine-tuning method | QLoRA / PEFT LoRA |
| Colab GPU | NVIDIA Tesla T4 (15 GB reported) |
| Quantization | 4-bit NF4 |
| LoRA settings | rank 8, alpha 16, dropout 0.05 |
| LoRA target modules | `q_proj`, `k_proj`, `v_proj`, `o_proj` |

**Model comparability caveat:** Prompt/RAG used the Ollama `qwen2.5:0.5b` tag, while fine-tuning used the Hugging Face `Qwen/Qwen2.5-0.5B-Instruct` checkpoint. They are related Qwen 2.5 0.5B variants, but this experiment did not establish that the exact checkpoint, tokenizer, quantization, or inference stack was identical. Therefore, observed differences cannot be attributed solely to the adaptation method.

## Repository Structure

```text
project-01-rag-vs-fine-tuning/
├── README.md
├── LICENSE
├── CITATION.cff
├── .gitignore
├── data/
│   ├── financial_knowledge.txt
│   ├── README_DATA.md
│   ├── evaluation/
│   │   ├── financial_qa_dataset.json
│   │   ├── evaluation_questions.json
│   │   └── finetuning_evaluation_questions.json
│   └── training/
│       ├── train.jsonl
│       └── finetuning_colab_upload.zip
├── src/
│   └── rag/
│       ├── run_research.py
│       ├── rag_engine.py
│       ├── evaluation.py
│       ├── requirements.txt
│       └── .env.example
├── notebooks/
│   └── Project_01_Fine_Tuning.ipynb
├── results/
│   ├── prompt_results.csv
│   ├── rag_results.csv
│   ├── finetuning_summary.json
│   ├── finetuning_per_question_metrics.csv
│   └── training_metrics.json
├── artifacts/
│   └── adapter/
│       └── finetuned_adapter.zip
└── docs/
    ├── research_report.pdf
    └── research_report_editable.docx
```

## How to Reproduce

### A. Prompt Engineering and RAG — Windows / PyCharm

**Prerequisites:** Python 3.11 or 3.12 recommended, Ollama installed, and the `qwen2.5:0.5b` model available locally.

1. Clone this repository:

```bash
git clone https://github.com/limbird/project-01-rag-vs-fine-tuning.git
cd project-01-rag-vs-fine-tuning
```

2. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r src/rag/requirements.txt
```

4. Copy the example environment file:

```powershell
Copy-Item src/rag/.env.example src/rag/.env
```

5. Pull the model and ensure Ollama is running:

```powershell
ollama pull qwen2.5:0.5b
ollama list
```

6. Run from the RAG source directory:

```powershell
cd src/rag
python run_research.py --mode prompt
python run_research.py --mode rag
```

Results are written to the repository's `results/` directory. The first RAG run downloads the embedding model.

### B. QLoRA Fine-Tuning — Google Colab

1. Open `notebooks/Project_01_Fine_Tuning.ipynb` in Google Colab.
2. Select a GPU runtime (Tesla T4 was used in the recorded experiment; availability depends on Colab).
3. Run the notebook cells from top to bottom.
4. When prompted, upload `data/training/finetuning_colab_upload.zip`.
5. The notebook trains the LoRA adapter, evaluates the 20 held-out questions, and saves the adapter and metrics.
6. Download the output files from Colab to preserve the results.

The notebook pins `bitsandbytes==0.50.2`, which was the version used to resolve the CUDA 13 / Colab runtime compatibility issue in this experiment. Colab's preinstalled PyTorch/CUDA stack may change over time; if compatibility errors occur, check the current runtime and the official bitsandbytes installation guidance before changing package versions.

## Results and Training Metrics

### Fine-Tuning metrics

| Metric | Recorded value |
|---|---:|
| Mean accuracy proxy | 49.42% |
| Mean inference latency | 2.83 s |
| Training runtime | 25.38 s |
| Trainer runtime | 24.72 s |
| Training loss | 3.4533 |
| Recorded epoch | 2.2667 |
| Training samples / second | 7.281 |

The notebook was configured for three epochs, while the recorded metrics show 2.2667 epochs. This discrepancy was not resolved and is disclosed rather than assuming that three full epochs completed.

### Cost interpretation

The experiment summaries recorded estimated API cost of USD 0.00 because no metered model API was used for the reported inference runs. This is not total cost of ownership. It excludes electricity, hardware depreciation, Colab compute/subscription charges, engineering time, and other operating costs.

## Key Findings

- RAG achieved the highest measured accuracy proxy: **73.42%**.
- Prompt Engineering achieved **66.17%**.
- QLoRA Fine-Tuning achieved **49.42%**.
- RAG recorded the lowest mean inference latency: **2.11 seconds**.
- Prompt Q10 was a major latency outlier and requires investigation/retesting.
- The fine-tuned outputs contained several substantive answer issues, including an incomplete EBITDA definition and an incorrect net profit margin formula.

## Limitations

1. Only 20 evaluation questions were used.
2. Lexical coverage is not semantic or expert grading.
3. The model checkpoints and inference stacks were not proven identical across methods.
4. No repeated trials, confidence intervals, or statistical tests were performed.
5. The cause of the prompt Q10 latency outlier was not established.
6. Cost excludes hardware, electricity, subscription, and labor.
7. The recorded training epoch differs from the configured target.
8. No blinded expert review of every answer was performed.

For the full methodology, result tables, interpretation, and limitations, see [`docs/research_report.pdf`](docs/research_report.pdf).

## Model and Dataset Notes

- The Qwen base model is not included in this repository; it is downloaded from Hugging Face when the Colab notebook runs. Review the model card and license terms at [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct).
- The adapter archive is a LoRA adapter, not a standalone full model. It requires a compatible base model.
- The financial QA dataset is a small educational/research benchmark. It is not investment advice and is not suitable for making real investment decisions.
- Do not add API keys, passwords, `.env` files, private datasets, or personal credentials to the public repository.

## Future Improvements

- Use identical base-model weights and controlled inference settings across all approaches.
- Expand the evaluation set with broader financial domains and more difficult multi-step questions.
- Add blinded human/expert scoring with a consistent rubric.
- Repeat each experiment and report mean, median, variance, and confidence intervals.
- Investigate the Q10 latency anomaly and verify training completion.
- Add retrieval precision/recall and citation-grounding metrics for RAG.

## License

- Source code: MIT License (see [`LICENSE`](LICENSE)).
- Dataset and research materials: see [`data/README_DATA.md`](data/README_DATA.md).
- Third-party models and libraries remain subject to their own licenses and terms.
