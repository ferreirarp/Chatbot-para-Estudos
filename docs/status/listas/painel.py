"""Painel PDF (esq.) x figuras extraídas (dir.) por questão, para conferir recortes à vista.
Uso (da raiz): python3 docs/status/listas/painel.py [pasta_saida/] <id> [<id> ...]"""
import sys, re, os, pdfplumber
from PIL import Image, ImageDraw
sys.path.insert(0,"docs/status/listas"); from editar import origem
SC=sys.argv.pop(1) if len(sys.argv)>1 and sys.argv[1].endswith("/") else "/tmp/painel/"; os.makedirs(SC,exist_ok=True)
PDFS={}
def separar_cab(ws):
    """2007: o PDF traz "Questão11" numa palavra só; separa em "Questão" + "11"."""
    out = []
    for w in ws:
        m = re.fullmatch(r"(?i)(quest[ãa]o)(\d{1,3})", w["text"])
        if m:
            out += [dict(w, text=m.group(1)), dict(w, text=m.group(2), x0=w["x0"] + 1)]
        else:
            out.append(w)
    # 2007: o número do cabeçalho fica 2 pt acima de "Questão"; alinha para a ordem de leitura
    for c in [w for w in out if re.fullmatch(r"(?i)quest[ãa]o", w["text"])]:
        for w in out:
            if re.fullmatch(r"\d{1,3}", w["text"]) and 0 < w["x0"] - c["x1"] < 30 and abs(w["top"] - c["top"]) < 5:
                w["top"] = c["top"]
    return out

def recorte_pdf(pdf, n):
    p=PDFS.setdefault(pdf,pdfplumber.open(pdf))
    for ip,pg in enumerate(p.pages):
        ws=separar_cab(pg.extract_words())
        for i,w in enumerate(ws[:-1]):
            if re.match(r"(?i)^quest[ãa]o$",w["text"]) and ws[i+1]["text"].lstrip("0")==str(n):
                meio=pg.width/2; fim=pg.height-40
                for w2 in ws:
                    if re.match(r"(?i)^quest[ãa]o$",w2["text"]) and w2["top"]>w["top"]+5 and ((w2["x0"]<meio)==(w["x0"]<meio)): fim=min(fim,w2["top"]-4)
                x0,x1=(0,meio+5) if w["x0"]<meio else (meio-5,pg.width)
                return pg.crop((x0,max(0,w["top"]-8),x1,fim)).to_image(resolution=110).original.convert("RGB")
    return recorte_sem_palavra(p, n)

def recorte_sem_palavra(p, n):
    """2004-2005: sem a palavra "Questão"; cada questão abre com o número (2005: "4"; 2004: "4.") em letra
    grande (tamanho >= 12), coluna única. A capa (página 1) fica de fora. Recorta do número até o próximo."""
    for ip, pg in enumerate(p.pages):
        if ip == 0:
            continue
        cabs=[w for w in pg.extract_words(extra_attrs=["size"])
              if re.fullmatch(r"\d{1,2}\.?", w["text"]) and w["size"] >= 12 and w["top"] < pg.height-60]
        for w in cabs:
            if int(w["text"].rstrip("."))==n:
                fim=min([c["top"]-4 for c in cabs if c["top"]>w["top"]+5]+[pg.height-40])
                return pg.crop((0,max(0,w["top"]-8),pg.width,fim)).to_image(resolution=90).original.convert("RGB")
for qid in sys.argv[1:]:
    q=origem(qid); ano=qid[:4]; url=q["fonte"]["prova"].rsplit("/",1)[1]
    esq=recorte_pdf(f".cache/enem/{ano}/{url}", int(qid.split("-")[4][1:4]))
    if esq is None: print("sem recorte do PDF:",qid); continue
    figs=[(f"bloco{i}",b["imagem"]) for i,b in enumerate(q.get("blocos") or []) if b.get("tipo")=="figura"]
    if q.get("imagem") and not q.get("blocos"): figs.insert(0,("imagem inteira",q["imagem"]))  # 1998-2008: a página mostra a imagem inteira
    figs+=[(f"alt {k}",v) for k,v in (q.get("alternativas_imagem") or {}).items()]
    ims=[]
    for r,p in figs:
        im=Image.open(f"data/enem/{ano}/{p}").convert("RGB"); im.thumbnail((620,900)); ims.append((r,im))
    W=esq.width+20+max([i.width for _,i in ims]+[100]); H=max(esq.height, sum(i.height+22 for _,i in ims))
    can=Image.new("RGB",(W,H),"white"); can.paste(esq,(0,0)); d=ImageDraw.Draw(can); y=0; x=esq.width+20
    d.line([(esq.width+10,0),(esq.width+10,H)],fill="red",width=2)
    for r,im in ims:
        d.text((x,y),r,fill="red"); y+=14; can.paste(im,(x,y)); d.rectangle([x-1,y-1,x+im.width,y+im.height],outline="blue"); y+=im.height+8
    can.save(SC+qid.split("-",2)[2]+".png")
