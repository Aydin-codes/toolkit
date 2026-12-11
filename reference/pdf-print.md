# PDF and print

<!-- Generated from catalog/pdf-print.yaml. Edit the YAML, then run: python scripts/build.py -->

Make, edit, read and OCR PDFs; print and layout tools.

★ = pick first. Within a group: free, then freemium, then paid.

## Accessibility

- [veraPDF](https://verapdf.org) (search: veraPDF Accessibility): Open-source PDF/A and PDF/UA validator; dual-licensed, treat as install-only. Free. License: GPL-3.0-or-later OR MPL-2.0. **Install only; never copy its files or code into another repo.** Get it: download from verapdf.org. Stack: java, cli. (354 stars, last commit 2026-12)

## Barcode and QR

- [bwip-js](https://github.com/metafloor/bwip-js) (search: bwip-js Barcode and QR): Barcode Writer in Pure JavaScript supporting 100+ symbologies. Free. License: MIT. Install: `npm i bwip-js`. Stack: javascript, node. (2.4k stars, last commit 2026-08)
- [JsBarcode](https://github.com/lindell/JsBarcode) (search: JsBarcode Barcode and QR): Generates 1D barcodes to SVG or canvas. Free. License: MIT. Install: `npm i jsbarcode`. Stack: javascript. (5.9k stars, last commit 2026-06)
- [node-qrcode](https://github.com/soldair/node-qrcode) (search: node-qrcode Barcode and QR): QR code generator to canvas, SVG, PNG or terminal. Free. License: MIT. Install: `npm i qrcode`. Stack: javascript, node. (8.2k stars, last commit 2024-08) *(unverified)*
- [ZXing](https://github.com/zxing/zxing) (search: ZXing Barcode and QR): Barcode and QR encode and decode library in maintenance mode. Free. License: Apache-2.0. Install: `Maven com.google.zxing:core`. Stack: java. (34.4k stars, last commit 2026-12)

## E-books

- [Calibre](https://calibre-ebook.com) (search: Calibre E-books): E-book manager and ebook-convert CLI between EPUB, MOBI, PDF; GPL, install-only. Free. License: GPL-3.0. **Install only; never copy its files or code into another repo.** Get it: download from calibre-ebook.com. Stack: desktop, cli. (26.7k stars, last commit 2026-12)
- [Calibre-Web](https://github.com/janeczku/calibre-web) (search: Calibre-Web E-books): Web UI for browsing and reading a Calibre library; GPL, install-only. Free. License: GPL-3.0. **Install only; never copy its files or code into another repo.** Install: `docker pull ghcr.io/linuxserver/calibre-web`. Stack: python, docker. (18.7k stars, last commit 2026-12)
- [epub.js](https://github.com/futurepress/epub.js) (search: epub.js E-books): Renders EPUB files in the browser. Free. License: BSD-2-Clause. Install: `npm i epubjs`. Stack: javascript. (7k stars, last commit 2026-03)
- [mdBook](https://rust-lang.github.io/mdBook/) (search: mdBook E-books): Builds a book from Markdown into HTML; PDF needs a separate backend. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `cargo install mdbook`. Stack: rust. (22.4k stars, last commit 2026-12)

## Edit and merge

- ★ [qpdf](https://qpdf.sourceforge.io) (search: qpdf PDF transformation command line): You need to merge, split, rotate, decrypt, linearize or repair PDFs from the command line without changing content. Free. License: Apache-2.0. Install: `apt install qpdf or brew install qpdf`. (5.6k stars, last commit 2026-11)
- [awesome-pdf (OneOffTech)](https://github.com/OneOffTech/awesome-pdf/) (search: OneOffTech awesome-pdf). Free. License: list. **Install only; never copy its files or code into another repo.** (34 stars, last commit 2026-07) *(unverified)*
- [MuPDF (mutool)](https://mupdf.com/product/ecosystem) (search: MuPDF mutool Artifex): you want a small, fast CLI to render, clean, merge and extract from PDFs, or the WASM build in JS AGPL, same terms as PyMuPDF. Free. License: AGPL-3.0-or-later or Artifex commercial license. **Install only; never copy its files or code into another repo.** Install: `apt install mupdf-tools (mutool), or npm i mupdf for the WASM build`. (1466.7k npm/week)
- [pikepdf](https://pikepdf.readthedocs.io/) (search: pikepdf Python qpdf): You want qpdf's robustness from Python, including low-level object edits and repairing damaged files. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `pip install pikepdf`. (2.8k stars, last commit 2026-11)
- [PyMuPDF](https://pymupdf.readthedocs.io/) (search: PyMuPDF fitz Python MuPDF): You need fast rendering, text extraction, redaction and page edits in one Python library and can accept AGPL AGPL; a closed-source product or service needs the paid Artifex license. Same engine as MuPDF / mutool. Free. License: AGPL-3.0 or Artifex commercial license. **Install only; never copy its files or code into another repo.** Install: `pip install pymupdf`. (11.2k stars, last commit 2026-11)
- [pypdf](https://pypdf.readthedocs.io/en/latest/) (search: pypdf Python PDF library): you merge, split, crop, encrypt or fill forms in pure Python with no native dependencies. Free. License: BSD-3-Clause. Install: `pip install pypdf`. (10.3k stars, last commit 2026-12) *(unverified)*
- [Stirling-PDF](https://github.com/Stirling-Tools/Stirling-PDF) (search: Stirling-PDF self-hosted PDF tools): You want a self-hosted web app and API with dozens of PDF operations (merge, convert, OCR, sign) Some features are not open source; check which build you run. Free. License: MIT core; Pro and Enterprise features under a proprietary license. **Install only; never copy its files or code into another repo.** Install: `docker run -p 8080:8080 stirlingtools/stirling-pdf`. (97.6k stars, last commit 2026-11) *(unverified)*
- [Adobe Acrobat Pro](https://www.adobe.com/acrobat/pricing.html) (search: Adobe Acrobat Pro): Reference editor for preflight, forms and redaction. Free option: qpdf, pypdf or Stirling-PDF. Paid. License: paid subscription. **Install only; never copy its files or code into another repo.** *(unverified)*
- [PDFtk Server (pdftk-java)](https://www.pdflabs.com/tools/pdftk-server) (search: pdftk-java PDF toolkit): You want the classic one-line commands for merging, splitting, stamping and filling forms The original C++ PDFtk is unmaintained; pdftk-java is the maintained port that distros ship. Paid. License: GPL-2.0-or-later; redistribution in non-GPL commercial products needs a paid license. **Install only; never copy its files or code into another repo.** Install: `apt install pdftk-java or brew install pdftk-java`.

## Extraction

- [GROBID](https://github.com/kermitt2/grobid) (search: GROBID Extraction): Extracts structured metadata, references and body from scholarly PDFs to TEI XML. Free. License: Apache-2.0. Install: `docker run grobid/grobid`. Stack: java, docker. (5.3k stars, last commit 2026-12)
- [PDF-Extract-Kit](https://github.com/opendatalab/pdf-extract-kit) (search: PDF-Extract-Kit Extraction): Layout, formula and table models used by MinerU; AGPL, install-only. Free. License: AGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `git clone then pip install -r requirements.txt`. Stack: python. (10.1k stars, last commit 2025-01) *(unverified)*
- [pdfminer.six](https://github.com/pdfminer/pdfminer.six) (search: pdfminer.six Extraction): Pure Python text and layout extraction that pdfplumber builds on. Free. License: MIT. Install: `pip install pdfminer.six`. Stack: python. (7.1k stars, last commit 2026-11)
- [Tabula](https://tabula.technology) (search: Tabula Extraction): Desktop app for pulling tables out of text-based PDFs into CSV. Free. License: MIT. Get it: download from tabula.technology. Stack: desktop, java. (7.5k stars, last commit 2025-03) *(unverified)*

## HTML to PDF engines

- [wkhtmltopdf](https://wkhtmltopdf.org) (search: wkhtmltopdf HTML to PDF engines): Archived Qt WebKit HTML to PDF CLI; old CSS support, avoid for new work. Free. License: LGPL-3.0. **Install only; never copy its files or code into another repo.** Get it: download from wkhtmltopdf.org. Stack: cli. (14.5k stars, last commit 2022-11) *(unverified)*

## Make PDFs

- ★ [Typst](https://typst.app) (search: Typst typesetting system): You want a fast, scriptable markup language that compiles straight to PDF with one small binary. Free. License: Apache-2.0. Install: `cargo install --locked typst-cli, brew install typst, or download a release binary; typst compile doc.typ`. (57.5k stars, last commit 2026-11)
- [Gotenberg](https://github.com/gotenberg/gotenberg) (search: Gotenberg Docker API PDF): You want an HTTP service that turns HTML, URLs, Markdown and Office files into PDF (Chromium and LibreOffice inside). Free. License: MIT. Install: `docker run --rm -p 3000:3000 gotenberg/gotenberg:8`. (13.7k stars, last commit 2026-11)
- [Pandoc](https://pandoc.org/) (search: Pandoc universal document converter): You convert Markdown, DOCX or HTML into PDF, DOCX, EPUB and other formats. Free. License: GPL-2.0-or-later. **Install only; never copy its files or code into another repo.** Install: `see https://pandoc.org/installing.html (apt install pandoc, brew install pandoc); needs a PDF engine such as Typst, WeasyPrint or LaTeX`. (47.1k stars, last commit 2026-11)
- [pdfme](https://pdfme.com/) (search: pdfme PDF template designer generator): You want a drag-and-drop template designer plus JSON data to generate forms, invoices and labels. Free. License: MIT. Install: `npm i @pdfme/generator @pdfme/common (add @pdfme/ui for the WYSIWYG designer)`. (5.1k stars, last commit 2026-11)
- [Playwright page.pdf()](https://playwright.dev/python/docs/api/class-page) (search: Playwright page.pdf): You want a PDF of a real web page exactly as headless Chromium prints it page.pdf() works in Chromium only. Free. License: Apache-2.0. Install: `npm i playwright (or pip install playwright), then page.pdf()`. (101.2k stars, last commit 2026-11)
- [Puppeteer](https://github.com/puppeteer/puppeteer) (search: Puppeteer page.pdf): You are already on Puppeteer and want headless Chrome to print pages to PDF. Free. License: Apache-2.0. Install: `npm i puppeteer`. (95.9k stars, last commit 2026-11)
- [React-PDF](https://github.com/diegomura/react-pdf) (search: react-pdf renderer diegomura): You build PDFs from React components in the browser or on Node, with its own flexbox layout. Free. License: MIT. Install: `npm i @react-pdf/renderer`. (16.9k stars, last commit 2026-11)
- [Tectonic](https://github.com/tectonic-typesetting/tectonic) (search: Tectonic TeX LaTeX engine): you need LaTeX output from one binary that fetches packages on demand, without a full TeX Live install. Free. License: MIT. Install: `brew install tectonic, cargo install tectonic, or a release binary; tectonic doc.tex`. (5.3k stars, last commit 2026-08) *(unverified)*
- [TeX Live](https://tug.org/texlive/) (search: TeX Live distribution): You need the complete LaTeX distribution with every package and engine (pdfLaTeX, XeLaTeX, LuaLaTeX). Free. License: free software, mixed licenses (LPPL, GPL and others per package). **Install only; never copy its files or code into another repo.** Install: `see https://www.tug.org/texlive/acquire.html (or apt install texlive-latex-recommended)`. *(unverified)*
- [Vivliostyle CLI](https://github.com/vivliostyle/vivliostyle-cli) (search: Vivliostyle CLI CSS typesetting): You typeset books from Markdown or HTML with CSS Paged Media, including vertical Japanese text AGPL; fine as a build tool, check terms before bundling into a served product. Free. License: AGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `npm i -D @vivliostyle/cli; npx vivliostyle build`. (247 stars, last commit 2026-11)
- [WeasyPrint](https://weasyprint.org/) (search: WeasyPrint HTML CSS to PDF Python): You already have HTML and CSS and want print-quality PDFs from Python without a browser. Free. License: BSD-3-Clause. Install: `pip install weasyprint`. (9.8k stars, last commit 2026-11)
- [DocRaptor](https://docraptor.com/) (search: DocRaptor HTML to PDF API): Hosted Prince engine. Free option: WeasyPrint or Paged.js. Paid. License: paid (hosted API, free test documents). **Install only; never copy its files or code into another repo.** *(unverified)*
- [Prince](https://princexml.com/) (search: Prince XML HTML to PDF): Strongest CSS Paged Media support. Free option: WeasyPrint or Vivliostyle. Paid. License: paid; free non-commercial license adds a logo to page one. **Install only; never copy its files or code into another repo.**

## OCR

- ★ [OCRmyPDF](https://ocrmypdf.readthedocs.io/) (search: OCRmyPDF searchable PDF): You add a searchable text layer to scanned PDFs in one command, with PDF/A output. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Install: `pip install ocrmypdf (needs Tesseract and Ghostscript), or apt install ocrmypdf`. (35.4k stars, last commit 2026-11)
- [docTR](https://mindee.github.io/doctr) (search: docTR Mindee OCR): You want a deep-learning OCR pipeline (detection plus recognition) on PyTorch. Free. License: Apache-2.0. Install: `pip install python-doctr`. (6.4k stars, last commit 2026-11)
- [EasyOCR](https://github.com/JaidedAI/EasyOCR) (search: EasyOCR OCR): Python OCR for 80+ languages on PyTorch. Free. License: Apache-2.0. Install: `pip install easyocr`. Stack: python. (30.2k stars, last commit 2026-11)
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) (search: PaddleOCR): You need higher accuracy on hard scans, photos, Chinese and mixed layouts than Tesseract gives. Free. License: Apache-2.0. Install: `pip install paddleocr (plus paddlepaddle)`. (93.4k stars, last commit 2026-09)
- [pytesseract](https://github.com/madmaze/pytesseract) (search: pytesseract Python wrapper): You call Tesseract from Python on images you already have in memory. Free. License: Apache-2.0. Install: `pip install pytesseract (needs Tesseract installed)`. (6.4k stars, last commit 2026-11)
- [Tesseract](https://github.com/tesseract-ocr/tesseract) (search: Tesseract OCR engine): You need the standard open OCR engine for images, with 100+ languages. Free. License: Apache-2.0. Install: `apt install tesseract-ocr or brew install tesseract`. (77.7k stars, last commit 2026-11)
- [Tesseract.js](https://github.com/naptha/tesseract.js) (search: tesseract.js OCR JavaScript): You need OCR in the browser or Node without a native install. Free. License: Apache-2.0. Install: `npm i tesseract.js`. (38.9k stars, last commit 2026-05)
- [Surya](https://github.com/datalab-to/surya) (search: Surya OCR): OCR, layout and table detection in 90+ languages; GPL code, model weights have their own limits for commercial use, install-only. Freemium. License: GPL-3.0. **Install only; never copy its files or code into another repo.** Install: `pip install surya-ocr`. Stack: python. (21.7k stars, last commit 2026-12) *(unverified)*

## Office documents

- [docx](https://docx.js.org) (search: docx Office documents): Builds .docx files declaratively in Node or browser. Free. License: MIT. Install: `npm i docx`. Stack: javascript, node. (6k stars, last commit 2026-12)
- [ExcelJS](https://github.com/exceljs/exceljs) (search: ExcelJS Office documents): Read, write and style .xlsx workbooks with streaming support. Free. License: MIT. Install: `npm i exceljs`. Stack: javascript, node. (15.5k stars, last commit 2025-01) *(unverified)*
- [LibreOffice](https://www.libreoffice.org) (search: LibreOffice Office documents): soffice --headless converts docx, xlsx, pptx to PDF. Free. License: MPL-2.0. **Install only; never copy its files or code into another repo.** Get it: download from libreoffice.org. Stack: desktop, cli. *(unverified)*
- [openpyxl](https://openpyxl.readthedocs.io) (search: openpyxl Office documents): Read and write .xlsx files in Python, including formulas and charts. Free. License: MIT. Install: `pip install openpyxl`. Stack: python. *(unverified)*
- [PptxGenJS](https://gitbrent.github.io/PptxGenJS/) (search: PptxGenJS Office documents): Generate .pptx decks in browser or Node. Free. License: MIT. Install: `npm i pptxgenjs`. Stack: javascript. (6.5k stars, last commit 2025-11) *(unverified)*
- [python-docx](https://python-docx.readthedocs.io) (search: python-docx Office documents): Create and edit Word .docx files from Python. Free. License: MIT. Install: `pip install python-docx`. Stack: python. (5.8k stars, last commit 2026-08)
- [python-pptx](https://python-pptx.readthedocs.io) (search: python-pptx Office documents): Create and edit PowerPoint .pptx files from Python. Free. License: MIT. Install: `pip install python-pptx`. Stack: python. (3.6k stars, last commit 2024-08) *(unverified)*
- [XlsxWriter](https://xlsxwriter.readthedocs.io) (search: XlsxWriter Office documents): Write-only .xlsx generator with charts and formatting. Free. License: BSD-2-Clause. Install: `pip install XlsxWriter`. Stack: python. (4k stars, last commit 2026-12)
- [SheetJS Community Edition](https://sheetjs.com) (search: SheetJS Community Edition Office documents): Parse and write spreadsheets in many formats; npm registry copy is outdated, Pro edition is paid. Freemium. License: Apache-2.0. Install: `npm i https://cdn.sheetjs.com/xlsx-latest/xlsx-latest.tgz`. Stack: javascript. (36.3k stars, 14588.3k npm/week, last commit 2024-04) *(unverified)*

## PDF command-line tools

- [Ghostscript](https://ghostscript.com) (search: Ghostscript PDF command-line tools): PDF and PostScript interpreter, common for compress and PDF/A conversion; AGPL, install-only. Free. License: AGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `apt install ghostscript`. Stack: cli. (322 stars, last commit 2026-12) *(unverified)*

## PDF desktop tools

- [PDFsam Basic](https://pdfsam.org) (search: PDFsam Basic PDF desktop tools): Desktop split, merge, rotate and extract; AGPL, install-only, paid Enhanced edition. Freemium. License: AGPL-3.0. **Install only; never copy its files or code into another repo.** Get it: download from pdfsam.org. Stack: desktop, java. *(unverified)*

## PDF libraries by language

- [dompdf](https://github.com/dompdf/dompdf) (search: dompdf PDF libraries by language): HTML and CSS 2.1 to PDF in PHP; LGPL, install-only. Free. License: LGPL-2.1. **Install only; never copy its files or code into another repo.** Install: `composer require dompdf/dompdf`. Stack: php. (11.2k stars, last commit 2026-12)
- [fpdf2](https://github.com/py-pdf/fpdf2) (search: fpdf2 PDF libraries by language): Simple Python PDF generation with HTML subset and Unicode fonts; LGPL, install-only. Free. License: LGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `pip install fpdf2`. Stack: python. (1.6k stars, last commit 2026-12)
- [jsPDF](https://github.com/parallax/jsPDF) (search: jsPDF PDF libraries by language): Client-side PDF generation with a drawing API, plus HTML rendering via html2canvas. Free. License: MIT. Install: `npm i jspdf`. Stack: javascript. (31.3k stars, last commit 2026-12)
- [mPDF](https://mpdf.github.io) (search: mPDF PDF libraries by language): PHP HTML to PDF with good UTF-8 and RTL support; GPL, install-only. Free. License: GPL-2.0. **Install only; never copy its files or code into another repo.** Install: `composer require mpdf/mpdf`. Stack: php. (4.7k stars, last commit 2026-12)
- [PDFKit](https://pdfkit.org) (search: PDFKit PDF libraries by language): Low-level PDF drawing and text API for Node and browser. Free. License: MIT. Install: `npm i pdfkit`. Stack: node, javascript. (10.7k stars, last commit 2026-12)
- [pdfmake](https://pdfmake.github.io/docs/) (search: pdfmake PDF libraries by language): Declarative JSON-style document definitions to PDF in browser or Node. Free. License: MIT. Install: `npm i pdfmake`. Stack: javascript, node. (12.4k stars, last commit 2026-12)
- [ReportLab](https://www.reportlab.com/opensource/) (search: ReportLab PDF libraries by language): Python PDF toolkit for programmatic reports; paid PLUS edition exists separately. Free. License: BSD-3-Clause. Install: `pip install reportlab`. Stack: python. *(unverified)*
- [TCPDF](https://tcpdf.org) (search: TCPDF PDF libraries by language): Older PHP PDF generator with barcodes and signing; LGPL, install-only. Free. License: LGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `composer require tecnickcom/tcpdf`. Stack: php. (4.5k stars, last commit 2026-12) *(unverified)*

## PDF viewing and rendering

- [MuPDF.js](https://github.com/ArtifexSoftware/mupdf.js) (search: MuPDF.js PDF viewing and rendering): MuPDF compiled to WebAssembly for render, text and edit; AGPL, install-only, commercial licence from Artifex. Free. License: AGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `npm i mupdf`. Stack: javascript, wasm. (615 stars, 1466.7k npm/week, last commit 2026-07)
- [Poppler](https://poppler.freedesktop.org) (search: Poppler PDF viewing and rendering): pdftotext, pdftoppm, pdfimages and other CLI tools; GPL, install-only. Free. License: GPL-2.0-or-later. **Install only; never copy its files or code into another repo.** Install: `apt install poppler-utils`. Stack: cli, c++. *(unverified)*

## Print and layout tools

- ★ [Scribus](https://www.scribus.net) (search: Scribus desktop publishing): You need page layout with CMYK, spot colors and PDF/X export for a print shop. Free. License: GPL-2.0-or-later. **Install only; never copy its files or code into another repo.** Install: `apt install scribus, or download from scribus.net; scriptable with Python`. *(unverified)*
- [Can I use CSS Paged Media](https://caniuse.com/css-paged-media) (search: caniuse CSS paged media): You check which @page features a browser supports before relying on browser print-to-PDF. Free. License: free reference, link only. **Install only; never copy its files or code into another repo.** *(unverified)*
- [CSS Paged Media Module Level 3 (W3C)](https://www.w3.org/TR/css-page/) (search: W3C CSS Paged Media Module Level 3): You need the spec for margin boxes, page counters and named pages used by Paged.js, WeasyPrint and Prince. Free. License: W3C Document License. **Install only; never copy its files or code into another repo.** *(unverified)*
- [MDN @page reference](https://developer.mozilla.org/docs/Web/CSS/@page) (search: MDN CSS @page): You need page size, margins and page selectors for print CSS. Free. License: CC-BY-SA-2.5 (MDN content). **Install only; never copy its files or code into another repo.** *(unverified)*
- [Scribus color management guide](https://raw.githubusercontent.com/scribusproject/scribus/master/doc/en/cms.html) (search: Scribus color management CMYK ICC): You need a plain explanation of ICC profiles, CMYK and soft-proofing before sending files to print. Free. License: GPL-2.0-or-later (Scribus docs). **Install only; never copy its files or code into another repo.** *(unverified)*

## Read and extract

- ★ [Docling](https://docling-project.github.io/docling) (search: Docling IBM document conversion): You turn PDFs, DOCX, PPTX and images into Markdown or JSON with layout, tables and reading order, for LLM use. Free. License: MIT. Install: `pip install docling`. (71.1k stars, last commit 2026-11)
- [Apache Tika](https://tika.apache.org) (search: Apache Tika content analysis toolkit): You need text and metadata out of more than a thousand file types through one Java server. Free. License: Apache-2.0. Install: `run the tika-server jar or Docker image; Python client via pip install tika`. (4.2k stars, last commit 2026-11)
- [awesome-pdf (py-pdf)](https://github.com/py-pdf/awesome-pdf) (search: py-pdf awesome-pdf). Free. License: list. **Install only; never copy its files or code into another repo.** (162 stars, last commit 2026-11) *(unverified)*
- [Camelot](https://camelot-py.readthedocs.io/) (search: Camelot PDF table extraction Python): You only need tables out of digital PDFs, straight into pandas DataFrames. Free. License: MIT. Install: `pip install camelot-py`. (3.9k stars, last commit 2026-11)
- [Marker](https://github.com/datalab-to/marker) (search: Marker PDF to markdown datalab): You want PDFs (including equations and tables) converted to Markdown with deep-learning layout models Larger companies need a paid license for the weights. Free. License: Apache-2.0 code; model weights under modified AI Pubs Open Rail-M (free for research, personal use and startups under $5M). Install: `pip install marker-pdf`. (41.1k stars, last commit 2026-11)
- [MinerU](https://mineru.net/) (search: MinerU PDF to markdown opendatalab): You convert complex PDFs (papers, formulas, Chinese text) to Markdown or JSON. Free. License: MinerU Open Source License (custom; read before commercial use). **Install only; never copy its files or code into another repo.** Install: `pip install mineru`. (84.4k stars, last commit 2026-11)
- [PDF.js](https://mozilla.github.io/pdf.js/) (search: Mozilla PDF.js): You render or read text from PDFs in the browser or Node with JavaScript. Free. License: Apache-2.0. Install: `npm i pdfjs-dist`. (54.2k stars, last commit 2026-11)
- [pdfplumber](https://github.com/jsvine/pdfplumber) (search: pdfplumber Python table extraction): You need exact text positions, lines and tables from digital (not scanned) PDFs. Free. License: MIT. Install: `pip install pdfplumber`. (10.9k stars, last commit 2026-11)
- [unpdf](https://github.com/unjs/unpdf) (search: unjs unpdf): You extract text or images from PDFs in serverless or edge JavaScript runtimes (PDF.js build without the DOM). Free. License: MIT. Install: `npm i unpdf`. (1.3k stars, last commit 2026-11)
- [Unstructured](https://github.com/Unstructured-IO/unstructured) (search: Unstructured document partitioning Python): You split many file types into typed elements (titles, tables, text) for RAG pipelines. Free. License: Apache-2.0. Install: `pip install unstructured (add extras like "unstructured[pdf]")`. (15.8k stars, last commit 2026-11)

## Signing and forms

- [SignServer](https://www.signserver.org) (search: SignServer Signing and forms): Server for signing PDFs and other documents with timestamping; LGPL, install-only. Free. License: LGPL-2.1-or-later. **Install only; never copy its files or code into another repo.** Get it: download from signserver.org. Stack: java. *(unverified)*
- [Documenso](https://documenso.com) (search: Documenso Signing and forms): Open-source DocuSign alternative with self-host option; AGPL, install-only. Freemium. License: AGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `docker compose up`. Stack: typescript, docker. (16.1k stars, last commit 2026-12)
- [DocuSeal](https://www.docuseal.com) (search: DocuSeal Signing and forms): Self-hosted document signing and fillable forms; AGPL, install-only, hosted plans available. Freemium. License: AGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `docker run docuseal/docuseal`. Stack: ruby, docker. (19.3k stars, last commit 2026-12)
- [OpenSign](https://www.opensignlabs.com) (search: OpenSign Signing and forms): Self-hostable e-signature app with templates and bulk send; AGPL, install-only. Freemium. License: AGPL-3.0. **Install only; never copy its files or code into another repo.** Install: `docker compose up`. Stack: javascript, docker. (7.4k stars, last commit 2026-12) *(unverified)*

## Templates

- [awesome-typst](https://github.com/qjcg/awesome-typst) (search: qjcg awesome-typst). Free. License: list. **Install only; never copy its files or code into another repo.** (3.6k stars, last commit 2026-08) *(unverified)*
- [LaTeXTemplates.com](https://www.latextemplates.com) (search: LaTeXTemplates.com): You want curated, well-kept LaTeX templates for books, theses, CVs and reports Treat templates with no listed license as all rights reserved. Free. License: per template (mostly LPPL, MIT, CC BY); some have no license. **Install only; never copy its files or code into another repo.** Get it: download the .zip from each template page.
- [Overleaf template gallery](https://overleaf.com/latex/templates) (search: Overleaf LaTeX templates gallery): You need a journal, conference or university template, often the official one. Free. License: per template (Overleaf recommends LPPL for templates). **Install only; never copy its files or code into another repo.** Install: `open in Overleaf or download the source zip`.
- [pdfme templates](https://pdfme.com/docs/template-contribution-guide) (search: pdfme templates playground): You want starting JSON templates (invoices, certificates, labels) for pdfme. Free. License: MIT. Install: `copy a template JSON from the pdfme playground; use with @pdfme/generator`. (5.1k stars, last commit 2026-11)
- [Typst official templates](https://github.com/typst/templates) (search: typst templates repository): you want small reference templates from the Typst team to learn from or adapt. Free. License: not stated on the repo page; check LICENSE. **Licence unclear; check before use.** (437 stars, last commit 2026-03) *(unverified)*
- [Typst Universe](https://typst.app/universe) (search: Typst Universe templates packages): you want ready Typst templates for CVs, theses, letters, posters and slides. Free. License: per package (each lists its own, mostly MIT, Apache or MIT-0). Install: `typst init @preview/<template>`. (1.1k stars, last commit 2026-12) *(unverified)*
