"""Confere as transcrições de imagem das propostas de redação com OCR (tesseract por).
Uso: python3 docs/status/listas/ocr_redacao.py ano_ini ano_fim
Mostra, por texto transcrito: palavras da transcrição que o OCR não viu (possível erro) e a taxa de acerto."""
import json, glob, subprocess, sys
sys.path.insert(0, "docs/status/listas"); sys.path.insert(0, "scripts")
from comparar_pdf import tokens
a0, a1 = int(sys.argv[1]), int(sys.argv[2])
for f in sorted(glob.glob("data/redacao/propostas/*.json")):
    d = json.load(open(f, encoding="utf-8"))
    if not (a0 <= d["ano"] <= a1): continue
    for t in d["textos_motivadores"]:
        if not t.get("transcrito_da_imagem") or not t.get("imagem"): continue
        ocr = subprocess.run(["tesseract", t["imagem"], "-", "-l", "por", "--psm", "11"], capture_output=True, text=True).stdout
        o = set(tokens(ocr)); oc = "".join(tokens(ocr))
        tr = [x for x in dict.fromkeys(tokens(" ".join(t.get("texto") or []))) if len(x) >= 4]
        nao = [x for x in tr if x not in o and x not in oc]
        taxa = 1 - len(nao) / max(1, len(tr))
        print(f"{d['id']} {t['numero']}\t{taxa:.0%}\t{' '.join(nao)[:250]}")
