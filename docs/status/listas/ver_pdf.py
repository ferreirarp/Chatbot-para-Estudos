"""Salva a imagem da coluna do PDF onde começa a questão N (para conferir à vista).
Uso: python3 docs/status/listas/ver_pdf.py <pdf> <N> <saida.png> [ocorrencia(0/1)] [paginas_extra]"""
import sys, re, pdfplumber
pdf, n, saida = sys.argv[1], int(sys.argv[2]), sys.argv[3]
oc = int(sys.argv[4]) if len(sys.argv) > 4 else 0
with pdfplumber.open(pdf) as p:
    achados = []
    for ip, pg in enumerate(p.pages):
        ws = pg.extract_words()
        for i, w in enumerate(ws[:-1]):
            if re.match(r"(?i)^quest[ãa]o$", w["text"]) and ws[i + 1]["text"].lstrip("0") == str(n):
                achados.append((ip, w))
    ip, w = achados[oc]
    pg = p.pages[ip]
    meio = pg.width / 2
    x0, x1 = (0, meio + 5) if w["x0"] < meio else (meio - 5, pg.width)
    im = pg.crop((x0, max(0, w["top"] - 10), x1, pg.height)).to_image(resolution=110)
    im.save(saida)
    print("página", ip + 1)
