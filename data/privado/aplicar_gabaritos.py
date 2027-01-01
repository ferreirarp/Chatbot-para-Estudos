"""Preenche as respostas que faltavam nas questões do PDF questoes-biologia.

Uso (na raiz do repositório):  python3 data/privado/aplicar_gabaritos.py
Depois:                        python3 scripts/gerar_banco.py   (grava data/banco_privado.js)

Lê data/privado/fontes/questoes-biologia_gabaritos.json, uma entrada por questão ("coleção-número"):
  gabarito   letra (múltipla escolha)      resposta  texto (questão aberta)
  origem     de onde veio a resposta       certeza   alta ou média
  trocas     [[texto errado, texto certo]] consertos de digitação do enunciado
e copia as figuras consertadas de data/privado/fontes/figuras-corrigidas/.

Nunca troca um gabarito que veio do PDF ou do INEP: nesse caso, para com erro, sem gravar nada.
Para corrigir uma resposta: mude neste arquivo de respostas e rode de novo.
O montar_questoes_biologia.py chama este script no fim, para que refazer as questões não apague as respostas.
"""
import json, shutil
from pathlib import Path

PRIV = Path(__file__).resolve().parent
FONTES = PRIV / "fontes"
IMG = PRIV / "img" / "questoes-biologia"


def aplicar():
    respostas = json.loads((FONTES / "questoes-biologia_gabaritos.json").read_text(encoding="utf-8"))["respostas"]
    nossas = {r["origem"] for r in respostas.values()}  # origens que este script pode regravar
    colecoes = {}; usadas = set()
    for arq in sorted((PRIV / "proprias").glob("*.json")):
        c = json.loads(arq.read_text(encoding="utf-8")); colecoes[arq] = c
        for q in c["questoes"]:
            chave = f"{c['colecao']}-{q['numero']}"; r = respostas.get(chave)
            if not r: continue
            usadas.add(chave)
            ja_tem = q.get("gabarito") or q.get("resposta_esperada")
            assert not ja_tem or q["gabarito_origem"] in nossas or q["gabarito_origem"].startswith("resolução do Claude"), f"{chave}: já tem gabarito de outra origem"
            for de, para in r.get("trocas", []):
                for campo in [q] + q["blocos"]:
                    for k in ("enunciado", "texto"):
                        if campo.get(k): campo[k] = campo[k].replace(de, para)
                assert para in q["enunciado"], f"{chave}: texto a trocar não encontrado"
            if q["tipo"] == "aberta": q["resposta_esperada"] = dict(texto=r["resposta"])
            else:
                assert r["gabarito"] in q["alternativas"], f"{chave}: letra fora das alternativas"
                q["gabarito"] = r["gabarito"]
            q["gabarito_origem"] = r["origem"]
    faltam = set(respostas) - usadas
    assert not faltam, f"respostas sem questão: {sorted(faltam)}"
    for arq, c in colecoes.items():  # só grava depois de conferir tudo
        arq.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for f in (FONTES / "figuras-corrigidas").glob("*.png"): shutil.copy(f, IMG / f.name)
    todas = [q for c in colecoes.values() for q in c["questoes"]]
    sem = sum(not (q.get("gabarito") or q.get("resposta_esperada")) for q in todas)
    print(f"{len(usadas)} respostas aplicadas; {len(todas)} questões, {sem} ainda sem resposta")


if __name__ == "__main__":
    aplicar()
