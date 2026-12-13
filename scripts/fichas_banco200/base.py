"""Funções comuns dos lotes de fichas do Banco ENEM Biologia (formato de dois perfis)."""
import json
import sys
from pathlib import Path
from recursos import rec, R  # noqa: F401  (reexportado para os lotes)

RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "data" / "enem" / "comentarios" / "proprio_biologia-banco-200.json"
DATA = "2026-11-30"
# conteúdos da taxonomia (Matriz de Referência do ENEM)
MOL = "Moléculas, células e tecidos"
HER = "Hereditariedade e diversidade da vida"
IDE = "Identidade dos seres vivos"
ECO = "Ecologia e ciências ambientais"
EVO = "Origem e evolução da vida"
QV = "Qualidade de vida das populações humanas"


def cl(conteudo, topico, sub):
    return {"disciplina": "Biologia", "conteudo": conteudo, "topico": topico, "subtopico": sub}


def recp(*chaves):
    return [{"titulo": R[k][0], "url": R[k][1], "tipo": R[k][2]} for k in chaves]


def mc(enun, correta, dist, dica, recursos, classif, analise, em_sala, atualidades, recs_prof):
    return {"enunciado": enun, "correta": correta, "distratores": dist, "dica": dica, "recursos": recursos,
            "classificacao": classif,
            "professor": {"analise": analise, "em_sala": em_sala, "atualidades": atualidades, "recursos": recs_prof},
            "pesquisado_em": DATA, "revisado": False}


def salvar(fichas: dict) -> None:
    atual = json.loads(DESTINO.read_text(encoding="utf-8")) if DESTINO.exists() else {}
    atual.update(fichas)
    # regra 10: complemento da habilidade (scripts/fichas_enem/regra10/proprio_biologia-banco-200.json)
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fichas_enem"))
    from regra10 import aplicar_em
    aplicar_em(DESTINO.stem, atual)
    ordenado = dict(sorted(atual.items(), key=lambda kv: int(kv[0])))
    DESTINO.write_text(json.dumps(ordenado, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(fichas)} fichas gravadas; total {len(ordenado)}/200")
