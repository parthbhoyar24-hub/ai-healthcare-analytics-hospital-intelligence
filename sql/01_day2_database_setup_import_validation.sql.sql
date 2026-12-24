-- CREATE DATABASE healthcare_analytics_db;
USE healthcare_analytics_db;
SELECT DATABASE();

CREATE TABLE hospital_encounters (
    encounter_id BIGINT PRIMARY KEY,
    patient_nbr BIGINT NOT NULL,
    race VARCHAR(50),
    gender VARCHAR(30),
    age VARCHAR(20),
    admission_type_id INT,
    discharge_disposition_id INT,
    admission_source_id INT,
    time_in_hospital INT,
    num_lab_procedures INT,
    num_procedures INT,
    num_medications INT,
    number_outpatient INT,
    number_emergency INT,
    number_inpatient INT,
    diag_1 VARCHAR(20),
    diag_2 VARCHAR(20),
    diag_3 VARCHAR(20),
    number_diagnoses INT,
    metformin VARCHAR(30),
    repaglinide VARCHAR(30),
    nateglinide VARCHAR(30),
    chlorpropamide VARCHAR(30),
    glimepiride VARCHAR(30),
    acetohexamide VARCHAR(30),
    glipizide VARCHAR(30),
    glyburide VARCHAR(30),
    tolbutamide VARCHAR(30),
    pioglitazone VARCHAR(30),
    rosiglitazone VARCHAR(30),
    acarbose VARCHAR(30),
    miglitol VARCHAR(30),
    troglitazone VARCHAR(30),
    tolazamide VARCHAR(30),
    examide VARCHAR(30),
    citoglipton VARCHAR(30),
    insulin VARCHAR(30),
    glyburide_metformin VARCHAR(30),
    glipizide_metformin VARCHAR(30),
    glimepiride_pioglitazone VARCHAR(30),
    metformin_rosiglitazone VARCHAR(30),
    metformin_pioglitazone VARCHAR(30),
    change_status VARCHAR(30),
    diabetesMed VARCHAR(30),
    readmitted VARCHAR(10),
    readmission_30d TINYINT,
    readmission_group VARCHAR(40)
);

SELECT COUNT(*) AS total_records FROM hospital_encounters;

SELECT COUNT(DISTINCT patient_nbr) AS unique_patients FROM hospital_encounters;

SELECT
    readmission_group,
    COUNT(*) AS encounter_count
FROM hospital_encounters
GROUP BY readmission_group;

SELECT
    ROUND(AVG(time_in_hospital), 2) AS average_hospital_stay
FROM hospital_encounters;

CREATE VIEW vw_readmission_summary AS
SELECT
    readmission_group,
    COUNT(*) AS encounter_count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM hospital_encounters),
        2
    ) AS percentage_of_encounters
FROM hospital_encounters
GROUP BY readmission_group;

SELECT *
FROM vw_readmission_summary;