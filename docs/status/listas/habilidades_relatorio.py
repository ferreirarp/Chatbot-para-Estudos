# Uso (na raiz do repositório): python3 docs/status/listas/habilidades_relatorio.py <ano>
# Lê o relatório pedagógico (.cache/enem/<ano>/microdados/) com pdftotext -layout e liga cada questão às linhas "Habilidade N".
# Para cada ano: lista (ordem, habilidade, página) das linhas "Habilidade N" e os números de questão sozinhos por página.
import subprocess,re,sys
a=int(sys.argv[1]); pdf=f".cache/enem/{a}/microdados/Relatorio_pedagogico_enem_{a}.pdf"
t=subprocess.run(["pdftotext","-layout",pdf,"-"],capture_output=True,text=True).stdout
pags=t.split("\f")
itens=[]
for p,tx in enumerate(pags,1):
    for l in tx.splitlines():
        m=re.match(r"(?i)^\s*habilidades?\s*:?\s*(\d{1,2})\s*($|[–\-—]\s*compet)",l)
        if m: itens.append((p,"H",int(m[1])))
        m=re.fullmatch(r"\s*(\d{1,2})\s*",l)
        if m: itens.append((p,"Q",int(m[1])))
# corta a lista da matriz: começa na 1ª página com Q=1 seguida de H
# 1ª linha H fora da lista da matriz (na lista as linhas H vêm em sequência, sem Q entre elas)
hs=[i for i,(p,k,v) in enumerate(itens) if k=="H"]
h0=next(i for j,i in enumerate(hs) if j+1<len(hs) and (hs[j+1]-i>1) and (j==0 or i-hs[j-1]>1))
ini=max(i for i in range(h0) if itens[i][1]=="Q" and itens[i][2]==1)
q=0; ordem=0; linha=[]
for p,k,v in itens[ini:]:
    if k=="Q" and v==q+1: q=v; linha.append(f"Q{v}(p{p})")
    elif k=="H": ordem+=1; linha.append(f"H{v}")
print(a," ".join(linha))
# monta questão -> habilidades
import json,collections
mp={};cur=0
for x in linha:
    if x.startswith("Q"): cur=int(x[1:x.index("(")]); mp[cur]=[]
    else: mp.setdefault(cur,[]).append(int(x[1:]))
um={q:v[0] for q,v in mp.items() if len(v)==1}
c=collections.Counter(um.values())
print("  questões achadas:",len([q for q in mp if q>0]),"| com 1 habilidade:",len(um),"| sem:",[q for q,v in mp.items() if not v],"| com várias:",{q:v for q,v in mp.items() if len(v)>1},"| fora de 3x:",{h:c.get(h,0) for h in range(1,22) if c.get(h,0)!=3})
json.dump(mp,open(f"docs/status/listas/.mp_{a}.json","w"))
