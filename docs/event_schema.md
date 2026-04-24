# Event Schema

## Required Fields

| Field | Type | Description |
|---|---|---|
| event_id | string | Unique event identifier |
| transaction_id | string | Business transaction identifier |
| customer_id | string | Customer identifier |
| merchant_id | string | Merchant identifier |
| amount | number | Transaction amount |
| currency | string | Currency code |
| channel | string | Transaction channel |
| event_ts | timestamp | Event timestamp |
| status | string | Transaction status |
| risk_score | number | Risk score from 0 to 100 |

## Valid Status Values

- APPROVED
- DECLINED
- PENDING
- REVERSED

## Valid Channels

- WEB
- MOBILE
- API
- BRANCH
