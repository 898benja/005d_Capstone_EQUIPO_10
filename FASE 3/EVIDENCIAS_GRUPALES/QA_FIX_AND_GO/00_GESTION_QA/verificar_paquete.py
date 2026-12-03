"""Comprueba recuentos, trazabilidad, rutas y hashes del dossier QA.

Uso: python 00_GESTION_QA/verificar_paquete.py
Dependencias: openpyxl, pypdf.
"""
from __future__ import annotations

import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

import openpyxl
from pypdf import PdfReader


root = Path(__file__).resolve().parents[1]
matrix = openpyxl.load_workbook(root / '01_MATRIZ/Casos_QA_40_Casos.xlsx', read_only=False, data_only=True)['Casos']
rows = {matrix.cell(r, 1).value: r for r in range(7, matrix.max_row + 1)}
states = Counter(matrix.cell(r, 12).value for r in rows.values())
assert len(rows) == 40 and states == {'Aprobado': 36, 'Parcial': 3, 'Apoyo automatizado': 1}, states

with (root / '00_GESTION_QA/Trazabilidad_40_Casos.csv').open(encoding='utf-8-sig', newline='') as stream:
    trace = list(csv.DictReader(stream))
assert len(trace) == 40
for item in trace:
    assert item['Estado'] == matrix.cell(rows[item['ID']], 12).value, item['ID']

checks = [root / 'README.md', root / '00_GESTION_QA/Trazabilidad_40_Casos.csv',
          root / '00_GESTION_QA/Casos_Adicionales_QA_053_060.csv']
pattern = re.compile(r'(?:11_EVIDENCIAS|03_INFORME)/[^;\n\r|]+?\.(?:png|jpg|jpeg|pdf|docx|xlsx|csv|log|json)', re.I)
missing = []
for path in checks:
    missing += [(path.name, rel) for rel in pattern.findall(path.read_text(encoding='utf-8-sig')) if not (root / rel.strip()).is_file()]
for r in rows.values():
    missing += [(matrix.cell(r, 1).value, rel) for rel in pattern.findall(str(matrix.cell(r, 14).value or '')) if not (root / rel.strip()).is_file()]
for path in (root / '00_GESTION_QA/Dossier_Gestion_QA_FIX_AND_GO.pdf', root / '03_INFORME/Informe_QA_40_Casos.pdf'):
    text = '\n'.join(page.extract_text() for page in PdfReader(path).pages)
    missing += [(path.name, rel) for rel in pattern.findall(text) if not (root / rel.strip()).is_file()]

registry = openpyxl.load_workbook(root / '11_EVIDENCIAS/Registro_Evidencias.xlsx', read_only=False, data_only=True)['Evidencias']
bad_hash = []
for r in range(7, registry.max_row + 1):
    rel = registry.cell(r, 3).value
    if not isinstance(rel, str):
        continue
    path = root / rel
    if not path.is_file():
        missing.append(('Registro_Evidencias.xlsx', rel))
        continue
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != registry.cell(r, 5).value:
        bad_hash.append(rel)

print('Casos:', len(rows), dict(states))
print('Rutas faltantes:', len(missing), 'Hashes incorrectos:', len(bad_hash))
if missing:
    print('Faltantes:', missing[:10])
if bad_hash:
    print('Hashes:', bad_hash[:10])
raise SystemExit(1 if missing or bad_hash else 0)
