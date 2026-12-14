"""Folha visual antes|depois das imagens que mudaram.
uso: folha.py <antes/enem> <depois/enem> <saida.png> id1 id2 ...   (ou ids de um arquivo com @arq)"""
import json, sys, hashlib
from pathlib import Path
from PIL import Image, ImageDraw
A, D, out = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
ids = sys.argv[4:]
if ids and ids[0].startswith("@"): ids = Path(ids[0][1:]).read_text().split()
def carrega(raiz):
    m = {}
    for f in raiz.glob("*/*_D?_CD*.json"):
        if "textos_base" in f.name: continue
        for q in json.loads(f.read_text()): m[q["id"]] = (q, f.parent)
    return m
MA, MD = carrega(A), carrega(D)
def imgs(q, base):
    r = [b["imagem"] for b in q.get("blocos") or [] if b["tipo"] == "figura"]
    r += list((q.get("alternativas_imagem") or {}).values())
    return [base / p for p in r]
linhas = []
for i in ids:
    (qa, ba), (qd, bd) = MA[i], MD[i]
    la, ld = imgs(qa, ba), imgs(qd, bd)
    h = lambda p: hashlib.md5(p.read_bytes()).hexdigest() if p.exists() else None
    ha, hd = [h(p) for p in la], [h(p) for p in ld]
    sa = [p for p, x in zip(la, ha) if x not in hd]
    sd = [p for p, x in zip(ld, hd) if x not in ha]
    if sa or sd: linhas.append((i, sa, sd))
ESC = 0.6
def abre(p):
    im = Image.open(p).convert("RGB"); return im.resize((int(im.width * ESC), int(im.height * ESC)))
blocos = []
for i, sa, sd in linhas:
    ia, idd = [abre(p) for p in sa], [abre(p) for p in sd]
    h = max([sum(x.height + 4 for x in ia), sum(x.height + 4 for x in idd), 14])
    w1 = max([x.width for x in ia] + [10]); w2 = max([x.width for x in idd] + [10])
    blocos.append((i, ia, idd, w1, w2, h + 16))
W = max([b[3] + b[4] + 30 for b in blocos] + [200]); H = sum(b[5] for b in blocos) + 4
c = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(c); y = 0
for i, ia, idd, w1, w2, h in blocos:
    d.text((2, y), i + "   (esq.: antes | dir.: depois)", fill="red"); yy = y + 14
    for x in ia: c.paste(x, (0, yy)); d.rectangle([0, yy, x.width - 1, yy + x.height - 1], outline="blue"); yy += x.height + 4
    yy = y + 14
    for x in idd: c.paste(x, (w1 + 20, yy)); d.rectangle([w1 + 20, yy, w1 + 19 + x.width, yy + x.height - 1], outline="green"); yy += x.height + 4
    d.line([0, y + h - 2, W, y + h - 2], fill="gray"); y += h
c.save(out); print(c.size, len(blocos), "questões com imagem diferente")
