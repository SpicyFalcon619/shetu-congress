# Contributing

## Workflow

Anyone can work on any part, and anyone can continue where someone else stopped. There are no area owners and no reviews. The full rules, written for people and AI assistants alike, are in [AGENTS.md](AGENTS.md); the current tasks are in [docs/PROJECT-STATE.md](docs/PROJECT-STATE.md) and the trail of who did what is in [docs/HANDOFF-LOG.md](docs/HANDOFF-LOG.md).

1. Pick a task in `docs/PROJECT-STATE.md` that nobody has claimed, set it to `In progress` with your name and the date, and push that.
2. Make the change. Commit with [Conventional Commits](https://www.conventionalcommits.org/): `feat(api): add change parsing`, `fix(web): keep persona after reload`.
3. Run the checks for the part you changed (the commands are in `AGENTS.md`; `make check` runs all of them where `make` is installed).
4. `git pull --rebase origin main`, then `git push` straight to `main`. No pull request or review is needed, and CI runs after the push. Never force-push.
5. Half-finished work that would break the app goes on a `wip/<short-name>` branch. List it in the handoff log.
6. Add an entry at the bottom of `docs/HANDOFF-LOG.md`, and set your task to `Done` or leave a note on where you stopped.

Use your own GitHub account and your own git identity for every commit.

## Rules for code

- Every model call goes through `apps/api/src/shetu_api/ai/gateway.py`. Nothing else imports a provider SDK.
- Model output is always validated against a Pydantic schema in `ai/schemas.py`.
- Dates, hours, capacity and every check live in `domain/rules.py` as pure functions with tests. The model never decides them.
- Permissions are checked in the API, never only in the UI.
- When an endpoint changes, run `make api-types` and commit both `apps/web/openapi.json` and `apps/web/src/lib/api/schema.d.ts`.
- Prompts are files in `ai/prompts/`. After changing one, re-check the replay fixtures the tests depend on.
- No secrets in the repo. Keys go in `.env` locally and in the host's environment settings.

## Product rules (do not break)

- No field, prompt or screen asks for the reason for leave, health, pregnancy or family.
- Nothing scores, ranks or rates people, or estimates how replaceable they are.
- Suggested duties are questions until the employee confirms them.
- Temporary assignments always end, and nothing becomes permanent without the employee's agreement.
- Every screen says the data is synthetic.
