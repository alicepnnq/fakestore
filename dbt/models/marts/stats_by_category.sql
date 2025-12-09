with fact_orders as (
    select * from {{ ref('fact_orders') }}
)

select
    category,
    avg(price) as avg_price,
    sum(total_spent) as total_revenue,
    sum(quantity) as total_quantity
from fact_orders
group by category
