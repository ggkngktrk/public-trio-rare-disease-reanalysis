# Public Trio Rare Disease Reanalysis

A reproducible reanalysis project using a public rare disease trio whole-exome sequencing dataset.

This repository is part of the **Learn the Unknown** project series, where I explore real-world bioinformatics problems using public datasets, open-source tools, and reproducible workflows. The series also serves as a way to experiment with, explore, and learn tools that I am unfamiliar with or have limited hands-on experience using.

## Goal

The goal of this project is to reproduce and document a trio-based rare disease variant analysis workflow using publicly available sequencing data.

## Dataset and Reference Study

This project uses a public trio whole-exome sequencing dataset from a patient with Glycogen Storage Disease IV (GSD IV) in Indonesia.

The dataset was published with the following reference article:

**Reference article:**  
[Clinical phenotype and trio whole exome sequencing data from a patient with glycogen storage disease IV in Indonesia](https://pmc.ncbi.nlm.nih.gov/articles/PMC11748688/)

**PMID:** 39840231  
**DOI:** 10.1016/j.dib.2024.111231

## Data Accessions

The clean and adapter-trimmed FASTQ files are available through NCBI.

| Resource | Accession / Link |
|---|---|
| BioProject | [PRJNA1077459](https://www.ncbi.nlm.nih.gov/bioproject/1077459) |
| SRA Study | [SRP490127](https://www.ncbi.nlm.nih.gov/Traces/study/?acc=SRP490127) |

### Trio Samples

| Role | BioSample | SRA Accession |
|---|---|---|
| Proband | SAMN39972817 | SRR27997292 |
| Mother | SAMN39972818 | SRR27997291 |
| Father | SAMN39972819 | SRR27997290 |