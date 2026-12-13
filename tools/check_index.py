#!/usr/bin/env python3
"""Valida o índice de labs do README (números únicos, link para aws-lab-NN-slug, status conhecido)."""
import re
import sys
from pathlib import Path

STATUS = {"planejado", "em-andamento", "concluido", "arquivado"}
text = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")
rows = [l for l in text.splitlines() if re.match(r"^\| \d{2} \|", l)]
errs, seen = [], set()
for row in rows:
    cols = [c.strip() for c in row.strip("|").split("|")]
    nn = cols[0]
    if nn in seen:
        errs.append(f"lab {nn} repetido")
    seen.add(nn)
    if not re.search(rf"\(https://github\.com/[\w-]+/aws-lab-{nn}-[a-z0-9-]+\)", cols[1]):
        errs.append(f"lab {nn}: link deve apontar para aws-lab-{nn}-slug")
    if len(cols) < 6 or cols[4] not in STATUS:
        errs.append(f"lab {nn}: status inválido")
print(f"{len(rows)} labs no índice", "OK" if not errs else "ERRO")
for e in errs:
    print(" -", e)
sys.exit(1 if errs or not rows else 0)
