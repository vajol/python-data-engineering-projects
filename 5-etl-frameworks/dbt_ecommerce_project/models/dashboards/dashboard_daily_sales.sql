{{
    config(
        materialized='view'
    )
}}

SELECT
    ds.order_date,
    ds.total_orders,
    ds.unique_customers,
    ds.total_amount,
    LAG(ds.total_amount) OVER (ORDER BY ds.order_date) as prev_day_amount,
    (ds.total_amount - LAG(ds.total_amount) OVER (ORDER BY ds.order_date)) / 
        LAG(ds.total_amount) OVER (ORDER BY ds.order_date) * 100 as daily_growth_percent
FROM {{ ref('fct_daily_sales') }} ds