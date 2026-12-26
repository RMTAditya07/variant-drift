
-- release_date, variation_id, gene_symbol, name, clinical_significance, review_status, last_evaluated and number_submitters.

CREATE TABLE variant_snapshot(
    release_date DATE,
    variation_id BIGINT,
    gene_symbol TEXT NOT NULL,
    name TEXT NOT NULL,
    clinical_significance TEXT,
    review_status TEXT,
    number_submitters INTEGER NOT NULL,
    last_evaluated DATE,
    PRIMARY KEY(release_date, variation_id)
);