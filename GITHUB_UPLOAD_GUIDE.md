# Publishing this project on GitHub

## Recommended repository details

- Repository name: `project-01-rag-vs-fine-tuning`
- Description: `Applied AI research comparing Prompt Engineering, RAG, and QLoRA Fine-Tuning for financial question answering.`
- Visibility: Public
- Suggested topics: `rag`, `fine-tuning`, `qlora`, `financial-ai`, `llm-evaluation`, `python`, `applied-ai`, `retrieval-augmented-generation`

## Option A — Upload using the GitHub website

1. Sign in to GitHub.
2. Open https://github.com/new
3. Set the repository name to `project-01-rag-vs-fine-tuning`.
4. Add the description above and select **Public**.
5. Do not initialize with a README, .gitignore, or license because these are already included in this project folder.
6. Create the repository.
7. Extract `project-01-rag-vs-fine-tuning-github.zip` on your computer.
8. Open the extracted folder. Select and upload the contents of the folder (not the outer folder itself) using **Add file → Upload files**.
9. Wait for upload completion. Enter commit message: `Add Project 01 research implementation and results`.
10. Select **Commit changes**.
11. Open the repository page and verify that README.md displays correctly.

GitHub's browser uploader has file-count and file-size limitations. If the upload is rejected or the adapter archive is too large, use Option B (Git) instead.

## Option B — Recommended: Git from Windows PowerShell

Install Git for Windows if needed: https://git-scm.com/download/win

Extract the ZIP, open PowerShell in the extracted project folder, then run:

```powershell
git init
git add .
git status
git commit -m "Add Project 01 research implementation and results"
git branch -M main
git remote add origin https://github.com/limbird/project-01-rag-vs-fine-tuning.git
git push -u origin main
```

If Git asks for authentication, complete the GitHub browser sign-in or use a GitHub Personal Access Token through Git Credential Manager. Never paste a token into this repository or commit it.

## Before making the repository public

- Check that no `.env`, API key, password, personal data, or private files are included.
- Keep `.env` local; commit only `.env.example`.
- Confirm the README results match the included result files.
- Confirm the adapter archive is intended for public release and that you have reviewed the base model's license.
- Do not claim expert-validated accuracy: the benchmark uses lexical expected-point coverage.
- Use the report's limitations when describing the result in a CV or LinkedIn post.

## Suggested LinkedIn / CV project entry

**Project 01 — RAG vs Fine-Tuning for Financial Question Answering**  
Designed and executed a comparative applied-AI experiment evaluating Prompt Engineering, Retrieval-Augmented Generation (RAG), and QLoRA fine-tuning on a shared 20-question financial QA benchmark. Implemented a local Python RAG pipeline, fine-tuned Qwen2.5-0.5B-Instruct with QLoRA on Google Colab, and compared answer-quality proxy, latency, and estimated API cost. RAG achieved the highest measured lexical coverage proxy (73.42%) in this specific experiment. Documented methodology, reproducibility artifacts, and evaluation limitations.

Use the project wording accurately; describe the score as a **lexical coverage proxy**, not validated semantic accuracy.
