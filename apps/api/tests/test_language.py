"""The interview language in "match me" mode is chosen by code from the employee's answers."""

from shetu_api.ai import tasks
from shetu_api.ai.schemas import NextQuestion

BANGLA = "আমি প্রতি মাসে আর্থিক বিবরণী তৈরি করি।"
BANGLISH = "ami protimash e financial statement banai ar quarter e donor report pathai"
ENGLISH = "I prepare the monthly financial statement and a quarterly donor report."


def _turns(*answers: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for a in answers:
        out += [("shetu", "Which reports do you prepare?"), ("employee", a)]
    return out


def test_detects_each_language_from_the_last_answer():
    assert tasks.detect_language(_turns(BANGLA)) == "bangla"
    assert tasks.detect_language(_turns(BANGLISH)) == "banglish"
    assert tasks.detect_language(_turns(ENGLISH)) == "english"


def test_no_employee_answer_yet_leaves_the_choice_open():
    assert tasks.detect_language([]) == "auto"
    assert tasks.detect_language([("shetu", "Which reports do you prepare?")]) == "auto"


def test_one_banglish_word_is_not_enough_and_two_are():
    assert tasks.detect_language(_turns("ami prepare the report")) == "english"  # one hit
    assert tasks.detect_language(_turns("ami report korte hoy")) == "banglish"  # three hits


def test_only_the_last_three_answers_count():
    turns = _turns(BANGLA, ENGLISH, ENGLISH, ENGLISH)
    assert tasks.detect_language(turns) == "english"  # the Bangla answer is four answers back


class _CapturingGateway:
    """Records the system prompt and returns a fixed question."""

    def __init__(self) -> None:
        self.system = ""

    def run(self, *, task: str, system: str, prompt: str, schema: type) -> NextQuestion:
        self.system = system
        return NextQuestion(question="Who approves this?", area="approvals", done=False)


def test_auto_mode_states_the_detected_language_to_the_model():
    gw = _CapturingGateway()
    tasks.next_question(
        gw,  # type: ignore[arg-type]
        job_description="Finance",
        turns=_turns(ENGLISH),
        duty_titles=[],
        language="auto",
    )
    assert "plain English only" in gw.system


def test_a_chosen_language_is_not_overridden_by_detection():
    gw = _CapturingGateway()
    tasks.next_question(
        gw,  # type: ignore[arg-type]
        job_description="Finance",
        turns=_turns(ENGLISH),
        duty_titles=[],
        language="bangla",
    )
    assert "Bangla script only" in gw.system
    assert "plain English only" not in gw.system
