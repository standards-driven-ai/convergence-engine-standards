"""The closed-question checks (definition.md § Closed-question): each one yes-or-no question, asked per item.

A question is answered by the closed-question service where it may be sent, and otherwise by a review agent, which
reads the same item and state and answers the same question (its review-agent form). Every question here passes on
yes and fails on no.
"""

from dataclasses import dataclass

from use_case_checks.domain.check_codes import CheckCode


@dataclass(frozen=True, slots=True)
class ClosedQuestion:
    check: CheckCode
    question: str
    yes_covers: str
    no_covers: str
    finding_reason: str  # what a no means, as the finding says it
    review_agent_instructions: str  # what a review agent does, beyond answering the question, to answer it


@dataclass(frozen=True, slots=True)
class QuestionItem:
    """One question about one item: where it is, what is judged, and the text the question is asked against."""

    check: CheckCode
    at: str
    item: str
    state: str


@dataclass(frozen=True, slots=True)
class DecidedAnswer:
    """A settled answer to one item's question, from the service or a review agent."""

    check: CheckCode
    at: str
    is_yes: bool
    passage: str  # the passage that decided it


@dataclass(frozen=True, slots=True)
class SourceMaterial:
    """A source's stored text, or None with why it cannot be read."""

    text: str | None
    why_unreadable: str


OWN_TERMS = "Answer from the text given alone; quote the passage that decided your answer."

CLOSED_QUESTIONS: dict[CheckCode, ClosedQuestion] = {
    question.check: question
    for question in (
        ClosedQuestion(
            CheckCode.ONE_GOAL,
            "Does this use case describe one actor pursuing one goal, named in the actor's own terms?",
            "One actor, one goal, and the goal says what the actor wants in words the actor would use.",
            "Several actors or goals, or a goal named in the product's or a builder's terms rather than the actor's.",
            "does not describe one actor pursuing one goal in the actor's own terms",
            f"The state is the whole use case. {OWN_TERMS}",
        ),
        ClosedQuestion(
            CheckCode.OBSERVABLE,
            "Does this statement say only what the actor or an outside system can observe, naming no component, library, "
            "route, data structure, function or store?",
            "Only what the actor or an outside system can see, do or receive.",
            "It names a component, library, route, data structure, function, table, column or store, or how the product is built.",
            "says how the product is built, not only what the actor or an outside system can observe",
            f"The state is one flow step or criterion. {OWN_TERMS}",
        ),
        ClosedQuestion(
            CheckCode.ONE_BEHAVIOUR,
            "Does this criterion's Then state exactly one outcome?",
            "The Then states one outcome, which may name several things that are all part of it.",
            "The Then states two or more outcomes that could each hold or fail on its own.",
            "its Then states more than one outcome",
            f"The state is one acceptance criterion; judge its Then line. {OWN_TERMS}",
        ),
        ClosedQuestion(
            CheckCode.NEGATIVE_TEST,
            "Does this criterion determine what must not happen precisely enough that a negative test can be written from it alone?",
            "A tester could write a test that fails when the criterion is broken, from the criterion alone.",
            "What must not happen is left open, so a negative test needs a guess; it needs a Not line.",
            "does not determine what must not happen precisely enough for a negative test; add a Not line",
            f"The state is one acceptance criterion without a Not line. {OWN_TERMS}",
        ),
        ClosedQuestion(
            CheckCode.MEASURABLE_QUALITY,
            "Does this quality criterion's Then state a measure, a threshold or a check, rather than an adjective alone?",
            "The Then names a measure with a threshold, or a check whose result is pass or fail.",
            "The Then rests on an adjective (fast, easy, accessible) with no measure, threshold or check.",
            "its Then states an adjective, not a measure, a threshold or a check",
            f"The state is one quality criterion; judge its Then line. {OWN_TERMS}",
        ),
        ClosedQuestion(
            CheckCode.SOURCE_SUPPORTS,
            "Does the cited source say what this statement says?",
            "Everything the statement says is said, or plainly entailed, by the cited sources given.",
            "The statement says something the cited sources do not say, or says it differently.",
            "says something its cited sources do not say",
            "The state is one statement and the stored text of each source it cites. Judge only against that text: "
            f"do not fetch or look anything up. {OWN_TERMS}",
        ),
    )
}
