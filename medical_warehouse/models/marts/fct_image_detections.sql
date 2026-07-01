{{ config(materialized='table') }}

WITH raw_detections AS (
    SELECT 
        CAST(message_id AS INTEGER) AS message_id, -- Ensure type matches
        detected_classes,
        avg_confidence AS confidence_score,
        image_category
    FROM {{ source('raw', 'image_detections') }}
)

SELECT 
    d.message_id,
    f.channel_key,
    f.date_key,
    d.detected_classes,
    d.confidence_score,
    d.image_category
FROM raw_detections d
JOIN {{ ref('fct_messages') }} f ON d.message_id = f.message_id