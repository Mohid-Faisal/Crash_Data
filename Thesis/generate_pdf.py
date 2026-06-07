"""Convert Complete_Thesis.md to Complete_Thesis.pdf."""
from pathlib import Path

import markdown
from xhtml2pdf import pisa

ROOT = Path(__file__).resolve().parent
MD_PATH = ROOT / "Complete_Thesis.md"
PDF_PATH = ROOT / "Complete_Thesis.pdf"

CSS = """
@page { size: A4; margin: 2cm; }
body { font-family: Georgia, 'Times New Roman', serif; font-size: 11pt; line-height: 1.45; color: #111; }
h1 { font-size: 20pt; margin-top: 28pt; page-break-before: always; }
h1:first-of-type { page-break-before: auto; }
h2 { font-size: 14pt; margin-top: 18pt; }
h3 { font-size: 12pt; margin-top: 14pt; }
h4 { font-size: 11pt; margin-top: 12pt; }
p { margin: 0 0 8pt 0; text-align: justify; }
ul, ol { margin: 0 0 8pt 18pt; }
table { border-collapse: collapse; width: 100%; margin: 10pt 0; font-size: 9pt; }
th, td { border: 1px solid #444; padding: 4pt 6pt; vertical-align: top; }
th { background: #f0f0f0; }
code, pre { font-family: Consolas, monospace; font-size: 8.5pt; }
pre { background: #f7f7f7; padding: 8pt; white-space: pre-wrap; word-wrap: break-word; }
hr { border: none; border-top: 1px solid #ccc; margin: 16pt 0; }
strong { font-weight: bold; }
"""

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8"/>
<style>{css}</style>
</head>
<body>
{body}
</body>
</html>
"""


def main() -> None:
    text = MD_PATH.read_text(encoding="utf-8")
    html_body = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "nl2br", "sane_lists"],
    )
    html = HTML_TEMPLATE.format(css=CSS, body=html_body)

    with PDF_PATH.open("wb") as pdf_file:
        status = pisa.CreatePDF(html, dest=pdf_file, encoding="utf-8")

    if status.err:
        raise SystemExit(f"PDF generation failed with {status.err} error(s)")

    print(f"Created {PDF_PATH} ({PDF_PATH.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
