"""Entry shell for the kernel's closed-question provider API, version 1 (the kernel's `artifact-types/registry.md`
§ Module Manifest, Closed-question providers).

`plan` returns every check's question and review-agent form, one item per question to ask, and the findings settled
without a question; `conclude` turns the answers the kernel settled, from the service or a review agent, into findings.
Plain data both ways, so the module imports nothing from the kernel.
"""

from pathlib import Path
from typing import Any

from use_case_checks.domain.check_codes import CheckCode
from use_case_checks.domain.closed_questions import CLOSED_QUESTIONS, DecidedAnswer
from use_case_checks.domain.errors import UseCaseUnreadableError
from use_case_checks.domain.model import Finding
from use_case_checks.services.check_closed_questions import conclude_closed_questions, plan_closed_questions_for_file
from use_case_checks.utils.stored_sources import index_stored_material

YES = "yes"


def finding_message(finding: Finding) -> str:
    quoted = f" (decided by «{finding.passage}»)" if finding.passage else ""
    return f"{finding.at}: {finding.reason}{quoted}"


def plan(root: str, module_root: str, record_paths: list[str]) -> dict[str, Any]:
    checks = [
        {
            "check_id": str(question.check),
            "question": question.question,
            "yes": question.yes_covers,
            "no": question.no_covers,
            "review_agent_instructions": question.review_agent_instructions,
        }
        for question in CLOSED_QUESTIONS.values()
    ]
    items: list[dict[str, str]] = []
    findings: list[tuple[str, str, str]] = []
    index = index_stored_material(Path(root)) if record_paths else None
    for relative in record_paths:
        try:
            planned = plan_closed_questions_for_file(Path(root) / relative, Path(root), index)
        except UseCaseUnreadableError as error:
            reason = f"cannot be read as a use case, so no closed question can be asked of it: {error}"
            findings.append((str(CheckCode.READABLE), relative, reason))
            continue
        items.extend(
            {"check_id": str(item.check), "path": relative, "at": item.at, "item": item.item, "state": item.state} for item in planned.items
        )
        findings.extend((str(finding.check), relative, f"{finding.at}: {finding.reason}") for finding in planned.findings)
    return {"checks": checks, "items": items, "findings": findings}


def conclude(root: str, module_root: str, decided: list[dict[str, str]]) -> list[tuple[str, str, str]]:
    """Each settled answer is `{check_id, path, at, answer, passage}`, the answer `yes` or `no`; a finding quotes the passage."""
    findings: list[tuple[str, str, str]] = []
    for answer in decided:
        decided_answer = DecidedAnswer(CheckCode(answer["check_id"]), answer["at"], answer["answer"] == YES, answer["passage"])
        findings.extend(
            (str(finding.check), answer["path"], finding_message(finding)) for finding in conclude_closed_questions([decided_answer])
        )
    return findings
