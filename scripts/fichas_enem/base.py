"""Funções comuns dos lotes de fichas das provas do ENEM (formato de dois perfis)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fichas_banco200"))
from recursos import R  # noqa: E402  biblioteca de recursos com URL conferida

RAIZ = Path(__file__).resolve().parents[2]
DATA = "2026-12-03"
EXTRA = {}  # recursos achados nos lotes desta pasta: chave -> (titulo, url, tipo)


def novo(chave, titulo, url, tipo="site"):
    """Registra um recurso cuja URL apareceu numa busca desta sessão."""
    EXTRA[chave] = (titulo, url, tipo)


def _r(k):
    return EXTRA[k] if k in EXTRA else R[k]


def rec(chave, trecho, credito=None):
    t, u, tp = _r(chave)
    d = {"titulo": t, "url": u, "tipo": tp, "trecho": trecho}
    if credito:
        d["credito"] = credito
    return d


def recp(*chaves):
    return [{"titulo": _r(k)[0], "url": _r(k)[1], "tipo": _r(k)[2]} for k in chaves]


def cl(disciplina, conteudo, topico, sub):
    return {"disciplina": disciplina, "conteudo": conteudo, "topico": topico, "subtopico": sub}


def mc(enun, correta, dist, dica, recursos, classif, analise, em_sala, atualidades, recs_prof, fontes=()):
    f = {"enunciado": enun, "correta": correta, "distratores": dist, "dica": dica, "recursos": recursos,
         "classificacao": classif,
         "professor": {"analise": analise, "em_sala": em_sala, "atualidades": atualidades, "recursos": recs_prof},
         "pesquisado_em": DATA, "revisado": False}
    if fontes:
        f["fontes_consultadas"] = list(fontes)
    return f


def salvar(prova: str, fichas: dict) -> None:
    """prova: nome do arquivo, ex. '2025_regular_D2_CD7'."""
    destino = RAIZ / "data" / "enem" / "comentarios" / f"{prova}.json"
    atual = json.loads(destino.read_text(encoding="utf-8")) if destino.exists() else {}
    atual.update(fichas)
    # regra 10: complemento "habilidade do INEP ligada à explicação" (regra10/<prova>.json)
    from regra10 import aplicar_em
    aplicar_em(prova, atual)
    # links abertos e reprovados (links_ruins.json) nunca voltam para os recursos
    from links_ruins import tirar
    tirar(atual)
    ordenado = dict(sorted(atual.items(), key=lambda kv: int(kv[0].split("-")[0])))
    destino.write_text(json.dumps(ordenado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{prova}: {len(fichas)} fichas gravadas; total {len(ordenado)}")
