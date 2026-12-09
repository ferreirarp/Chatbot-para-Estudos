"""ENEM 2017 reaplicação (PPL, 2ª aplicação), 2º dia, caderno 7 azul: dados do INEP lidos do banco
e registro dos links de resolução achados nas buscas desta sessão."""
import json
from pathlib import Path

from base import novo

RAIZ = Path(__file__).resolve().parents[2]
PREF = "2017-reaplicacao-D2-CD7-Q"
PROVA = "2017_reaplicacao_D2_CD7"


def _banco():
    s = (RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
    i = s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
    return json.JSONDecoder().raw_decode(s[i:].lstrip(" ="))[0]


Q = {int(q["id"][len(PREF):]): q for q in _banco() if q["id"].startswith(PREF)}


def inep(n):
    """Frase padrão com a habilidade e o nível de dificuldade do INEP (só o que o banco traz)."""
    q = Q[n]
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    t = (h.get("texto") or "").rstrip(".")
    t = t[:1].lower() + t[1:]
    if d.get("nivel"):
        s = f"**Dados do INEP:** {h.get('codigo')} ({t}); {d['nivel'].lower()} (nota {d.get('nota_equivalente')})."
    else:
        s = f"**Dados do INEP:** {h.get('codigo')} ({t}); sem nível de dificuldade divulgado."
    if q.get("descartada_da_nota"):
        # motivo registrado nos microdados do INEP para o descarte do item
        s += (" O INEP **descartou este item do cálculo da nota**"
              f" (motivo informado: \"{q.get('motivo_descarte')}\"); o gabarito oficial continua valendo para estudo.")
    return s


def registrar(des, ass, ag):
    """Registra as resoluções (Descomplica, Plataforma Assaad, Projeto Agatha) cujas URLs apareceram
    nos resultados de busca desta sessão com título que identifica a questão do ENEM 2017 PPL/2ª aplicação.
    Devolve a função fontes(n, *extra), usada em fontes_consultadas."""
    for n, u in des.items():
        novo(f"des{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2017 Segunda Aplicação: gabarito comentado (Descomplica)", u, "comentario")
    for n, u in ass.items():
        novo(f"ass{n}", f"Questão {n} do ENEM 2017 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")
    for n, u in ag.items():
        novo(f"ag{n}", f"ENEM 2017 PPL, questão {n} (caderno azul): resolução do Projeto Agatha", u, "comentario")

    def fontes(n, *extra):
        return tuple(d[n] for d in (des, ass, ag) if n in d) + extra
    return fontes
