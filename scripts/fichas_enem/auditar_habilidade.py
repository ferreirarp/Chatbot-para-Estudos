#!/usr/bin/env python3
"""Auditoria da habilidade nas fichas (área revisão). Só lê; não altera nenhuma ficha.

Uso:
  python3 scripts/fichas_enem/auditar_habilidade.py [prova ...]
  (sem prova: só as provas publicadas, 2016 em diante e banco próprio)

Grava o relatório em docs/status/revisao_auditoria/habilidade.md e .json.

Verificações, para cada ficha cuja questão tem habilidade no banco:
  codigo      o "Dados do INEP" não cita o código do banco (ou cita outro)
  outro       a análise cita um código Hn diferente do do banco (pode ser legítimo; ler)
  par_dados   a paráfrase entre parênteses do "Dados do INEP" se parece mais com o texto
              de OUTRA habilidade da mesma área do que com o da habilidade certa
  par_arg     o mesmo teste para o trecho "A Hn pede ..." do argumento
  ligacao     o trecho do argumento depois de "aqui" quase não usa palavras do
              enunciado nem da resolução da ficha (argumento possivelmente genérico)
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from regra10 import COM, RAIZ, _banco, id_da_ficha  # noqa: E402

SAIDA = RAIZ / "docs" / "status" / "revisao_auditoria"
# Matriz do ENEM 2009 em diante (habilidades por área, dentro de "areas").
# Pendente: questões de outras matrizes (1998-2008, autorais) devem escolher o arquivo pela
# habilidade.matriz da questão no banco; por enquanto o auditor só cobre a matriz de 2009.
MATRIZ = json.loads((RAIZ / "data" / "matrizes" / "enem2009.json").read_text(encoding="utf-8"))["areas"]
AREAS = {"Ciências da Natureza": "CN", "Ciências Humanas": "CH", "Matemática": "MT", "Linguagens": "LC"}

# Palavras comuns demais para indicar semelhança (comparadas já sem acento e cortadas)
COMUNS = set("""
para pela pelo pelos pelas como mais entre sobre seus suas esse essa este esta isso
quando onde cada outro outra outros outras muito pode podem deve devem qual quais
tambem ainda aqui ser sao foi estar esta tem ter sendo questao habilidade pede
alternativa resposta texto enunciado aluno contexto situacoes situacao diferentes
""".split())


def _sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def palavras(texto):
    """Conjunto de 'raízes' (primeiras 5 letras) das palavras com 4+ letras.
    Cortar em 5 letras junta formas próximas: 'avaliar'/'avaliação' -> 'avali'."""
    ws = re.findall(r"[a-z]{4,}", _sem_acento(texto.lower()))
    return {w[:5] for w in ws if w not in COMUNS}


def semelhanca(trecho, oficial):
    """Fração das raízes do trecho que aparecem no texto oficial (0 a 1)."""
    a = palavras(trecho)
    return len(a & palavras(oficial)) / len(a) if a else 0.0


def sigla_area(q, hab):
    chave = hab.get("chave") or ""
    if chave[:2] in MATRIZ:
        return chave[:2]
    for nome, sig in AREAS.items():
        if (q.get("area") or "").startswith(nome):
            return sig
    return None


def paragrafo(analise, rotulo):
    for p in analise.split("\n\n"):
        if p.lstrip().startswith(f"**{rotulo}"):
            return p
    return ""


def compara_parafrase(trecho, codigo, area):
    """Devolve (nota da certa, melhor outro código, nota dele) se outra H ganhar com folga."""
    hs = MATRIZ.get(area) or {}
    if not trecho or codigo not in hs or len(palavras(trecho)) < 3:
        return None
    certa = semelhanca(trecho, hs[codigo]["texto"])
    outro, nota = max(((h, semelhanca(trecho, v["texto"])) for h, v in hs.items() if h != codigo),
                      key=lambda x: x[1])
    # "com folga": evita acusar empates entre habilidades de texto parecido
    if nota >= certa + 0.15 and nota >= 0.4:
        return round(certa, 2), outro, round(nota, 2)
    return None


def auditar_ficha(prova, chave, f, q):
    hab = q.get("habilidade") or {}
    codigo = hab.get("codigo")
    if not codigo:
        return None  # sem habilidade no banco: regra não se aplica
    area = sigla_area(q, hab)
    analise = (f.get("professor") or {}).get("analise", "")
    achados = []
    num = codigo.lstrip("H")

    dados = paragrafo(analise, "Dados do INEP")
    arg = paragrafo(analise, "Habilidade na questão") or next(
        (p for p in analise.split("\n\n") if re.search(rf"\bH\s?{num}\b", p) and p != dados), "")
    # Banco próprio não tem "Dados do INEP" (não é questão do INEP): confere o código no argumento
    onde, texto = ("Dados do INEP", dados) if dados else ("argumento", arg)
    cods = set(re.findall(r"\bH\s?(\d+)\b", texto))
    if num not in cods or cods - {num}:
        achados.append(("codigo", f"{onde} cita {sorted(cods) or 'nenhum'}; banco {codigo}"))

    outros = set(re.findall(r"\bH\s?(\d+)\b", analise)) - {num}
    if outros and not achados:
        achados.append(("outro", "análise cita também " + ", ".join("H" + o for o in sorted(outros, key=int))))

    m = re.search(r"\(([^()]{15,})\)", dados)
    r = compara_parafrase(m.group(1) if m else "", codigo, area)
    if r:
        achados.append(("par_dados", f"paráfrase parece {r[1]} ({r[2]}) mais que {codigo} ({r[0]}): «{m.group(1)[:140]}»"))

    m = re.search(rf"H\s?{num}\s+(?:\([^()]*\)\s+)?(?:pede|exige|envolve|trata|cobra|avalia|consiste)\s+(.+?)(?:;|\.\s|:\s)", arg)
    r = compara_parafrase(m.group(1) if m else "", codigo, area)
    if r:
        achados.append(("par_arg", f"«pede…» parece {r[1]} ({r[2]}) mais que {codigo} ({r[0]}): «{m.group(1)[:140]}»"))

    # Ligação: parte do argumento depois de "aqui"/"nesta questão" (se não houver, o argumento todo)
    m = re.search(r"(?:\baqui\b|nesta questão|na questão)(.*)", arg, re.I | re.S)
    trecho = m.group(1) if m else arg
    # Desde 01/01/2027 o "enunciado" da ficha não repete a questão: a comparação usa também o texto da própria questão
    texto_q = q.get("enunciado") or " ".join(b.get("texto") or "" for b in q.get("blocos") or [])
    base = " ".join([texto_q, f.get("enunciado", ""), f.get("correta", ""), " ".join((f.get("distratores") or {}).values())])
    comuns = palavras(trecho) & palavras(base)
    if arg and len(comuns) < 3:
        achados.append(("ligacao", f"só {len(comuns)} palavra(s) do enunciado/resolução no argumento"))
    if not arg:
        achados.append(("ligacao", "parágrafo do argumento não encontrado"))
    return achados


def main(provas):
    banco = _banco()
    arquivos = sorted(COM.glob("*.json"))
    if provas:
        arquivos = [a for a in arquivos if a.stem in provas]
    else:
        # Padrão: só as provas já publicadas na página (2016 em diante e banco próprio)
        arquivos = [a for a in arquivos if a.stem.startswith("proprio_") or a.stem[:4] >= "2016"]
    resultado, total, com_hab = {}, 0, 0
    contagem = {}
    for arq in arquivos:
        fichas = json.loads(arq.read_text(encoding="utf-8"))
        por_prova = {}
        for chave, f in fichas.items():
            total += 1
            q = banco.get(id_da_ficha(arq.stem, chave))
            if not q:
                por_prova[chave] = [("sem_banco", "questão não encontrada no banco")]
                continue
            ach = auditar_ficha(arq.stem, chave, f, q)
            if ach is None:
                continue
            com_hab += 1
            if ach:
                por_prova[chave] = ach
                for tipo, _ in ach:
                    contagem[tipo] = contagem.get(tipo, 0) + 1
        resultado[arq.stem] = por_prova

    SAIDA.mkdir(parents=True, exist_ok=True)
    (SAIDA / "habilidade.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    linhas = ["# Auditoria da habilidade nas fichas", "",
              f"Gerado por `scripts/fichas_enem/auditar_habilidade.py`. Fichas: {total}; "
              f"com habilidade no banco: {com_hab}.", "",
              "Contagem por tipo: " + ", ".join(f"{k} {v}" for k, v in sorted(contagem.items())), ""]
    for prova, ach in resultado.items():
        n = len(ach)
        linhas.append(f"## {prova} ({n} ficha(s) apontada(s))")
        for chave, lst in sorted(ach.items(), key=lambda x: (int(x[0].split('-')[0]), x[0])):
            for tipo, txt in lst:
                linhas.append(f"- Q{chave} [{tipo}] {txt}")
        linhas.append("")
    (SAIDA / "habilidade.md").write_text("\n".join(linhas), encoding="utf-8")
    print(f"fichas {total} | com habilidade {com_hab} | apontadas {sum(len(a) for a in resultado.values())}")
    print("por tipo:", contagem)
    for prova, ach in resultado.items():
        print(f"  {prova}: {len(ach)}")


if __name__ == "__main__":
    main(sys.argv[1:])
