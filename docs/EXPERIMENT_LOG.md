# Experiment Log

## Recorded outcomes

| Method | Questions | Mean accuracy proxy | Mean latency |
|---|---:|---:|---:|
| Prompt Engineering | 20 | 66.17% | 148.55 s |
| RAG | 20 | 73.42% | 2.11 s |
| QLoRA Fine-Tuning | 20 | 49.42% | 2.83 s |

Prompt Q10 latency: 2898.23 seconds. Prompt mean excluding Q10: 3.83 seconds.

Fine-tuning:
- Training runtime: 25.38 seconds
- Trainer runtime: 24.72 seconds
- Training loss: 3.4533
- Recorded epoch: 2.2667

## Interpretation cautions

Accuracy is expected-point lexical coverage, not semantic grading. The Q10 latency outlier is unexplained. Model/runtime differences and the training epoch discrepancy remain limitations. See `research_report.pdf` for full discussion.
