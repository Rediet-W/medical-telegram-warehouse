{{ config(materialized='table') }}

SELECT
    {{ dbt_utils.generate_surrogate_key(['channel_name']) }} AS channel_key,
    channel_name,
    -- Simple logic for categorization
    CASE 
        WHEN channel_name ILIKE '%pharma%' THEN 'Pharmaceutical'
        WHEN channel_name ILIKE '%cosmetic%' THEN 'Cosmetics'
        ELSE 'Medical'
    END AS channel_type,
    MIN(message_date) AS first_post_date,
    MAX(message_date) AS last_post_date,
    COUNT(*) AS total_posts,
    AVG(view_count) AS avg_views
FROM {{ ref('stg_telegram_messages') }}
GROUP BY 1, 2