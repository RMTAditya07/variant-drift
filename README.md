# variant-drift

A genetic variant called "uncertain" last year may be "pathogenic" today. Would anyone notice?

ClinVar is a public database of genetic variants and their relationships to human health.

This project compares two ClinVar releases, a year apart, to find which variants changed classification and which of those changes are medically meaningful.

**Starting genes:** BRCA1, BRCA2, TP53, MLH1, CFTR

**Status**: milestone 1 complete, web page next

*For research and learning only. Not for clinical use.*

## Findings: December 2025 vs December 2026

Of 51,354 variants present in both releases, 728 (1.4%) moved between clinical groups.

| Change | Variants|
| --- | --- |
| Became conflicting (labs disagree) | 473 |
| Conflict resolved | 203 |
| Moved directly between other groups | 52 |

Only 16 moved directly from uncertain to pathogenic or likely pathogenic

**How I counted:** labels are grouped as harmful, harmless, uncertain or conflicting.
Moves within a group and variants without a classification in either release are not counted.

ClinVar lists most variants once per reference genome version.
I kept only GRCh38, the newer one, so each variant is counted once. A small number of variants without a GRCh38 record are left out.


## Background

- **DNA** is a long instruction book written in four letters: A,C,G and T.
- A **gene** is one section of that book. Many genes tell the cell how to build a protein, and proteins do much of the work in your body.
- A **variant** is a spelling difference in the book. Many are harmless, but some break the instruction.
- BRCA1 is short for **BR**east **CA**ncer gene **1**. Its normal job is to help repair damaged DNA, which protects against cancer. The risk comes from inheriting a harmful variant in it.

People share nearly all of their DNA. The small differences are called variants.

Same DNA in all cells also has exceptions. Mature RBCs have no nuclear DNA, egg and sperm cells carry half, and cells pick up small changes over a lifetime. 

> So saying someone "has the BRCA1 gene" is misleading. What matters is which variant they have.

### Why does this project matter?
Suppose, someone's BRCA1 variant was labelled "uncertain" last year. Doctors generally shouldn't base major decisions on an uncertain result. If it's now "pathogenic", that person may be offered extra screening or preventive options, but only if someone notices the change.

## Why ClinVar?

Imagine a lab finds a variant in a patient's BRCA1 gene. The key question is: **is it harmful?** ClinVar is where labs and expert groups publicly share their answers.

### Why these five genes?

| Gene | Normal Job | In simple terms | When it's broken |
| -- | --- | --- | --- |
BRCA1, BRCA2 | Help repair broken DNA | Repair crew for broken DNA | Higher risk of breast, ovarian and some other cancers |
TP53 | Stops damaged cells from multiplying | Emergency brake | Li-Fraumeni syndrome: high risk of many cancers
MLH1 | Fixes DNA copying mistakes | Spell-checker | Lynch syndrome: higher risk of bowel, womb and other cancers 
CFTR | Moves salt (chloride) in and out of cells | Salt gate | Cystic fibrosis

- They are heavily studied so there are lots of variants to compare.
- The classification matters since it can affect screening or treatment.
- CFTR is a useful contrast. For the other four, one faulty inherited copy is enough to raise cancer risk. Cystic fibrosis usually needs two.

**Their weakness:** well-studied genes don't represent all genes, so we can't say "ClinVar changes this much overall" from these five.

## Why do we need to read the difference?

- The variant itself doesn't change. Our understanding of it does.
- New patient data, lab studies or updated guidelines can lead experts to reclassify it. 

> A label can also change because labs disagree or ClinVar updates its wording, so not every change is a medical one.


## How to run
1. Copy the settings and choose a password: `cp .env.example .env`
2. Install the requirements:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Start Postgres: `make up`
4. Create the table and view:
   ```
   make run-sql file=sql/001_create_variant_snapshot.sql
   make run-sql file=sql/002_create_variant_grouped.sql
   ```
5. Download both releases (commands below)
6. Load them:
   ```
   python src/load_snapshot.py data/variant_summary_2025-12.txt.gz
   python src/load_snapshot.py data/variant_summary_2026-12.txt.gz
   ```
7. See what changed: `make run-sql file=sql/count_grouped_changes.sql`

To download the dataset from ClinVar:
```
mkdir -p data
curl -f -o data/variant_summary_2025-12.txt.gz https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/archive/variant_summary_2025-12.txt.gz
curl -f -o data/variant_summary_2026-12.txt.gz https://ftp.ncbi.nlm.nih.gov/pub/clinvar/tab_delimited/archive/variant_summary_2026-12.txt.gz
```