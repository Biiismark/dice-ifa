#!/usr/bin/env python3
"""Extrai títulos candidatos de Odù do PDF; exige conferência antes de publicar."""
import fitz
import json
import re
import sys
import unicodedata
from pathlib import Path

src = Path(sys.argv[1] if len(sys.argv) > 1 else "edoc.site_tratado-dos-256-odus-de-ifa-brasil.pdf")
out = Path(sys.argv[2] if len(sys.argv) > 2 else "data/odu-catalog.json")
roots = (
    "EJIOGBE", "OGBE", "OYEKU", "IWORI", "ODI", "IROSO", "OWONRIN",
    "OBARA", "OKANRAN", "OGUNDA", "OSA", "IKA", "OTURUKPON", "OTURA",
    "IRETE", "OXE", "OFUN"
)
ignore = ("REZA", "ITAN", "EBÓ", "CÂNTICO", "TRABALHO", "SEGREDO",
          "PARTE", "AXÉ", "BANHO", "COMO", "PARA", "OFERTA", "OFERENDA",
          "LAVAGEM", "PATUÁ", "DESPACHO", "ORIKI", "ORIXÁ", "BIBLIOGRAFIA",
          "SEGURANÇA", "EXÚ")

def slugify(value):
    value = unicodedata.normalize("NFKD", value)
    value = "".join(ch for ch in value if not unicodedata.combining(ch))
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value.lower())).strip("-")

doc = fitz.open(src)
found = {}
for page_index, page in enumerate(doc):
    # O conteúdo principal de Odùs termina antes das páginas finais explicativas.
    if page_index < 3 or page_index > 619:
        continue
    lines = [line.strip() for line in page.get_text().splitlines() if line.strip()]
    printed_match = re.search(r"Página\s+(\d+)\s+de\s+\d+", page.get_text(), re.I)
    printed_page = int(printed_match.group(1)) if printed_match else page_index + 1
    for line in lines[:20]:
        if not 3 <= len(line) <= 40:
            continue
        if not re.fullmatch(r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ][A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9 .-]*", line):
            continue
        normalized = re.sub(r"[^A-ZÁÉÍÓÚÂÊÔÃÕÇ]", "", line)
        if not normalized.startswith(roots) or any(term in line for term in ignore):
            continue
        if re.fullmatch(r"[I ]+", line):
            continue
        name = re.sub(r"\s+", " ", line).strip(" .")
        key = slugify(name)
        if not key:
            continue
        record = found.setdefault(key, {
            "name": name,
            "slug": key,
            "pdf_page": page_index + 1,
            "printed_page": printed_page,
            "status": "needs_review",
            "aliases": [],
            "sections": [],
            "itans": [],
            "source": "Dice Ifá — Assim disse Ifá"
        })
        if page_index + 1 < record["pdf_page"]:
            record["pdf_page"] = page_index + 1
            record["printed_page"] = printed_page

records = sorted(found.values(), key=lambda item: (item["pdf_page"], item["name"]))
payload = {
    "source_file": src.name,
    "pdf_pages": len(doc),
    "candidate_count": len(records),
    "validated_odu_count": 0,
    "warning": "Inventário automático. Títulos podem ser variantes, subtítulos ou ruído de diagramação. Não equivale a um catálogo validado dos 256 Odùs.",
    "items": records
}
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"{len(records)} candidatos salvos em {out}. Nenhum registro foi publicado.")
