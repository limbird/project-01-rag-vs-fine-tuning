



Project 01 — RAG vs Fine-Tuning for Financial Question Answering

An applied AI experiment comparing Prompt Engineering, Retrieval-Augmented Generation (RAG), and QLoRA Fine-Tuning on a shared financial QA benchmark.






Author: Md Selim Azad
Research question: Does fine-tuning outperform RAG for financial question answering?

Research Report · Fine-Tuning Notebook · Experimental Results · Experiment Log





Research at a glance

This project evaluates three approaches using the same 20-question financial QA evaluation set:







Approach



Mean accuracy proxy



Mean latency





Prompt Engineering



66.17%



148.55 s*





RAG



73.42%



2.11 s





QLoRA Fine-Tuning



49.42%



2.83 s



Observed result: RAG achieved the highest expected-point lexical coverage proxy in this experiment. Fine-tuning did not outperform RAG on this particular benchmark.

The prompt-engineering mean includes Q10, which took 2,898.23 seconds. The other 19 questions averaged 3.83 seconds. The raw observation is retained; the cause was not established.



Important evaluation note: “Accuracy” here means expected-point lexical coverage: the proportion of predefined answer points found as normalized text in the generated answer. It is not expert-graded semantic accuracy. It may penalize valid paraphrases and does not reliably identify incorrect reasoning. Treat the scores as an experimental proxy, not validated model accuracy.

Research objectives





Compare Prompt Engineering, RAG, and QLoRA Fine-Tuning on a shared financial QA task.



Keep the 20 evaluation questions and reference answer points consistent across methods.



Measure answer-quality proxy, inference latency, and estimated API cost.



Record fine-tuning training metrics and preserve the trained LoRA adapter.



Identify which approach performed best in this small experiment and document methodological limitations.

Methodology and technical setup







Component



Configuration





Evaluation benchmark



20 financial questions





Fine-tuning examples



60 instruction-response examples





Prompt / RAG model



Ollama qwen2.5:0.5b





Fine-tuning base checkpoint



Qwen/Qwen2.5-0.5B-Instruct





Embedding model



sentence-transformers/all-MiniLM-L6-v2





Retrieval



NumPy cosine-similarity search; top-3 passages





Fine-tuning



QLoRA with PEFT LoRA adapters





Colab GPU used



NVIDIA Tesla T4





Quantization



4-bit NF4





LoRA configuration



rank 8, alpha 16, dropout 0.05





Target modules



q_proj, k_proj, v_proj, o_proj

Model comparability caveat

Prompt/RAG used the Ollama qwen2.5:0.5b model tag, while fine-tuning used the Hugging Face Qwen/Qwen2.5-0.5B-Instruct checkpoint. The experiment did not establish identical checkpoint files, tokenizers, quantization, or inference stacks across all methods. The observed differences therefore cannot be attributed solely to the adaptation method.

Repository structure

project-01-rag-vs-fine-tuning/
├── assets/
│   ├── project-banner.png
│   └── accuracy-comparison.png
├── artifacts/
│   └── adapter/
│       └── finetuned_adapter.zip
├── data/
│   ├── financial_knowledge.txt
│   ├── evaluation/
│   └── training/
├── docs/
│   ├── EXPERIMENT_LOG.md
│   ├── research_report.pdf
│   └── research_report_editable.docx
├── notebooks/
│   └── Project_01_Fine_Tuning.ipynb
├── results/
│   ├── prompt_results.csv
│   ├── rag_results.csv
│   ├── finetuning_results.csv
│   ├── finetuning_per_question_metrics.csv
│   ├── finetuning_summary.json
│   └── training_metrics.json
├── src/
│   └── rag/
│       ├── evaluation.py
│       ├── rag_engine.py
│       ├── run_research.py
│       └── requirements.txt
├── CITATION.cff
├── LICENSE
└── README.md

Reproduce the experiments

1. Prompt Engineering and RAG — Windows / PyCharm

Prerequisites: Python 3.11 or 3.12 recommended, Ollama installed, and the qwen2.5:0.5b model available locally.

Clone the repository:

git clone https://github.com/limbird/project-01-rag-vs-fine-tuning.git
cd project-01-rag-vs-fine-tuning

Create and activate a virtual environment in PowerShell:

python -m venv .venv
.\.venv\Scripts\Activate.ps1

Install dependencies:

python -m pip install --upgrade pip
python -m pip install -r src/rag/requirements.txt

Pull the local model:

ollama pull qwen2.5:0.5b
ollama list

Run the experiments from the RAG source directory:

cd src/rag
python run_research.py --mode prompt
python run_research.py --mode rag

The first RAG run downloads the embedding model. Results are written to the repository's results/ directory.

2. QLoRA Fine-Tuning — Google Colab





Open [notebooks/Project_01_Fine_Tuning.ipynb](notebooks/Project_01_Fine_Tuning.ipynb) in Google Colab.



Select a GPU runtime. The recorded experiment used an NVIDIA Tesla T4; availability depends on Colab.



Run the notebook cells in order.



Upload the training/evaluation ZIP when prompted by the notebook.



Run fine-tuning and evaluation, then download the adapter and metric files.

The recorded Colab setup used bitsandbytes==0.50.2. Colab's preinstalled PyTorch/CUDA stack can change; check current compatibility if reproducing later.

Fine-tuning metrics







Metric



Recorded value





Mean accuracy proxy



49.42%





Mean inference latency



2.83 s





Training runtime



25.38 s





Trainer runtime



24.72 s





Training loss



3.4533





Recorded epoch



2.2667





Training samples / second



7.281

The notebook was configured for three epochs, while the recorded metrics show 2.2667 epochs. This discrepancy remains unresolved and is disclosed rather than assuming that three full epochs completed.

Interpretation and limitations





The evaluation set contains only 20 questions.



Lexical coverage is not semantic or expert grading.



Model checkpoints and inference stacks were not proven identical across methods.



No repeated trials, confidence intervals, or statistical tests were performed.



The cause of the prompt Q10 latency outlier was not established.



The recorded USD 0.00 API cost excludes electricity, hardware depreciation, Colab compute/subscription charges, and engineering time.



The recorded training epoch differs from the configured target.



No blinded expert review of every answer was performed.

The experiment is a compact applied-AI research prototype. It does not establish that RAG is universally superior to fine-tuning.

Research report and artifacts





Full report: [docs/research_report.pdf](docs/research_report.pdf)



Editable report: [docs/research_report_editable.docx](docs/research_report_editable.docx)



Colab notebook: [notebooks/Project_01_Fine_Tuning.ipynb](notebooks/Project_01_Fine_Tuning.ipynb)



Prompt results: [results/prompt_results.csv](results/prompt_results.csv)



RAG results: [results/rag_results.csv](results/rag_results.csv)



Fine-tuning results: [results/finetuning_results.csv](results/finetuning_results.csv)



Training metrics: [results/training_metrics.json](results/training_metrics.json)



Adapter archive: [artifacts/adapter/finetuned_adapter.zip](artifacts/adapter/finetuned_adapter.zip)

Model, data, and responsible-use notes





The Qwen base model is not bundled here. It is downloaded from Hugging Face when the Colab notebook runs. Review the Qwen2.5-0.5B-Instruct model card and applicable terms.



The adapter archive contains a LoRA adapter, not a standalone full model; it requires a compatible base checkpoint.



The financial QA dataset is a small educational/research benchmark. It is not investment advice and is not suitable for real investment decisions.



Never commit API keys, passwords, private datasets, or local .env files.

Future work





Evaluate all methods with the exact same base checkpoint and controlled inference settings.



Expand the benchmark across financial domains and multi-step reasoning tasks.



Add blinded expert scoring with a predefined rubric.



Repeat runs and report median, variance, and confidence intervals.



Investigate the Q10 latency anomaly and verify training completion.



Add retrieval precision/recall and citation-grounding evaluation for RAG.

Citation

If you use this project, please cite it as:



Azad, Md Selim. RAG vs Fine-Tuning for Financial Question Answering. Project 01, 2026.

See [CITATION.cff](CITATION.cff).

License

Source code is released under the MIT License. Dataset and research materials are described in [data/README_DATA.md](data/README_DATA.md). Third-party models and libraries remain subject to their respective licenses and terms.
