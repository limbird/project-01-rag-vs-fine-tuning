![Project 01 — RAG vs Fine-Tuning](assets/project-banner.png)
Project 01: RAG vs Fine-Tuning for Financial Question Answering
Applied AI Research | LLM Evaluation | Financial QA
An applied experiment comparing Prompt Engineering, Retrieval-Augmented Generation (RAG), and QLoRA Fine-Tuning on a shared financial question-answering benchmark.
Author: Md Selim Azad
---
Research Question
> **Does fine-tuning outperform RAG for financial question answering?**
Results at a Glance
This experiment evaluates three approaches using the same 20-question financial QA evaluation set.
Approach	Mean answer-quality proxy	Mean latency
Prompt Engineering	66.17%	148.55 s*
RAG	73.42%	2.11 s
QLoRA Fine-Tuning	49.42%	2.83 s
![Comparison of mean answer-quality proxy](assets/accuracy-comparison.png)
Key observation: RAG achieved the highest measured lexical-coverage proxy in this experiment. Fine-tuning did not outperform RAG on this particular benchmark.
*Prompt Engineering's mean latency includes Q10, which took 2,898.23 seconds. The other 19 questions averaged approximately 3.83 seconds. The cause of this outlier was not established.
Important evaluation note
The reported “accuracy proxy” is expected-point lexical coverage: the proportion of predefined reference points detected in a generated answer using text matching. It is not expert-graded semantic accuracy. It may penalize valid paraphrases and does not reliably identify incorrect reasoning. Treat these percentages as an experimental proxy, not validated model accuracy.
---
Research Objectives
Compare Prompt Engineering, RAG, and QLoRA Fine-Tuning on a shared financial QA task.
Use the same 20 evaluation questions and reference points across all approaches.
Measure answer-quality proxy, inference latency, and estimated API cost.
Record fine-tuning metrics and preserve the trained LoRA adapter.
Identify the best-performing approach in this experiment and document its limitations.
Experimental Setup
Component	Configuration
Evaluation benchmark	20 financial questions
Fine-tuning examples	60 instruction-response examples
Prompt / RAG model	Ollama `qwen2.5:0.5b`
Fine-tuning base checkpoint	`Qwen/Qwen2.5-0.5B-Instruct`
Embedding model	`sentence-transformers/all-MiniLM-L6-v2`
Retrieval method	NumPy cosine similarity; top-3 passages
Fine-tuning method	QLoRA with PEFT LoRA adapters
Colab GPU	NVIDIA Tesla T4
Quantization	4-bit NF4
LoRA configuration	rank 8, alpha 16, dropout 0.05
Target modules	`q_proj`, `k_proj`, `v_proj`, `o_proj`
Model comparability caveat
Prompt/RAG used the Ollama `qwen2.5:0.5b` model tag, while fine-tuning used the Hugging Face `Qwen/Qwen2.5-0.5B-Instruct` checkpoint. The experiment did not establish that the underlying checkpoint files, tokenizers, quantization settings, and inference stacks were identical. Therefore, the observed differences cannot be attributed solely to the adaptation method.
Repository Contents
`assets/` — project banner and results chart.
`artifacts/adapter/` — exported LoRA adapter archive.
`data/` — financial knowledge, evaluation questions, and training examples.
`docs/` — experiment log and research reports.
`notebooks/` — Google Colab fine-tuning notebook.
`results/` — per-question outputs, CSV summaries, and JSON metrics.
`src/rag/` — RAG engine, evaluation code, runner, and dependencies.
`CITATION.cff` and `LICENSE` — citation metadata and source-code license.
Reproduce the Experiments
1. Prompt Engineering and RAG — Windows / PyCharm
Prerequisites: Python, Ollama, and the `qwen2.5:0.5b` model.
Clone the repository:
```bash
git clone https://github.com/limbird/project-01-rag-vs-fine-tuning.git
cd project-01-rag-vs-fine-tuning
```
Create and activate a virtual environment in PowerShell:
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
Install dependencies:
```powershell
python -m pip install --upgrade pip
python -m pip install -r src/rag/requirements.txt
```
Download the local model:
```powershell
ollama pull qwen2.5:0.5b
```
Run the experiments:
```powershell
cd src/rag
python run_research.py --mode prompt
python run_research.py --mode rag
```
The first RAG run downloads the sentence-transformer embedding model. Results are written to the repository's `results/` directory.
2. QLoRA Fine-Tuning — Google Colab
Open `notebooks/Project_01_Fine_Tuning.ipynb` in Google Colab.
Select a GPU runtime. The recorded experiment used an NVIDIA Tesla T4; availability depends on Colab.
Run the notebook cells in order.
Provide the training/evaluation data when prompted.
Run fine-tuning and evaluation, then download the adapter and metric files.
The recorded Colab environment used `bitsandbytes==0.50.2`. Colab's preinstalled PyTorch/CUDA versions can change, so check package compatibility when reproducing the experiment.
Fine-Tuning Metrics
Metric	Recorded value
Mean answer-quality proxy	49.42%
Mean inference latency	2.83 s
Training runtime	25.38 s
Trainer runtime	24.72 s
Training loss	3.4533
Recorded epoch	2.2667
Training samples / second	7.281
The notebook was configured for three epochs, while the recorded metrics show 2.2667 epochs. This discrepancy remains unresolved and is disclosed rather than assuming that three full epochs completed.
Research Outputs
Full research report
Editable research report
Fine-tuning notebook
Prompt results
RAG results
Fine-tuning results
Per-question fine-tuning metrics
Fine-tuning summary
Training metrics
Experiment log
The adapter archive is stored under `artifacts/adapter/`. It contains LoRA adapter weights, not a standalone full model, and requires a compatible base checkpoint.
Limitations
The evaluation set contains only 20 questions.
Lexical coverage is not semantic or expert grading.
The underlying model checkpoints and inference stacks were not proven identical across approaches.
No repeated trials, confidence intervals, or statistical tests were performed.
The cause of the Prompt Engineering Q10 latency outlier was not established.
The reported USD 0.00 API cost excludes electricity, hardware depreciation, Colab compute/subscription charges, and engineering time.
Recorded training progress was 2.2667 epochs although the notebook was configured for three.
No blinded expert review of every answer was performed.
This is a compact applied-AI research prototype. It does not establish that RAG is universally superior to fine-tuning.
Future Research
Repeat the comparison using the exact same base checkpoint and controlled inference settings.
Expand the benchmark to cover more financial domains and multi-step reasoning.
Introduce blinded expert scoring with a predefined rubric.
Repeat runs and report medians, variance, and confidence intervals.
Investigate the Q10 latency anomaly and verify training completion.
Evaluate retrieval precision, recall, and citation grounding.
Model and Responsible-Use Notes
The Qwen base model is downloaded from Hugging Face when the Colab notebook runs. Review the Qwen2.5-0.5B-Instruct model card and its applicable terms.
The adapter is not a standalone model.
The financial QA dataset is a small educational/research benchmark. It is not investment advice and is not suitable for real investment decisions.
Never commit API keys, passwords, private datasets, or local `.env` files.
Citation
Azad, Md Selim. RAG vs Fine-Tuning for Financial Question Answering. Project 01, 2026. See `CITATION.cff`.
License
The source code is released under the MIT License. Third-party models, libraries, and datasets remain subject to their respective licenses and terms.
