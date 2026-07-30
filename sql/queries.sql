SELECT scheme_name, aum_crore
FROM 07_scheme_performance
ORDER BY aum_crore DESC
LIMIT 5;

SELECT AVG(nav) AS average_nav
FROM 02_nav_history;

SELECT SUM(amount_inr) AS total_sip
FROM 08_investor_transactions
WHERE transaction_type='SIP';

SELECT transaction_type, COUNT(*) AS total
FROM 08_investor_transactions
GROUP BY transaction_type;

SELECT scheme_name, expense_ratio_pct
FROM 07_scheme_performance
WHERE expense_ratio_pct < 1;

SELECT AVG(return_1yr_pct) AS avg_return
FROM 07_scheme_performance;

SELECT category, COUNT(*) AS total
FROM 07_scheme_performance
GROUP BY category;

SELECT MAX(nav) AS highest_nav
FROM 02_nav_history;

SELECT COUNT(*) AS total_transactions
FROM 08_investor_transactions;

SELECT fund_house,
SUM(aum_crore) AS total_aum
FROM "07_scheme_performance"
GROUP BY fund_house
ORDER BY total_aum DESC
LIMIT 5;