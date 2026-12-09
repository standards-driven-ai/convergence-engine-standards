---
technical_design_uuid: c9915949-bc54-4a3b-9f0a-c3f24e5cc43e
technical_design_slug: library-catalogue-system
title: "Library Catalogue: Technical Design of the System"
product_slug: library-catalogue
record_schema_version: 1
written_on: 2026-12-09
realized_use_cases:
  - {record_kind: use_case, record_uuid: 9cc429e9-882f-4792-b73c-06b4232fbf3f, record_title: "Renew a Library Loan"}
read_at_commit: 4be0c9d1f2a3b4c5d6e7f8091a2b3c4d5e6f7081
made_under:
  - {engine_slug: example-design, engine_uuid: fa3d9185-91d9-46ee-b13f-a81f9837419d, commit: 3c8e1f0a9b7d6c5e4f3a2b1c0d9e8f7a6b5c4d3e}
  - {module_slug: http-apis, module_uuid: 0eac9242-e9df-499f-bf1b-57ab2243538d, commit: 7d1e2f3a4b5c6d7e8f9011223344556677889900}
owned_files:
  - products/library-catalogue/designs/library-catalogue-system/contracts/loans.v1.openapi.yaml
  - products/library-catalogue/designs/library-catalogue-system/test-specifications/unit-loans.md
---

# Library Catalogue: Technical Design of the System

The design of the library catalogue's loans service as a whole: one macro-service that reads and renews loans in the library's own loan records, behind one HTTP API, used by the catalogue's web pages. It is built from the one use case of part 1.

| File | Part |
| --- | --- |
| `contracts/loans.v1.openapi.yaml` | 7. Contracts |
| `test-specifications/unit-loans.md` | 12. Test Specifications |

## 1. Inputs

| Use case | UUID | Criteria covered |
| --- | --- | --- |
| Renew a Library Loan | 9cc429e9-882f-4792-b73c-06b4232fbf3f | AC-1 to AC-10, QC-1, QC-2 |

## 2. Responsibilities

| Responsibility | Layer |
| --- | --- |
| Validate a renewal request's fields in the fixed order, reporting every failure | composed, over atomic-pure field validators |
| Decide whether one loan can be renewed (reservations, the renewal limit, fines) | atomic-pure |
| Read a borrower's loans and fines from the loan records | atomic-effect |
| Renew one loan in the loan records, conditioned on its state when read | atomic-effect |
| Renew the loans a borrower asks to renew | use-case |

## 3. Responsibility Inventory

| Id | Layer | Takes | Returns or raises | Calls |
| --- | --- | --- | --- | --- |
| `handle-renew-loans` | entry shell | the HTTP request | the HTTP response | `renew-loans` |
| `renew-loans` | use-case | `borrower_id`, `loan_ids` | each loan's new due date or refusal; `RequestInvalid`, `LoanRecordsUnavailable` | `validate-renewal-request`, `read-loans`, `decide-renewable`, `renew-loan` |
| `validate-renewal-request` | composed | the parsed body | the validated `loan_ids`, or `RequestInvalid` with every failure | field validators |
| `decide-renewable` | atomic-pure | a loan, its reservations, the borrower's fines | renewable, or the reason it is not | none |
| `read-loans` | atomic-effect | `borrower_id` | the loans and the fines owed | none |
| `renew-loan` | atomic-effect | `loan_id`, the state read | the new due date, or `LoanChanged` | none |

## 4. Execution Order and Timing

Every request is synchronous. Effects run validate, read, decide, then renew each loan in the order given; a loan refused does not stop the others (AC-5). Failure precedence: `422` for an invalid request, then `503` when the loan records are unavailable, before any loan is renewed (AC-10).

## 5. Where Managers Sit

| Use-case function | Manager | Behaviour |
| --- | --- | --- |
| `renew-loans` | error | Raises typed errors only; an unexpected error is logged with its cause and answers `500` |
| `renew-loans` | retry | One retry of `read-loans` after 200 ms when the loan records do not answer, then `LoanRecordsUnavailable` |

## 6. Data

The loan records are the library's own, owned by the circulation system; this service stores nothing of its own. A loan's new due date is today plus 21 days, computed on renewal; whether a loan can be renewed is derived on every read, never stored.

## 7. Contracts

`POST /v1/borrowers/{borrower_id}/renewals`, written contract first in `contracts/loans.v1.openapi.yaml`, with the shared response envelope and error block.

## 8. Validation

`loan_ids`: present, a list of one to 50 loan ids, each a UUID, none repeated; each failure raises `RequestInvalid` naming the field, every failure reported together.

## 9. User Experience and Interface

The loans page lists each loan with its due date and a Renew control where it can be renewed; a renewal names the item and its new due date, and a refusal says why beside the loan. Every control is reachable by keyboard, and focus moves to the result after a renewal.

## 10. Infrastructure

One function behind one HTTP endpoint, reading and writing the circulation system's loan records through its own interface; no store of its own.

## 11. Migration Plan

Not applicable: the design changes no persisted data.

## 12. Test Specifications

The unit cases for every responsibility of part 3 are in `test-specifications/unit-loans.md`, each citing the criterion it proves.

## 13. Deferred Scope

### DS-1: Renewal reminders

- **Target:** A borrower is told two days before a loan is due, with a link that renews it.
- **Reopens when:** The library adopts a way to send messages to borrowers.
- **Gap meanwhile:** A borrower checks the loans page for due dates.

## 14. Open Questions

None.

## 15. System Context

| Party | Kind | Interfaces crossing the boundary |
| --- | --- | --- |
| The borrower, through a browser | Actor | The renewals endpoint (part 7) |
| The circulation system | Outside system | Its loan records interface, read and written |

## 16. Quality Targets

A renewal answers within two seconds at the 95th percentile (QC-1), measured at the endpoint; the loans page has no violation under the accessibility checker (QC-2).

## 17. Capacity and Cost

At most 200 renewals an hour, each one read and up to 50 writes of the loan records; cost is driven by function invocations alone.

## 18. Dependencies and Their Failures

The circulation system's loan records: unavailable after one retry gives `LoanRecordsUnavailable` and changes nothing (AC-10).

## 19. Security and Privacy

A borrower renews only their own loans, enforced in the handler from the signed-in borrower. STRIDE: spoofing is answered by the sign-in; tampering by the condition on each renewal; repudiation by the log line per renewal; information disclosure by returning only the borrower's own loans; denial of service by the 50-loan bound; elevation of privilege by the handler's check. No personal data is stored here.

## 20. Observability

One log line per request with `borrower_id`, the loans renewed and refused, and the outcome; an alert when `LoanRecordsUnavailable` exceeds 5 % of requests in ten minutes.

## 21. Rollout and Rollback

Released behind no switch; rolling back redeploys the previous version, since no data changes shape.

## 22. Design Choices

None.

## 23. Risks and Accepted Debt

None.

## 24. Glossary

- **Renewal:** extending a loan's due date to 21 days after today.

## 25. Stack

| Layer | Choice | Rested on | Rule that produced it | Assumptions that must stay true | Review at selection |
| --- | --- | --- | --- | --- | --- |
| `compute` | A function platform, one function per endpoint | At most 200 renewals an hour (part 17) | Stated by the member who owns the library catalogue | Load stays within part 17 | Not run |
| `operational-data` | The circulation system's interface for loan records | Loans are held there (part 15) | Stated by the member who owns the library catalogue | That interface stays the loans' one home | Not run |
