"""Join every PDF of a folder into one file, in file name order.

    export RAPIDAPI_KEY=...
    python merge_folder.py invoices/ all-invoices.pdf
    python merge_folder.py invoices/ all-invoices.pdf --first-page     # only page 1 of each file
    python merge_folder.py chapters/ book.pdf --duplex                 # every file starts on a new sheet
"""
import os
import sys
from pathlib import Path

import requests

HOST = "pdf-merge-split-api-page-ranges-duplex-printing.p.rapidapi.com"
HEADERS = {"x-rapidapi-host": HOST, "x-rapidapi-key": os.environ["RAPIDAPI_KEY"]}


def main(folder, target, *flags):
    pdfs = sorted(Path(folder).glob("*.pdf"))
    if not 1 <= len(pdfs) <= 20:
        sys.exit(f"{len(pdfs)} PDF files in {folder}: one call takes 1 to 20 files, 20 MB in all")
    data = {"action": "merge", "output": "file"}
    if "--first-page" in flags:
        data["pages"] = "|".join("1" for _ in pdfs)  # one entry per file
    if "--duplex" in flags:
        data["duplex"] = "true"
    r = requests.post(f"https://{HOST}/pdf-merge", headers=HEADERS, data=data, timeout=120,
                      files=[("files", (p.name, p.read_bytes(), "application/pdf")) for p in pdfs])
    if r.status_code != 200:
        sys.exit(f"HTTP {r.status_code} {r.text[:300]}")
    Path(target).write_bytes(r.content)
    print(f"{len(pdfs)} files -> {target} ({len(r.content):,} bytes)")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
