<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/header-small-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/header-small-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <img src="./assets/header-light.svg" width="100%" alt="Xinyu Chen · AI agents and information retrieval · @JackeyChen-Yu">
</picture>

I'm an MSc student in Artificial Intelligence at **The Chinese University of Hong Kong**. I build tools for reading papers and study how AI agents decide what to retrieve, which tool to call, and when to search again.

## Selected work

### <img src="./assets/research.svg" width="20" alt=""> [ResearchOS](https://github.com/JackeyChen-Yu/ResearchOS)

I built a macOS app with LangGraph to compare research papers. Open a citation in a generated report to read the original passage, check the publication date, and see whether the evidence supports the claim.

[macOS releases](https://github.com/JackeyChen-Yu/ResearchOS/releases) · [Setup guide in Chinese](https://github.com/JackeyChen-Yu/ResearchOS/blob/main/docs/macos.md)

### <img src="./assets/papers.svg" width="20" alt=""> [Paper Search & Analysis](https://github.com/JackeyChen-Yu/Paper-Search-and-Analysis-System)

I combined BM25 with vector search and fine-tuned Qwen2.5-7B to rerank the results. On 50 queries over 446 papers, Recall@5 rose from **0.97 to 1.00**, while MRR@5 and nDCG@5 dipped slightly.

### <img src="./assets/route.svg" width="20" alt=""> [CARE-Route](./notes/CARE-Route.md)

When should an agent search beyond its first choice of tool category? On a synthetic shopping benchmark, widening the search when category scores were close increased correct decisions from **149 to 163 out of 168**. A full search scored 164.

### <img src="./assets/link.svg" width="20" alt=""> [Record Linkage](https://github.com/JackeyChen-Yu/Data-Mining-Record-Linkage)

I use character n-grams and BERT embeddings to match names across datasets and flag likely duplicates.

## Tools I use

<img src="./assets/model.svg" width="16" alt=""> **Models and agents** &nbsp; `PyTorch` `Transformers` `TRL` `LangGraph`

<img src="./assets/db.svg" width="16" alt=""> **Search** &nbsp; `Milvus` `BM25` `Sentence Transformers`

<img src="./assets/dev.svg" width="16" alt=""> **Development** &nbsp; `Python` `Flask` `Vue` `TypeScript`

## On GitHub

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/projects-small-dark.svg">
  <source media="(max-width: 600px)" srcset="./assets/projects-small-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/projects-dark.svg">
  <img src="./assets/projects-light.svg" width="100%" alt="Language shares and default branch commits for three public repositories. Python is the main language in each.">
</picture>

[All repositories](https://github.com/JackeyChen-Yu?tab=repositories) · [Contribution history](https://github.com/JackeyChen-Yu#js-contribution-activity-description) · [ResearchOS issues](https://github.com/JackeyChen-Yu/ResearchOS/issues)
