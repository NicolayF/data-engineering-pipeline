SELECT
    city,
    CAST(temperature AS FLOAT64) AS temperature,
    CAST(humidity AS INT64) AS humidity,
    TIMESTAMP(timestamp) AS timestamp
FROM `data-pipeline-493322.weather_data.raw_weather`