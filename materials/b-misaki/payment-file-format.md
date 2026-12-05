# Oosterkade Spaarbank — payment file for public schemes (format)
A scheme sends its payments **as one CSV file**, uploaded where the bank asks. The bank does not type payments from lists or messages.

| column | meaning |
|---|---|
| payment_ref | unique per line |
| claim_item | the scheme's item number |
| beneficiary | name of the business or organisation |
| pay_to | `applicant`, `contractor` (written instruction of the applicant attached) or `lender` (deed of assignment attached) |
| beneficiary_account_ref | the account reference given in the claim, if any (otherwise the bank matches the beneficiary to its own customer file) |
| amount_eur | amount, no thousands separator |
| approved_by_1, approved_by_2 | two different people of the scheme |

Execution: two bank staff approve the file in turn. Files received by 10:00 are paid the same day by 11:00. A line that does not match the format is not paid and comes back with the reason.
