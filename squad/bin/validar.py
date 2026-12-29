#!/usr/bin/env python3
"""Confere as seções do relatório contra projeto/fatos.csv. Sai com 1 se houver erro."""
import csv, re, sys
from pathlib import Path

raiz = Path(__file__).resolve().parents[2] / "projeto"
erros, avisos, fatos = [], [], {}
with open(raiz / "fatos.csv", encoding="utf-8-sig", newline="") as f:
    for n, linha in enumerate(csv.DictReader(f), 2):
        cod = (linha.get("codigo") or "").strip()
        if not re.fullmatch(r"F-\d{3,}", cod):
            erros.append(f"fatos.csv:{n}: código inválido '{cod}' (use F-001)")
            continue
        if cod in fatos:
            erros.append(f"fatos.csv:{n}: código repetido {cod}")
        fatos[cod] = linha
        if not (linha.get("fonte") or "").strip():
            erros.append(f"fatos.csv:{n}: {cod} sem fonte")

TERMOS = r"\b(carentes?|coitad[oa]s?|menos favorecid[oa]s?|dar voz a)\b"
secoes = sorted((raiz / "secoes").glob("*.md"))
for s in secoes:
    texto = s.read_text(encoding="utf-8")
    for n, linha in enumerate(texto.splitlines(), 1):
        onde = f"{s.name}:{n}"
        cods = re.findall(r"F-\d+", linha)
        for c in cods:
            if c not in fatos:
                erros.append(f"{onde}: {c} não existe em fatos.csv")
            elif (fatos[c].get("tipo") or "").strip().lower() in ("depoimento", "foto") and \
                    (fatos[c].get("consentimento") or "").strip().lower() != "sim":
                erros.append(f"{onde}: {c} sem consentimento registrado")
        for m in re.finditer(TERMOS, linha, re.I):
            erros.append(f"{onde}: termo inadequado '{m.group()}'")
        if "DADO PENDENTE" in linha:
            avisos.append(f"{onde}: dado pendente")
        limpa = re.sub(r"\[.*?\]", "", linha)
        if re.search(r"\d", limpa) and not cods and not linha.startswith("#"):
            avisos.append(f"{onde}: número sem código de fato")
    if "[Sugestão Visual:" not in texto:
        erros.append(f"{s.name}: falta [Sugestão Visual: ...]")

for e in erros: print("ERRO ", e)
for a in avisos: print("AVISO", a)
print(f"{len(secoes)} seção(ões), {len(fatos)} fato(s), {len(erros)} erro(s), {len(avisos)} aviso(s)")
sys.exit(bool(erros))
