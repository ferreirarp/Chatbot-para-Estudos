"""Painel PDF (esq.) x figuras extraídas (dir.) por questão, para conferir recortes à vista.
Uso (da raiz): python3 docs/status/listas/painel.py [pasta_saida/] <id> [<id> ...]"""
import sys, re, os, pdfplumber
from PIL import Image, ImageDraw
sys.path.insert(0,"docs/status/listas"); from editar import origem
SC=sys.argv.pop(1) if len(sys.argv)>1 and sys.argv[1].endswith("/") else "/tmp/painel/"; os.makedirs(SC,exist_ok=True)
PDFS={}
def recorte_pdf(pdf, n):
    p=PDFS.setdefault(pdf,pdfplumber.open(pdf))
    for ip,pg in enumerate(p.pages):
        ws=pg.extract_words()
        for i,w in enumerate(ws[:-1]):
            if re.match(r"(?i)^quest[ãa]o$",w["text"]) and ws[i+1]["text"].lstrip("0")==str(n):
                meio=pg.width/2; fim=pg.height-40
                for w2 in ws:
                    if re.match(r"(?i)^quest[ãa]o$",w2["text"]) and w2["top"]>w["top"]+5 and ((w2["x0"]<meio)==(w["x0"]<meio)): fim=min(fim,w2["top"]-4)
                x0,x1=(0,meio+5) if w["x0"]<meio else (meio-5,pg.width)
                return pg.crop((x0,max(0,w["top"]-8),x1,fim)).to_image(resolution=110).original.convert("RGB")
for qid in sys.argv[1:]:
    q=origem(qid); ano=qid[:4]; url=q["fonte"]["prova"].rsplit("/",1)[1]
    esq=recorte_pdf(f".cache/enem/{ano}/{url}", int(qid.split("-")[4][1:4]))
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
