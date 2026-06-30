{{ config(materialized='table') }}

SELECT
    s.message_id,
    c.channel_key,
    TO_CHAR(s.message_date, 'YYYYMMDD')::INTEGER AS date_key,
    s.message_text,
    s.message_length,
    s.view_count,
    s.forward_count,
    s.has_image
FROM {{ ref('stg_telegram_messages') }} s
JOIN {{ ref('dim_channels') }} c ON s.channel_name = c.channel_name