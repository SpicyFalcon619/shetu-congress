# Handoff log

An append-only trail so anyone can pick up where the last person stopped. Add your entry at the **bottom**. Never edit or delete another person's entry. Newest entry last.

Write an entry at the end of every working session, even a short one. Keep it factual: name files, commands and commit hashes.

## Template

```
### YYYY-MM-DD: <member> : <short title>

- **Did:** what you finished, with commit hashes.
- **Left unfinished:** exactly where you stopped (file, function, what is missing). A `wip/<name>` branch, if there is one.
- **Stubbed or fake:** anything that is not real yet.
- **Broken or risky:** anything that fails, or that you are unsure about.
- **Next person, start here:** the first one or two things to do.
- **Setup to refresh:** commands to run after pulling (for example reinstall, delete the local database, regenerate API types).
```

## Entries

### 2026-12-08: Ahmad Maruf Hossain : audit and team setup

- **Did:** Went through the competition portal, the Congress event page, the live app and every main screen. Wrote the team's shared status document, then `AGENTS.md`, `docs/PROJECT-STATE.md`, this log and `docs/DECISIONS.md`, so any member or AI can continue without asking. Recent product work on `main`: the interview language switch, a scrollable and full-screen chat, a sign-in page that fits the screen, and the sidebar badge (commits `d3346dd`, `2c992a7`, `52e78f4`).
- **Left unfinished:** Every task in `docs/PROJECT-STATE.md` is `Not started`. No code was changed for those tasks.
- **Stubbed or fake:** Nothing new. The interview and Role Map screens show replay answers when the API runs in replay mode.
- **Broken or risky:** None known on `main`. CI was green on the last push. Two Dependabot pull requests (#15, #17) are still open.
- **Next person, start here:** Read `docs/PROJECT-STATE.md`, claim a task (set it to `In progress` with your name), and push that claim first. The product tasks with the earliest dates are D2 (maker-checker, 10 Dec), D1 (evaluation, 11 Dec) and E1 (test the interview in all four language modes, 10 Dec).
- **Setup to refresh:** `uv sync` in `apps/api`, `pnpm install` in `apps/web`. If the API reports a missing column, delete `apps/api/shetu.db` and restart it.

### 2026-12-10: Ahmad Maruf Hossain : evaluation harness and retrieval measurement

- **Did:** Claimed D1, E1 and a new D8. Built `apps/api/eval/`: five synthetic personas with hidden duties as an answer key (`personas.py`), a runner that tests four methods with a simulated employee and a judge model (`run_eval.py`), and a retrieval measurement with no model calls (`retrieval_eval.py`). Fixed the retrieval tokenizer, which split Bangla-script words at vowel signs; added a test.
- **Left unfinished:** The evaluation has only been started for one persona (Nusrat); the other four personas and repeat runs are not done. Results go to `apps/api/eval/results/` (`results.md`, `matches.md`, `raw/`). The judge's matches have not been hand-checked. The embeddings test for paraphrased questions (D8) is not started.
- **Stubbed or fake:** Nothing stubbed. The simulated employee and the judge are models; `results.md` states this.
- **Broken or risky:** Groq's free tier answered "429 request too large" on output tokens per minute during the run, so the gateway fell back to Gemini; runs are slow. Run `eval.run_eval` with live keys in `apps/api/.env`; it switches recording off so it does not write into `fixtures/replay/`.
- **Next person, start here:** `uv run python -m eval.run_eval --personas arif,bank_ops,telecom_kam,hospital_admin --runs 1` (existing runs are skipped), then hand-check `eval/results/matches.md`. For D8, add an embeddings variant to `eval/retrieval_eval.py` first, measure, and only then touch `retrieval.py`.
- **Setup to refresh:** none.


### 2026-12-10: Ahmad Maruf Hossain : maker-checker (R12), task D2

- **Did:** Added rule R12 (`check_maker_checker` in `domain/rules.py`). The maker is read from the audit log (`cover.proposed` and `assignment.changed`). Approval is open to the leave's manager or HR (`_approver` in `routes.py`) but blocked for the maker with a 409 that names R12. `LeaveDetail.plan_maker` is new; the rules panel shows R12; the Approve button is disabled for the maker with the reason. Tests: 2 rule tests, the API flow now approves as Farzana, and a browser test for Rafiq (blocked) and Farzana (allowed).
- **Left unfinished:** HR cannot propose a plan yet, so the maker is always the manager in the demo. Nothing in the deck or README beyond the rule table mentions R12.
- **Stubbed or fake:** Nothing.
- **Broken or risky:** None known. R12 applies to every plan, not only to plans with a signing duty.
- **Next person, start here:** Add R12 to the deck and the portal text (P1, S1). Optional: let HR propose, so the demo can also show the manager approving.
- **Setup to refresh:** none. If your local database is old, delete `apps/api/shetu.db`.

### 2026-12-11: Ahmad Maruf Hossain : OpenRouter provider; evaluation paused on free-tier limits

- **Did:** Added `openrouter` as a provider (`gateway.py`, `config.py`, README table, `.env.example`, one test). Set `SHETU_AI_PROVIDER=openrouter`, or add `openrouter` to `SHETU_AI_FALLBACK`, once `SHETU_OPENROUTER_API_KEY` is in `apps/api/.env`. The default model is `google/gemini-3.8-flash`.
- **Left unfinished:** The evaluation (D1) stopped on 10 Dec: Gemini's free quota is used up and Groq limits output to about 1,000 tokens a minute. Finished runs: Nusrat (all four methods), Arif and the bank persona (partly). Not run: the telecom and hospital personas. The OpenRouter provider is untested against the real service because no key has been set yet.
- **Stubbed or fake:** Nothing.
- **Broken or risky:** Gemini is the live app's fallback; if the live app shares the exhausted key, its fallback is gone until the quota resets. The key must never be committed: use `apps/api/.env`, and a key with a spending limit.
- **Next person, start here:** With a key set, run `uv run python -m eval.run_eval --personas arif,bank_ops,telecom_kam,hospital_admin --runs 1` from `apps/api` (finished runs are skipped), then `--rejudge` if any run shows duties with no verdict. D8 (embeddings for retrieval) also needs the key.
- **Setup to refresh:** none.
