#!/usr/bin/env python3
"""Gera inventário preliminar de cabeçalhos por página; não publica nem transcreve o livro."""
import fitz,re,json,sys
from pathlib import Path
src=Path(sys.argv[1] if len(sys.argv)>1 else 'edoc.site_tratado-dos-256-odus-de-ifa-brasil.pdf')
out=Path(sys.argv[2] if len(sys.argv)>2 else 'data/book-inventory.json')
doc=fitz.open(src);ignore=('REZA','REZAS','ITAN','EBÓ','CÂNTICO','TRABALHO','SEGREDO','PARTE','AXÉ','BANHO','COMO ','PARA ','OFERTA','OFERENDA','LAVAGEM','PATUÁ','DESPACHO','ORIKI','ORIXÁ','BIBLIOGRAFIA','SEGURANÇA','EXÚ ')
rows=[]
for i,page in enumerate(doc):
 if i<3 or i>619:continue
 for line in [x.strip() for x in page.get_text().splitlines() if x.strip()]:
  if not 3<=len(line)<=34 or not re.fullmatch(r'[A-ZÁÉÍÓÚÂÊÔÃÕÇ][A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9 -]*',line):continue
  if any(x in line for x in ignore) or re.fullmatch(r'[I ]+',line):continue
  rows.append({'candidate':line,'pdf_page':i+1,'printed_page':i-2,'review_status':'needs_human_review'})
merged={}
for row in rows:
 key=row['candidate']
 if key not in merged:merged[key]={**row,'occurrences':[]}
 merged[key]['occurrences'].append({'pdf_page':row['pdf_page'],'printed_page':row['printed_page']})
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps({'source_file':src.name,'pdf_pages':len(doc),'generated_records':len(merged),'warning':'Inventário automático de candidatos; não equivale a catálogo validado dos 256 Odùs. Revisão editorial obrigatória.','items':list(merged.values())},ensure_ascii=False,indent=2),encoding='utf-8')
print(f'{len(merged)} candidatos salvos em {out}; revisar antes de publicar.')