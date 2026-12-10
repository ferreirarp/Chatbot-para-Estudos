# Mostra a questão: imagem original à esquerda, figuras dos blocos à direita; imprime os textos
import sys,json
from PIL import Image
ano,prova=sys.argv[1],sys.argv[2]
qs={str(q['numero'])+('-'+q['lingua_estrangeira'] if q.get('lingua_estrangeira') else ''):q for q in json.load(open(f'data/enem/{ano}/{prova}.json'))}
for n in sys.argv[3:]:
    q=qs[n]; base=f'data/enem/{ano}/'
    ims=[Image.open(base+q['imagem']).convert('RGB')] if q.get('imagem') else []
    figs=[Image.open(base+b['imagem']).convert('RGB') for b in q.get('blocos') or [] if b['tipo']=='figura']
    figs+=[Image.open(base+p).convert('RGB') for p in (q.get('alternativas_imagem') or {}).values()]
    H=max([i.height for i in ims]+[sum(f.height+6 for f in figs)]); W=sum(i.width for i in ims)+max([f.width for f in figs]+[0])+20
    o=Image.new('RGB',(W,H),'gray'); x=0
    for i in ims: o.paste(i,(0,0)); x=i.width+20
    y=0
    for f in figs: o.paste(f,(x,y)); y+=f.height+6
    s=min(1,1800/W); o=o.resize((int(W*s),int(H*s)))
    import os; os.makedirs('/tmp/ver_questoes', exist_ok=True); o.save(f'/tmp/ver_questoes/{prova}_{n}.png')
    print('=====',n,'gab',q['gabarito'])
    for b in q.get('blocos') or []: print('['+b['tipo']+']', b.get('texto',b.get('imagem')))
    if not q.get('blocos'): print(q['enunciado'])
    print('ALTS',json.dumps(q['alternativas'],ensure_ascii=False))
