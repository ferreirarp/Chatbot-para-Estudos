import json,glob,re,sys
from PIL import Image
import numpy as np
ano=sys.argv[1]
E=json.load(open('data/enem/edicoes/edicoes.json'))
def borda(p):
    a=np.asarray(Image.open(p).convert('L'))<128; return a[:2].mean(), a[-2:].mean()
for f in sorted(glob.glob(f'data/enem/{ano}/*_D*_CD*.json')):
    if f.endswith('_textos_base.json'): continue  # textos-base (2025+, 2009-2011) não são lista de questões
    d=json.load(open(f)); qs=d['questoes'] if isinstance(d,dict) else d
    for q in qs:
        if q['id'] in E: continue
        bl=q.get('blocos') or []; t=[b['tipo'] for b in bl]; avisos=[]
        txt=' '.join(b.get('texto','') for b in bl) if bl else q['enunciado']
        alts=' '.join(q['alternativas'].values())
        if re.search(r'\(cid:',txt+alts): avisos.append('cid')
        s=re.findall(r'[∂∆◊ÿ≈«»‰œ]',txt+alts)
        if s: avisos.append('símbolo '+''.join(set(s)))
        for l,a in q['alternativas'].items():
            if re.search(r'[a-zà-ú]\.\s+[a-zà-ú]{3,}',a): avisos.append(f'alt {l} desalinhada?')
        ls=[x for x in (txt if not bl else '\n'.join(b.get('texto','') for b in bl)).split('\n') if x.strip()]
        if any(ls[i]==ls[i-1] and len(ls[i])>8 for i in range(1,len(ls))): avisos.append('linha duplicada')
        if any(t[i]==t[i+1]=='figura' for i in range(len(t)-1)): avisos.append('figuras seguidas')
        for i,b in enumerate(bl):
            if b['tipo']=='figura':
                tp,bt=borda(f'data/enem/{ano}/'+b['imagem'])
                if tp>0.02 or bt>0.02: avisos.append(f'borda f{i}')
            else:
                lns=[x for x in b['texto'].split('\n') if x.strip()]
                cand=([lns[0]] if i>0 and bl[i-1]['tipo']=='figura' else [])+([lns[-1]] if i+1<len(bl) and bl[i+1]['tipo']=='figura' else [])
                for l in cand:
                    toks=l.split(); nums=sum(bool(re.fullmatch(r'[\d.,%°º()–-]+',x)) for x in toks)
                    if (toks and nums/len(toks)>=0.4) or len(l)<20: avisos.append(f'rótulo? "{l[:30]}"')
        if avisos: print(q['id'],'|',' ; '.join(avisos))
