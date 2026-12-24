// Join PDF files. Node.js 20 or newer, no packages.
//   RAPIDAPI_KEY=... node merge.mjs merged.pdf contract.pdf appendix.pdf
import { openAsBlob } from "node:fs";
import { writeFile } from "node:fs/promises";
import { basename } from "node:path";

const HOST = "pdf-merge-split-api-page-ranges-duplex-printing.p.rapidapi.com";
const [target, ...files] = process.argv.slice(2);
if (files.length < 2) throw new Error("usage: node merge.mjs <target.pdf> <a.pdf> <b.pdf> ...");

const form = new FormData();
for (const f of files) form.append("files", await openAsBlob(f), basename(f));
form.append("output", "file");
const r = await fetch(`https://${HOST}/pdf-merge`, {
  method: "POST",
  headers: { "x-rapidapi-host": HOST, "x-rapidapi-key": process.env.RAPIDAPI_KEY },
  body: form,
});
if (!r.ok) throw new Error(`HTTP ${r.status} ${await r.text()}`);
await writeFile(target, Buffer.from(await r.arrayBuffer()));
console.log(`${files.length} files -> ${target}`);
