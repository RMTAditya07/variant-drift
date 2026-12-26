import csv
import gzip
import sys
from collections import Counter
import re
from datetime import date, datetime
import os
import psycopg
from dotenv import load_dotenv

INSERT_SQL = """
    INSERT INTO variant_snapshot( release_date, variation_id, gene_symbol, name, clinical_significance, review_status, number_submitters, last_evaluated)
VALUES (%(release_date)s, %(variation_id)s, %(gene_symbol)s, %(name)s, %(clinical_significance)s, %(review_status)s, %(number_submitters)s, %(last_evaluated)s)
"""

GENES = {"BRCA1", "BRCA2", "TP53", "MLH1", "CFTR"}

csv.field_size_limit(10_000_000)

def clean_text(value):
    """Turn ClinVar's missing marker into None."""
    if value in ('-',""):
        return None
    return value

def parse_date(value):
    if clean_text(value) is None:
        return None
    return datetime.strptime(value, "%b %d, %Y").date()

def release_date_from(path):
    """variant_summary_2026-12.txt.gz -> date(2026,12,1)"""
    match = re.search(r"(\d{4})-(\d{2})\.txt\.gz$",path)
    if match is None:
        raise ValueError(f"No release date in the file name: {path}")
    return date(int(match[1]), int(match[2]),1)

def clean_row(row,release_date):
    """Convert one raw row into the 8 values our table needs"""
    return {
        "release_date":release_date,
        "variation_id":int(row["VariationID"]),
        "gene_symbol":row["GeneSymbol"],
        "name":clean_text(row["Name"]),
        "clinical_significance":clean_text(row["ClinicalSignificance"]),
        "review_status":clean_text(row["ReviewStatus"]),
        "number_submitters": int(row["NumberSubmitters"]),
        "last_evaluated":parse_date(row["LastEvaluated"])
    }

def read_variants(path):
    """Yield GRCh38 rows for the genes we track"""
    with gzip.open(path,"rt",encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        for row in reader:
            if row["Assembly"] == "GRCh38" and row["GeneSymbol"] in GENES:
                yield row

def load(rows, release_date):
    """Replace one release in the table, all or nothing"""
    load_dotenv()
    with psycopg.connect(
        host="localhost",
        port=os.environ["POSTGRES_PORT"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        dbname=os.environ["POSTGRES_DB"],
    ) as conn, conn.cursor() as cur:
        cur.execute(
            "DELETE FROM variant_snapshot WHERE release_date = %s",
            (release_date,),
        )
        cur.executemany(INSERT_SQL,rows)

if __name__ == "__main__" :
    path = sys.argv[1]
    release_date = release_date_from(path)
    missing = Counter()
    total = 0
    rows=[]
    for row in read_variants(path):
        cleaned = clean_row(row, release_date)
        total+=1
        for column, value in cleaned.items():
            if value is None:
                missing[column] +=1
        rows.append(cleaned)
    if not rows:
        sys.exit(f"No matching variants found in {path}")
    load(rows,release_date)
    print(release_date, total, missing)
    