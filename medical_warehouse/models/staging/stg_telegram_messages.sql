{{ config(materialized='view') }}

SELECT 
    CAST(message_id AS INTEGER) AS message_id,
    channel_name,
    CAST(message_date AS TIMESTAMP) AS message_date,
    message_text,
    LENGTH(message_text) AS message_length,
    views AS view_count,
    forwards AS forward_count,
    has_media AS has_image
FROM {{ source('raw', 'telegram_messages') }}