with carts as (
    select * from {{ ref('stg_carts') }}
),
products as (
    select * from {{ ref('stg_products') }}
),
users as (
    select * from {{ ref('stg_users') }}
)

select
    c.cart_id,
    c.user_id,
    u.full_name,
    u.city,
    c.product_id,
    p.title,
    p.category,
    p.price,
    c.quantity,
    (c.quantity * p.price) as total_spent,
    c.date
from carts c
join products p on c.product_id = p.product_id
join users u on c.user_id = u.user_id
