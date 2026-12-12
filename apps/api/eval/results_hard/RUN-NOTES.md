# Vague-employee test (12 Dec 2026)

- **What it is:** the same five invented employees, but the simulated employee answers vaguely first and names an unwritten item only when a question asks for specifics (which one, who, how large, how often, what exactly). A generic "anything else?" gets "no". Command: `uv run python -m eval.run_eval --hard --arms form,shetu --personas <ids> --runs 1 --out eval/results_hard`.
- **Why separate:** a fixed form cannot ask a follow-up, so this test favours adaptive questioning by construction. It is never merged with the cooperative-employee table in `../results_haiku/`.
- **Model:** every role ran on Claude Haiku 5.5 (recorded in each run file as `cloud_model`), no fallback model. One run per method per employee.
- **Result:** fixed form 8 of 23 hidden duties (35%), Shetu interview 19 of 23 (83%). Per employee, form then Shetu: Nusrat 50% and 83%, Arif 25% and 50%, bank operations 20% and 80%, telecom 0% and 100%, hospital 75% and 100%. Found duties not in the key: form 33%, Shetu 11%.
- **Not checked by a person.** One run per cell, so read the direction, not a precise rate.
