#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PROJECT="${PROJECT:-PRJNA1077459}"
OUT="${ROOT}/data/metadata/ena_${PROJECT}_read_run.tsv"

mkdir -p "$(dirname "${OUT}")"

curl -L \
  "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=${PROJECT}&result=read_run&format=tsv&fields=run_accession,sample_accession,experiment_accession,library_layout,library_strategy,library_source,instrument_model,fastq_ftp,fastq_md5,fastq_bytes,submitted_ftp,submitted_md5,submitted_bytes" \
  -o "${OUT}"

echo "Wrote ${OUT}"
