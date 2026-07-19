"""Download ENA read-run metadata and extract FASTQ URLs + MD5 checksums."""

import csv
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT = "PRJNA1077459"
METADATA = ROOT / f"data/metadata/ena_{PROJECT}_read_run.tsv"
URL_OUT = ROOT / "data/metadata/fastq_urls.txt"
MD5_OUT = ROOT / "data/metadata/checksums/fastq.md5"
RAW_FASTQ = "data/raw_fastq"
FETCH_SCRIPT = SCRIPT_DIR / "fetch_ena_metadata.sh"


def main() -> None:
    subprocess.run(
        [str(FETCH_SCRIPT)],
        check=True,
        env={**os.environ, "PROJECT": PROJECT},
    )

    urls: list[str] = []
    md5_lines: list[str] = []

    with METADATA.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            ftp_field = row.get("submitted_ftp") or row.get("fastq_ftp") or ""
            md5_field = row.get("submitted_md5") or row.get("fastq_md5") or ""

            ftp_files = [x for x in ftp_field.split(";") if x]
            md5s = [x for x in md5_field.split(";") if x]

            for i, ftp in enumerate(ftp_files):
                url = ftp if ftp.startswith(("http://", "https://", "ftp://")) else f"https://{ftp}"
                urls.append(url)

                if i < len(md5s):
                    md5_lines.append(f"{md5s[i]}  {RAW_FASTQ}/{Path(ftp).name}")

    URL_OUT.parent.mkdir(parents=True, exist_ok=True)
    MD5_OUT.parent.mkdir(parents=True, exist_ok=True)
    URL_OUT.write_text("\n".join(urls) + "\n", encoding="utf-8")
    MD5_OUT.write_text("\n".join(md5_lines) + "\n", encoding="utf-8")

    print(f"Wrote {len(urls)} URLs to {URL_OUT}")
    print(f"Wrote {len(md5_lines)} MD5 records to {MD5_OUT}")


if __name__ == "__main__":
    main()
