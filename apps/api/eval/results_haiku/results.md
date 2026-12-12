# Evaluation results (synthetic)

Generated 2026-12-12 from 20 runs in `eval/results/raw/`. Every person, employer and duty is invented. Nothing here is a study of real people.

## What was measured

A simulated employee (a model that knows the persona's hidden duties) was asked about its job by four methods. A judge model then marked every duty each method found against the answer key. **Hidden-duty recall** is the share of hidden duties found. **Evidenced recall** counts only duties that the method backs with the employee's exact words (rule R1) or the job description. **Unsupported** is the share of found duties that match neither the key nor the job description.

## Results by method

| Method | Runs | Hidden-duty recall | Evidenced recall | Duties found | Unsupported |
| --- | --- | --- | --- | --- | --- |
| Job-description checklist | 5 | 0% | 0% | 4.2 | 0% |
| Fixed form, 8 generic questions | 5 | 100% | 100% | 9.6 | 8% (0 to 11) |
| General chatbot, 6 turns | 5 | 27% (0 to 75) | 27% (0 to 75) | 6.4 | 16% (12 to 20) |
| Shetu interview, 12 questions | 5 | 100% | 100% | 9.8 | 10% (0 to 20) |

## Results by persona (hidden-duty recall)

| Persona | Hidden duties | Job-description checklist | Fixed form, 8 generic questions | General chatbot, 6 turns | Shetu interview, 12 questions |
| --- | --- | --- | --- | --- | --- |
| Nusrat Jahan (banglish) | 6 | 0% | 100% | 17% | 100% |
| Arif Hasan (english) | 4 | 0% | 100% | 25% | 100% |
| Tanvir Ahmed (banglish) | 5 | 0% | 100% | 20% | 100% |
| Mahin Chowdhury (english) | 4 | 0% | 100% | 0% | 100% |
| Sharmin Akter (bangla) | 4 | 0% | 100% | 75% | 100% |

## Models

Not recorded in these run files. Current setting: provider `anthropic`, model `claude-haiku-5-5`, fallback list `none`. If the fallback list is not empty, either model may have answered any call.

## Limits, stated plainly

- The simulated employee and the judge are models, and they share model families with the methods being tested. Results compare methods under one simulation; they do not predict how real employees behave.
- The job-description checklist finds no hidden duty by construction: it copies the written description, which is how handover checklists are made today. It is the baseline, not a competitor that was tried and lost.
- Every method's output goes through the same extractor, so differences come from the questions asked, not from the extraction.
- The judge's matches have not all been checked by hand. `matches.md` lists every match so a person can check them; the count of corrections is recorded below once someone does.
- Few runs per cell. Read the ranges, not only the means.
- This does not test the rules engine (cover plans, signing limits, return guard): those are deterministic code with unit tests, not something a simulation measures.

Hand-check status: not done yet.
