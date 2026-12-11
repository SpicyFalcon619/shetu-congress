"""Language probe: does the interviewer reply in the right language, and does it build on the answer?

Three synthetic employee answers (Bangla script, Banglish, English) are each tried in all four
interview modes. It prints the question each model asks and how long it took, so a person who
reads Bangla can judge them. No scoring: the output is for reading.

Run from apps/api:
    uv run python -m eval.language_probe --provider local --model shetu-qwen3-4b
    uv run python -m eval.language_probe --provider groq
AI NOTE: synthetic text only. Never paste real chat messages into this file.
"""

import argparse
import time

from shetu_api.ai import tasks
from shetu_api.ai.gateway import AIError, Gateway, build_provider
from shetu_api.config import get_settings

JD = (
    "Senior Executive, Finance and Grants\n"
    "- Prepare monthly financial statements.\n"
    "- Approve vendor payments up to Tk 2,00,000."
)
CASES = {
    "Bangla answer": [
        ("shetu", "Which reports do you prepare, and when are they due?"),
        ("employee", "আমি প্রতি মাসে আর্থিক বিবরণী তৈরি করি আর প্রতি ত্রৈমাসিকে দাতার রিপোর্ট পাঠাই।"),
    ],
    "Banglish answer": [
        ("shetu", "Which reports do you prepare?"),
        ("employee", "ami protimash e financial statement banai ar quarter e donor report pathai"),
    ],
    "English answer": [
        ("shetu", "Which reports do you prepare?"),
        ("employee", "I prepare the monthly financial statement and a quarterly donor report."),
    ],
}
MODES = ("auto", "bangla", "banglish", "english")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", default="local")
    ap.add_argument("--model", default=None, help="model name for the local provider")
    args = ap.parse_args()
    update: dict[str, object] = {
        "ai_record": False,
        "ai_fallback": "",
        "ai_provider": args.provider,
    }
    if args.model:
        update["local_model"] = args.model
    gw = Gateway(build_provider(get_settings().model_copy(update=update)))
    for name, turns in CASES.items():
        for mode in MODES:
            t = time.time()
            try:
                q = tasks.next_question(
                    gw, job_description=JD, turns=turns, duty_titles=[], language=mode
                ).question
            except AIError as exc:
                q = f"(failed: {str(exc)[:60]})"
            print(f"{name:16} mode={mode:8} {time.time() - t:4.0f}s  {q}", flush=True)


if __name__ == "__main__":
    main()
