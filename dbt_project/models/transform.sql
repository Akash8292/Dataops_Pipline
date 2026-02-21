SELECT
    species,
    AVG(sepal_length) AS avg_sepal_length,
    AVG(sepal_width) AS avg_sepal_width
FROM raw_iris
GROUP BY species