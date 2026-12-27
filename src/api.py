from fastapi import FastAPI, HTTPException
from psycopg.rows import dict_row
from fastapi.responses import FileResponse
from pathlib import Path

from db import connect

GENES = {"BRCA1", "BRCA2", "TP53", "MLH1", "CFTR"}

PAGE = Path(__file__).parent / "static" / "index.html"

CHANGES_SQL = """
    SELECT
        after.gene_symbol,
        after.variation_id,
        after.name,
        before.clinical_significance as old_label,
        after.clinical_significance as new_label,
        before.label_group as old_group,
        after.label_group as new_group
    FROM variant_grouped AS before
    JOIN variant_grouped AS after
    ON before.variation_id = after.variation_id
    WHERE before.release_date = '2025-12-01'
    AND after.release_date = '2026-12-01'
    AND before.label_group IS DISTINCT FROM after.label_group
    AND before.label_group != 'none' and after.label_group != 'none'
    and after.gene_symbol = %(gene)s
    ORDER BY after.variation_id  
"""

app = FastAPI(title="variant-drift")

@app.get("/")
def home():
    return FileResponse(PAGE)

@app.get("/genes/{gene}/changes")
def gene_changes(gene: str):
    gene = gene.upper()
    if gene not in GENES:
        raise HTTPException(status_code=404, detail=f"{gene} is not tracked")
    with connect() as conn, conn.cursor(row_factory=dict_row) as cur:
        cur.execute(CHANGES_SQL, {"gene":gene})
        changes = cur.fetchall()
    return {"gene":gene, "count":len(changes),"changes":changes}