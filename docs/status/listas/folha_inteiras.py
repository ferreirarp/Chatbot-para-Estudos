# Folha de contato das imagens inteiras de um ano (1998-2008), em duas colunas. Uso (da raiz): python3 docs/status/listas/folha_inteiras.py <ano> <prefixo_saida> [largura]
import sys, glob
from PIL import Image, ImageDraw
ano, saida = sys.argv[1], sys.argv[2]; w = int(sys.argv[3]) if len(sys.argv) > 3 else 440
fs = [f for f in sorted(glob.glob(f"data/enem/{ano}/img/*_Q0*.png")) if "_f" not in f.split("/")[-1] and "_ed" not in f]
cel = []
for f in fs:
    im = Image.open(f).convert("RGB"); im = im.resize((w, int(im.height * w / im.width)))
    c = Image.new("RGB", (w + 16, im.height + 26), "white"); d = ImageDraw.Draw(c)
    d.text((4, 3), f.split("/")[-1], fill="blue"); c.paste(im, (8, 20)); d.rectangle([7, 19, 8 + w, 20 + im.height], outline="red"); cel.append(c)
H = 1900; folhas = []; cols = [[], []]; alt = [0, 0]
def fecha():
    F = Image.new("RGB", (2 * (w + 16), max(alt)), "white")
    for k in (0, 1):
        y = 0
        for x in cols[k]: F.paste(x, (k * (w + 16), y)); y += x.height
    folhas.append(F)
for c in cel:
    k = 0 if alt[0] <= alt[1] else 1
    if alt[k] + c.height > H:
        k = 1 - k
        if alt[k] + c.height > H: fecha(); cols = [[], []]; alt = [0, 0]; k = 0
    cols[k].append(c); alt[k] += c.height
if any(cols): fecha()
for n, F in enumerate(folhas): F.save(f"{saida}_{n:02d}.png")
print(len(folhas), "folhas")
