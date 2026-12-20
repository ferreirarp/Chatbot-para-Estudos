#!/usr/bin/env python3
"""Regra 10 (docs/comentarios_enem.md): a ficha precisa ligar a habilidade do INEP à explicação.

Uso:
  python3 scripts/fichas_enem/regra10.py checar [prova ...]   # lista, por prova, as fichas que falham
  python3 scripts/fichas_enem/regra10.py aplicar [prova ...]  # aplica os complementos de regra10/<prova>.json
  python3 scripts/fichas_enem/regra10.py mostrar <prova> [ini fim]  # habilidade, análise e dica de cada ficha

Por que um arquivo de complementos e não a edição de cada lote:
  as fichas de 2019-2026 passaram por revisões gravadas direto no JSON depois dos lotes;
  rodar os lotes de novo desfaria essas correções. O complemento fica em
  scripts/fichas_enem/regra10/<prova>.json e é aplicado por este script e também pelo
  salvar() de base.py, então continua valendo se algum lote for rodado de novo.

Formato do complemento (chave = chave da ficha, ex. "91" ou "1-ingles"):
  {"91": {"argumento": "A H7 pede ...; aqui ...",       # obrigatório; cita o código Hn
          "estudante": "Frase simples, sem o código.",  # opcional; vai para o fim da dica
          "trocar": [["texto antigo", "texto novo"]]}}  # opcional; correções exatas na analise
          "trocar_em": {"enunciado": [["antigo", "novo"]]}  # opcional; idem em outro campo (enunciado, correta, dica, em_sala...)
  Uma entrada só com "trocar" (sem "argumento") corrige texto de ficha que já cumpre a regra.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
COM = RAIZ / "data" / "enem" / "comentarios"
PASTA = Path(__file__).resolve().parent / "regra10"

# Frases-modelo que só afirmam a ligação, sem argumento (removidas ao aplicar o complemento)
VAZIAS = [
    "A habilidade combina com a resolução.",
    "A habilidade combina com o enunciado.",
]


# ---------------------------------------------------------------- banco e chaves
def _banco():
    s = (RAIZ / "data" / "banco_questoes.js").read_text(encoding="utf-8")
    i = s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
    return {q["id"]: q for q in json.JSONDecoder().raw_decode(s[i:].lstrip(" ="))[0]}


def id_da_ficha(prova, chave):
    """'2025_regular_D2_CD7', '1-ingles' -> '2025-regular-D2-CD7-Q001-ingles'."""
    num, _, lingua = chave.partition("-")
    if prova.startswith("proprio_"):
        base = "proprio-" + prova.removeprefix("proprio_")
    else:
        base = prova.replace("_", "-")
    return f"{base}-Q{int(num):03d}" + (f"-{lingua}" if lingua else "")


# ---------------------------------------------------------------- detecção
def _fora_dos_dados(analise):
    """Parágrafos da análise, menos o "**Dados do INEP:**" (que só traz o código e o nível)."""
    return [p for p in analise.split("\n\n") if not p.lstrip().startswith("**Dados do INEP")]


def tem_codigo(analise, codigo):
    """Mesmo critério do validador (scripts/comentarios.py): código fora do parágrafo de dados."""
    num = codigo.lstrip("H")
    return any(re.search(rf"\bH\s?{num}\b|\bhabilidade\s+{num}\b", p, re.I) for p in _fora_dos_dados(analise))


def tem_argumento(analise, codigo):
    """Além do código, o parágrafo que o cita tem frase própria (≥ 12 palavras fora de
    parênteses e de frases-modelo). Detecta "citou o código e copiou o texto da habilidade"."""
    num = codigo.lstrip("H")
    for p in _fora_dos_dados(analise):
        if not re.search(rf"\bH\s?{num}\b|\bhabilidade\s+{num}\b", p, re.I):
            continue
        limpo = re.sub(r"\([^()]*\)", " ", p)
        limpo = re.sub(r"\*\*[^*]+:\*\*", " ", limpo)
        for v in VAZIAS:
            limpo = limpo.replace(v, " ")
        if len(re.findall(r"\w+", limpo)) >= 12:
            return True
    return False


_NIVEIS = [("para não zerar", "para não zerar"), ("facílima", "facílima"), ("dificílima", "dificílima"),
           ("impossível", "impossível"), ("fácil", "fácil"), ("mediana", "mediana"), ("mediano", "mediana"),
           ("difícil", "difícil")]


def nivel_escrito(analise):
    """Nível de dificuldade escrito no parágrafo "Dados do INEP" (None se não houver)."""
    for p in analise.split("\n\n"):
        if p.lstrip().startswith("**Dados do INEP"):
            # "muito fácil (faixa "para não zerar")": vale a faixa escrita entre aspas. Sem isso,
            # o parêntese saía junto com o da habilidade e sobrava "fácil" (aviso falso)
            faixa = re.search(r'faixa\s*["“]([^"”]+)["”]', p.lower())
            if faixa:
                nome = faixa.group(1).strip()
                for w, n in _NIVEIS:
                    if re.fullmatch(rf"{w}", nome):
                        return n
            t = re.sub(r"\([^()]*\)", " ", p.lower())  # ignora o texto da habilidade entre parênteses
            achados = [(t.find(w), n) for w, n in _NIVEIS if re.search(rf"\b{w}\b", t)]
            return min(achados)[1] if achados else None
    return None


def checar(provas=None):
    B = _banco()
    total = {"ok": 0, "sem_codigo": 0, "sem_argumento": 0, "sem_habilidade": 0}
    for arq in sorted(COM.glob("*.json")):
        prova = arq.stem
        if provas and prova not in provas:
            continue
        F = json.loads(arq.read_text(encoding="utf-8"))
        falhas = {"sem_codigo": [], "sem_argumento": []}
        niveis = []  # o nível do banco é relativo (gerar_banco.py) e muda quando entra prova nova
        sem_h = 0
        for k, f in F.items():
            q = B.get(id_da_ficha(prova, k))
            cod = ((q or {}).get("habilidade") or {}).get("codigo")
            if not cod:
                sem_h += 1
                continue
            a = (f.get("professor") or {}).get("analise", "")
            nb = ((q.get("dificuldade") or {}).get("nivel") or "").lower()
            ne = nivel_escrito(a)
            if nb and ne and ne != nb:
                niveis.append(f"{k}({ne}→{nb})")
            if not tem_codigo(a, cod):
                falhas["sem_codigo"].append(k)
            elif not tem_argumento(a, cod):
                falhas["sem_argumento"].append(k)
        n_ok = len(F) - sem_h - len(falhas["sem_codigo"]) - len(falhas["sem_argumento"])
        total["ok"] += n_ok
        total["sem_habilidade"] += sem_h
        for t in falhas:
            total[t] += len(falhas[t])
        print(f"{prova}: {len(F)} fichas | ok {n_ok} | sem código {len(falhas['sem_codigo'])} "
              f"| sem argumento {len(falhas['sem_argumento'])} | sem habilidade no banco {sem_h}")
        for t, ks in falhas.items():
            if ks:
                print(f"   {t}: {', '.join(ks)}")
        if niveis:
            print(f"   nível no 'Dados do INEP' diferente do banco ({len(niveis)}): {', '.join(niveis)}")
    print("TOTAL:", total)
    return total["sem_codigo"] + total["sem_argumento"]


# ---------------------------------------------------------------- aplicação
def aplicar_em(prova, fichas):
    """Aplica regra10/<prova>.json nas fichas (dict chave -> ficha). Usado por base.salvar()."""
    arq = PASTA / f"{prova}.json"
    if not arq.exists():
        return 0
    P = json.loads(arq.read_text(encoding="utf-8"))
    n = 0
    for k, p in P.items():
        f = fichas.get(k)
        if not f:
            continue
        prof = f["professor"]
        a = prof["analise"]
        for antigo, novo in p.get("trocar", []):
            if antigo in a:
                a = a.replace(antigo, novo, 1)
        arg = (p.get("argumento") or "").strip()  # sem argumento: entrada só com "trocar"
        if arg and arg not in a:
            cod = re.search(r"\bH\d+\b", arg).group(0)  # o argumento cita o código
            ps = a.split("\n\n")
            for j, t in enumerate(ps):
                for v in VAZIAS:  # tira a frase-modelo sem argumento
                    t = t.replace(" " + v, "").replace(v, "")
                ps[j] = t
            ps = [t for t in ps if t.strip()]
            i = next((j for j, t in enumerate(ps) if t.lstrip().startswith("**Dados do INEP")), None)
            novo = f"**Habilidade na questão:** {arg}"
            ps.insert(len(ps) if i is None else i + 1, novo)
            a = "\n\n".join(ps)
        prof["analise"] = a
        for campo, pares in p.get("trocar_em", {}).items():  # correções exatas em outros campos
            alvo = prof if campo in prof else f
            for antigo, novo_t in pares:
                if antigo in alvo.get(campo, ""):
                    alvo[campo] = alvo[campo].replace(antigo, novo_t, 1)
        est = (p.get("estudante") or "").strip()
        if est and est not in (f.get("dica") or ""):
            f["dica"] = ((f.get("dica") or "").rstrip() + "\n\n" + est).strip()
        n += 1
    return n


def aplicar(provas=None):
    for arq in sorted(PASTA.glob("*.json")):
        prova = arq.stem
        if provas and prova not in provas:
            continue
        destino = COM / f"{prova}.json"
        F = json.loads(destino.read_text(encoding="utf-8"))
        n = aplicar_em(prova, F)
        destino.write_text(json.dumps(F, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{prova}: complemento da regra 10 em {n} fichas")


def mostrar(prova, ini=0, fim=10**6):
    """Mostra o que o redator do argumento precisa: habilidade, resumo, resolução, análise e dica."""
    B = _banco()
    F = json.loads((COM / f"{prova}.json").read_text(encoding="utf-8"))
    P = json.loads((PASTA / f"{prova}.json").read_text(encoding="utf-8")) if (PASTA / f"{prova}.json").exists() else {}
    for k, f in F.items():
        if not ini <= int(k.split("-")[0]) <= fim:
            continue
        q = B.get(id_da_ficha(prova, k)) or {}
        h = q.get("habilidade") or {}
        d = q.get("dificuldade") or {}
        extra = (" | ANULADA" if q.get("anulada") else "") + (" | DESCARTADA DA NOTA" if q.get("descartada_da_nota") else "")
        print(f"\n===== {k} | gab {q.get('gabarito')}{extra} | {h.get('chave')} | dificuldade no banco: "
              f"{d.get('nivel')} (nota {d.get('nota_equivalente')}) | já tem complemento: {'sim' if k in P else 'não'}")
        if h:
            print("HABILIDADE:", h.get("texto"))
            print("COMPETÊNCIA:", (h.get("competencia") or {}).get("texto"))
        print("RESUMO:", f.get("enunciado"))
        print("RESOLUÇÃO:", f.get("correta"))
        print("ANÁLISE:", f["professor"]["analise"])
        print("DICA:", f.get("dica"))


if __name__ == "__main__":
    cmd, provas = (sys.argv[1] if len(sys.argv) > 1 else "checar"), sys.argv[2:] or None
    if cmd == "aplicar":
        aplicar(provas)
    elif cmd == "mostrar":  # mostrar <prova> [ini fim]
        a = sys.argv[2:]
        mostrar(a[0], *(int(x) for x in a[1:3]))
    else:
        sys.exit(1 if checar(provas) else 0)
