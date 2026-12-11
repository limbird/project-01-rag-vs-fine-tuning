# Dataset and data provenance

This repository contains a compact educational financial question-answering dataset created for Project 01.

- `training/train.jsonl`: 60 instruction-response examples used for QLoRA fine-tuning.
- `evaluation/financial_qa_dataset.json`: shared 20-question evaluation dataset and expected answer points.
- `evaluation/evaluation_questions.json`: RAG/Prompt evaluation questions.
- `evaluation/finetuning_evaluation_questions.json`: fine-tuning holdout questions.
- `financial_knowledge.txt`: small text corpus used by the RAG retriever.

The 20 evaluation questions are intended to be held out from the fine-tuning examples. This is a small prototype benchmark, not a validated industry-standard financial QA benchmark. Review and independently verify all content before using it in other research.

The dataset is released under Creative Commons Attribution 4.0 International (CC BY 4.0). Attribution: Md Selim Azad, Project 01.
