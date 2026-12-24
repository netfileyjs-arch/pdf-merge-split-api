"""Split one PDF into several files.

    export RAPIDAPI_KEY=...
    python split.py scan.pdf 1-3,4-6     # two files: pages 1-3 and 4-6
    python split.py scan.pdf every:2     # a new file every 2 pages
"""
import base64
import os
import sys
from pathlib import Path

import requests

HOST = "pdf-merge-split-api-page-ranges-duplex-printing.p.rapidapi.com"
HEADERS = {"x-rapidapi-host": HOST, "x-rapidapi-key": os.environ["RAPIDAPI_KEY"]}


def main(source, how):
    source = Path(source)
    data = {"action": "split"}
    if how.startswith("every:"):
        data["every"] = how.split(":")[1]
    else:
        data["ranges"] = how
    r = requests.post(f"https://{HOST}/pdf-merge", headers=HEADERS, data=data, timeout=120,
                      files=[("files", (source.name, source.read_bytes(), "application/pdf"))])
    if r.status_code != 200:
        sys.exit(f"HTTP {r.status_code} {r.text[:300]}")
    for part in r.json()["files"]:
        target = source.with_name(f"{source.stem}-{part['name']}")
        target.write_bytes(base64.b64decode(part["pdf"].split(",", 1)[1]))
        print(f"{target}  {part['pages']} pages")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(*sys.argv[1:])
