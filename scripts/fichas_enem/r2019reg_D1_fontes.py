"""ENEM 2019, aplicação regular, 1º dia (caderno 1, azul): URLs achadas nas buscas e funções comuns dos lotes.

Cada URL abaixo apareceu num resultado de busca desta sessão (nada montado à mão).
"""
import json
from pathlib import Path

from base import novo, rec, recp

PROVA = "2019_regular_D1_CD1"
RAIZ = Path(__file__).resolve().parents[2]
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2019/primeiro-dia/"

# chave da questão -> final do endereço da resolução da Descomplica
SLUG = {
    "1i": "ao-discutir-sobre-influencia-de-animais-de-estimacao-no-bem-estar-ser-humano-autora-fim/",
    "2i": "ao-abordar-o-assunto-obesidade-em-uma-secao-de-jornal-o-autor/",
    "3i": "cancao-muitas-vezes-e-uma-forma-de-manifestar-sentimentos-e-emocoes-da-vida-cotidiana/",
    "4i": "valores-culturais-de-um-povo-revelam-sua-forma-de-ser-agir-e-pensar-na-concepcao-da-autora/",
    "5i": "no-cartum-o-estudante-faz-uma-pergunta-usando-turn-thing-por/",
    "1e": "nessa-estrofe-o-poeta-e-dramaturgo-espanhol-manuel-machado-reflete-acerca/",
    "2e": "o-texto-aponta-caracteristicas-e-interesses-da-geracao-y-nele-expressao-dejar-su-huella-refere/",
    "3e": "fabula-e-um-genero-de-ampla-divulgacao-frequentemente-revisitado-com-diversos-objetivos/",
    "4e": "gastronomia-e-uma-das-formas-de-expressao-cultural-de-um-povo-nesse-poema-ao-personificar/",
    "5e": "considerando-necessidade-de-assumir-uma-conduta-mais-responsavel-com-o-meio-ambiente-paul-bomini/",
    6: "pela-analise-conteudo-constata-se-que-essa-campanha-publicitaria-tem-como-funcao-social/",
    7: "essa-letra-de-cancao-foi-composta-especialmente-para-uma-campanha-de-combate-violencia-contra/",
    8: "considerando-o-objetivo-da-carta-de-tobias-gregson-sequencia-de-enunciados-negativos-presente/",
    9: "8795/",
    10: "essa-campanha-se-destaca-pela-maneira-como-utiliza-linguagem-para-conscientizar-sociedade-da/",
    11: "relacao-entre-os-elementos-tradicionais-e-modernos-nos-jogos-dos-povos-indigenas-desencadeou/",
    12: "o-texto-exemplifica-obra-de-um-artista-surda-que-promove-uma-experiencia-de-leitura-inovadora/",
    13: "o-fragmento-da-peca-teatral-de-oswald-de-andrade-ironiza-reacao-da-sociedade-brasileira-dos-anos/",
    14: "viagem-e-ausencia-remetem-um-repertorio-poetico-tradicional-no-poema-voz-lirica-dialoga/",
    15: "funcao-da-linguagem-que-predomina-nesse-texto-se-caracteriza-por/",
    16: "nessa-cronica-o-efeito-de-humor-e-basicamente-construido-por-uma/",
    17: "de-acordo-com-esse-infografico-redes-sociais-estimulam-diferentes-comportamentos-dos-usuarios/",
    18: "criacao-de-softwares-livres-contribui-para-producao-conhecimento-na-sociedade-porque/",
    19: "sobre-o-compartilhamento-parental-excessivo-em-midias-sociais-o-texto-destaca/",
    20: "entre-novas-possibilidades-promovidas-pelo-desenvolvimento-de-novas-tecnologias-o-texto-destaca/",
    21: "escrita-na-decada-de-1960-narrativa-poe-em-evidencia-uma-dramaticidade-centrada-na/",
    22: "com-apuro-formal-o-poema-tece-um-conjunto-semantico-que-metaforiza-atitude-feminina-de/",
    23: "nesse-cartaz-o-uso-da-imagem-calcado-aliada-ao-texto-verbal-tem-o-objetivo-de/",
    24: "todo-genero-apresenta-elementos-constitutivos-que-condicionam-seu-uso-em-sociedade/",
    25: "noticia-relata-um-evento-cultural-que-marca/",
    26: "8871/",
    27: "educacao-para-saude-pressupoe-adocao-de-comportamentos-com-base-na-interacao-de-fatores/",
    28: "tracando-genese-simbolica-de-sua-cidade-o-narrador-imprime-ao-texto-um-sentido-estetico/",
    29: "no-contexto-das-novas-tecnologias-de-informacao-e-comunicacao-circulacao-de-saberes-depende-da/",
    30: "relacionando-se-ideias-dos-textos-respeito-da-historia-e-memoria-das-linguas-quanto-formacao/",
    31: "na-obra-cabeca-de-touro-o-material-descartado-torna-se-objeto-de-arte-por-meio-da/",
    32: "para-convencer-o-leitor-de-que-o-exercicio-fisico-e-importante-o-autor-usa-estrategia-de-divulgar/",
    33: "reconhecido-pela-linguagem-impressionista-raul-pompeia-desenvolveu-na-prosa-poetica-em-que/",
    34: "considerando-informacoes-no-texto-e-aspectos-historicos-e-formacao-da-lingua-atual-escrita-dos/",
    35: "preocupacao-excessiva-com-o-peso-corporal-pode-provocar-o-desenvolvimento-de-disturbios/",
    36: "utilizando-chocolate-derretido-como-materia-prima-essa-obra-de-vick-muniz-reproduz-celebre/",
    37: "o-texto-aborda-tematica-das-tecnologias-da-informacao-e-comunicacao-especificamente-o-uso-de/",
    38: "o-exito-e-limitacoes-da-tecnologia-utilizada-na-composicao-conto-evidenciam/",
    39: "8850/",
    40: "o-documento-de-marinetti-de-1909-propoe-os-referenciais-esteticos-futurismo-que-valorizam/",
    41: "incorporando-o-devaneio-da-personagem-o-narrador-compoe-uma-alegoria-que-representa-o-anseio-de/",
    42: "como-estrategia-de-progressao-texto-o-autor-simula-uma-interlocucao-com-o-publico-leitor-ao-reco/",
    43: "o-texto-tem-o-formato-de-uma-carta-de-jogo-e-apresenta-dados-respeito-de-marcelo-gleiser/",
    44: "nesse-texto-mobilizacao-uso-padrao-das-formas-verbais-e-pronominais/",
    45: "nesses-versos-ha-uma-exaltacao-ao-sertao-cariri-em-uma-ambientacao-linguisticamente-apoiada/",
    70: "no-texto-o-tratamento-predominante-na-midia-sobre-relacao-entre-saude-e-corpo/",
    85: "produzida-no-chile-no-final-da-decada-de-1970-imagem-expressa-um-conflito-entre-culturas/",
}

# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {
    "1i": "https://plataformaassaad.com.br/?p=12087", "2i": "https://plataformaassaad.com.br/?p=12089",
    "3i": "https://plataformaassaad.com.br/?p=12091", "4i": "https://plataformaassaad.com.br/?p=12093",
    "5i": "https://plataformaassaad.com.br/?p=12095",
    "1e": "https://plataformaassaad.com.br/questao-001-caderno-azul-do-enem-2019-dia-1-espanhol/",
    "2e": "https://plataformaassaad.com.br/?p=12103", "3e": "https://plataformaassaad.com.br/?p=12105",
    "4e": "https://plataformaassaad.com.br/?p=12107", "5e": "https://plataformaassaad.com.br/?p=12109",
    6: "https://plataformaassaad.com.br/?p=12123", 8: "https://plataformaassaad.com.br/?p=12127",
    9: "https://plataformaassaad.com.br/?p=12129",
    10: "https://plataformaassaad.com.br/questao-010-caderno-azul-do-enem-2019-dia-1/",
    11: "https://plataformaassaad.com.br/questao-11-caderno-azul-do-enem-2019-dia-1/",
    12: "https://plataformaassaad.com.br/?p=12293", 13: "https://plataformaassaad.com.br/?p=12295",
    15: "https://plataformaassaad.com.br/?p=12299", 16: "https://plataformaassaad.com.br/?p=12301",
    17: "https://plataformaassaad.com.br/?p=12303", 18: "https://plataformaassaad.com.br/?p=12305",
    20: "https://plataformaassaad.com.br/?p=12309", 22: "https://plataformaassaad.com.br/?p=12313",
    26: "https://plataformaassaad.com.br/?p=12417", 27: "https://plataformaassaad.com.br/?p=12419",
    29: "https://plataformaassaad.com.br/?p=12423", 30: "https://plataformaassaad.com.br/?p=12425",
    34: "https://plataformaassaad.com.br/?p=12510", 36: "https://plataformaassaad.com.br/?p=12514",
    39: "https://plataformaassaad.com.br/?p=12520", 41: "https://plataformaassaad.com.br/?p=12549",
    42: "https://plataformaassaad.com.br/?p=12551",
}

# outras resoluções que a busca mostrou para uma questão específica
OUTRAS = {
    "5e": [("agatha5e", "El Hombre Electrónico: resolução comentada (Projeto Agatha Edu)",
            "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/arte-visual/01-enem-2019-el-hombre-electronico.php")],
    6: [("agatha6", "Questão 6: resolução comentada (Projeto Agatha Edu)",
         "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/elementos-textuais/03-enem-2019-pela-analise-do-conteudo-constata-se-que-essa-campanha-publicitaria-tem-como-funcao-social.php")],
    9: [("agatha9", "Questão 9: resolução comentada (Projeto Agatha Edu)",
         "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/educacao-fisica/15-enem-2019-midias-aliadas-ou-inimigas-da-educacao-fisica-escolar.php")],
    11: [("agatha11", "Questão 11: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/educacao-fisica/16-enem-2019-esporte-e-cultura-analise-acerca-da-esportivizacao-de-praticas-corporais-nos-jogos-indigenas.php")],
    13: [("agatha13", "Questão 13: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/literatura/modernismo/01-enem-2019-o-fragmento-da-peca-teatral-de-oswald-de-andrade-ironiza-a-reacao-da-sociedade-brasileira-dos-anos.php")],
    15: [("agatha15", "Questão 15: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/funcoes-da-linguagem/01-enem-2019-o-instituto-de-arte-de-chicago-disponibilizou-para-visualizacao-on-line-compartilhamento-ou-download-sob.php")],
    17: [("agatha17", "Questão 17: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/linguagem-nao-verbal/02-enem-2019-de-acordo-com-esse-infografico-as-redes-sociais-estimulam-diferentes-comportamentos-dos.php")],
    18: [("agatha18", "Questão 18: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/tecnologia-da-informacao-2/01-enem-2019-a-criacao-de-softwares-livres-contribui-para-a-producao-do-conhecimento-na-sociedade-porque.php")],
    20: [("agatha20", "Questão 20: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/tecnologia-da-informacao-2/03-enem-2019-o-projeto-data-viva-consiste-na-oferta-de-dados-oficiais-sobre-exportacoes-atividades-economicas.php")],
    22: [("agatha22", "Questão 22: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/literatura/modernismo/02-enem-2019-com-apuro-formal-o-poema-tece-um-conjunto-semantico-que-metaforiza-a-atitude-feminina-de.php")],
    26: [("agatha26", "Questão 26: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/intertextualidade/01-enem-2019-na-comparacao-entre-os-textos-conclui-se-que-as-regras-do-estatuto-do-idoso.php")],
    36: [("agatha36", "Questão 36: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/artes/arte-contemporanea/05-enem-2019-utilizando-chocolate-derretido-como-materia-prima-essa-obra-de-vick-muniz-reproduz-a-celebre.php")],
    41: [("agatha41", "Questão 41: resolução comentada (Projeto Agatha Edu)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/literatura/contemporanea/03-enem-2019-ela-nasceu-lesma-vivia-no-meio-das-lesmas-mas-nao-estava-satisfeita-com-sua-condicao-nao.php")],
}

# resoluções consultadas que discordam do gabarito oficial (só em fontes_consultadas, nunca em recursos)
DIVERGENTES = {
    42: "https://projetoagathaedu.com.br/resolucao-questoes-enem/linguagens/coesao-textual/01-enem-2019-como-estrategia-de-progressao-do-texto-o-autor-simula-uma-interlocucao-com-o-publico-leitor-ao-recorrer-a.php",
}


def _rotulo(k):
    if isinstance(k, str):
        lingua = "inglês" if k.endswith("i") else "espanhol"
        return f"questão {k[:-1]} de {lingua}"
    return f"questão {k}"


def registrar():
    for k, s in SLUG.items():
        novo(f"desc{k}", f"Resolução da {_rotulo(k)} do 1º dia do ENEM 2019 (Descomplica)", DESC + s, "comentario")
    for k, u in ASS.items():
        novo(f"ass{k}", f"{_rotulo(k).capitalize()} do ENEM 2019: resolução comentada (Plataforma Assaad)", u, "comentario")
    for lista in OUTRAS.values():
        for chave, titulo, url in lista:
            novo(chave, titulo, url, "comentario")


def fontes(k):
    """URLs consultadas para a questão k (só as que apareceram nas buscas)."""
    us = []
    if k in SLUG:
        us.append(DESC + SLUG[k])
    if k in ASS:
        us.append(ASS[k])
    us += [u for _, _, u in OUTRAS.get(k, [])]
    if k in DIVERGENTES:
        us.append(DIVERGENTES[k])
    return tuple(us)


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
        qid = f"2019-regular-D1-CD1-Q{int(k[:-1]):03d}-" + ("ingles" if k.endswith("i") else "espanhol")
    else:
        qid = f"2019-regular-D1-CD1-Q{k:03d}"
    q = _B[qid]
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    area, hab = (h.get("chave") or " ").split(" ", 1)
    partes = [f"habilidade {hab} de {AREA.get(area, area)}"] if h.get("chave") else []
    if d.get("nivel"):
        partes.append(f"dificuldade {d['nivel'].lower()} (nota equivalente {d['nota_equivalente']})")
    return "\n\n**Dados do INEP:** " + "; ".join(partes) + "." if partes else ""


def recs(k, trecho_ass="analise"):
    """Recursos do estudante: Descomplica na resposta certa; Assaad e Agatha no trecho indicado."""
    r = []
    if k in SLUG:
        r.append(rec(f"desc{k}", "correta", "Descomplica"))
    for chave, _, _ in OUTRAS.get(k, []):
        r.append(rec(chave, "analise", "Projeto Agatha Edu"))
    if k in ASS:
        r.append(rec(f"ass{k}", trecho_ass, "Plataforma Assaad"))
    return r


def recsp(k):
    """Recursos do professor: as mesmas resoluções."""
    ch = ([f"desc{k}"] if k in SLUG else []) + [c for c, _, _ in OUTRAS.get(k, [])] + ([f"ass{k}"] if k in ASS else [])
    return recp(*ch)


# --- URLs acrescentadas a partir do lote 6 (todas vistas nas buscas desta sessão) ---
SLUG.update({
    46: "concepcao-apresentada-considera-existencia-de-uma-nova-epoca-geologica-concebida-partir-da/",
    47: "geracao-de-imagens-por-meio-da-tecnologia-ilustrada-depende-da-variacao-doa/",
    48: "relacao-entre-ser-humano-e-natureza-ressaltada-no-texto-refletia-permanencia-da-seguinte/",
    49: "qual-solucao-para-o-problema-apresentado-garante-produtividade-da-agricultura-moderna/",
    50: "hospitalidade-pura-consiste-em-acolher-aquele-que-chega-antes-de-lhe-impor-condicoes/",
    51: "o-sentido-geral-e-fundamental-direito-conforme-foi-destacado-refere-se/",
    52: "considerando-formacao-espaco-atlantico-esse-produto-exemplifica-historicamente/",
    53: "os-paises-mencionados-no-texto-justificam-sua-pretensao-com-base-na-seguinte-caracteristica-comum/",
    54: "dificilmente-passa-se-uma-noite-sem-que-algum-sitiante-tenha-seu-celeiro-ou-sua-planilha-de-cereais/",
    55: "no-processo-de-independencia-brasil-o-caso-mencionado-e-emblematico-porque-evidencia/",
    68: "no-texto-estrategias-territoriais-dos-grupos-de-remanescentes-de-quilombo-visam-garantir/",
    74: "o-texto-aponta-que-subjetivacao-se-efetiva-numa-dimensao/",
    76: "partir-da-analise-da-autora-no-encontro-das-temporalidades-historicas-evidencia-se/",
    78: "releitura-realizada-pela-poeta-inverte-seguintes-ideias-centrais-pensamento-kantiano/",
    80: "mobilizacao-analisada-representou-um-alerta-na-medida-em-que-acao-popular-questionava/",
    81: "na-materia-o-jornalista-informa-uma-mudanca-na-dinamica-trafico-atlantico-que-esta-relacionada/",
    84: "declaracao-citada-no-texto-introduziu-uma-nova-concepcao-nas-relacoes-internacionais-ao/",
    90: "o-texto-demonstra-que-o-problema-alimentar-apresentado-tem-uma-dimensao-politica-por-estar-associado/",
})
# número da página (?p=) da Plataforma Assaad que a busca associou a cada questão
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    46: 12559, 47: 12561, 48: 12563, 49: 12565, 50: 12567, 51: 12580, 52: 12582, 53: 12586,
    54: 12584, 55: 12588}.items()})
_AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
OUTRAS.update({k: [(f"agatha{k}", f"Questão {k}: resolução comentada (Projeto Agatha Edu)", _AG + u)] for k, u in {
    48: "filosofia/moderna-1/06-enem-2019-dizem-que-humboldt-naturalista-do-seculo-xix-maravilhado-pela-geografia-flora-e-fauna.php",
    51: "sociologia/direito/01-enem-2019-em-sentido-geral-e-fundamental-direito-e-a-tecnica-da-coexistencia-humana-isto-e-a-tecnica.php",
    52: "historia/colonia-1/13-enem-2019-o-processamento-da-mandioca-era-uma-atividade-ja-realizada-pelos-nativos-que-viviam-no.php",
    54: "historia/contemporanea-1/08-enem-2019-dificilmente-passa-se-uma-noite-sem-que-algum-sitiante-tenha-seu-celeiro-ou-sua-pilha-de.php",
    55: "historia/primeiro-reinado/03-enem-2019-entre-os-combatentes-estava-a-mais-famosa-heroina-da-independencia-nascida-em-feira-de.php",
    58: "filosofia/medieval/01-enem-2019-de-fato-nao-e-porque-o-homem-pode-usar-a-vontade-livre-para-pecar-que-se-deve-supor-que-deus-concedeu.php",
}.items()})

# --- acrescentadas no lote 7 ---
SLUG.update({
    56: "dinamica-de-transformacao-da-geografia-das-industrias-descrita-expoes-complementaridade-entre/",
    57: "no-hemisferio-sul-sequencia-latitudinal-dos-desertos-representada-na-imagem-sofre-uma-interrupcao/",
    58: "nesse-texto-o-filosofo-cristao-agostinho-de-hipona-sustenta-que-punicao-divina-tem-como/",
    59: "divisao-politica-mundo-como-representada-na-imagem-seria-possivel-caso-o-planeto/",
    60: "no-texto-o-espaco-descrito-se-caracteriza-pela-associacao-entre-ampliacao-das-atividades-urbanas/",
    61: "sao-identificadas-nos-textos-respectivamente-seguintes-posturas-em-relacao-natureza/",
    77: "manifestacao-artistica-expressa-na-imagem-e-apresentada-no-texto-integra-um-movimento/",
})
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    56: 12590, 57: 12592, 58: 12594, 59: 12596, 60: 12598, 61: 12763}.items()})


def sem_fonte(c1, c2, letra):
    """Nota da análise para questão sem resolução publicada achada (regra 8: dois caminhos)."""
    return (f"\n\n**Fontes:** não encontramos resolução publicada desta questão nas buscas desta sessão "
            f"(a cota de buscas acabou antes). Resolvemos por dois caminhos: (1) {c1}; (2) {c2}. "
            f"Os dois levam à letra {letra}, que é o gabarito oficial.")


# --- acrescentadas na rodada de links das questões que estavam sem fonte (todas vistas nas buscas) ---
SLUG.update({
    62: "praticas-descritas-no-texto-sao-incompativeis-com-dinamica-de-uma-sociedade-laica-e-democratica/",
    63: "entre-os-seculos-xvi-e-xix-diferentes-concepcoes-sobre-relacoes-entre-estado/",
    64: "em-contraponto-uma-interpretacao-idealizada-o-texto-aponta-para-seguinte-dimensao-fundamental/",
    65: "o-texto-aponta-uma-inovacao-na-teoria-politica-na-epoca-moderna-na-distincao-entre/",
    66: "segundo-o-texto-duas-caracteristicas-da-concepcao-da-politica-publica-analisada-sao/",
    67: "os-textos-abordam-um-questionamento-da-construcao-da-modernidade-que-defende-um-modelo/",
    69: "dinamica-de-ocupacao-territorial-descrita-foi-decorrente-da/",
    71: "condicao-para-inclusao-dos-trabalhadores-no-novo-processo-produtivo-descrito/",
    72: "de-acordo-com-os-artigos-dispositivo-legal-apresentado-o-sistema-eleitoral-instituido-no-inicio/",
    73: "com-o-objetivo-de-se-fortalecer-instituicao-mencionada-no-texto-adotou-praticas-descritas/",
    75: "os-textos-indicam-uma-relacao-da-sociedade-diante-da-natureza-caracterizada-pela/",
    79: "nas-cidades-estado-da-antiguidade-classica-proporcao-de-cidadaos-descrita-no-texto-e-explicada/",
    82: "tratava-se-agora-de-construir-um-ritmo-novo-para-tanto-era-necessario-convocar-todas-forcas/",
    83: "no-texto-ha-uma-critica-ao-seguinte-aspecto-mundo-globalizado/",
    86: "tatica-adotada-pela-inglaterra-seculo-xvi-conforme-citada-no-texto-foi-o-meio-encontrado-para/",
    87: "estrategia-defendida-no-texto-para-reduzir-o-problema-social-apontado-consiste-em/",
    88: "acao-estatal-que-contribui-para-o-aproveitamento-bonus-demografico-e-o-estimulo/",
    89: "o-fenomeno-descrito-esta-relacionado-ao-fato-de-cidade-citada-ter-uma-posicao-geografica-condicion/",
})
# Assaad: só as páginas que o resultado da busca ligou explicitamente à questão
ASS.update({k: f"https://plataformaassaad.com.br/?p={v}" for k, v in {
    64: 12769, 66: 12779, 73: 12844, 79: 12915, 83: 12935, 86: 12941, 87: 12943, 88: 12945, 89: 12947}.items()})
ASS.update({
    63: "https://plataformaassaad.com.br/questao-63-caderno-azul-do-enem-2019-dia-1/",
    69: "https://plataformaassaad.com.br/questao-69-caderno-azul-do-enem-2019-dia-1/",
})
OUTRAS.update({k: [(f"agatha{k}", f"Questão {k}: resolução comentada (Projeto Agatha Edu)", _AG + u)] for k, u in {
    62: "sociologia/cidadania/02-enem-2019-a-maior-parte-das-agressoes-e-manifestacoes-discriminatorias-contra-as-religioes-de-matrizes.php",
    63: "sociologia/politica-e-estado/02-enem-2019-entre-os-seculos-xvi-e-xix-diferentes-concepcoes-sobre-as-relacoes-entre-estado.php",
    64: "filosofia/filosofia-da-ciencia/01-enem-2019-a-lenda-diz-que-em-um-belo-dia-ensolarado-newton-estava-relaxando-sob-uma-macieira.php",
    65: "filosofia/moderna-1/02-enem-2019-para-maquiavel-quando-um-homem-decide-dizer-a-verdade-pondo-em-risco-a-propria.php",
    66: "sociologia/politica-e-estado/01-enem-2019-a-criacao-do-sistema-unico-de-saude-sus-como-uma-politica-para-todos-constitui-se-uma-das-mais.php",
    67: "filosofia/moderna-1/03-enem-2019-os-textos-abordam-um-questionamento-da-construcao-da-modernidade-que-defende-um-modelo.php",
    69: "sociologia/movimentos-sociais/05-enem-2019-localizado-a-160-km-da-cidade-de-porto-velho-capital-do-estado-de-rondonia-nos-limites-da.php",
    71: "historia/contemporanea-1/07-enem-2019-no-sistema-capitalista-as-muitas-manifestacoes-de-crise-criam-condicoes-que-forcam-a.php",
    72: "sociologia/democracia-e-estado/02-enem-2019-art-90-as-nomeacoes-dos-deputados-e-senadores-para-a-assemblei-geral-dos-conselhos-gerais-das.php",
    75: "sociologia/cultura/02-enem-2019-os-textos-indicam-uma-relacao-da-sociedade-diante-da-natureza-caracterizada-pela.php",
    86: "historia/moderna-1/11-enem-2019-a-ocasiao-fez-o-ladrao-francis-drake-travava-sua-guerra-de-pirataria-contra-a-espanha.php",
}.items()})


def com_fonte(c1, c2, letra):
    """Nota da análise quando a resolução publicada foi achada depois de a ficha ter sido resolvida sozinha."""
    return (f"\n\n**Fontes:** a resolução publicada da Descomplica (link nos recursos, com as demais resoluções achadas) "
            f"chega à letra {letra}, a mesma do gabarito oficial. Antes de achá-la, já tínhamos resolvido por dois caminhos: "
            f"(1) {c1}; (2) {c2}. Os dois também levam à letra {letra}.")
