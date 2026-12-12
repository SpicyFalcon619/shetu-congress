# How these runs were made (12 Dec 2026)

- **Model:** every role (simulated employee, interviewer, chatbot, extractor, judge) ran on Claude Haiku 5.5 through the gateway: `SHETU_AI_PROVIDER=anthropic SHETU_ANTHROPIC_MODEL=claude-haiku-5-5 SHETU_AI_FALLBACK=` (no fallback model). The run files made before the `cloud_model` field existed do not record this; this note is the record.
- **Runs:** one run per method per invented employee, 20 runs (5 employees x 4 methods). Command: `uv run python -m eval.run_eval --personas <id> --runs 1 --out eval/results_haiku`. Nusrat first as a cost pilot, then two employees at a time.
- **Interview language:** the Shetu arm used "match me" mode, so the language was chosen by `detect_language` from the employee's answers.
- **Cost:** about 775,000 input and 295,000 output tokens in all (counted by the gateway).
- **Retries:** a network error at about 14:28 made the Arif and hospital Shetu runs slow (about 28 minutes each) but did not change their content.
- **Checked by an AI assistant, not yet by a person:** all 46 hidden-duty matches in the form and Shetu arms pair a found duty with the same piece of work in the key. The 9 duties marked "not in the key" are 3 suggestions (they stay questions until the employee confirms them) and 6 duties the simulated employee mentioned beyond the key, each with a quote. A person should still check `matches.md`.
- **What this does not show:** the simulated employee is cooperative and the judge is a model of the same family, so a fixed form and the Shetu interview both reach the ceiling here. It measures the method on one model, not the live models (Groq, Gemini), and not real people.
