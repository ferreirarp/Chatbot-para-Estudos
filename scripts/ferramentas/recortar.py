"""Recorta de novo uma figura direto do PDF, entre duas âncoras de texto."""
import sys, re, json; sys.path.insert(0,'scripts')
import pdfplumber
import extrair_prova_regular as X
from comum import CACHE
_cache={}
def doc(ano,ap,dia,cd):
    k=(ano,ap,dia,cd)
    if k not in _cache:
        nome,_=X.arquivos(ano,ap,dia,cd); b=pdfplumber.open(str(CACHE/str(ano)/nome)); X.configurar_geometria(b,ano,ap)
        pdf=X.Documento(b); _cache[k]=(pdf,X.segmentar(pdf))
    return _cache[k]
def recortar(ano,ap,dia,cd,n,ini,fim,saida,ocorr=1,x=None,folga=(3,3),ate_topo=False,ini_base=False):
    pdf,qs=doc(ano,ap,dia,cd)
    q=[q for q in qs if q['numero']==n][ocorr-1]
    ws=[]
    for ip,r in q['pedacos']:
        for w in pdf.pages[ip].crop(r).extract_words(): ws.append((ip,r,w))
    a=next(t for t in ws if re.search(ini,t[2]['text']))
    b=next(t for t in ws if re.search(fim,t[2]['text']) and (t[0],t[2]['top'])>=(a[0],a[2]['top']))
    ip,r,_=a; assert b[0]==ip
    x0,x1=(r[0],r[2]) if x is None else x
    caixa=(x0,(a[2]['bottom'] if ini_base else a[2]['top'])-folga[0],x1,(b[2]['top'] if ate_topo else b[2]['bottom'])+folga[1])
    pdf.pages[ip].crop(caixa).to_image(resolution=200).original.convert('RGB').save(saida,optimize=True)
    return caixa
