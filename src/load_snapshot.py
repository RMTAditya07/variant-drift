import csv
import gzip
import sys
from collections import Counter

GENES = {"BRCA1", "BRCA2", "TP53", "MLH1", "CFTR"}

csv.field_size_limit(10_000_000)

def read_variants(path):
    """Yield GRCh38 rows for the genes we track"""
    with gzip.open(path,"rt",encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        for row in reader:
            if row["Assembly"] == "GRCh38" and row["GeneSymbol"] in GENES:
                yield row

if __name__ == "__main__" :
    counts = Counter()
    for row in read_variants(sys.argv[1]):
        counts[row["GeneSymbol"]] +=1
    print(counts, counts.total())