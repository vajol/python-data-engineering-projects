{{
    config(
        materialized='table',
        partition_by={
            "field": "order_date",
            "data_type": "date"
        }
    )
}}

SELECT
    o.order_date,
    COUNT(DISTINCT o.order_id) as total_orders,
    COUNT(DISTINCT o.customer_id) as unique_customers,
    SUM(o.amount) as total_amount
FROM {{ ref('stg_orders') }} o
GROUP BY o.order_date