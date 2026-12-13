"""ENEM 2016, 3ª aplicação (PPL; no projeto, "reaplicacao"), 2º dia, caderno 13 cinza:
constantes, classificações e registro dos links de resolução.

Todas as URLs abaixo apareceram em resultados de busca (WebSearch) desta sessão, com título que
identifica a questão do ENEM PPL 2016, caderno 13 (a Plataforma Assaad às vezes rotula o caderno como
"branco (13)", mas o conteúdo e a numeração conferem com o caderno 13 cinza). A lista é explícita,
nunca montada por fórmula. Esta aplicação não está nos microdados do INEP: as fichas não trazem
habilidade nem nível de dificuldade.
"""
import json
from pathlib import Path

from base import mc, novo, rec, recp

PROVA = "2016_reaplicacao_D2_CD13"
PREF = "2016-reaplicacao-D2-CD13-Q"


def _gabarito():
    """Lê o gabarito oficial do banco; chave no formato das fichas ("136", "91-ingles")."""
    s = (Path(__file__).resolve().parents[2] / "data/banco_questoes.js").read_text(encoding="utf-8")
    i = s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
    g = {}
    for q in json.JSONDecoder().raw_decode(s[i:].lstrip(" ="))[0]:
        if q["id"].startswith(PREF):
            n, _, lingua = q["id"][len(PREF):].partition("-")
            g[str(int(n)) + ("-" + lingua if lingua else "")] = q["gabarito"]
    return g


GAB = _gabarito()
POR, ING, ESP, EF, ART, MAT = ("Língua Portuguesa", "Língua Inglesa", "Língua Espanhola", "Educação Física",
                               "Artes", "Matemática")

# Conteúdos de Linguagens (exatamente como em data/enem/taxonomia.json)
TX = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ASP = "Estudo dos aspectos linguísticos da língua portuguesa"
ASPD = "Estudo dos aspectos linguísticos em diferentes textos"
DIG = "Estudo dos gêneros digitais"
LE = "Língua estrangeira: leitura e gramática (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
GRA = "Gramática da língua portuguesa (complemento)"
PC = "Estudo das práticas corporais"
PA = "Produção e recepção de textos artísticos"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
MODOS = "modos de organização da composição textual"
REG = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COES = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
        "textos ou à construção da micro estrutura do texto")
MACRO = "organização da macroestrutura semântica e a articulação entre ideias e proposições (relações lógico- semânticas)"
GENLIT = ("associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros "
          "(épico/narrativo, lírico e dramático) e formas diversas")
REPLIT = "representação literária: natureza, função, organização e estrutura do texto literário"
PROCLIT = "produção literária e processo social"
CONT = "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira"

# Conteúdos de Matemática
NUM = "Conhecimentos numéricos"
GEO = "Conhecimentos geométricos"
EST = "Conhecimentos de estatística e probabilidade"
ALG = "Conhecimentos algébricos"
AG = "Conhecimentos algébricos/geométricos"

A = "https://plataformaassaad.com.br/?p="
ASSAAD = {
    "91-ingles": "25063", "95-ingles": "25073", "91-espanhol": "25077", "93-espanhol": "25083",
    "95-espanhol": "25087", "96": "25130", "99": "25137", "100": "25141", "101": "25145", "103": "25151",
    "107": "25163", "108": "25169", "109": "25173", "110": "25176", "111": "25223", "116": "25238",
    "119": "25248", "126": "25109", "128": "25113", "130": "25117",
    "136": "25177", "137": "25183", "138": "25191", "139": "25193", "140": "25195", "141": "25197",
    "142": "25199", "143": "25201", "145": "25205", "146": "25207", "147": "25209", "148": "25219",
    "149": "25211", "150": "25221", "151": "25313", "152": "25323", "153": "25327", "154": "25365",
    "155": "25370", "157": "25377", "158": "25382", "160": "25390", "161": "25415", "162": "25418",
    "163": "25424", "168": "25457", "172": "25474", "173": "25477", "176": "25492", "178": "25500",
    "179": "25503",
    # Acrescentados na busca de 13/12/2026 (fichas que estavam sem resolução publicada); cada URL
    # apareceu num resultado de busca com título "Questão N, caderno branco/cinza (13) do ENEM PPL 2016".
    "92-ingles": "25066", "93-ingles": "25068", "94-ingles": "25070", "92-espanhol": "25080",
    "94-espanhol": "25085", "97": "25132", "98": "25135", "102": "25148", "104": "25154", "105": "25156",
    "106": "25160", "112": "25227", "113": "25230", "114": "25233", "115": "25235", "117": "25241",
    "118": "25244", "120": "25251", "121": "25099", "122": "25101", "123": "25103", "124": "25105",
    "125": "25107", "127": "25111", "129": "25115", "131": "25138", "132": "25158", "133": "25164",
    "134": "25167", "135": "25171",
    "144": "25203", "156": "25373", "159": "25385", "164": "25430", "165": "25434", "166": "25447",
    "167": "25451", "169": "25461", "170": "25467", "171": "25471", "174": "25484", "175": "25487",
    "177": "25496", "180": "25507",
}
PAG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
AGATHA = {
    "111": PAG + "artes/folclore-e-a-danca/09-enem-2016-3-aplicacao-baiao-e-um-ritmo-popular-da-regiao-nordeste-do-brasil-derivado-de-um-tipo-de-lundu-denominado.php",
    "116": PAG + "historia/contemporanea-2/12-enem-ppl-2016-a-pintura-napoleao-cruzando-os-alpes-do-artista-frances-jacques-louis-david.php",
    "141": PAG + "fisica/notacao-cientifica/06-enem-2016-a-volemia-v-de-um-individuo-e-a-quantidade-total-de-sangue-em-seu-sistema-circulatorio-coracao.php",
    "134": PAG + "artes/teatro/09-enem-2016-3-aplicacao-a-tecnica-de-jogos-teatrais-propoe-uma-aprendizagem-nao-verbal-em-que-o-aluno-reune-os.php",
    "165": PAG + "fisica/cinematica-3/08-enem-2016-ppl-observou-se-que-todas-as-formigas-de-um-formigueiro-trabalham-de-maneira-ordeira-e-organizada.php",
}
ESTRAT = {"141": "https://vestibulares.estrategia.com/public/questoes/volemia-V-individuo-e1411abd3a1c/"}


def _rot(q):
    n, _, lingua = q.partition("-")
    return f"{n} ({ {'ingles': 'inglês', 'espanhol': 'espanhol'}[lingua]})" if lingua else n


for _q, _p in ASSAAD.items():
    novo(f"pa16r{_q}", f"ENEM PPL 2016, caderno 13, questão {_rot(_q)}: resolução comentada (Plataforma Assaad)",
         A + _p, "comentario")
for _q, _u in AGATHA.items():
    novo(f"ag16r{_q}", f"ENEM 2016 PPL/3ª aplicação, questão {_rot(_q)}: resolução (Projeto Agatha)", _u, "comentario")
for _q, _u in ESTRAT.items():
    novo(f"es16r{_q}", f"ENEM 2016 3ª aplicação, questão {_rot(_q)}: questão com gabarito (Estratégia Vestibulares)",
         _u, "comentario")


def chaves(q):
    return [p + q for p, d in (("pa16r", ASSAAD), ("ag16r", AGATHA), ("es16r", ESTRAT)) if q in d]


def recs(q, trecho="correta"):
    """Recursos do estudante: as resoluções publicadas achadas nas buscas."""
    cred = {"pa16r": "Plataforma Assaad", "ag16r": "Projeto Agatha", "es16r": "Estratégia Vestibulares"}
    return [rec(k, trecho, cred[k[:5]]) for k in chaves(q)]


def rprof(q):
    return recp(*chaves(q))


def fontes(q):
    return tuple(u for d, base in ((ASSAAD, A), (AGATHA, ""), (ESTRAT, "")) for k, u in d.items() if k == q
                 for u in [base + u])


def pub(q, caminhos, letra):
    """Frase da análise sobre resolução publicada (ou regra 8, quando não há)."""
    if chaves(q):
        return (f"**Resolução publicada:** há resolução desta questão (ver recursos); conferi por dois caminhos "
                f"({caminhos}), e ambos levam a {letra}, igual ao gabarito oficial.")
    return ("**Sem resolução publicada localizada:** as buscas desta sessão não acharam página de resolução desta "
            f"questão da 3ª aplicação. Por isso resolvi por dois caminhos ({caminhos}); ambos levam a {letra}, "
            "igual ao gabarito oficial.")


def fx(q, enun, corr, dist, dica, classif, obj, facil, dific, caminhos, em_sala, atual, letra=None, trecho="correta"):
    """Monta a ficha no padrão do projeto (mc), com a análise do professor em quatro partes:
    objetivo, o que facilita, o que dificulta e a nota sobre a resolução publicada."""
    letra = letra or GAB[q]
    analise = (f"**Objetivo:** {obj}\n\n**O que facilita:** {facil}\n\n**O que dificulta:** {dific}\n\n"
               + pub(q, caminhos, letra))
    return mc(enun, corr, dist, dica, recs(q, trecho), classif, analise, em_sala, atual, rprof(q), fontes(q))
