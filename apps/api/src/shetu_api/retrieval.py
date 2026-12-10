"""Retrieval for "Ask the handover": find the passages of one leave that answer a question.

Plain code, no model: the leave's own sources (confirmed duties with their quotes, what the
employee said in the interview, the job description) are split into passages and ranked with
BM25, the standard keyword-ranking formula. It works on Bangla, English and Banglish because it
compares words, not meanings, and it is deterministic, so the same question always retrieves the
same passages. The model then writes an answer only from these passages (rule: cite or refuse).
"""

import math
import re
from collections import Counter
from dataclasses import dataclass

from shetu_api.models import Leave, Speaker

# AI NOTE: plain \w+ breaks Bangla script at every vowel sign and conjunct, so a word like
# "অক্সিজেন" became "অক", "স", "জ", "ন" and fragments such as "কর" matched unrelated passages.
# The Bengali block (U+0980 to U+09FF) is added so a Bangla word stays one token.
_WORD = re.compile(r"[\w" + chr(0x0980) + "-" + chr(0x09FF) + "]+", re.UNICODE)
# Common words in English and Banglish that carry no meaning for retrieval.
_STOP = set(
    [
        "a",
        "an",
        "the",
        "and",
        "or",
        "of",
        "to",
        "in",
        "on",
        "for",
        "with",
        "at",
        "by",
        "from",
        "is",
        "are",
        "was",
        "were",
        "be",
        "it",
        "this",
        "that",
        "what",
        "which",
        "who",
        "how",
        "when",
        "where",
        "do",
        "does",
        "did",
        "i",
        "you",
        "he",
        "she",
        "they",
        "we",
        "my",
        "your",
        "her",
        "his",
        "their",
        "our",
        "me",
        "ami",
        "tumi",
        "apni",
        "ki",
        "ke",
        "kon",
        "er",
        "e",
        "o",
        "ar",
        "na",
        "hoy",
        "kore",
        "kori",
        "ache",
        "chilo",
        "theke",
        "jonno",
        "shathe",
        "ta",
        "te",
    ]
)

# A question needs at least this much evidence before the model is asked to answer.
MIN_SCORE = 1.0
K1 = 1.5
B = 0.75


@dataclass(frozen=True)
class Passage:
    ref: str  # P1, P2... in the order given to the model
    kind: str  # duty, interview, job_description
    label: str  # what the source is, for people
    text: str


def _tokens(text: str) -> list[str]:
    return [t for t in (w.lower() for w in _WORD.findall(text)) if len(t) > 1 and t not in _STOP]


def passages_for(leave: Leave) -> list[tuple[str, str, str]]:
    """(kind, label, text) for every source of this leave."""
    out: list[tuple[str, str, str]] = []
    for d in sorted(leave.duties, key=lambda d: d.position):
        if not d.confirmed and d.evidence.value == "suggested":
            continue  # an unconfirmed suggestion is not part of the handover (rule R2)
        parts = [d.title, f"({d.frequency}, about {d.hours_per_week:g} h a week)"]
        if d.detail:
            parts.append(d.detail)
        if d.quote:
            parts.append(f'In the employee\'s words: "{d.quote}"')
        out.append(("duty", f"Role Map: {d.title}", " ".join(parts)))
    for t in sorted(leave.turns, key=lambda t: t.seq):
        if t.speaker == Speaker.EMPLOYEE and t.text.strip():
            out.append(("interview", f"Interview, answer {t.seq}", t.text.strip()))
    for i, line in enumerate(
        (ln.strip(" -•\t") for ln in leave.job_description.splitlines()), start=1
    ):
        if len(line) > 3:
            out.append(("job_description", f"Job description, line {i}", line))
    return out


def search(leave: Leave, question: str, k: int = 4) -> list[Passage]:
    """The k best passages for the question, best first; empty when nothing is relevant enough."""
    sources = passages_for(leave)
    if not sources:
        return []
    docs = [_tokens(f"{label} {text}") for _, label, text in sources]
    query = set(_tokens(question))
    if not query:
        return []
    n = len(docs)
    avg = sum(len(d) for d in docs) / n or 1.0
    df = Counter(t for d in docs for t in set(d))
    scored: list[tuple[float, int]] = []
    for i, doc in enumerate(docs):
        tf = Counter(doc)
        score = 0.0
        for term in query:
            if term not in tf:
                continue
            idf = math.log(1 + (n - df[term] + 0.5) / (df[term] + 0.5))
            freq = tf[term]
            score += idf * freq * (K1 + 1) / (freq + K1 * (1 - B + B * len(doc) / avg))
        if score > 0:
            scored.append((score, i))
    scored.sort(reverse=True)
    if not scored or scored[0][0] < MIN_SCORE:
        return []
    top = [i for score, i in scored[:k] if score >= MIN_SCORE / 2]
    return [
        Passage(ref=f"P{n + 1}", kind=sources[i][0], label=sources[i][1], text=sources[i][2])
        for n, i in enumerate(top)
    ]
