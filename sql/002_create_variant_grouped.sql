CREATE OR REPLACE VIEW variant_grouped AS
SELECT *,
    CASE
        WHEN clinical_significance IN (
            'Pathogenic', 'Likely pathogenic', 'Pathogenic/Likely pathogenic',
            'Pathogenic; drug response', 'Pathogenic/Likely pathogenic; other',
            'Pathogenic/Likely pathogenic/Pathogenic, low penetrance'
        ) THEN 'harmful'
                WHEN clinical_significance IN (
            'Benign', 'Likely benign', 'Benign/Likely benign'
        ) THEN 'harmless'

        WHEN clinical_significance IN (
            'Uncertain significance', 'VUS-high',
            'Uncertain significance/VUS-high'
        ) THEN 'uncertain'

        WHEN clinical_significance = 'Conflicting classifications of pathogenicity'
            THEN 'conflicting'
        WHEN clinical_significance IS NULL OR clinical_significance IN(
            'not provided', 'drug response',
            'no classification for the single variant',
            'no classifications from unflagged records'
        ) THEN 'none'
        ELSE 'unmapped'
    END as label_group
FROM variant_snapshot