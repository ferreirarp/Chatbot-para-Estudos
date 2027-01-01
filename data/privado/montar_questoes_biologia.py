"""Monta as 4 coleções privadas a partir do PDF questoes-biologia.pdf (compilação da Roberta, 28/12/2026).

Uso (na raiz do repositório):  python3 data/privado/montar_questoes_biologia.py CAMINHO/questoes-biologia.pdf
Depois:                        python3 scripts/gerar_banco.py   (grava data/banco_privado.js)

O que faz, em ordem:
  1. ler()     lê cada linha e cada figura do PDF, com a posição na página;
  2. juntar()  une as linhas em parágrafos;
  3. montar()  corta os parágrafos em questões. O começo de cada questão está em
               data/privado/fontes/questoes-biologia_inicios.txt (lista conferida à mão):
               página|começo do texto|origem [=gabarito] [@aberta] [@cabN]
  4. grava data/privado/proprias/*.json e as figuras em data/privado/img/questoes-biologia/.

Para corrigir um gabarito: acrescente ou troque o "=X" na lista de inícios e rode de novo.
Respostas que o PDF não traz: data/privado/fontes/questoes-biologia_gabaritos.json (ver aplicar_gabaritos.py).
"""
import json, re, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path
import pdfplumber
from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
PRIV = RAIZ / "data" / "privado"
IMG = PRIV / "img" / "questoes-biologia"
DPI = 200

# ---------------------------------------------------------------- leitura do PDF
SUB=str.maketrans('0123456789+-–−','₀₁₂₃₄₅₆₇₈₉₊₋₋₋');SOB=str.maketrans('0123456789+-–−on','⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁻ºⁿ')
def ler(caminho):
    itens=[]
    with pdfplumber.open(caminho) as pdf:
        for n,pg in enumerate(pdf.pages,1):
            amar=[r for r in pg.rects if r.get('non_stroking_color') and len(r['non_stroking_color'])==3 and r['non_stroking_color'][0]>.95 and r['non_stroking_color'][1]>.95 and r['non_stroking_color'][2]<.6]
            cs=pg.dedupe_chars().chars
            # espaço desenhado em cima da letra seguinte = hífen invisível de quebra; não separa a palavra
            letras={(round(c['x0']*2),round(c['bottom'])) for c in cs if c['text'].strip() and c['text']!='\xad'}
            cs=[c for c in cs if not(c['text']==' ' and any((round(c['x0']*2)+d,round(c['bottom'])+e) in letras for d in (-1,0,1) for e in (-1,0,1)))]
            peq=[c for c in cs if 8.6<c['size']<8.8 and c['text'].strip()]
            gr=[]
            for c in sorted((c for c in cs if not 8.6<c['size']<8.8),key=lambda c:c['bottom']):
                if gr and abs(gr[-1][0]['bottom']-c['bottom'])<3: gr[-1].append(c)
                else: gr.append([c])
            gr=[g for g in gr if any(c['text'].strip() for c in g)]
            for c in peq:  # índice (abaixo da linha) ou expoente (acima)
                g=min(gr,key=lambda g:abs((g[0]['bottom']+g[0]['top'])/2-(c['top']+c['bottom'])/2))
                sub=(c['top']+c['bottom'])/2>(g[0]['bottom']+g[0]['top'])/2
                g.append(dict(c,text=c['text'].translate(SUB if sub else SOB),tam0=1))
                if c['text'].translate(SUB if sub else SOB)==c['text']: print('sem par:',n,c['text'],sub)
            for g in gr:
                base=[c for c in g if not c.get('tam0') and c['text'].strip()]; g.sort(key=lambda c:c['x0'])
                t='';x=None
                for c in g:
                    if c['text']=='\xad': x=c['x1']; continue  # hífen invisível: não vira espaço
                    if x is not None and c['x0']-x>2 and not t.endswith(' ') and c['text']!=' ' and not c.get('tam0'): t+=' '
                    t+=c['text']; x=c['x1']
                t=re.sub(r' +',' ',t).strip()
                tam=Counter(round(c['size'],1) for c in base).most_common(1)[0][0]
                bold=sum('emi' in c['fontname'] or 'Bold' in c['fontname'] for c in base)>.8*len(base)
                top=min(c['top'] for c in base);bot=max(c['bottom'] for c in base);x0=min(c['x0'] for c in base);x1=max(c['x1'] for c in base)
                am=any(r['x0']<x1 and r['x1']>x0 and r['top']<bot-3 and r['bottom']>top+3 for r in amar)
                w1=0
                for c in g:
                    if c['text'] in (' ',''): 
                        if w1: break
                        continue
                    w1=c['x1']-x0
                itens.append(dict(p=n,top=top,bot=bot,x0=x0,x1=x1,t=t,tam=tam,b=bold,am=am,w1=w1))
            for im in pg.images:
                if im['width']>25 and im['height']>20:
                    itens.append(dict(p=n,top=im['top'],bot=im['bottom'],x0=im['x0'],x1=im['x1'],fig=1))
    itens.sort(key=lambda i:(i['p'],i['top'],i['x0']))
    # tira figura repetida (máscara de transparência) na mesma posição
    out=[]
    for i in itens:
        if i.get('fig') and any(o.get('fig') and o['p']==i['p'] and abs(o['top']-i['top'])<3 and abs(o['x0']-i['x0'])<3 for o in out[-6:]): continue
        out.append(i)
    return out

DIR=544.5  # margem direita da página
MARCA=re.compile(r'\(?[a-eA-E][).] ?|[IVX]+\s*[.–)-]|\d+[.)]|\(\s*\)|\(\d+\)|[-*•] |Proposta \d|Fonte')
def juntar(L,log=None):
    P=[];ant=None;pend=None
    for l in L:
        if 'fig' in l:
            P.append(dict(l,fig=1)); ant=None; continue
        t=l['t'].strip(' '); modo='novo'
        if ant is not None and ant['tam']==l['tam']:
            cabe = ant['x1']+l['w1']+4 < DIR       # a palavra seguinte caberia: a quebra é proposital
            fim = re.search(r'[.:?!;]["”)]?$',ant['t'])
            if l['p']==ant['p']:
                g=l['top']-ant['top']
                if g<16.3: modo='quebra' if cabe else 'junta'
                elif g<19 and not cabe and not fim and not MARCA.match(t): modo='junta'; log is not None and log.append(('gap',l['p'],ant['t'][-40:],t[:40]))
            elif not cabe and not MARCA.match(t):
                modo='junta' if not fim else 'novo'
                if log is not None: log.append(('pag '+modo,l['p'],ant['t'][-50:],t[:50]))
            elif not re.match(r'\(?[a-eA-E][).]|\d+\.',t) and log is not None: log.append(('PAG novo cabe=%s'%cabe,l['p'],ant['t'][-50:],t[:50]))
        if re.match(r'\(?[a-eA-E][).] ',t): modo='novo'
        if modo=='novo': P.append(dict(p=l['p'],t=t,ls=[l],b=l['b'],tam=l['tam'],am=l['am'],x0=l['x0'],top=l['top'],bot=l['bot']))
        else:
            q=P[-1]; q['t']+=('\n' if modo=='quebra' else '' if re.search(r'\w-$',q['t']) else ' ')+t; q['ls'].append(l); q['am']|=l['am']; q['pf']=l['p']; q['bot']=l['bot']
        ant=l
    return P

# ---------------------------------------------------------------- dados conferidos à mão
AREA = "Ciências da Natureza e suas Tecnologias"
COLECOES = {
    "P1": ("Banco geral de Biologia", "Biologia"),
    "P2": ("Doenças parasitárias e microrganismos (Anglo 2019)", "Biologia"),
    "P3": ("Evolução e genética", "Biologia"),
    "P4": ("Matéria, massa e volume (Notion 2023)", "Química"),
}
# Gabarito impresso no fim da parte 2, na ordem das questões 1 a 33
GAB_P2 = "CECEDDCCCDDDDCBBAEEBCDEECEDBACADD"
# Resposta das questões abertas em que o PDF marca a resposta em amarelo
RESPOSTAS = {"(UEPG)": "Soma: 19 (01 + 02 + 16).", "6. (UFPB) Um professor": "I, II, III e IV."}
# Trocas de texto antes de separar as alternativas: só letras/numeração repetidas ou trocadas no PDF
TROCAS = {
    "15. (UESC)": [("a) A reciclagem", "c) A reciclagem"), ("b) O nitrato fixado", "d) O nitrato fixado"), ("c) Consumidores", "e) Consumidores")],
    "12. (UFMT)": [("A. As áreas", "I. As áreas"), ("A. Da chuva", "II. Da chuva")],
    "f) (UFJF)": [("g) ", "a) "), ("h) ", "b) "), ("i) ", "c) "), ("j) ", "d) "), ("k) ", "e) ")],
    "7.UFMG": [(" a) a estação", "\n\na) a estação"), (" b) o processo", "\n\nb) o processo"), (" c) os grilos", "\n\nc) os grilos"), (" d) os grilos", "\n\nd) os grilos")],
    "(Mackenzie-SP) Numa": [("A) 0,3. D) 0,09.", "A) 0,3."), ("B) 0,12. E) 0,7.", "B) 0,12."), ("C) 0,16.", "C) 0,16.\n\nD) 0,09.\n\nE) 0,7.")],
    "U. E. Maringá": [(f" {n}) ", f"\n{n}) ") for n in ("02", "04", "08", "16", "32")],
    "26.(PUC-SP)": [("ecológicas Ao longo", "ecológicas\n\nAo longo")],
    "20. (UFOP)": [("semelhantes: I - aparelho", "semelhantes:\n\n@T I - aparelho")],
}
# Alternativas que são desenhos: a figura fica no enunciado
SO_FIGURA = {"11. No Ecossistema": 5, "5. (Enem) Um agricultor": 5, "XXVI. (Mackenzie": 5}
# Continuação de frase que o PDF partiu em dois parágrafos (lista conferida à mão)
CONTINUA = ("Marrakesh nem", "seres humanos modernos. Mas", "claramente humanos. Com", "hora do almoço", "mutação reorganiza", "origem a vários grupos",
            "ao fruto.", "respectivamente:", "pertencem a um ramo", "verdadeiras e F nas", "apresentam")
FONTE = re.compile(r"\(?(Dispon[ií]vel|Adaptad|Acesso|Fonte|FONTE|http|www\.|Folha de|Extra[ií]do|Paulo Roberto Soares)|^[A-ZÇÃÉ]{3,}, [A-Z]\. ?[A-Z]?|^MINISTÉRIO DA|^GILBSON|^CRESTA|^AMABIS|^TOWNSEND|^\(SIMONI|^SANDES|^Nanotubos de carbono inc|^Vírus: guerra|^Virologia, cap|^Figura disponível|^\(MARGULIS")
OPC = re.compile(r"\(?([a-eA-E])[).]\s*(?=\S)")


def limpar(t):
    t = t.replace("\xa0", " ").replace("ﬂ", "fl").replace("ﬁ", "fi")
    # "____" é lacuna; a página leria "__" como itálico, então vai um caractere invisível entre os traços
    t = re.sub(r"_{2,}", lambda m: "\u200b".join(m[0]), t)
    return "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in t.split("\n"))


def sem_rotulo(t, origem):
    """Tira do começo o número da lista e o nome da prova (que voltam padronizados); devolve (número, resto)."""
    m = re.match(r"\s*(\d{1,2}\s?[.)]|[XVI]+\.|[ef]\)|\.)\s*", t)
    num = None
    if m:
        num = m[1].strip(".) ") or None; t = t[m.end():]
    if origem != "-":
        t = re.sub(r"^(\[?\(?[^()\[\]]{2,32}[)\]]|U\. E\. Maringá-PR|PUC - RJ|UFMG)\s*[–-]?\s*(\((?=[^)]*$))?", "", t, count=1)
    return num, t.strip()


def separar(pars, ini=1):
    """Acha a última sequência de alternativas A, B, C...; devolve (início, {letra: texto}, resto)."""
    itens = []
    for i, p in enumerate(pars):
        t = p.get("t", "")
        m = OPC.match(t) if i >= ini and p.get("tam", 10) > 9 else None
        if not m: itens.append((i, None, t, p)); continue
        L = m[1].upper(); resto = t[m.end():]
        while True:  # várias alternativas na mesma linha: "a) I b) I e IV c) II e III"
            prox = chr(ord(L) + 1)
            k = re.search(rf"\s{prox.lower()}\)\s*(?=\S)", resto) if prox <= "E" else None
            if not k: break
            itens.append((i, L, resto[:k.start()], p)); resto = resto[k.end():]; L = prox
        itens.append((i, L, resto, p))
    seqs = []; atual = None
    for i, L, t, p in itens:
        if L == "A": atual = [i, {"A": t}, []]; seqs.append(atual)
        elif L and atual and L == chr(ord(max(atual[1])) + 1): atual[1][L] = t
        elif atual and L is None:
            if p.get("fig") or p.get("tam", 10) < 9 or t.strip() in (".", "") or t.startswith("Gabarito"): continue
            atual[2].append(t); atual[1][max(atual[1])] += "\n" + t
    seqs = [s for s in seqs if len(s[1]) >= 2]
    return seqs[-1] if seqs else None


def montar(pdf):
    P = juntar(ler(pdf))
    norm = lambda s: re.sub(r"\s+", " ", s.replace("\xa0", " ")).strip()
    regs = []; parte = secao = None; pos = 0
    for l in (PRIV / "fontes" / "questoes-biologia_inicios.txt").read_text(encoding="utf-8").splitlines():
        if re.match(r"P\d ", l): parte, col = l.split(); continue
        if l.startswith("="): secao = l[1:]; continue
        pg, anc, resto = l.split("|"); pg = int(pg)
        while not (P[pos]["p"] == pg and (P[pos].get("fig") if anc == "FIGURA" else norm(P[pos].get("t", "")).startswith(anc))): pos += 1
        regs.append(dict(parte=parte, col=col, secao=secao, i=pos, anc=anc, resto=resto))
    cols = {}; paginas = {}; relatorio = []
    for r, s in zip(regs, regs[1:] + [dict(i=len(P))]):
        if r["resto"] in ("PULA", "FIM"): continue
        pars = [dict(p) for p in P[r["i"]:s["i"]] if p.get("fig") or p["tam"] < 12]
        flags = re.findall(r"@\w+", r["resto"]); g = re.search(r"=([A-E])", r["resto"])
        origem = re.sub(r"\s*(@\w+|=[A-E])", "", r["resto"]).strip()
        titulo, disc = COLECOES[r["parte"]]
        c = cols.setdefault(r["parte"], dict(colecao=r["col"], titulo=titulo, fonte=dict(arquivo="questoes-biologia.pdf", parte=int(r["parte"][1])),
                                             area=AREA, disciplina=disc, estilo="compilação", textos={}, questoes=[]))
        if origem == "TEXTO":
            c["textos"]["lagoa-azul"] = dict(titulo="", blocos=[dict(tipo="texto", texto=limpar(p["t"]), **({"estilo": "titulo"} if p["t"].startswith("LAGOA") else {})) for p in pars[1:]])
            continue
        n = len(c["questoes"]) + 1
        for f in flags:
            if f.startswith("@cab"): pars = pars[int(f[4:]):]
        aberta = "@aberta" in flags
        # trocas conferidas
        k = next((k for k in TROCAS if any(p.get("t", "").startswith(k) for p in pars)), None)
        if k:
            novos = []
            for p in pars:
                if p.get("fig"): novos.append(p); continue
                t = p["t"].replace("\xa0", " ")
                for de, para in TROCAS[k]:
                    if t.startswith(de) or (de[0] == " " and de in t) or len(de) > 12 and de in t: t = t.replace(de, para, 1); 
                    if t.startswith(para) and len(para) == 3: break
                novos += [dict(p, t=x) for x in t.split("\n\n")]
            pars = novos
        if r["parte"] == "P4" and not aberta:  # "( ) texto" vira A, B, C... na ordem
            j = 0
            for p in pars:
                if p.get("t", "").startswith("( )"): p["t"] = f"{'abcde'[j]}) " + p["t"][3:].strip(); j += 1
        alts = {}; corte = len(pars); extra = []
        if not aberta:
            fig = next((v for kk, v in SO_FIGURA.items() if any(p.get("t", "").startswith(kk) for p in pars)), None)
            if fig: alts = {L: f"Opção {L} da figura." for L in "ABCDE"[:fig]}
            else:
                s0 = separar(pars, 1)
                if s0: corte, alts, extra = s0
                else: relatorio.append(f"{r['parte']} Q{n}: SEM ALTERNATIVAS {r['anc']}")
        primeiro = next(i for i, p in enumerate(pars) if not p.get("fig"))
        numero, resto = sem_rotulo(limpar(pars[primeiro]["t"]), origem)
        if not resto and primeiro + 1 < corte and not pars[primeiro + 1].get("fig"):  # só o nome da prova na linha
            pars.pop(primeiro); corte -= 1; resto = limpar(pars[primeiro]["t"])
        pars[primeiro]["t"] = ((f"({origem}) " if origem != "-" else "") + resto).strip()
        blocos = []; nfig = 0
        for p in pars[:corte]:
            if p.get("fig"):
                if p["p"] not in paginas:
                    with tempfile.TemporaryDirectory() as d:
                        subprocess.run(["pdftoppm", "-r", str(DPI), "-f", str(p["p"]), "-l", str(p["p"]), "-png", pdf, d + "/p"], check=True)
                        paginas[p["p"]] = Image.open(next(Path(d).glob("*.png"))).convert("RGB")
                nfig += 1; e = DPI / 72; nome = f"{r['col']}_q{n:03d}_{nfig}.png"
                paginas[p["p"]].crop([round(v * e) for v in (p["x0"], p["top"], p["x1"], p["bot"])]).quantize(128).save(IMG / nome, optimize=True)
                blocos.append(dict(tipo="figura", imagem=f"data/privado/img/questoes-biologia/{nome}", dpi=DPI)); continue
            if p["tam"] < 9 or p["t"].strip() in (".", "") or re.match(r"Soma:\s*_", p["t"]) : continue
            t = limpar(p["t"]) if not p["t"].startswith("@T") else p["t"]
            if t.startswith("@T"):  # duas colunas da questão da UFOP
                t = re.sub(r"\s+", " ", t[3:]); pares = re.findall(r"([IV]+ - .+?) ([a-f] - .+?)(?= [IV]+ - |$)", t)
                blocos.append(dict(tipo="texto", estilo="tabela", texto="Pluricelular | Unicelular\n" + "\n".join(" | ".join(x) for x in pares))); continue
            if blocos and blocos[-1]["tipo"] == "texto" and (t.startswith(CONTINUA[:-1]) or t == CONTINUA[-1]):
                blocos[-1]["texto"] += " " + t; continue
            b = dict(tipo="texto", texto=t)
            if FONTE.match(t) and len(t) < 420: b["estilo"] = "fonte"
            blocos.append(b)
        if r["anc"].startswith("11. No Ecossistema"):  # o PDF só rotula b) a e); as 2 primeiras figuras são a opção a)
            blocos.insert(next(i for i, b in enumerate(blocos) if b["tipo"] == "figura"), dict(tipo="texto", texto="a)"))
        gab = g[1] if g else GAB_P2[n - 1] if r["parte"] == "P2" else None
        q = dict(numero=n, tipo="aberta" if aberta else "multipla", serie=None, texto_base="lagoa-azul" if r["anc"].startswith(("XXIX.", "XXX.")) else None,
                 enunciado="\n".join(b["texto"] for b in blocos if b["tipo"] == "texto"), blocos=blocos,
                 alternativas={L: re.sub(r"^\( \) ?", "", limpar(t)) for L, t in alts.items()}, gabarito=gab, habilidade=None, objeto=r["secao"],
                 origem=None if origem == "-" else origem, numero_no_pdf=numero, pagina_no_pdf=pars[0]["p"],
                 gabarito_origem=None if not gab else {"P2": "lista no fim da parte 2", "P4": "lista no fim da parte 4"}.get(r["parte"], "linha 'Gabarito' na questão" if origem == "PUCMG 2009" else "destaque em amarelo no PDF"))
        for kk, v in RESPOSTAS.items():
            if r["anc"].startswith(kk): q["resposta_esperada"] = dict(texto=v); q["gabarito_origem"] = "destaque em amarelo no PDF"
        if extra: relatorio.append(f"{r['parte']} Q{n}: continuação na última alternativa: {extra}")
        # confere o destaque amarelo com o gabarito digitado na lista
        am = [OPC.match(p["t"])[1].upper() for p in pars[corte:] if p.get("am") and OPC.match(p["t"])]
        if am and am != [gab]: relatorio.append(f"{r['parte']} Q{n}: amarelo {am} x gabarito {gab}")
        if gab and gab not in alts: relatorio.append(f"{r['parte']} Q{n}: gabarito fora das alternativas")
        if not aberta and len(alts) not in (4, 5): relatorio.append(f"{r['parte']} Q{n}: {len(alts)} alternativas")
        c["questoes"].append(q)
    return cols, relatorio


if __name__ == "__main__":
    IMG.mkdir(parents=True, exist_ok=True); (PRIV / "proprias").mkdir(exist_ok=True)
    for f in IMG.glob("*.png"): f.unlink()  # só as figuras que este script gera
    cols, rel = montar(sys.argv[1])
    # lista feita por comparar_com_banco.py: o que já está no banco sai; o que só existe
    # nas provas ainda não publicadas (1998-2008 e 2010) fica e recebe o gabarito oficial
    arq = PRIV / "fontes" / "questoes-biologia_repetidas.json"
    rep = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() and "--todas" not in sys.argv else {}
    for c in cols.values():
        for q in c["questoes"]:
            r = rep.get(f"{c['colecao']}-{q['numero']}")
            if r and not r["no_banco"] and r["gabarito"]:
                q["gabarito"] = r["gabarito"]; q["gabarito_origem"] = f"gabarito oficial do ENEM ({r['id']})"
        c["questoes"] = [q for q in c["questoes"] if not rep.get(f"{c['colecao']}-{q['numero']}", {}).get("no_banco")]
        (PRIV / "proprias" / f"{c['colecao']}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        q = c["questoes"]
        print(f"{c['colecao']}: {len(q)} questões, {sum(x['tipo'] == 'aberta' for x in q)} abertas, {sum(bool(x['gabarito'] or x.get('resposta_esperada')) for x in q)} com resposta, {sum(b['tipo'] == 'figura' for x in q for b in x['blocos'])} figuras")
    usadas = {Path(b["imagem"]).name for c in cols.values() for q in c["questoes"] for b in q["blocos"] if b["tipo"] == "figura"}
    for f in IMG.glob("*.png"):
        if f.name not in usadas: f.unlink()  # figura de questão que ficou de fora
    import aplicar_gabaritos; aplicar_gabaritos.aplicar()  # respostas aprovadas depois, que não estão no PDF
    print(*rel, sep="\n")
