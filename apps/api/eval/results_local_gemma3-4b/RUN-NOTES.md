# Shetu interview on a local model: gemma3-4b (12 Dec 2026)

- **What it is:** the interviewer and the duty extractor ran on a local model through Ollama on a laptop (6 GB GPU, model `shetu-gemma3-4b`, thinking off, 8k context). The simulated employee (cooperative mode) and the judge ran on Claude Haiku 5.5. One run per employee, five employees, 23 hidden duties.
- **Command:** `SHETU_AI_PROVIDER=anthropic SHETU_ANTHROPIC_MODEL=claude-haiku-5-5 uv run python -m eval.run_eval --arms shetu_local --local-model shetu-gemma3-4b --runs 1 --out eval/results_local_gemma3-4b`.
- **Prompt:** the interviewer prompt and language detection as committed on 12 Dec (no example sentences, question built on the last answer).
- **Result:** see `results.md`. Cloud model on the same employees: 23 of 23.
- **Limits:** one run per employee; a person has not checked the matches. A local model keeps all data on the machine and is much weaker, especially in Banglish.
