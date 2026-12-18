"""Filtra as "faltas" de questões com figura: lê as figuras com OCR (tesseract, português)
e descarta o trecho que falta quando metade ou mais das palavras dele está na figura.
Uso: python3 docs/status/listas/ocr_figuras.py > ocr_figuras_restantes.tsv"""
import csv, json, os, subprocess, sys
sys.path.insert(0, "docs/status/listas"); sys.path.insert(0, "scripts")
import comparar_pdf as C

B, TB = C.carregar_banco(); Q = {q["id"]: q for q in B}
linhas = list(csv.reader(open("docs/status/listas/comparar_pdf_2016_2026.tsv", encoding="utf-8"), delimiter="\t"))[1:]
print("id\tfalta_que_nao_esta_na_figura")
for l in linhas:
    if len(l) < 6 or l[1] != "fig" or not l[5]:
        continue
    q = Q[l[0]]
    imgs = [b["imagem"] for b in (q.get("blocos") or []) if b.get("tipo") == "figura"]
    imgs += list((q.get("alternativas_imagem") or {}).values())
    ocr = ""
    for im in imgs:
        if im and os.path.exists(im):
            # --psm 11: texto esparso (rótulos soltos de gráfico e mapa)
            r = subprocess.run(["tesseract", im, "-", "-l", "por", "--psm", "11"], capture_output=True, text=True)
            ocr += " " + r.stdout
    ok = set(C.tokens(ocr)) | set(C.tokens(C.texto_final(q, TB)))
    restam = []
    for run in l[5].split(" || "):
        ts = [t for t in C.tokens(run) if len(t) >= 3 and not t.isdigit()]
        if ts and sum(t in ok for t in ts) / len(ts) < 0.5:
            restam.append(run)
    if restam:
        print(f"{l[0]}\t{' || '.join(restam)[:400]}")
