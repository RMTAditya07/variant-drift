# variant-drift

A genetic variant called "uncertain" last year may be "pathogenic" today. Would anyone notice?

ClinVar is a public database of genetic variants and their relationships to human health.

This project compares two ClinVar releases, a year apart, to find which variants changed classification and which of those changes are medically meaningful.

**Starting genes:** BRCA1, BRCA2, TP53, MLH1, CFTR

**Status**: in-progress

*for research and learning only. Not for clinical use.*

## Background

- **DNA** is a long instruction book written in four letters: A,C,G and T.
- A **gene** is one section of that book. Many genes tell the cell how to build a protein, and proteins do much of the work in your body.
- A **variant** is a spelling difference in the book. Many are harmless, but some break the instruction.
- BRCA1 is short for **BR**east **CA**ncer gene **1**. Its normal job is to help repair damaged DNA, which protects against cancer. The risk comes from inheriting a harmful variant in it.

Nearly all people have same DNA with some differences

| Idea | What differs |
|---|---|
| **Between people** | The spelling: we have mostly the same genes in the same order, with small DNA differences called variants. |
| **Between cells in one person** | Which genes are switched on: a liver cell and a brain cell have nearly the same DNA but use different genes. This is called gene **expression**. |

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
- CFTR is a useful contrast. The remaining four are known for inherited cancer risk with only one faulty copy is enough to raise it Whereas the Cystic fibrosis usually needs two faulty copies.

**Their weakness:** well-studied genes don't represent all genes, so we can't say "ClinVar changes this much overall" from these five.

## Why do we need to read the difference?

- The variant itself doesn't change. Our understanding of it does.
- New patient data, lab studies or updated guidelines can lead experts to reclassify it. 

> A label can also change because labs disagree or ClinVar updates its wording, so not every change is a medical one.