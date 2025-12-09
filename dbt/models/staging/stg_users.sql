with src as (
  -- adapte si tu utilises source() ou ref()
  select * from {{ source('raw', 'users') }}
)
select
  "id"        as user_id,
  "email"     as email,
  "username"  as username,
  "name"      as full_name,
  "city" as city,
  current_timestamp as _loaded_at
from src
