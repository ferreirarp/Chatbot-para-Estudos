"""ENEM 2018 reaplicação (PPL), 2º dia, caderno 19: dados do INEP lidos do banco (habilidade e dificuldade)."""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PREF = "2018-reaplicacao-D2-CD19-Q"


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
