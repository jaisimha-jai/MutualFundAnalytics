# Data Dictionary

## 02_nav_history.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | Integer | Unique fund identifier |
| date | Date | NAV date |
| nav | Float | Net Asset Value |

---

## 08_investor_transactions.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| investor_id | String | Investor ID |
| transaction_date | Date | Transaction date |
| transaction_type | String | SIP / Lumpsum / Redemption |
| amount_inr | Float | Transaction amount |
| kyc_status | String | KYC verification status |

---

## 07_scheme_performance.csv

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | Integer | Fund identifier |
| scheme_name | String | Scheme name |
| return_1yr_pct | Float | 1-year return |
| return_3yr_pct | Float | 3-year return |
| return_5yr_pct | Float | 5-year return |
| expense_ratio_pct | Float | Expense ratio (%) |
| aum_crore | Float | Assets Under Management (Crores) |