SELECT
    order_date,
    total_amount
FROM {{ ref('fct_daily_sales') }}
WHERE total_amount <= 0