with src as (
  select * from {{ source('raw', 'carts') }}
)
select
  "id"        as cart_id,
  "userId"    as user_id,
  "productId" as product_id,
  "quantity"  as quantity,
  "date" as date
from src
