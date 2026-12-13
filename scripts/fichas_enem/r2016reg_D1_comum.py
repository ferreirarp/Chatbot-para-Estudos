#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): recursos e funções comuns aos lotes r2016reg_D1_*.

Em 2016 o 1º dia era Ciências Humanas (Q1-45) e Ciências da Natureza (Q46-90).
Todas as URLs registradas pelos lotes apareceram em resultados de busca desta sessão (WebSearch, dez. 2026);
nenhuma foi montada à mão. Este módulo não grava nada: cada lote chama salvar().
"""
import json
from pathlib import Path

from base import novo, rec, recp

PROVA = "2016_regular_D1_CD1"
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# Índice das questões do 1º dia no Descomplica (apareceu em várias buscas)
DESC_IDX = "https://descomplica.com.br/gabarito-enem/questoes/2016/primeiro-dia"
novo("desc16", "Prova do ENEM 2016, 1º dia: questões comentadas (Descomplica)", DESC_IDX, "comentario")

# Resoluções específicas de cada questão vistas nas buscas: n -> [(chave, título, url)]
LINKS = {}


def link(n, chave, titulo, url):
    """Registra uma resolução da questão n cuja URL apareceu numa busca desta sessão."""
    novo(chave, titulo, url, "comentario")
    LINKS.setdefault(n, []).append((chave, titulo, url))


def desc(n, url):
    link(n, f"d16_{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2016 (Descomplica)", url)


def ass(n, url):
    link(n, f"ass16_{n}", f"Questão {n}, caderno azul do ENEM 2016, dia 1 (Plataforma Assaad)", url)


def ag(n, titulo, url):
    link(n, f"ag16_{n}", f"ENEM 2016: {titulo} (Projeto Agatha)", url)


def pz(n, titulo, url):
    link(n, f"pz16_{n}", f"ENEM 2016: {titulo} (Profez)", url)


# Crédito de cada resolução, pelo começo da chave
_CRED = (("d16_", "Descomplica"), ("ass16_", "Plataforma Assaad"), ("ag16_", "Projeto Agatha"), ("pz16_", "Profez"))


def chaves(n):
    return [k for k, _t, _u in LINKS.get(n, [])]


def recs(n, *extras):
    """Recursos do estudante: a 1ª resolução explica a correta; as outras servem de análise extra.
    Sem resolução específica, entra o índice do Descomplica como dica de estudo."""
    r = []
    for i, k in enumerate(chaves(n)):
        cred = next(c for p, c in _CRED if k.startswith(p))
        r.append(rec(k, "correta" if i == 0 else "analise", cred))
    if not r:
        r.append(rec("desc16", "dica", "Descomplica"))
    for ch, trecho in extras:
        r.append(rec(ch, trecho))
    return r


def recsp(n, *extras):
    """Recursos do professor: as mesmas resoluções (ou o índice, se não houver) e leituras extras."""
    return recp(*((chaves(n) or ["desc16"]) + list(extras)))


def fontes(n, *extra):
    return tuple(u for _k, _t, u in LINKS.get(n, [])) + extra


# ---- dados do INEP lidos do banco (os mesmos que ver.py mostra) ----
_RAIZ = Path(__file__).resolve().parents[2]
_s = (_RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2016-regular-D1-CD1-Q")}
_AREA = {"CH": "Ciências Humanas", "CN": "Ciências da Natureza"}


def inep(n):
    """Parágrafo final da análise: habilidade, dificuldade (ou o descarte da nota)."""
    q = _B[f"2016-regular-D1-CD1-Q{n:03d}"]
    h, d = q.get("habilidade") or {}, q.get("dificuldade") or {}
    partes = []
    if h.get("chave"):
        area, hab = h["chave"].split(" ", 1)
        partes.append(f"habilidade {hab} de {_AREA.get(area, area)} ({h['texto'].rstrip('.')})")
    if d.get("nivel"):
        partes.append(f"dificuldade {d['nivel'].lower()} (nota equivalente {d['nota_equivalente']})")
    if q.get("descartada_da_nota"):
        partes.append("questão descartada do cálculo da nota pelo INEP (não anulada), com o motivo registrado "
                      f"nos dados do INEP: \"{q.get('motivo_descarte')}\"")
    return "\n\n**Dados do INEP:** " + "; ".join(partes) + "." if partes else ""


FONTE = ("\n\n**Fonte:** a resolução publicada desta questão (ver recursos) concorda com o gabarito oficial; "
         "a resposta foi refeita aqui antes de gravar.")


def sem_fonte(c1, c2, letra):
    """Nota da regra 8: sem resolução publicada encontrada, resolução por dois caminhos."""
    return ("\n\n**Fontes:** não encontramos resolução publicada desta questão nas buscas desta sessão "
            "(o limite de buscas acabou antes). "
            f"Resolvemos por dois caminhos: (1) {c1}; (2) {c2}. "
            f"Os dois levam à letra {letra}, que é o gabarito oficial.")


def nota(n, c1=None, c2=None):
    """FONTE quando há resolução publicada da questão n; senão, a nota da regra 8 (precisa de c1 e c2)."""
    if LINKS.get(n):
        return FONTE
    letra = _B[f"2016-regular-D1-CD1-Q{n:03d}"]["gabarito"]
    return sem_fonte(c1, c2, letra)


# ---- resoluções das questões 11 a 90 vistas nas buscas (endereços copiados dos resultados) ----
_D = "https://descomplica.com.br/gabarito-enem/questoes/2016/primeiro-dia/"
_AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
for _n, _s in {
    11: "a-eleicao-dos-novos-bens-ou-melhor-de-novas-formas-de-se-conceber-a-condicao-do-patrimonio-cultura/",
    12: "no-inicio-de-maio-de-2014-a-instalacao-da-plataforma-petrolifera-de-perfuracao-hysy-981/",
    13: "a-operacao-condor-esta-diretamente-vinculada-as-experiencias-historicas/",
    14: "a-regulacao-das-relacoes-de-trabalho-compoe-uma-estrutura-complexa/",
    17: "a-onu-faz-referencia-a-uma-projecao-cartografica-em-seu-logotipo/",
    18: "segundo-a-conferencia-de-quioto-os-paises-centrais-industrializados/",
    19: "dados-recentes-mostram-que-muitos-sao-os-paises-perifericos-que-dependem-dos-recursos/",
    20: "nunca-nos-tornaremos-matematicos-por-exemplo-embora-nossa-memoria-possua/",
    23: "fragmento-b91-nao-se-pode-banhar-duas-vezes-no-mesmo-rio-nem-substancia-mortal-alcancar-duas-vezes/",
    25: "a-promessa-da-tecnologia-moderna-se-converteu-em-uma-ameaca-ou-esta-se-associou-aquela-de-forma-ind/",
    26: "os-santos-tornaram-se-grandes-aliados-da-igreja/",
    28: "pirro-afirmava-que-nada-e-nobre-nem-vergonhoso-justo-ou-injusto-e-que-da-mesma-maneira/",
    31: "o-posicionamento-governamental-citado-nos-textos-e-criticado-pelo-acnur/",
    35: "o-coronelismo-era-fruto-de-alteracao-na-relacao-de-forcas/",
    37: "vi-os-homens-sumirem-se-numa-grande-tristeza-os-melhores-cansaram-se-das-suas-obras/",
    41: "ser-moderno-e-encontrar-se-em-um-ambiente-que-promete-aventura-poder-alegria-crescimento-autotra/",
    42: "nao-estou-mais-pensando-como-costumava-pensar-percebo-isso-de-modo-mais-acentuado-quando-estou-lend/",
    47: "a-usina-de-itaipu-e-uma-das-maiores-hidreletricas-do-mundo-em-geracao-de-energia/",
    48: "a-coleta-das-fezes-dos-animais-domesticos-em-sacolas-plasticas-e-o-seu-descarte/",
    49: "uma-ambulancia-a-em-movimento-retilineo-e-uniforme-aproxima-se-de-um-observador-o-em-repouso/",
    50: "o-benzeno-um-importante-solvente-para-a-industria-quimica-e-obtido-industrialmente/",
    52: "os-feromonios-sao-substancias-utilizadas-na-comunicacao-entre-individuos/",
    54: "durante-a-primeira-fase-do-projeto-de-uma-usina-de-geracao-de-energia-eletrica-os-engenheiros/",
    55: "a-figura-1-apresenta-o-grafico-da-intensidade-em-decibeis-db-da-onda-sonora-emitida/",
    57: "o-morcego-emite-pulsos-de-curta-duracao-de-ondas-ultrassonicas-os-quais-voltam-na-forma-de-ecos/",
    58: "a-minimizacao-do-tempo-e-custo-de-uma-reacao-quimica-bem-como-o-aumento-na-sua-taxa/",
    59: "por-apresentar-significativa-resistividade-eletrica-o-grafite-pode-ser-utilizado-para-simular/",
    61: "um-pesquisador-investigou-o-papel-da-predacao-por-peixes-na-densidade-e-tamanho/",
    63: "dois-veiculos-que-trafegam-com-velocidade-constante-em-uma-estrada-na-mesma-direcao-e-sentido/",
    64: "biocelulas-combustiveis-sao-uma-alternativa-tecnologica/",
    66: "a-invencao-e-o-acoplamento-entre-engrenagens-revolucionaram-a-ciencia-na-epoca-e-propiciaram/",
    70: "pesquisadores-recuperaram-dna-de-ossos-de-mamute-mammuthus-primigenius-encontrados/",
    72: "uma-pessoa-e-responsavel-pela-manutencao-de-uma-sauna-umida/",
    74: "tres-lampadas-identicas-foram-ligadas-no-circuito-esquematizado-a-bateria-apresenta-resistencia/",
    77: "o-trilho-de-ar-e-um-dispositivo-utilizado-em-laboratorios-de-fisica-para-analisar-movimentos/",
    78: "apos-seu-desgaste-completo-os-pneus-podem-ser-queimados-para-a-geracao-de-energia/",
    79: "varios-metodos-sao-empregados-para-prevencao-de-infeccoes-por-microrganismos/",
    81: "a-lipofilia-e-um-dos-fatores-fundamentais-para-o-planejamento-de-um-farmaco/",
    82: "uma-invencao-que-significou-um-grande-avanco-tecnologico-na-antiguidade-a-polia-composta/",
    85: "os-tensoativos-sao-compostos-capazes-de-interagir-com-substancias-polares-e-apolares/",
    86: "um-experimento-para-comprovar-a-natureza-ondulatoria-da-radiacao-de-micro-ondas-foi-realizado/",
    89: "o-aquecimento-de-um-material-por-irradiacao-com-micro-ondas-ocorre-por-causa-da-interacao-da-onda/",
}.items():
    desc(_n, _D + _s)

ass(25, "https://plataformaassaad.com.br/questao-25-caderno-azul-do-enem-2016-dia-1/")
ass(50, "https://plataformaassaad.com.br/questao-50-caderno-azul-do-enem-2016/")
ass(82, "https://plataformaassaad.com.br/questao-82-caderno-azul-enem-2016/")
ass(85, "https://plataformaassaad.com.br/questao-85-caderno-azul-enem-2016/")

for _n, _t, _s in [
    (13, "Operação Condor", "historia/ditadura-militar/05-enem-2016-a-operacao-condor-esta-diretamente-vinculada-as-experiencias-historicas-das-ditaduras.php"),
    (14, "Justiça do Trabalho no Estado Novo", "historia/era-vargas/12-enem-2016-a-regulacao-das-relacoes-de-trabalho-compoe-uma-estrutura-complexa-em-que-cada-elemento.php"),
    (28, "Pirro e o ceticismo", "filosofia/antiga/07-enem-2016-pirro-afirmava-que-nada-e-nobre-nem-vergonhoso-justo-ou-injusto-e-que-da-mesma.php"),
    (42, "internet e concentração (Nicholas Carr)", "sociologia/tecnologia-da-informacao/03-enem-2016-nao-estou-mais-pensando-como-costumava-pensar-percebo-isso-de-modo-mais-acentuado-quando-estou.php"),
    (47, "potência não aproveitada em Itaipu", "fisica/energia-e-trabalho/08-enem-2016-a-usina-de-itaipu-e-uma-das-maiores-hidreletricas-do-mundo-em-geracao-de-energia-com-20-unidades.php"),
    (49, "efeito Doppler na sirene da ambulância", "fisica/ondulatoria-1/20-enem-2016-uma-ambulancia-a-em-movimento-retilineo-e-uniforme-aproxima-se-de-um-observador-o-em-repouso-a.php"),
    (50, "trimerização do acetileno e lei de Hess", "quimica/termoquimica/04-enem-2016-o-benzeno-um-importante-solvente-para-a-industria-quimica-e-obtido-industrialmente-pela.php"),
    (55, "intensidade sonora e distância do alto-falante", "fisica/acustica/04-enem-2016-a-figura-1-apresenta-o-grafico-da-intensidade-em-decibeis-d-b-da-onda-sonora-emitida-por-um.php"),
    (58, "rendimento molar na obtenção do metanol", "quimica/estequiometria/05-enem-2016-a-minimizacao-do-tempo-e-custo-de-uma-reacao-quimica-bem-como-o-aumento-na-sua-taxa-de-conversao.php"),
    (59, "resistores de grafite no desenho do sorvete", "fisica/eletricidade-1/26-enem-2016-por-apresentar-significativa-resistividade-eletrica-o-grafite-pode-ser-utilizado-para-simular.php"),
    (61, "predação por peixes em costões rochosos", "biologia/ecologia-3/10-enem-2016-um-pesquisador-investigou-o-papel-da-predacao-por-peixes-na-densidade-e-tamanho-das-presas-como.php"),
    (63, "gráfico velocidade x distância na freada", "fisica/cinematica/19-enem-2016-dois-veiculos-que-trafegam-com-velocidade-constante-em-uma-estrada-na-mesma-direcao-e-sentido-devem.php"),
    (66, "engrenagens do cronômetro", "fisica/cinematica/20-enem-2016-a-invencao-e-o-acoplamento-entre-engrenagens-revolucionaram-a-ciencia-na-epoca-e-propiciaram-a-invencao-de.php"),
    (70, "datação do mamute por carbono-14", "quimica/radiotividade/03-enem-2016-pesquisadores-recuperaram-dna-de-ossos-de-mamute-mammuthus-primigenius-encontrados-na.php"),
    (72, "aromatização da sauna por arraste a vapor", "quimica/separacao-de-misturas/03-enem-2016-uma-pessoa-e-responsavel-pela-manutencao-de-uma-sauna-umida-todos-os-dias-cumpre-o-mesmo-ritual.php"),
    (74, "correntes no circuito de três lâmpadas", "fisica/eletricidade-1/29-enem-2016-tres-lampadas-identicas-foram-ligadas-no-circuito-esquematizado-a-bateria-apresenta-resistencia.php"),
    (78, "remoção dos gases da queima de pneus", "quimica/equilibrio-quimico/01-enem-2016-apos-seu-desgaste-completo-os-pneus-podem-ser-queimados-para-a-geracao-de-energia-dentre-os-gases.php"),
    (79, "probióticos e vacinas", "biologia/programas-de-saude-1/22-enem-2016-varios-metodos-sao-empregados-para-prevencao-de-infeccoes-por-microrganismos-dois-desses-metodos.php"),
    (81, "lipofilia e coeficiente de partição", "quimica/compostos-organicos/06-enem-2016-a-lipofilia-e-um-dos-fatores-fundamentais-para-o-planejamento-de-um-farmaco-ela-mede-o-grau-de.php"),
    (82, "polias de Arquimedes", "fisica/dinamica/10-enem-2016-uma-invencao-que-significou-um-grande-avanco-tecnologico-na-antiguidade-a-polia-composta-ou-a-associacao.php"),
    (85, "tensoativos na superfície da água", "quimica/compostos-organicos/04-enem-2016-os-tensoativos-sao-compostos-capazes-de-interagir-com-substancias-polares-e-apolares-a-parte.php"),
    (86, "onda estacionária no forno de micro-ondas", "fisica/ondulatoria-1/22-enem-2016-um-experimento-para-comprovar-a-natureza-ondulatoria-da-radiacao-de-micro-ondas-foi-realizado-da.php"),
]:
    ag(_n, _t, _AG + _s)

pz(61, "predação por peixes e densidade das presas",
   "https://profez.com.br/questoes-enem/2016/biologia/um-pesquisador-investigou-o-papel-da-predacao-por-peixes-na-densidade-e-tamanho-das-presas-2")
pz(70, "DNA de mamute e carbono-14",
   "https://profez.com.br/questoes-enem/2016/biologia/pesquisadores-recuperaram-dna-de-ossos-de-mamute-mammuthus-primigenius-encontrados-na-siberia-que-tiveram-sua")
pz(79, "probióticos e vacinas",
   "https://profez.com.br/questoes-enem/2016/biologia/varios-metodos-sao-empregados-para-prevencao-de-infeccoes-por-microrganismos-dois-desses-metodos-utilizam-microrganismos")

# ---- resoluções achadas na 2ª rodada de buscas (WebSearch, dez. 2026): questões que antes ficaram sem link ----
# Cada endereço foi copiado de um resultado de busca cujo título/trecho traz o enunciado da questão.
for _n, _s in {
    15: "hoje-a-industria-cultural-assumiu-a-heranca-civilizatoria-da-democracia-de-pioneiros-e-empresarios/",
    16: "dentro-das-atuais-redes-produtivas-o-referido-bloco-apresenta-composicao-estrategica/",
    21: "pois-quem-seria-tao-inutil-ou-indolente-a-ponto-de-nao-desejar/",
    22: "a-memoria-recuperada-pela-autora-apresenta-a-relacao-entre/",
    24: "a-democracia-deliberativa-afirma-que-as-partes-do-conflito-politico-devem-deliberar-entre-si-e-por/",
    27: "em-1935-o-governo-brasileiro-comecou-a-negar-vistos-a-judeus/",
    29: "o-conceito-de-funcao-social-da-cidade-incorpora-a-organizacao-do-espaco-fisico/",
    30: "o-bioma-cerrado-foi-considerado-recentemente-um-dos-25-hotspots-de-biodiversidade-do-mundo/",
    32: "a-sociologia-ainda-nao-ultrapassou-a-era-das-construcoes-e-das-sinteses-filosoficas/",
    33: "o-regime-do-apartheid-adotado-de-1948-a-1994-na-africa-do-sul/",
    34: "a-linhagem-dos-primeiros-criticos-ambientais-brasileiros-nao-praticou-o-elogio-laudatorio-da-beleza/",
    36: "conforme-a-analise-do-documento-cartografico-a-area-de-concentracao-das-usinas-de-dessalinizacao/",
    38: "no-anuncio-ha-referencias-a-algumas-das-transformacoes/",
    39: "pesca-industrial-provoca-destruicao-na-africa/",
    40: "a-mundializacao-introduz-o-aumento-da-produtividade-do-trabalho/",
    43: "uma-scena-franco-brazileira-franco/",
    44: "participei-de-uma-entrevista-com-o-musico-renato-teixeira-certa-hora-alguem-pediu/",
    45: "o-numero-de-filhos-por-casal-diminui-rapidamente-para-a-maioria-do-economistas/",
    46: "em-sua-formulacao-o-spray-de-pimenta-contem-porcentagens-variadas-de-oleorresina/",
    51: "em-meados-de-2003-mais-de-20-pessoas-morreram-no-brasil-apos-terem-ingerido/",
    53: "o-esquema-representa-de-maneira-simplificada-o-processo-de-producao-de-etanol/",
    56: "as-proteinas-de-uma-celula-eucariotica-possuem-peptideos-sinais/",
    60: "o-carvao-ativado-e-um-material-que-possui-elevado-teor-de-carbono-sendo-muito-utilizado-para-a-remo/",
    62: "ao-percorrer-o-trajeto-de-uma-cadeia-alimentar-o-carbono-elemento-essencial/",
    65: "a-formacao-de-coagulos-sanguineos-em-veias-e-arterias-e-um-dos-fatores/",
    67: "primeiro-em-relacao-aquilo-a-que-chamamos-agua-quando-congela/",
    68: "para-cada-litro-de-etanol-produzido-em-uma-industria-de-cana-de-acucar-sao-gerados-cerca-de-18-l/",
    69: "recentemente-um-estudo-feito-em-campos-de-trigo-mostrou-que-niveis-elevados-do-dioxido-de-carbono/",
    71: "a-vegetacao-apresenta-adaptacoes-ao-ambiente-como-plantas-arboreas-e-arbustivas/",
    73: "os-ecossistemas-degradados-por-intensa-atividade-agricola-apresentam-geralmente/",
    75: "a-figura-ilustra-o-movimento-da-seiva-xilemica-em-uma-planta/",
    76: "nucleofilos-nu-sao-bases-de-lewis-que-reagem-com-haletos-de-alquila/",
    80: "o-painel-intergovernamental-de-mudancas-climaticas-na-sigla-em-ingles-ipcc/",
    83: "o-brasil-possui-um-grande-numero-de-especies-distintas-entre-animais-vegetais-e-microrganismos/",
    84: "num-experimento-um-professor-deixa-duas-bandejas-de-mesma-massa-uma-de-plastico/",
    87: "portadores-de-diabetes-insipidus-reclamam-da-confusao-feita-pelos-profissionais-da-saude/",
    88: "a-magnetohipertermia-e-um-procedimento-terapeutico-que-se-baseia-na-elevacao-da-temperatura/",
    90: "apesar-da-grande-diversidade-biologica-a-hipotese-de-que-a-vida-na-terra/",
}.items():
    desc(_n, _D + _s)

ass(43, "https://plataformaassaad.com.br/questao-43-caderno-azul-do-enem-2016/")
ass(56, "https://plataformaassaad.com.br/questao-56-caderno-azul-do-enem-2016/")
ass(65, "https://plataformaassaad.com.br/questao-65-caderno-azul-enem-2016/")

for _n, _t, _u in [
    (27, "vistos negados a judeus no governo Vargas", _AG + "historia/era-vargas/13-enem-2016-em-1935-o-governo-brasileiro-comecou-a-negar-vistos-a-judeus-posteriormente-durante-o.php"),
    (33, "a lei do passe no Apartheid", _AG + "historia/contemporanea-2/08-enem-2016-o-regime-do-apartheid-adotado-de-1948-a-1994-na-africa-do-sul-fundamentava-se-em-acoes.php"),
    (51, "contraste de sulfato de bário contaminado", _AG + "quimica/reacoes-inorganicas/03-enem-2016-em-meados-de-2003-mais-de-20-pessoas-morreram-no-brasil-apos-terem-ingerido-uma.php"),
    (53, "hidrólise do amido na produção de etanol", _AG + "quimica/reacoes-organicas/06-enem-2016-o-esquema-representa-de-maneira-simplificada-o-processo-de-producao-de-etanol.php"),
    (56, "peptídeos sinais e mitocôndria", _AG + "biologia/citologia-1/24-enem-2016-as-proteinas-de-uma-celula-eucariotica-possuem-peptideos-sinais-que-sao-sequencias-de-aminoacidos.php"),
    (60, "adsorção de benzeno no carvão ativado", _AG + "quimica/ligacoes-quimicas/03-enem-2016-o-carvao-ativado-e-um-material-que-possui-elevado-teor-de-carbono-sendo-muito-utilizado-para-a.php"),
    (62, "carbono na cadeia alimentar marinha", "https://projetoagathaedu.com.br/resolucao-biologia/cadeias-e-teias/05-enem-2016-ao-percorrer-o-trajeto-de-uma-cadeia-alimentar-o-carbono-elemento-essencial-e-majoritario-da-materia.php"),
    (65, "anticoagulantes e mosquitos hematófagos", _AG + "biologia/ecologia-3/12-enem-2016-a-formacao-de-coagulos-sanguineos-em-veias-e-arterias-e-um-dos-fatores-responsaveis-pela-ocorrencia.php"),
    (69, "CO2 elevado e absorção de nitrato pelo trigo", _AG + "biologia/ecologia-3/13-enem-2016-recentemente-um-estudo-feito-em-campos-de-trigo-mostrou-que-niveis-elevados-do-dioxido-de-carbono-na.php"),
    (73, "sistemas agroflorestais", _AG + "biologia/ecologia-3/15-enem-2016-os-ecossistemas-degradados-por-intensa-atividade-agricola-apresentam-geralmente-diminuicao-de-sua-a.php"),
    (75, "transporte da seiva xilêmica", _AG + "biologia/botanica/17-enem-2016-a-figura-ilustra-o-movimento-da-seiva-xilemica-em-uma-planta.php"),
    (83, "meiose e variabilidade genética", _AG + "biologia/genetica-2/01-enem-2016-o-brasil-possui-um-grande-numero-de-especies-distintas-entre-animais-vegetais-e.php"),
    (84, "gelo nas bandejas de plástico e alumínio", _AG + "fisica/temperatura-e-calor-1/19-enem-2016-num-experimento-um-professor-deixa-duas-bandejas-de-mesma-massa-uma-de-plastico-e-outra-de.php"),
    (87, "diabetes insipidus e ADH", _AG + "biologia/fisiologia/12-enem-2016-portadores-de-diabetes-insipidus-reclamam-da-confusao-feita-pelos-profissionais-da-saude-quanto-aos.php"),
    (88, "magnetohipertermia", _AG + "fisica/eletromagnetismo/06-enem-2016-a-magnetohipertermia-e-um-procedimento-terapeutico-que-se-baseia-na-elevacao-da-temperatura-das.php"),
]:
    ag(_n, _t, _u)

pz(53, "hidrólise do amido na produção de etanol",
   "https://profez.com.br/questoes-enem/2016/biologia/o-esquema-representa-de-maneira-simplificada-o-processo-de-producao-de-etanol-utilizando-milho-como")
pz(56, "peptídeos sinais e mitocôndria",
   "https://profez.com.br/questoes-enem/2016/biologia/as-proteinas-de-uma-celula-eucariotica-possuem-peptideos-sinais-que-sao-sequencias-de-aminoacidos-responsaveis")
pz(62, "carbono na cadeia alimentar",
   "https://profez.com.br/questoes-enem/2016/biologia/ao-percorrer-o-trajeto-de-uma-cadeia-alimentar-o-carbono-elemento-essencial-e-majoritario-da")
pz(71, "adaptações da vegetação do Cerrado",
   "https://profez.com.br/questoes-enem/2016/biologia/a-vegetacao-apresenta-adaptacoes-ao-ambiente-como-plantas-arboreas-e-arbustivas-com-raizes-que-se")
pz(73, "sistemas agroflorestais",
   "https://profez.com.br/questoes-enem/2016/biologia/os-ecossistemas-degradados-por-intensa-atividade-agricola-apresentam-geralmente-diminuicao-de-sua-diversidade-e-perda")
pz(75, "transporte da seiva xilêmica",
   "https://profez.com.br/questoes-enem/2016/biologia/a-figura-ilustra-o-movimento-da-seiva-xilemica-em-uma-planta-mesmo-que-essa-planta-2")
pz(87, "diabetes insipidus e ADH",
   "https://profez.com.br/questoes-enem/2016/biologia/portadores-de-diabetes-insipidus-reclamam-da-confusao-feita-pelos-profissionais-da-saude-quanto-aos-dois-2")
