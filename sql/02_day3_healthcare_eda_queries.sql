USE healthcare_analytics_db;

-- Query 1: Overall healthcare KPIs

SELECT
    COUNT(*) AS total_encounters,
    COUNT(DISTINCT patient_nbr) AS unique_patients,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(SUM(readmission_30d) * 100.0 / COUNT(*), 2)
        AS readmission_within_30_days_percentage,
    ROUND(AVG(time_in_hospital), 2) AS average_hospital_stay,
    ROUND(AVG(num_lab_procedures), 2) AS average_lab_procedures,
    ROUND(AVG(num_medications), 2) AS average_medications
FROM hospital_encounters;


-- Query 2: Readmission by age group

SELECT
    age,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY age
ORDER BY age;


-- Query 3: Readmission by gender

SELECT
    gender,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY gender
ORDER BY readmission_rate_percentage DESC;


-- Query 4: Readmission by length-of-stay group

SELECT
    CASE
        WHEN time_in_hospital BETWEEN 1 AND 3
            THEN '1-3 days'
        WHEN time_in_hospital BETWEEN 4 AND 7
            THEN '4-7 days'
        WHEN time_in_hospital BETWEEN 8 AND 14
            THEN '8-14 days'
        ELSE 'Other'
    END AS stay_group,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY stay_group
ORDER BY
    CASE stay_group
        WHEN '1-3 days' THEN 1
        WHEN '4-7 days' THEN 2
        WHEN '8-14 days' THEN 3
        ELSE 4
    END;


-- Query 5: Readmission by previous inpatient visits

SELECT
    CASE
        WHEN number_inpatient = 0
            THEN '0 previous inpatient visits'
        WHEN number_inpatient = 1
            THEN '1 previous inpatient visit'
        WHEN number_inpatient BETWEEN 2 AND 3
            THEN '2-3 previous inpatient visits'
        ELSE '4 or more previous inpatient visits'
    END AS previous_inpatient_group,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY previous_inpatient_group
ORDER BY readmission_rate_percentage DESC;

-- Query : Readmission by age group
SELECT
    age,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY age
ORDER BY age;

-- Query 3: Readmission by gender

SELECT
    gender,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY gender
ORDER BY readmission_rate_percentage DESC;

-- Query 4: Readmission by length-of-stay group

SELECT
    CASE
        WHEN time_in_hospital BETWEEN 1 AND 3
            THEN '1-3 days'
        WHEN time_in_hospital BETWEEN 4 AND 7
            THEN '4-7 days'
        WHEN time_in_hospital BETWEEN 8 AND 14
            THEN '8-14 days'
        ELSE 'Other'
    END AS stay_group,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY stay_group
ORDER BY
    CASE stay_group
        WHEN '1-3 days' THEN 1
        WHEN '4-7 days' THEN 2
        WHEN '8-14 days' THEN 3
        ELSE 4
    END;
    
    -- Query 5: Readmission by previous inpatient visits

SELECT
    CASE
        WHEN number_inpatient = 0
            THEN '0 previous inpatient visits'
        WHEN number_inpatient = 1
            THEN '1 previous inpatient visit'
        WHEN number_inpatient BETWEEN 2 AND 3
            THEN '2-3 previous inpatient visits'
        ELSE '4 or more previous inpatient visits'
    END AS previous_inpatient_group,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY previous_inpatient_group
ORDER BY readmission_rate_percentage DESC;

-- Query 6: Readmission by admission type ID

SELECT
    admission_type_id,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY admission_type_id
ORDER BY readmission_rate_percentage DESC;

-- Query 7: Readmission by previous emergency visits

SELECT
    CASE
        WHEN number_emergency = 0
            THEN '0 previous emergency visits'
        WHEN number_emergency = 1
            THEN '1 previous emergency visit'
        WHEN number_emergency BETWEEN 2 AND 3
            THEN '2-3 previous emergency visits'
        ELSE '4 or more previous emergency visits'
    END AS previous_emergency_group,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY previous_emergency_group
ORDER BY readmission_rate_percentage DESC;

-- Query 8: Readmission by previous outpatient visits

SELECT
    CASE
        WHEN number_outpatient = 0
            THEN '0 previous outpatient visits'
        WHEN number_outpatient = 1
            THEN '1 previous outpatient visit'
        WHEN number_outpatient BETWEEN 2 AND 3
            THEN '2-3 previous outpatient visits'
        ELSE '4 or more previous outpatient visits'
    END AS previous_outpatient_group,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY previous_outpatient_group
ORDER BY readmission_rate_percentage DESC;

-- Query 9: Readmission by diabetes medication usage

SELECT
    diabetesMed,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY diabetesMed
ORDER BY readmission_rate_percentage DESC;


-- Query 10: Readmission by insulin status

SELECT
    insulin,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY insulin
ORDER BY readmission_rate_percentage DESC;

-- Query 11: Readmission by number of diagnoses

SELECT
    CASE
        WHEN number_diagnoses BETWEEN 1 AND 4
            THEN '1-4 diagnoses'
        WHEN number_diagnoses BETWEEN 5 AND 8
            THEN '5-8 diagnoses'
        WHEN number_diagnoses BETWEEN 9 AND 12
            THEN '9-12 diagnoses'
        ELSE '13 or more diagnoses'
    END AS diagnosis_count_group,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY diagnosis_count_group
ORDER BY readmission_rate_percentage DESC;

-- Query 12: Primary diagnosis codes with at least 100 encounters

SELECT
    diag_1 AS primary_diagnosis_code,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
WHERE diag_1 <> 'Unknown'
GROUP BY diag_1
HAVING COUNT(*) >= 100
ORDER BY readmission_rate_percentage DESC,
         total_encounters DESC
LIMIT 10;

-- Query 13: Readmission by race

SELECT
    race,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY race
ORDER BY readmission_rate_percentage DESC;

-- Query 14: Readmission by discharge disposition ID

SELECT
    discharge_disposition_id,
    COUNT(*) AS total_encounters,
    SUM(readmission_30d) AS readmitted_within_30_days,
    ROUND(
        SUM(readmission_30d) * 100.0 / COUNT(*),
        2
    ) AS readmission_rate_percentage
FROM hospital_encounters
GROUP BY discharge_disposition_id
HAVING COUNT(*) >= 100
ORDER BY readmission_rate_percentage DESC;

-- Query 15: Rank age groups by readmission rate using a CTE and window function

WITH age_summary AS (
    SELECT
        age,
        COUNT(*) AS total_encounters,
        SUM(readmission_30d) AS readmitted_within_30_days,
        ROUND(
            SUM(readmission_30d) * 100.0 / COUNT(*),
            2
        ) AS readmission_rate_percentage
    FROM hospital_encounters
    GROUP BY age
)

SELECT
    age,
    total_encounters,
    readmitted_within_30_days,
    readmission_rate_percentage,
    RANK() OVER (
        ORDER BY readmission_rate_percentage DESC
    ) AS readmission_rate_rank
FROM age_summary
ORDER BY readmission_rate_rank;