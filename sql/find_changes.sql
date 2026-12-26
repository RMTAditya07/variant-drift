SELECT
    after.gene_symbol,
    after.variation_id,
    after.name,
    before.clinical_significance as old_label,
    after.clinical_significance as new_label
FROM variant_snapshot AS before
JOIN variant_snapshot AS after
ON before.variation_id = after.variation_id
WHERE before.release_date = '2025-12-01'
AND after.release_date = '2026-12-01'
AND before.clinical_significance IS DISTINCT FROM after.clinical_significance
ORDER BY after.gene_symbol, after.variation_id