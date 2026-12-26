SELECT
before.clinical_significance as old_label,
after.clinical_significance as new_label,
count(*)
FROM
variant_snapshot as before
join 
variant_snapshot as after
on before.variation_id = after.variation_id
where before.clinical_significance is distinct from after.clinical_significance
and before.release_date = '2025-12-01' and after.release_date = '2026-12-01'
group by old_label, new_label
order by count desc