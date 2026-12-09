# Unit Test Specifications: Loans

| Id | Unit | Criterion | Given | When | Then |
| --- | --- | --- | --- | --- | --- |
| UT-1 | `renew-loans` | AC-3 | a loan that can be renewed | renew it | its due date is 21 days after today |
| UT-2 | `renew-loans` | AC-3 | a loan reserved by another borrower | renew it | it is refused; no due date changes |
| UT-3 | `validate-renewal-request` | AC-5 | 51 loan ids | renew | `422` on `loan_ids`; nothing renewed |
| UT-4 | `renew-loans` | AC-10 | the loan records unavailable | renew | `503`; nothing renewed |
