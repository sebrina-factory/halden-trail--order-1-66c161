# Mold: Halden Trail

Goal: Automate return and refund processing while maintaining policy compliance and routing complex cases to the team.

## Success measures

- At least 70% of routine tickets closed without human intervention
- Zero refunds that break the policy

## Approval

Above 25000 cents (exclusive) waits for approval in `refund-approvals`. Source: ask:tomas#6

## Rules

| Id | When | Then | Source |
|---|---|---|---|
| ORDER | every delivery | We sell outdoor gear online and get about 400 return and refund requests a week. We want software that reads each request, checks the order, applies our returns policy, refunds or offers credit or an exchange, asks the customer when something is missing, and passes the odd ones to my team. Any refund over our approval limit needs one of us to approve it in our team chat first. Every decision should say which part of the policy it rests on. We measure success by how many routine tickets close without my team touching them, with zero refunds that break the policy. | order |
| R1 | Unused items in original condition returned within 30 days of delivery (day 0 is delivery day) | Issue full refund to original payment method | ask:ivy#13 |
| R2 | Unused items returned between day 31 and day 60 | Issue store credit or exchange | ask:ivy#11 |
| R3 | Item defective in normal use within 1 year of delivery | Offer replacement; if out of stock or declined, refund in full | ask:ivy#14 |
| R5 | Return is not due to Halden Trail error | Deduct 800 cents for label fee; do not refund original shipping | ask:tomas#8 |
| R6 | Processing any refund or credit | Limit to amount paid for items minus previous refunds | ask:tomas#9 |
| R9 | No order number or email match | Ask customer for information, take no other action | ask:ivy#16 |
| R11 | Injury/safety incident, legal threat, open payment dispute, or >3 returns in 90 days | Pass to team, make no refund decision | ask:rosa#2 |

## Hand to a person

- Injury or safety incident, legal threat, open payment dispute, or >3 returns in 90 days (ask:rosa#2)

## Open questions

- Confirm if '3 returns in 90 days' is a rolling window or calendar window (Rosa)
- Clarify if 'defective' requires proof (e.g., photo) before replacement (Ivy)
