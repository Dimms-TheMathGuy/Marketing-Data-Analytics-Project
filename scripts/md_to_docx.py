"""Konversi sintesis Markdown -> .docx (siap upload ke Google Drive).

Menangani subset Markdown yang dipakai dokumen sintesis:
heading #/##/###, tabel pipa, bullet (-), numbered list, bold **..**, italic *..*,
inline code `..`, horizontal rule (diabaikan).
"""
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

SRC = "reports/Sintesis analisis SPORTZ (untuk tim).md"
DST = "reports/Sintesis analisis SPORTZ (untuk tim).docx"

INLINE = re.compile(r"(\*\*.+?\*\*|\*[^*]+?\*|`[^`]+?`)")

def add_runs(par, text):
    for tok in INLINE.split(text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = par.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = par.add_run(tok[1:-1]); r.italic = True
        elif tok.startswith("`") and tok.endswith("`"):
            r = par.add_run(tok[1:-1]); r.font.name = "Consolas"
        else:
            par.add_run(tok)

IMG = re.compile(r"^!\[(.*?)\]\((.+?)\)\s*$")

def is_table_line(line):
    return line.strip().startswith("|") and line.strip().endswith("|")

def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]

doc = Document()
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(11)

lines = open(SRC, encoding="utf-8").read().splitlines()
i = 0
while i < len(lines):
    line = lines[i].rstrip()
    if not line.strip() or line.strip() == "---":
        i += 1
        continue
    if line.startswith("### "):
        doc.add_heading(line[4:].strip(), level=3)
    elif line.startswith("## "):
        doc.add_heading(line[3:].strip(), level=2)
    elif line.startswith("# "):
        doc.add_heading(line[2:].strip(), level=1)
    elif (m := IMG.match(line.strip())):
        alt, path = m.group(1), m.group(2)
        img = Path(path)
        if img.exists():
            doc.add_picture(str(img), width=Cm(14.5))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            print("PERINGATAN: gambar tidak ditemukan:", path)
        if alt:
            cap = doc.add_paragraph()
            r = cap.add_run(alt)
            r.italic = True
            r.font.size = Pt(9)
            cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif is_table_line(line):
        rows = []
        while i < len(lines) and is_table_line(lines[i]):
            cells = split_row(lines[i])
            if not all(set(c) <= set("-: ") for c in cells):  # skip separator line
                rows.append(cells)
            i += 1
        if rows:
            t = doc.add_table(rows=len(rows), cols=max(len(r) for r in rows))
            t.style = "Table Grid"
            for ri, row in enumerate(rows):
                for ci, cell in enumerate(row):
                    p = t.rows[ri].cells[ci].paragraphs[0]
                    add_runs(p, cell)
                    if ri == 0:
                        for r in p.runs:
                            r.bold = True
        continue
    elif re.match(r"^\d+\.\s", line.strip()):
        p = doc.add_paragraph(style="List Number")
        add_runs(p, re.sub(r"^\d+\.\s", "", line.strip()))
    elif line.strip().startswith("- "):
        p = doc.add_paragraph(style="List Bullet")
        add_runs(p, line.strip()[2:])
    else:
        p = doc.add_paragraph()
        add_runs(p, line.strip())
    i += 1

doc.save(DST)
print("tersimpan:", DST)
