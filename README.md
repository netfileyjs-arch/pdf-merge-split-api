# PDF Merge and Split API - Python, Node.js, cURL and n8n examples

Join up to 20 PDF files into one or split one PDF into several with a single request. You can pick pages per file and add blank pages so that every document starts on a new sheet in two-sided printing.

API: [PDF Merge & Split API - Page Ranges, Duplex Printing](https://rapidapi.com/sugared-ship-tools-api/api/pdf-merge-split-api-page-ranges-duplex-printing) on RapidAPI. The free plan has 100 requests a month and stops at the limit.

## Quick start

1. Get a key: open the [pricing page](https://rapidapi.com/sugared-ship-tools-api/api/pdf-merge-split-api-page-ranges-duplex-printing/pricing), pick **BASIC** (free) and copy your key from the playground.
2. Run an example:

```bash
git clone https://github.com/netfileyjs-arch/pdf-merge-split-api
cd pdf-merge-split-api
pip install requests        # only for the Python examples
export RAPIDAPI_KEY=your-key
```

```text
$ python python/split.py contract.pdf 1,2-3
contract-p1.pdf  1 pages
contract-p2-3.pdf  2 pages
```

## Examples

| File | What it does | Run |
|---|---|---|
| [`python/merge_folder.py`](python/merge_folder.py) | Every PDF of a folder into one file | `python python/merge_folder.py invoices/ all.pdf` |
| [`python/merge_folder.py`](python/merge_folder.py) | Only the first page of each file | `python python/merge_folder.py invoices/ covers.pdf --first-page` |
| [`python/split.py`](python/split.py) | Split by ranges or every N pages | `python python/split.py scan.pdf 1-3,4-6` |
| [`node/merge.mjs`](node/merge.mjs) | Join files, no packages | `node node/merge.mjs merged.pdf a.pdf b.pdf` |

### cURL

```bash
curl -X POST "https://pdf-merge-split-api-page-ranges-duplex-printing.p.rapidapi.com/pdf-merge" \
  -H "x-rapidapi-host: pdf-merge-split-api-page-ranges-duplex-printing.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY" \
  -F files=@contract.pdf \
  -F files=@appendix.pdf \
  -F output=file \
  -o merged.pdf
```

## No code: n8n, Make, Zapier

**n8n:** import [`n8n/pdf-merge-split-api.json`](n8n/pdf-merge-split-api.json) (menu > *Import from File*) and put your key in the HTTP Request node. Opens a small upload form and returns the finished file. Connect Google Drive, Gmail or S3 after it.

In Make add **HTTP > Make a request** with body type *Multipart/form-data*:

| Field | Value |
|---|---|
| URL | `https://pdf-merge-split-api-page-ranges-duplex-printing.p.rapidapi.com/pdf-merge` |
| Method | POST |
| Header `x-rapidapi-host` | `pdf-merge-split-api-page-ranges-duplex-printing.p.rapidapi.com` |
| Header `x-rapidapi-key` | your key |
| Body (multipart/form-data) | `files` = the file, `files` = the file, `output` = `file` |

## Good to know

- 20 MB per request, all files together.
- Password protected files are refused.
- A digital signature does not stay valid after merging or splitting.

## When you do not need this API

If your files may not leave your machine, or you can install software, use [pypdf](https://github.com/py-pdf/pypdf) or [qpdf](https://github.com/qpdf/qpdf): they are free and good. The API is for places where you cannot install anything: no-code tools, serverless functions, spreadsheets.

## Price

| Plan | Price / month | Requests / month |
|---|---|---|
| BASIC | Free | 100 |
| PRO | $4.99 | 5,000 |
| ULTRA | $12.99 | 25,000 |
| MEGA | $39.99 | 100,000 |

Prices are those of the [RapidAPI page](https://rapidapi.com/sugared-ship-tools-api/api/pdf-merge-split-api-page-ranges-duplex-printing/pricing), which is always the current one.

## More tools

Same maker, same style: [Website to Markdown API](https://github.com/netfileyjs-arch/website-to-markdown-api), [PDF Compress API](https://github.com/netfileyjs-arch/pdf-compress-api), [App Store Reviews API](https://github.com/netfileyjs-arch/app-store-reviews-api), [Disposable Email Check API](https://github.com/netfileyjs-arch/disposable-email-check-api). All of them: [sugared-ship-tools](https://github.com/netfileyjs-arch/sugared-ship-tools).

Found a bug or need another example? Open an issue.

The code in this repository is MIT licensed. It is maintained by Sugared Ship Tools, the maker of the API.
