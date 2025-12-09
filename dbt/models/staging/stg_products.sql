with src as (
  select * from {{ source('raw', 'products') }}
)
select
  "id"          as product_id,
  "title"       as title,
  "price"       as price,
  "category"    as category,
  "description" as description,
  current_timestamp as _loaded_at
from src
