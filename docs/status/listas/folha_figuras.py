"""Monta folhas de contato com figuras do banco final (para conferir cortes à vista).
Uso: python3 docs/status/listas/folha_figuras.py <lista id:indice_do_bloco ...> <prefixo_saida>"""
import json, sys
from PIL import Image, ImageDraw
s = open("data/banco_questoes.js", encoding="utf-8").read(); i = s.index("window.BANCO_QUESTOES = ") + 24
B, _ = json.JSONDecoder().raw_decode(s[i:]); Q = {q["id"]: q for q in B}
itens = sys.argv[1:-1]; pref = sys.argv[-1]
cel = []
for it in itens:
    qid, f = it.rsplit(":", 1)
    b = Q[qid]["blocos"][int(f)]  # índice do bloco (como no checar.py)
    if b["tipo"] != "figura":
        print("não é figura:", it); continue
    im = Image.open(b["imagem"]).convert("RGB")
    im.thumbnail((560, 420))
    c = Image.new("RGB", (580, im.height + 34), "white"); d = ImageDraw.Draw(c)
    d.text((4, 2), f"{qid} f{f}", fill="black")
    c.paste(im, (10, 24)); d.rectangle([9, 23, 10 + im.width, 24 + im.height], outline="red")
    cel.append(c)
for n in range(0, len(cel), 6):
    grupo = cel[n:n + 6]; linhas = [grupo[j:j + 2] for j in range(0, len(grupo), 2)]
    H = sum(max(x.height for x in l) for l in linhas); F = Image.new("RGB", (1160, H), "white"); y = 0
    for l in linhas:
        for j, x in enumerate(l): F.paste(x, (j * 580, y))
        y += max(x.height for x in l)
    F.save(f"{pref}_{n // 6 + 1}.png")
print((len(cel) + 5) // 6, "folhas")
