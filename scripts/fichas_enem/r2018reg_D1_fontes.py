"""ENEM 2018, aplicação regular, 1º dia (caderno 1, azul): URLs achadas nas buscas e funções comuns dos lotes.

Cada URL abaixo apareceu num resultado de busca (WebSearch) desta sessão; nenhuma foi montada à mão.
Chave da questão: "1i".."5i" (inglês), "1e".."5e" (espanhol), 6..90 (número da questão).
"""
import json
from pathlib import Path

from base import novo, rec, recp

PROVA = "2018_regular_D1_CD1"
RAIZ = Path(__file__).resolve().parents[2]
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2018/primeiro-dia/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# chave da questão -> final do endereço da resolução da Descomplica (como apareceu na busca)
SLUG = {
    "1i": "relacao-dos-vocabularios-shower-bus-e-homeless-no-texto-refere-se/",
    "2i": "no-cartum-critica-esta-no-fato-de-sociedade-exigir-adolescente-que/",
    "3i": "poetisa-kamala-das-como-muitos-escritores-indianos-escreve-suas-obras-em-ingles-apesar-de-essa/",
    "4i": "com-o-impacto-das-tecnologias-e-ampliacao-das-redes-sociais-consumidores-encontram-na-internet-po/",
    "5i": "o-romance-1984-descreve-os-perigos-de-um-estado-totalitario/",
    "1e": "na-introducao-romance-o-narrador-resgata-lembrancas-de-placida-linero-relacionadas-seu-filho-s/",
    "2e": "no-texto-alguns-dos-beneficios-de-se-utilizar-estruturas-pre-moldadas-na-construcao-de-altos-edific/",
    "3e": "acoes-solidarias-contribuem-para-o-enfrentamento-de-problemas-sociais/",
    "4e": "na-regiao-da-catalunha-espanha-convivem-duas-linguas-oficiais-o-catalao-e-o-espanhol/",
    "5e": "ao-elencar-algumas-frases-proferidas-durante-protestos-na-espanha-o-enunciador-transcreve-de-forma/",
    6: "defendendo-ideia-de-que-os-direitos-humanos-devem-ser-o-alicerce-para-todo-o-progresso-direto/",
    7: "utilizacao-de-determinadas-variedades-linguisticas-em-campanhas-educativas-tem-funcao-de-atingir/",
    8: "nesse-texto-associacao-de-vocabulos-da-lingua-portuguesa-determinados-dias-da-semana-remete-ao/",
    9: "ao-abordar-postura-internauta-brasileiro-mapeada-por-meio-de-uma-pesquisa-em-plataformas-virtua/",
    10: "na-literatura-de-tematica-negra-produzida-no-brasil-e-recorrente-presenca-de-elementos-que-tradu/",
    11: "nos-textos-concepcao-de-body-art-esta-relacionada-intencao-de/",
    12: "por-ser-multipla-e-apresentar-peculiaridades-de-acordo-com-intencao-emissor-linguagem-aprese/",
    13: "o-segundo-texto-que-propoe-uma-reflexao-sobre-o-primeiro-acerca-impacto-de-mudancas-no-estilo-de/",
    14: "quanto-materializacao-da-linguagem-apresentacao-de-dados-relativos-violencia-contra-mulher/",
    16: "na-apresentacao-da-paisagem-e-da-personagem-o-narrador-estabelece-uma-correlacao-de-sentidos-em-que/",
    17: "nesse-fragmento-fim-de-atrair-atencao-leitor-e-de-estabelecer-um-fio-condutor-de-sentido-o/",
    18: "entre-estrategias-argumentativas-utilizadas-para-sustentar-tese-apresentada-nesse-fragmento-de/",
    19: "internet-proporcionou-o-surgimento-de-novos-paradigmas-sociais-e-impulsionou-modificacao-de-outr/",
    20: "situacao-narrada-revela-uma-tensao-fundamentada-na-perspectiva/",
    21: "o-uso-da-norma-padrao-na-letra-hino-nacional-brasil-e-justificado-por-tratar-se-de-um/",
    22: "fotografia-exibe-fachada-de-um-supermercado-em-foz-iguacu-cuja-localizacao-transfronteirica/",
    23: "o-romance-de-1939-traz-cena-tipos-e-situacoes-que-espelham-o-rio-de-janeiro-daquela-epoca/",
    24: "o-cumprimento-da-funcao-referencial-da-linguagem-e-uma-marca-caracteristica-genero-resumo-de-arti/",
    25: "imagem-integra-uma-adaptacao-em-quadrinhos-da-obra-grande-sertao-veredas-de-guimaraes-rosa/",
}

# páginas da Plataforma Assaad que a busca ligou explicitamente a cada questão
ASS = {
    "1i": "https://plataformaassaad.com.br/?p=13386", "2i": "https://plataformaassaad.com.br/?p=13396",
    "3i": "https://plataformaassaad.com.br/?p=13403", "4i": "https://plataformaassaad.com.br/?p=13407",
    "5i": "https://plataformaassaad.com.br/?p=13411",
    "1e": "https://plataformaassaad.com.br/?p=13488", "2e": "https://plataformaassaad.com.br/?p=13493",
    "3e": "https://plataformaassaad.com.br/?p=13498", "4e": "https://plataformaassaad.com.br/?p=13502",
    "5e": "https://plataformaassaad.com.br/?p=13504",
    6: "https://plataformaassaad.com.br/?p=13644", 7: "https://plataformaassaad.com.br/?p=13651",
    8: "https://plataformaassaad.com.br/?p=13666", 9: "https://plataformaassaad.com.br/?p=13670",
    10: "https://plataformaassaad.com.br/?p=13678", 11: "https://plataformaassaad.com.br/?p=13866",
    12: "https://plataformaassaad.com.br/?p=13878", 13: "https://plataformaassaad.com.br/?p=13886",
    15: "https://plataformaassaad.com.br/?p=13896", 17: "https://plataformaassaad.com.br/?p=14159",
    18: "https://plataformaassaad.com.br/?p=14172", 20: "https://plataformaassaad.com.br/?p=14192",
    21: "https://plataformaassaad.com.br/?p=14223", 22: "https://plataformaassaad.com.br/?p=14239",
    23: "https://plataformaassaad.com.br/?p=14541", 24: "https://plataformaassaad.com.br/?p=14543",
}

# resoluções do Projeto Agatha Edu que a busca mostrou para uma questão específica
AGATHA = {
    6: "linguagens/estrategias-argumentativas/05-enem-2018-a-declaracao-universal-dos-direitos-humanos-esta-completando-70-anos-em-tempos-de-desafios-crescentes.php",
    9: "linguagens/estrategias-argumentativas/03-enem-2018-ao-abordar-a-postura-do-internauta-brasileiro-mapeada-por-meio-de-uma-pesquisa-em-plataformas-virtuais-o.php",
    12: "linguagens/funcoes-da-linguagem/03-enem-2018-deficientes-visuais-ja-podem-ir-a-algumas-salas-de-cinema-e-teatros-para-curtir-em-maior-intensidade-as.php",
    13: "linguagens/intertextualidade/02-enem-2018-o-segundo-texto-que-propoe-uma-reflexao-sobre-o-primeiro-acerca-do-impacto-de-mudancas-no-estilo-de-vida.php",
    21: "linguagens/variacao-linguistica/02-enem-2018-o-uso-da-norma-padrao-na-letra-do-hino-nacional-do-brasil-e-justificado-por-tratar-se-de.php",
    23: "literatura/modernismo/06-enem-2018-o-trabalho-nao-era-penoso-colar-rotulos-meter-vidros-em-caixas-etiqueta-las-sela-las-envolve.php",
}

# resoluções vistas na busca que, segundo o trecho exibido, apontam letra diferente do gabarito oficial
# (entram só em fontes_consultadas, nunca em recursos)
DIVERGENTES = {
    15: [DESC + "o-processo-de-construcao-texto-formata-uma-mensagem-por-ele-dimensionada-uma-vez-que/"],
}
# resoluções vistas na busca cuja letra não pudemos conferir (só em fontes_consultadas)
SO_FONTE = {
    15: [AG + "linguagens/poesia/04-enem-2018-o-processo-de-construcao-do-texto-formata-uma-mensagem-por-ele-dimensionada-uma-vez-que.php"],
}


def _rotulo(k):
    if isinstance(k, str):
        return f"questão {k[:-1]} de {'inglês' if k.endswith('i') else 'espanhol'}"
    return f"questão {k}"


def registrar():
    for k, s in SLUG.items():
        novo(f"desc{k}", f"Resolução da {_rotulo(k)} do 1º dia do ENEM 2018 (Descomplica)", DESC + s, "comentario")
    for k, u in ASS.items():
        novo(f"ass{k}", f"{_rotulo(k).capitalize()} do ENEM 2018: resolução comentada (Plataforma Assaad)", u, "comentario")
    for k, u in AGATHA.items():
        novo(f"agatha{k}", f"{_rotulo(k).capitalize()} do ENEM 2018: resolução comentada (Projeto Agatha Edu)", AG + u, "comentario")


def tem_fonte(k):
    return k in SLUG or k in ASS or k in AGATHA


def fontes(k):
    """URLs consultadas para a questão k (só as que apareceram nas buscas)."""
    us = []
    if k in SLUG:
        us.append(DESC + SLUG[k])
    if k in ASS:
        us.append(ASS[k])
    if k in AGATHA:
        us.append(AG + AGATHA[k])
    us += DIVERGENTES.get(k, []) + SO_FONTE.get(k, [])
    return tuple(us)


def recs(k, trecho_ass="analise"):
    """Recursos do estudante: Descomplica na resposta certa; Agatha e Assaad no trecho indicado."""
    r = []
    if k in SLUG:
        r.append(rec(f"desc{k}", "correta", "Descomplica"))
    if k in AGATHA:
        r.append(rec(f"agatha{k}", "analise", "Projeto Agatha Edu"))
    if k in ASS:
        r.append(rec(f"ass{k}", trecho_ass, "Plataforma Assaad"))
    return r


def recsp(k):
    """Recursos do professor: as mesmas resoluções."""
    ch = ([f"desc{k}"] if k in SLUG else []) + ([f"agatha{k}"] if k in AGATHA else []) + ([f"ass{k}"] if k in ASS else [])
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
        qid = f"2018-regular-D1-CD1-Q{int(k[:-1]):03d}-" + ("ingles" if k.endswith("i") else "espanhol")
    else:
        qid = f"2018-regular-D1-CD1-Q{k:03d}"
    q = _B[qid]
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    partes = []
    if h.get("chave"):
        area, hab = h["chave"].split(" ", 1)
        partes.append(f"habilidade {hab} de {AREA.get(area, area)}")
    if d.get("nivel"):
        partes.append(f"dificuldade {d['nivel'].lower()} (nota equivalente {d['nota_equivalente']})")
    return "\n\n**Dados do INEP:** " + "; ".join(partes) + "." if partes else ""


def sem_fonte(c1, c2, letra, k=None):
    """Nota da análise com a conferência por dois caminhos (regra 8).

    Sem k: a primeira frase diz que não houve resolução publicada. Com k (questão cuja
    resolução foi achada numa rodada posterior): a primeira frase aponta as resoluções
    publicadas que estão nos recursos; o resto da nota fica igual.
    """
    if k is not None and tem_fonte(k):
        # sites com resolução desta questão, na mesma ordem em que aparecem nos recursos
        sites = [n for n, d in (("Descomplica", SLUG), ("Projeto Agatha Edu", AGATHA), ("Plataforma Assaad", ASS)) if k in d]
        abre = f"\n\n**Fontes:** há resolução publicada desta questão ({', '.join(sites)}; links nos recursos). "
    else:
        abre = "\n\n**Fontes:** não encontramos resolução publicada desta questão nas buscas desta sessão. "
    return (abre +
            f"Resolvemos por dois caminhos: (1) {c1}; (2) {c2}. "
            f"Os dois levam à letra {letra}, que é o gabarito oficial.")


# --- acrescentadas no lote 4 (todas vistas nas buscas desta sessão) ---
SLUG.update({
    26: "no-contexto-das-aulas-de-educacao-fisica-escolar-os-valores-olimpicos-e-paralimpicos-podem-ser-iden/",
    27: "no-titulo-proposto-para-esse-texto-de-divulgacao-cientifica-ao-dissociar-os-elementos-da-expressao/",
    28: "nessa-campanha-principal-estrategia-para-convencer-o-leitor-fazer-reciclagem-no-lixo-e-util/",
    29: "no-fotograma-de-man-ray-o-distanciamento-da-representacao-figurativa-que-se-refere-o-texto-l-ma/",
    30: "nesse-poema-de-stela-patrocinio-singularidade-da-expressao-lirica-manifesta-se-na/",
    31: "o-texto-indica-que-mudancas-na-praticas-corporais-especificamente-no-futebol/",
    32: "o-grupo-o-teatro-magico-apresenta-composicoes-autorais-que-tem-referencias-esteticas-rock-pop/",
    33: "os-generos-textuais-podem-ser-caracterizados-dentre-outros-fatores-por-seus-objetivos-esse-fragme/",
    34: "duas-imagens-sao-producoes-que-tem-ceramica-como-materia-prima-obra-estrutura-vertical-dupl/",
    35: "no-processo-de-elaboracao-poema-autora-confere-ao-eu-lirico-uma-identidade-que-aqui-representa/",
    36: "o-sujeito-poetico-questiona-o-uso-vocabulo-enseada-porque/",
    38: "num-texto-narrativo-sequencia-dos-fatores-contribui-para-o-progresso-tematica-no-fragmento-esse/",
    41: "nesse-texto-busca-se-convencer-o-leitor-mudar-seu-comportamento-por-meio-da-associacao-de-verbos/",
    42: "publicado-em-1979-o-texto-compartilha-com-outras-obras-da-literatura-brasileira-escritas-no-periodo/",
    43: "no-contexto-apresentado-relacao-entre-pratica-futebol-e-mulheres-e-caracterizada-por-um/",
    37: "da-perspectiva-usuario-o-pajuba-ganha-status-de-dialeto-caracterizando-se-como-elemento-de-patr/",
    39: "essa-imagem-ilustra-reacao-dos-celiacos-pessoas-sensiveis-ao-gluten-ao-ler-rotulos-de-alimentos/",
    40: "o-twitter-e-reconhecido-por-promover-o-compartilhamento-de-textos-nessa-noticia-essa-rede/",
    44: "segundo-o-texto-ferramenta-farejador-de-plagio-alcanca-seu-objetivo-por-meio-da/",
    45: "os-textos-destacam-inovar-artistica-proposta-por-stephen-lund-partir/",
})
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    37: 13583, 39: 13587, 44: 13756, 45: 13776}.items()})
# --- acrescentadas no lote 6 ---
SLUG.update({
    46: "no-contexto-historico-apresentado-exaltacao-da-ciencia-geografica-decorre-seu-uso-para-oa/",
    47: "existencia-em-jerusalem-de-um-hospital-voltado-para-o-alojamento/",
    48: "o-modelo-politico-das-sociedades-discutidas-no-texto-contrasta-com-o-estado-liberal-burgues-porqu/",
    49: "o-texto-apresenta-um-entendimento-acerca-dos-elementos-constitutivos-da-atividade-filosofo-que-s/",
    50: "esse-onibus-relaciona-se-ao-ato-praticado-em-1955-por-rosa-parks-apresentada-em-fotografia/",
    51: "o-texto-apresenta-uma-elaboracao-teorica-de-tomas-de-aquino-caracterizada-por/",
    52: "os-trechos-apresentam-divergencias-conceituais-entre-autores-que-sustentam-um-entendimento-segundo/",
    53: "maior-complexidade-dos-espacos-urbanos-contemporaneos-ressaltada-no-texto-explica-se-pela/",
    54: "criticas-desses-cronistas-ao-processo-de-colonizacao-portuguesa-na-america-estavam-relacionadas/",
    55: "o-texto-indica-que-durante-guerra-fria-relacoes-internas-em-um-mesmo-bloco-foram-marcados/",
    57: "praticas-culturais-narradas-remetem/",
})
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    46: 13864, 47: 13870, 48: 13872, 49: 13876, 50: 13880, 51: 13939, 52: 13942, 53: 13946,
    54: 13948, 55: 13950}.items()})
AGATHA.update({
    47: "historia/moderna-1/13-enem-2018-a-existencia-em-jerusalem-de-um-hospital-voltado-para-o-alojamento-e-o-cuidado-dos.php",
    48: "sociologia/democracia-e-estado/03-enem-2018-a-tribo-nao-possui-um-rei-mas-um-chefe-que-nao-e-chefe-de-estado-o-que-significa-isso.php",
    50: "sociologia/movimentos-sociais/09-enem-2018-esse-onibus-relaciona-se-ao-ato-praticado-em-1955-por-rosa-parks-apresentada-em-fotografia-ao.php",
    51: "filosofia/medieval/03-enem-2018-desde-que-tenhamos-compreendido-o-significado-da-palavra-deus-sabemos-de-imediato-que-deus-existe.php",
    52: "filosofia/moderna-1/09-enem-2018-os-trechos-apresentam-divergencias-conceituais-entre-autores-que-sustentam-um-entendimento.php",
    55: "historia/guerra-fria/02-enem-2018-os-sovieticos-tinham-chegado-a-cuba-muito-cedo-na-decada-de-1960-esgueirando-se-pela.php",
})

# --- acrescentadas no lote 7 ---
SLUG.update({
    56: "tecnica-descrita-foi-aplicada-na-seguinte-forma-de-representacao-espaco/",
    58: "em-um-momento-de-radicalizacao-politica-retorica-no-discurso-presidente-joao-goulart-proferid/",
    59: "o-desencadeamento-dessa-revolta-na-america-portuguesa-seiscentista-foi-o-resultado-doa/",
    60: "o-cenario-descrito-aponta-para-uma-crise-humanitaria-que-e-explicada-pelo-processo-de/",
    61: "considerando-decadas-de-1950-e-1960-no-brasil-os-trechos-dos-programas-psd-e-udn-convergiam/",
    62: "situacao-demografica-de-israel-e-muito-particular-desde-1967-esquerda/",
    63: "qual-caracteristica-meio-fisico-e-condicao-necessaria-para-distribuicao-espacial-fenomeno-re/",
    64: "pratica-historico-cultural-de-matriz-africana-descrita-no-texto-representava-uma/",
    65: "uma-mudanca-que-permitiu-aos-portos-adequarem-se-novas-necessidades-comerciais-apontadas-no-text/",
})
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    56: 14415, 58: 14423, 59: 14428, 60: 14437, 61: 13339, 62: 13343, 63: 13349, 64: 13353,
    65: 13356}.items()})
AGATHA.update({
    58: "historia/nova-republica/05-enem-2018-a-democracia-que-eles-pretendem-e-a-democracia-dos-privilegios-a-democracia-da.php",
    59: "historia/colonia-1/17-enem-2018-a-rebeliao-luso-brasileira-em-pernambuco-comecou-a-ser-urdida-em-1644-e-explodiu-em-13.php",
    64: "sociologia/cultura-e-diversidade-cultural/05-enem-2018-outra-importante-manifestacao-das-crencas-e-tradicoes-africanas-na-colonia-eram-os-objetos.php",
})

# --- acrescentadas no lote 8 ---
SLUG.update({
    66: "no-ambiente-cultural-antigo-regime-discussao-filosofica-mencionada-no-texto-tinha-como-uma-de/",
    67: "dinamica-hidrologica-expressa-no-grafico-demonstra-que-o-processo-de-urbanizacao-promove/",
    68: "no-contexto-da-conquista-conforme-analise/",
    69: "no-referido-texto-historico-manifestacao-cartunista-henfill-expressava-uma-critica-aoa/",
    70: "uma-manifestacao-contemporanea-fenomeno-descrito-no-texto-e-oa/",
    71: "eclosao-desse-conflito-foi-resultado-da-tensao-acumulada-na-marinha-brasil-peloa/",
    72: "o-texto-apresenta-um-novo-olhar-sobre-configuracao-da-floresta-amazonica-por-romper-com-ideia-de/",
    73: "situacoes-apresentadas-atestam-importancia-da-relacao-entre-topografia-e-oa/",
    74: "essa-imagem-foi-impressa-em-cartilha-escolar-durante-vigencia-estado/",
    75: "em-meados-seculo-xx-o-fenomeno-social-descrito-contribuiu-para-o-processo-europeu-de/",
})
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    66: 13360, 67: 13363, 68: 13368, 69: 13371, 70: 13374, 71: 13380, 72: 13681, 73: 13693,
    74: 13696, 75: 13699}.items()})
AGATHA.update({
    66: "historia/moderna-1/12-enem-2018-o-seculo-xviii-e-por-diversas-razoes-um-seculo-diferenciado-razao-e-experimentacao-se.php",
    69: "historia/ditadura-militar/01-enem-2018-no-referido-contexto-historico-a-manifestacao-do-cartunista-henfil-expressava-uma-critica.php",
    70: "sociologia/democracia-e-sociedade/03-enem-2018-a-primeira-fase-da-dominacao-da-economia-sobre-a-vida-social-acarretou-no-modo-de-definir-toda.php",
})

# Q40: o resumo da busca não deixou claro qual letra a Assaad defende; fica só nas fontes consultadas
SO_FONTE[40] = ["https://plataformaassaad.com.br/?p=13590"]
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    26: 14558, 27: 14565, 28: 14581, 29: 14597, 30: 14630, 31: 13561, 32: 13564, 33: 13567,
    34: 13570, 35: 13573, 43: 13754}.items()})
AGATHA.update({
    28: "linguagens/linguagem-nao-verbal/04-enem-2018-nessa-campanha-a-principal-estrategia-para-convencer-o-leitor-a-fazer-a-reciclagem-do-lixo.php",
    30: "linguagens/poesia/07-enem-2018-nesse-poema-de-stela-do-patrocinio-a-singularidade-da-expressao-lirica-manifesta-se-na.php",
    32: "artes/teatro/02-enem-2018-o-grupo-o-teatro-magico-apresenta-composicoes-autorais-que-tem-referencias-esteticas-do-rock-do-pop-e.php",
    33: "linguagens/elementos-textuais/04-enem-2018-a-trajetoria-de-liesel-meminger-e-contada-por-uma-narradora-morbida-surpreendentemente-simpatica-ao.php",
    34: "artes/arte-visual/02-enem-2018-as-duas-imagens-sao-producoes-que-tem-a-ceramica-como-materia-prima-a-obra-estrutura-vertical.php",
    35: "linguagens/poesia/06-enem-2018-no-processo-de-elaboracao-do-poema-a-autora-confere-ao-eu-lirico-uma-identidade-que-aqui-representa-a.php",
})

# --- acrescentadas na rodada de links (Q76-Q90; todas vistas nos resultados de busca desta rodada) ---
SLUG.update({
    76: "no-inicio-da-primeira-republica-legislacao-penal-vigente-evidenciava-se/",
    77: "qual-tipo-climatico-favorece-o-processo-de-alteracao-solo-descrito-no-texto/",
    78: "um-dos-fatores-que-contribuiram-para-efetivacao-da-medida-mencionada-no-texto-foi/",
    79: "remanescente-periodo-helenistico-maxima-apresentada-valoriza-seguinte-virtude/",
    80: "em-uma-leitura-que-extrapola-esfera-economica-o-autor-associa-acirramento-da-pobreza/",
    81: "ressignificacao-contemporanea-da-ideia-de-fronteira-compreende/",
    82: "de-acordo-com-informacoes-apresentadas-seca-de-2014-no-sudeste-teve-como-causa-natural/",
    83: "questao-da-eternidade-tal-como-abordada-pelo-autor-e-um-exemplo-da-reflexao-filosofica-sobre/",
    84: "erico-verissimo-tematiza-em-obra-ficcional-o-seguinte-aspecto-caracteristico-da-vida-politica/",
    85: "decisao-califa-al-mansur-754-775-de-construir-bagda-nesse-local-orientou-se-pela/",
    86: "que-tipo-de-intervencao-poder-publico-no-espaco-rural-e-capaz-de-reduzir-marginalizacao/",
    87: "o-anuncio-publicitario-da-decada-de-1940-reforca-os-seguintes-estereotipos-atribuidos-historicamente/",
    88: "considerando-diferencas-entre-extrativismo-vegetal-e-silvicultura/",
    89: "no-contexto-da-producao-cientifica-necessidade-de-reconstrucao-desse-modelo-conforme-exposto-no/",
    90: "metaforas-utilizadas-no-texto-referem-se-uma-concepcao-de-democracia-fundamentada-noa/",
})
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    76: 13703, 77: 13837, 79: 13842, 80: 13846, 81: 13849, 82: 13852, 83: 13856, 85: 14137,
    86: 14140, 87: 14156, 88: 14483, 89: 14487, 90: 14489}.items()})
AGATHA.update({
    81: "filosofia/contemporanea/06-enem-2018-a-ressignificacao-contemporanea-da-ideia-de-fronteira-compreende-a.php",
    83: "filosofia/medieval/04-enem-2018-nao-e-verdade-que-estao-ainda-cheios-de-velhice-espiritual-aqueles-que-nos-dizem-que-fazia-deus-antes.php",
    90: "sociologia/democracia-e-estado/04-enem-2018-um-dos-teoricos-da-democracia-moderna-hans-kelsen-considera-elemento-essencial-da-democracia-real.php",
})
