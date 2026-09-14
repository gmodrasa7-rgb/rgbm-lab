# Pure Node Transparency Ledger

## Design goal
A public accounting layer that lets any outsider answer:
1. How much came in?
2. What fees were paid?
3. Where did the money go?
4. How concentrated is support?
5. Did commercial or donor incentives distort research?

The public ledger must never expose private payment credentials or supporter PII.

## Event model
Use append-only events. Corrections are new events, not silent edits.

### support_received
- event_id
- timestamp_utc
- provider
- provider_event_id_hash
- gross_amount
- gross_currency
- gross_krw_reference
- fx_source
- fx_timestamp
- pn_credited
- supporter_public_id (nullable)
- anonymous_public (boolean)
- fee_estimate (nullable until settled)

### support_refunded
- event_id
- original_event_id
- timestamp_utc
- refund_amount
- refund_currency
- pn_reversed
- reason_category

### fee_settled
- event_id
- period
- provider
- platform_fee
- processing_fee
- payout_fee
- fx_fee
- other_fee
- currency
- krw_reference

### expense
- event_id
- timestamp_utc
- category
- amount
- currency
- krw_reference
- public_description
- evidence_hash_or_reference
- related_party (boolean)

Allowed public categories initially:
- researcher_compensation
- compute_api
- hardware_infrastructure
- experiment_cost
- external_replication_review
- legal_accounting_admin
- payment_platform
- travel_collaboration
- publication_hosting
- nutrition_business_transfer
- access_pool_transfer
- refund_chargeback
- tax
- other_with_explanation

### transfer
Every movement between Research Fund, Product Business, and Nutrition Access Pool must be recorded gross as a transfer. Never net transfers away.

## Supporter public profile
Store public profile separately from provider/KYC data.

Public fields:
- public_id
- display_name
- avatar_url
- coarse_region (optional)
- message (optional)
- external_url (optional)
- lifetime_pn
- current_year_pn
- first_support_date

Private provider email, legal name, billing address, bank/card identifiers, and exact KYC data must never enter the public repository.

## Concentration metrics
Publish monthly:
- total PN
- unique supporters
- median PN per supporter
- Top 1 share
- Top 5 share
- Top 10 share
- HHI of support concentration
- largest corporate/organizational supporter share if known and voluntarily/disclosably classified

### Independence warning bands
Initial experimental bands, versionable with evidence:
- Green: Top 1 < 15% and Top 10 < 50%
- Amber: Top 1 >= 15% or Top 10 >= 50%
- Red: Top 1 >= 30% or a single supporter is necessary for >= 90 days of projected operations

These are governance alarms, not moral labels.

## Compensation disclosure
Publish exact compensation paid by the project per month and the rule/version that generated it.
Do not publish household spending after compensation leaves the fund.

## Monthly public reconciliation
For each month:

`opening_cash + gross_inflows - refunds - fees - expenses - outbound_transfers + inbound_transfers = closing_cash`

Difference must equal zero after settled items, except explicitly identified timing/FX reconciliation items.

## Dashboard headline metrics
- Gross support
- Net support
- Total PN
- Unique Nodes
- Current runway days
- Top-1 concentration
- Research spend
- Independent validation spend
- Founder/researcher compensation
- Commercial transfers
- Access-pool transfers

## Integrity controls
- Verify provider webhooks with signature/HMAC where available.
- Enforce idempotency by provider event ID.
- Never store payment secrets in GitHub.
- Hash or redact evidence references before publishing where they could expose PII.
- Refunds and chargebacks must automatically reverse public PN totals.
- Corrections require reason + timestamp + superseded event reference.
- Periodically export provider settlement totals and reconcile against ledger.

## Research-integrity audit
Quarterly, publish whether:
- a large donor requested favorable conclusions;
- publication was delayed/suppressed for fundraising reasons;
- product revenue created pressure on negative findings;
- any donor received non-public governance power;
- independence warning bands were breached.

A `yes` answer is not automatically misconduct; it triggers a documented review and response.
