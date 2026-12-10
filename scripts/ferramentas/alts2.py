import sys, json, re; sys.path.insert(0,'scripts/ferramentas'); sys.path.insert(0,'scripts')
from recortar import doc
import estruturar_questoes as es
from PIL import ImageDraw
def alts(ano,ap,dia,cd,n,saida_fmt,ultima_palavra):
    pdf,qs=doc(ano,ap,dia,cd); q=[q for q in qs if q['numero']==n][0]
    out={}
    for ip,r in q['pedacos']:
        pg=pdf.pages[ip]
        ms=[m for m in es._marcadores(pg,r)]
        if not ms: continue
        ws=[w for w in pg.crop(r).extract_words() if w['text']==ultima_palavra and w['top']<min(m['top'] for m in ms)]
        topo=max(w['bottom'] for w in ws)+1 if ws else r[1]
        zonas=es._zonas_alternativas(ms,r,topo,pg)
        for L,(m,z) in zonas.items():
            x0=r[0]; y0,x1,y1=z[1],z[2],z[3]
            im=pg.crop((x0,y0,x1,y1)).to_image(resolution=200).original.convert('RGB')
            s=200/72; d=ImageDraw.Draw(im)
            d.rectangle(((m['x0']-x0)*s-2,(m['top']-y0)*s-2,(m['x1']-x0)*s+2,(m['bottom']-y0)*s+2),fill='white')
            f=saida_fmt.format(L); im.save(f,optimize=True); out[L]=f
    return out
