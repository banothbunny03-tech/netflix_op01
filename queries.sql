-- 1. Total number of titles by content type
SELECT type, COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY type
ORDER BY total_titles DESC;

-- 2. Top 10 release years by number of titles
SELECT release_year, COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY release_year
ORDER BY total_titles DESC
LIMIT 10;

-- 3. Top 10 countries (first listed country in the country field)
SELECT TRIM(SUBSTR(country || ',', 1, INSTR(country || ',', ',') - 1)) AS first_country,
       COUNT(*) AS total_titles
FROM netflix_titles
WHERE country IS NOT NULL AND country <> 'Unknown'
GROUP BY first_country
ORDER BY total_titles DESC
LIMIT 10;

-- 4. Most common ratings
SELECT rating, COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY rating
ORDER BY total_titles DESC
LIMIT 10;

-- 5. Average duration value by content type
-- Note: duration_value means minutes for Movies and seasons for TV Shows.
SELECT type, ROUND(AVG(duration_value), 2) AS average_duration_value
FROM netflix_titles
GROUP BY type;

-- 6. Movies released in or after 2018
SELECT title, release_year, rating, duration
FROM netflix_titles
WHERE type = 'Movie' AND release_year >= 2018
ORDER BY release_year DESC
LIMIT 25;

-- 7. Content added to Netflix per year
SELECT date_added_year, COUNT(*) AS titles_added
FROM netflix_titles
WHERE date_added_year IS NOT NULL
GROUP BY date_added_year
ORDER BY date_added_year;
