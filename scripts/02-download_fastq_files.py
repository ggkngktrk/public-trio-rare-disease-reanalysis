"""Download FASTQ files listed in fastq_urls.txt using aria2c."""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URLS_FILE = ROOT / "data/metadata/fastq_urls.txt"
RAW_FASTQ_DIR = ROOT / "data/raw_fastq"


def main() -> None:
    RAW_FASTQ_DIR.mkdir(parents=True, exist_ok=True)

    subprocess.run(
        [
            "aria2c",
            "-x", "8",
            "-s", "8",
            "-c",
            "-i", str(URLS_FILE),
            "-d", str(RAW_FASTQ_DIR),
            "--file-allocation=none",
            "--summary-interval=60",
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
