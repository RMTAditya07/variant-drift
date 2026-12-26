SELECT
before.label_group as old_label,
after.label_group as new_label,
count(*)
FROM
variant_grouped as before
join 
variant_grouped as after
on before.variation_id = after.variation_id
where before.label_group is distinct from after.label_group
and before.release_date = '2025-12-01' and after.release_date = '2026-12-01'
group by old_label, new_label
order by count desc