"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): URLs achadas nas buscas e funções comuns dos lotes.

Cada URL abaixo apareceu num resultado de busca (WebSearch) desta sessão; nenhuma foi montada à mão.
Chave da questão: "1i".."5i" (inglês), "1e".."5e" (espanhol), 6..90 (número da questão).
"""
import json
from pathlib import Path

from base import novo, rec, recp

PROVA = "2017_regular_D1_CD1"
RAIZ = Path(__file__).resolve().parents[2]
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2017/primeiro-dia/"

# chave da questão -> final do endereço da resolução da Descomplica (como apareceu na busca)
SLUG = {
    "1i": "one-of-the-things-that-made-an-incredible-impression-on-me-in-the/",
    "2i": "british-government-recruit-teens-next-generation-spies-50-years-since-first-jame/",
    "3i": "take-car-just-anyplace-oil-change-may-regret-road-nesse-texto-publi/",
    "4i": "letters-children-guns-published-may-72013-editor-re-girls-death-gunshot-reject/",
    "5i": "israel-travel-guide-israel-always-standout-destination-days-prophets/",
    "1e": "no-conto-de-galeano-experssao-ni-le-va-ni-le-viene-encerra-uma-opiniao/",
    "2e": "para-algunos-hombres-el-virus-del-papiloma-humano-hpv-es-algo-muy-lejano-se-olvidan/",
    "3e": "aqui-estoy-establecido-en-los-estados-unidos-diez-anos-pasaran-ya-en-que-cruce-de-mojado-papeles/",
    "4e": "el-entonces-mandatario-uruguayo-recebioel-carino-de-sus-compatriotas-residentes-en-nueva-york/",
    "5e": "no-texto-confrontam-se-duas-versoes-de-mundo-da-cultura-ocidental/",
    6: "romanos-usavam-redes-sociais-ha-dois-mil-anos/",
    7: "garcia-tinha-se-chegado-ao-cadaver-levantara-o-lenco-e-contemplara-por-alguns-instantes-feicoes/",
    8: "mas-assim-que-penetramos-no-universo-da-web-descobrimos-que-ele-constitui-nao-apenas-um-imenso/",
    9: "o-comentario-texto-ii-sobre-o-texto-evoca-mobilizacao-da-lingua-oral-que-em-determinados/",
    10: "essas-mocas-tinham-o-vezo-de-afirmar-o-contrario-que-desejavam-notei-singularidade/",
    11: "o-consumidor-seculo-xxi-chamado-de-novo-consumidor-social-tende-se-comportar-modo/",
    12: "lingua-tupi-no-brasil-ha-300-anos-morar-na-vila-de-sao-paulo-de-piratininga-peixe-seco-em-tupi/",
    13: "obra-de-murilo-mendes-situa-se-na-fase-inicial-modernismo-cujas-propostas-esteticas/",
    14: "de-acordo-com-o-texto-estrategias-argumentativas-e-o-uso/",
    15: "nos-versos-de-um-menino-de-12-anos-o-emprego-da-palavra/",
    16: "os-dois-textos-apresentados-versam-sobre-o-tema-criatividade/",
    17: "textos-e-hipertextos-procurando-o-equilibrio-ha-um-medo-por-parte-dos-pais-e-de-alguns-professores/",
    18: "o-mundo-revivido-sobre-esta-casa-e-arvores-que-o-tempo-esqueceu-de-levar-sobre-o-curral/",
    19: "ascensao-social-por-meio-esporte-mexe-com-o-imaginario-das-pessoas-pois-em-poucos-anos/",
    20: "esta-e-uma-confissao-de-amor-amo-lingua-portuguesa-ela-nao-e-facil-nao-e-maleavel/",
    21: "na-sua-producao-goeldi-buscou-refletir-seu-caminho-pessoal-e-politico-sua-melancolia-e-paixao/",
    22: "lingua-ticuna-e-o-idioma-mais-falado-mais-falado-entre-os-indigenas-brasileiros-de-acordo/",
    23: "surgiram-outras-naturalmente-sem-nem-olhar-minha-cara-tomavam-banho/",
    24: "e-aqui-antes-de-continuar-este-espetaculo-e-necessario-que-facamos/",
    25: "uma-noite-em-67-mas-foi-uma-noite-aquela-noite-de-sabado-21-de-outubro-de-1967/",
    26: "apesar-de-muitas-criancas-e-adolescentes-terem-barbie-como-exemplo-de-beleza/",
    27: "euforia-alegria-barulhenta-felicidade-alegria-silenciosa/",
    28: "quem-bate-na-mulher-machuca-familia-inteira-campanhas-publicitarias-podem-evidenciar-problemas-soc/",
    29: "fundamentam-se-as-regras-da-gramatica-normativa-nas-obras-dos-grandes/",
    30: "busca-pela-identidade-constitui-uma-faceta-da-tradicao-literaria/",
    31: "o-sentido-de-esporte-participacao-construido-no-texto/",
    32: "uma-sala-da-prefeitura-o-ambiente-e-modesto-durante-mutacao-ouve-se-um-dobrado-e-vivas-odoric/",
    33: "qual-aspecto-da-organizacao-gramatical-atualiza-os-eventos-apresentados/",
    34: "os-textos-publicitarios-sao-produzidos-para-cumprir-determinadas-funcoes/",
    36: "obra-de-rubem-valentim-apresenta-emblemas-que/",
    37: "instalacao-dengo-transformou-sala-mam-sp-em-um-ambiente-singular-explorando-como-principal/",
    38: "naquela-manha-de-ceu-limpo-e-ar-leve-devido-chuva-torrencial-da-noite-anterior/",
    39: "ze-araujo-comecou-cantar-num-tom-triste-dizendo-aos-curiosos-que-comecaram-chegar/",
    40: "lavadeira-comecou-viver-como-uma-servical-que-impoe-respeito-e-nao-mais-como-escrava/",
    41: "nesse-cartaz-publicitario-de-uma-empresa-de-papel-e-celulose-a-combinacao-dos-elementos-verbais/",
    42: "fim-de-semana-no-parque-olha-o-meu-povo-nas-favelas-e-vai-perceber-daqui-eu-vejo-uma-caranga-ano/",
    43: "paulo-cesar-silva-mais-conhecido-como-speto-e-um-grafiteiro-paulista-envolvido-com-o-skate/",
    44: "o-homem-disse-esta-chover-e-depois-quem-e-voce-nao-sou-daqui-anda-procura-de-comida/",
    45: "obra-de-rauschenberg-chocou-o-publico-na-epoca-em-que-foi-feita-e-recebeu-forte-influencia/",
    46: "no-imperio-africano-malo-no-seculo-xiv-tombuctu-foi-centro-de-um-comercio-internacional-onde-tu/",
    47: "apos-declaracao-universal-dos-direitos-humanos-pela-onu-em-1948-unesco-publicou-estudos-de-cie/",
    48: "moralidade-bentham-exortava-nao-e-uma-questao-de-agradar-deus-muito-menos-de-fidelidade-reg/",
    49: "fala-se-muito-nos-dias-de-hoje-em-direitos-homem-pois-bem-foi-no-seculo-xviii-em-1789-precis/",
    50: "artigo-231-sao-reconhecidos-aos-indios-sua-organizacao-social-costumes-linguas-crencas-e-tradico/",
    51: "fotografia-datada-de-1860-e-um-indicio-da-cultura-escravista-no-brasil-ao-expressar/",
    52: "configuracao-espaco-urbano-da-regiao-entorno-distrito-federal-assemelha-se-demais/",
    53: "mexico-colombia-e-chile-decidiram-um-caminho-mais-curto-para-integracao-regional/",
    54: "leitura-dos-dados-revela-que-areas-com-maior-cobertura-vegetal-tem-o-potencial-de-intensificar/",
    55: "o-desgaste-acelerado-sempre-existira-se-o-agricultor-nao-tiver-o-devido-cuidado-de-combater-causa/",
    56: "os-maiores-consumidores-da-infraestrutura-logistica-para-exportacao-brasil-sao-os-produtos-gra/",
    57: "diversidade-de-atividades-relacionadas-ao-setor-terciario-reforca-tendencia-mais-geral/",
    58: "muitos-paises-se-caracterizam-por-terem-paises-com-populacoes-multietnicas/",
    59: "temperaturas-medias-mensais-e-taxas-de-pluviosidade-expressas-no-climograma-apresentam-o-clima/",
    60: "procuramos-demonstrar-que-o-desenvolvimento-pode-ser-visto-como-um-processo-de-expansao-das-liberdad/",
    61: "primeira-guerra-golfo-genuinamente-apoiada-pelas-nacoes-unidas-e-pela-comunidade-internacional/",
    62: "o-new-deal-visa-restabelecer-o-equilibrio-entre-o-custo-de-producao-e-o-preco-entre-cidade-e-o-ca/",
    63: "e-venham-entao-os-alegres-incendiarios-de-dedos-carbonizados-vamos-ateiem-fogo-estantes-das/",
    64: "uma-sociedade-e-uma-associacao-mais-ou-menos-autossuficiente-de-pessoas-que-em-suas-relacoes-mutuas-2/",
    65: "representacao-de-democrito-e-semelhante-de-anaxagoras-na-medida-em-que-um-infinitamente/",
    66: "uma-conversacao-de-tal-natureza-transforma-o-ouvinte-o-contato-de-socrates-paralisa-e-embaraca-lev/",
    67: "grande-maioria-dos-paises-ocidentais-democraticos-adotou-o-tribunal-constitucional-como-mecanismo-2/",
    68: "ao-destruir-uma-paisagem-de-arvores-de-troncos-retorcidos-folhas-e-arbustos-asperos-sobre-os-solos-2/",
    69: "instalacao-de-uma-refinaria-obedece-diversos-fatores-tecnicos-um-dos-mais-importantes-e-local-2/",
    70: "mas-era-sobretudo-la-que-os-compradores-vindos-da-flandres-ou-da-italia-procuravam-por-toda-pa/",
    71: "comparando-os-dados-das-hidreletricas-uma-caracteristica-territorial-positiva-de-belo-monte-e-oa-2/",
    72: "trata-se-da-perda-progressiva-da-produtividade-de-biomas-inteiros-afetando-parcelas-muito/",
    73: "o-fenomeno-da-mobilidade-populacional-vem-desde-ultimas-decadas-seculo-xx-apresentando-trans/",
    74: "participacao-da-mulher-no-processo-de-decisao-politica-ainda-e-extremamente-limitada-em-praticamen/",
    75: "palestinos-se-agruparam-em-frente-aparelhos-de-televisao-e-telas-montadas-ao-ar-livre/",
    76: "sou-filho-natural-de-uma-negra-africana-livre-da-costa-da-mina-nago-de-nacao-de-nome-luiza-mah/",
    77: "nas-imagens-constam-informacoes-sobre-formacao-de-brisas-em-areas-litoraneas/",
    78: "durante-o-estado-novo-os-encarregados-da-propaganda-procuraram-aperfeicoar-se-na-arte-da/",
    79: "solon-e-o-primeiro-nome-grego-que-nos-vem-mente-quando-terra-e-divida-sao-mencionadas-juntas/",
    80: "com-lei-de-terras-de-1850-o-acesso-terra-passou-ser-possivel-por-meio-da-compra/",
    81: "estao-ai-como-se-sabe-dois-candidatos-presidencia-os-senhores-eduardo-gomes-e-eurico-dutra/",
    82: "o-instituto-popular-de-acordo-com-o-exame-da-razao-fez-da-figura-do-alferes-xavier/",
    83: "no-periodo-anterior-ao-golpe-militar-de-1964-os-documentos-episcopais-indicavam-para-os-bispos-que/",
    84: "o-conceito-de-democracia-no-pensamento-de-habermas-e-construido-partir-de-uma-dimensao-procediment/",
    85: "uma-pessoa-ve-se-forcada-pela-necessidade-obrigada-pedir-dinheiro-emprestado/",
    86: "o-terremoto-de-88-na-escala-richter-que-atingiu-costa-oeste-chile-em-fevereiro-provocou-muda/",
    87: "no-dia-em-que-foram-colhidos-os-dados-meteorologicos-apresentados-qual-fator-climatico-foi/",
    88: "se-pois-para-coisas-que-fazemos-existe-um-fim-que-desejamos-por-ele-mesmo-e-tudo-o-mais-e/",
    89: "o-comercio-soube-extrair-um-bom-proveito-da-interatividade-propria-meio-tecnologico/",
    90: "elaborada-em-1969-releitura-contida-na-figura-2-revela-aspectos/",
}

# resoluções vistas na busca cuja letra não pudemos conferir ou que, pelo resumo exibido,
# podem apontar letra diferente do gabarito (entram só em fontes_consultadas, nunca em recursos)
SO_FONTE = {
    35: [DESC + "em-textos-de-diferentes-generos-algumas-estrategias-argumentativas/"],
}


def _rotulo(k):
    if isinstance(k, str):
        return f"questão {k[:-1]} de {'inglês' if k.endswith('i') else 'espanhol'}"
    return f"questão {k}"


def registrar():
    for k, s in SLUG.items():
        novo(f"desc{k}", f"Resolução da {_rotulo(k)} do 1º dia do ENEM 2017 (Descomplica)", DESC + s, "comentario")


def tem_fonte(k):
    return k in SLUG


def fontes(k):
    """URLs consultadas para a questão k (só as que apareceram nas buscas)."""
    us = [DESC + SLUG[k]] if k in SLUG else []
    return tuple(us + SO_FONTE.get(k, []))


def recs(k, *extras):
    """Recursos do estudante: Descomplica no trecho 'correta' e, se houver, recursos extras (chave, trecho)."""
    r = [rec(f"desc{k}", "correta", "Descomplica")] if k in SLUG else []
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(k, *extras):
    """Recursos do professor: a mesma resolução e as leituras extras."""
    ch = ([f"desc{k}"] if k in SLUG else []) + list(extras)
    return recp(*ch)


def _banco():
    s = (RAIZ / "data/banco_questoes.js").read_text()
    i = s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
    return {q["id"]: q for q in json.JSONDecoder().raw_decode(s[i:].lstrip(" ="))[0]}


_B = None
AREA = {"LC": "Linguagens", "CH": "Ciências Humanas"}


def inep(k):
    """Linha '**Dados do INEP:**' montada a partir do banco (habilidade e dificuldade da questão)."""
    global _B
    if _B is None:
        _B = _banco()
    if isinstance(k, str):
        qid = f"2017-regular-D1-CD1-Q{int(k[:-1]):03d}-" + ("ingles" if k.endswith("i") else "espanhol")
    else:
        qid = f"2017-regular-D1-CD1-Q{k:03d}"
    q = _B[qid]
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    partes = []
    if h.get("chave"):
        area, hab = h["chave"].split(" ", 1)
        partes.append(f"habilidade {hab} de {AREA.get(area, area)}")
    if d.get("nivel"):
        partes.append(f"dificuldade {d['nivel'].lower()} (nota equivalente {d['nota_equivalente']})")
    return "\n\n**Dados do INEP:** " + "; ".join(partes) + "." if partes else ""


def sem_fonte(c1, c2, letra, abre=None):
    """Nota da análise com a conferência por dois caminhos (regra 8).

    abre: primeira frase alternativa (para questão cuja única resolução vista não pôde ser conferida).
    """
    if abre is None:
        abre = ("não encontramos resolução publicada desta questão nas buscas desta sessão "
                "(o limite de buscas acabou antes).")
    return ("\n\n**Fontes:** " + abre + " "
            f"Resolvemos por dois caminhos: (1) {c1}; (2) {c2}. "
            f"Os dois levam à letra {letra}, que é o gabarito oficial.")
