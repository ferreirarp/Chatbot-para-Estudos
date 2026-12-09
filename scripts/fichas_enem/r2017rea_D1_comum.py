"""ENEM 2017, reaplicação/PPL (2ª aplicação), 1º dia (caderno 1, azul): constantes e recursos comuns aos lotes.

Todas as URLs abaixo apareceram em resultados de busca (WebSearch) desta sessão, com título
identificando a questão do ENEM 2017 Segunda Aplicação / PPL; a lista é explícita, nunca montada
por fórmula. (A 2ª aplicação e o PPL de 2017 usaram o mesmo caderno, aplicado em 12 e 13/12/2017.)
"""
from base import novo

PROVA = "2017_reaplicacao_D1_CD1"
POR, ING, ESP = "Língua Portuguesa", "Língua Inglesa", "Língua Espanhola"
EF, ART = "Educação Física", "Artes"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"

# Conteúdos (exatamente como em data/enem/taxonomia.json)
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
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
REP = "Representação espacial"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
GEOC = "Geografia: conceitos e população (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"

# Tópicos longos usados com frequência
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
ARTIC = ("articulações entre os recursos expressivos e estruturais do texto literário e o processo social relacionado "
         "ao momento de sua produção")

# Descomplica: página de cada questão ("Questão NN da prova azul do primeiro dia do Enem 2017 Segunda Aplicação").
# Somente endereços vistos em resultados de busca desta sessão; preenchido lote a lote.
DCB = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/primeiro-dia/"
DESCOMPLICA = {
    "1-espanhol": "ciudad-de-mexico-jose-rodriguez-camina-junto-su-nieto-frente-al-altar-gigante/",
    "1-ingles": "four-oxen-lion-lion-used-prowl-field-four-oxen-used-live-many/",
    "2-espanhol": "e-comum-fazer-trocadilhos-com-ditos-populares-para-recriar-sentidos/",
    "2-ingles": "furniture-burns-quicker-firefighters-reconsider-tactics/",
    "3-espanhol": "en-la-republica-democratica-del-congo-menos-del-29-de-la-poblacion-rural-tiene-acceso/",
    "3-ingles": "proposta-da-capa-da-revista-associando-aspectos-verbais-e-visuais-transmite-seguinte-mensagem/",
    "4-espanhol": "o-texto-publicitario-objetiva-adesao-publico-uma-campanha-ambiental/",
    "4-ingles": "synopsis-filmed-nearly-three-years-waste-land/",
    "5-espanhol": "un-gran-disco-rojo-siluetas-de-manos-y-flguras-animales-que-decoran-las-paredes/",
    "5-ingles": "youre-hear-message-wherever-stand-im-calling-every-woman/",
    "6": "o-mundo-mudou-o-mundo-mudou-o-mundo-mudou-porque-esta-sempre-mudando/",
    "7": "arte-de-luis-otavio-burnier-o-movimento-natural-corpo-segue-leis-cotidianas/",
    "8": "sou-um-homem-comum-brasileiro-maior-casado-reservista-e-nao-vejo-na-vida-amigo-nenhum-sentido/",
    "9": "orgulho-de-ser-nordestino-esse-e-o-lema-de-uma-das-torcidas-organizadas-ceara/",
    "10": "o-exercicio-da-cronica-escrever-prosa-e-uma-arte-ingrata-eu-digo-prosa-fiada/",
    "11": "no-processo-de-criacao-da-capa-de-uma-revista-e-parte-importante-nao-destacar-o-tema/",
    "12": "entrei-numa-lida-muito-dificultosa-martirio-sem-fim-o-de-nao-entender-nadinha-que-vinha/",
    "13": "tenho-visto-criaturas-que-trabalham-demais-e-nao-progridem/",
    "14": "os-esportes-podem-ser-classificados-levando-em-consideracao-criterios-como-quantidade/",
    "15": "recusei-mao-de-minha-filha-porque-o-senhor-e-filho-de-uma-escrava/",
    "16": "o-jornal-vai-morrer-e-ameaca-mais-constante-dos-especialistas-e-essa-nem-e-uma-profecia-nova/",
    "17": "inovando-os-padroes-esteticos-de-sua-epoca-obra-de-pablo-picasso-foi-produzida/",
    "18": "o-ultimo-refugio-da-lingua-geral-no-brasil-no-coracao-da-floresta-amazonica-e-falada/",
    "19": "e-dia-de-festa-na-roca-fogueira-posicionada-caipiras-arrumados/",
    "20": "o-comportamento-publico-em-geral-parece-indicar-o-seguinte-o-texto-da-peca-de-teatro-nao-basta/",
    "21": "na-tirinha-o-leitor-e-conduzido-refletir-sobre-relacionamentos-afetivos/",
    "23": "chamou-o-bragantino-e-levou-pelos-corredores-e-patios-ate-ao-hospicio-propriamente/",
    "26": "pra-onde-vai-essa-estrada-augusto-pra-onde-vai-essa-estrada-o-senhor-augusto-eu-moro-aqui/",
    "29": "como-se-apresentam-os-atos-de-ler-e-escrever-no-contexto-dos-canais-de-chat-da-internet/",
    "30": "texto-frevo-danca-de-rua-e-de-salao-e-grande-alucinacao-carnaval-pernambucano/",
    "32": "ao-ser-questionado-sobre-seu-processo-de-criacao-de-ready-mades-marcei-duchamp-afirmou/",
    "33": "pela-primeira-vez-na-vida-teve-pena-de-haver-tantos-assuntos-no-mundo-que-nao-compreendia/",
    "35": "inteligencia-esta-na-rede-pergunta-ha-tecnologias-que-melhoram-vida-humana/",
    "36": "campanhas-de-conscientizacao-para-o-diagnostico-precoce-cancer-de-mama-estao-presentes-no-cotidia/",
    "37": "inspiracao-no-lixo-o-paulistano-jaime-prades-um-dos-precursores-grafite-e-da-arte-urbana-chegou/",
    "39": "importantes-recursos-de-reflexao-e-critica-proprios-genero-textual-esses-quadrinhos-possibilitam/",
    "43": "um-conto-de-palavras-que-valessem-mais-por-sua-modulacao-que-por-seu-significado-um-conto-abstrato/",
    "44": "dois-parlamentos-nestes-cemiterios-gerais-nao-ha-morte-pessoal-nenhum-morto-se-viu-com-modelo-seu/",
    "45": "em-1956-o-artista-flavio-de-resende-carvalho-desfilou-pela-avenida-paulista/",
    "49": "o-dicionario-da-real-academia-espanhola-nao-usa-terminologia-de-estado-nacao-e-lingua-no-sentido/",
    "50": "seguranca-alimentar-perseguida-por-cada-agrupamento-humano-ao-longo-da-historia/",
    "52": "o-ganhador-premio-nobel-philip-fearnside-ja-alertava-em-estudos-de-2004-que-como-consequencia/",
    "56": "o-racismo-institucional-e-negacao-coletiva-de-uma-organizacao-em-prestar-servicos-adequados/",
    "58": "frantz-fanon-publicou-pela-primeira-vez-em-1952-seu-estudo-sobre-colonialismo/",
    "60": "o-garfo-muito-grande-com-dois-dentes-que-era-usado-para-servir-carnes-aos-convidados/",
    "76": "os-produtores-de-nova-europa-sp-estao-insatisfeitos-com-proibicao-da-queima-e-corte/",
    "86": "na-antiga-vila-de-sao-jose-del-rei-atual-cidade-de-tiradentes-mg-na-primeira-metade-seculo/",
    "89": "o-impacto-apresentado-nesse-ambiente-tem-sido-intensificado-pela/",
    "22": "acho-que-educar-e-como-catar-piolho-na-cabeca-de-crianca/",
    "24": "tecnologia-esta-definitivamente-presente-na-vida-cotidiana/",
    "25": "doutor-dos-sentimentos-veja-quem-e-e-o-que-pensa-o-portugues-antonio-damasio/",
    "27": "essa-escultura-foi-produzida-durante-o-periodo-da-ditadura-stalinista-na-ex-uniao-sovietica/",
    "28": "este-mes-reportagem-de-capa-veio-meu-umbigo-ou-melhor-veio-de-um-mal-estar-que-comecei/",
    "31": "madrasta-retalhava-um-tomate-em-fatias-assim-finas-capaz-de-envenenara-todos/",
    "34": "fazer-70-anos-fazer-70-anos-nao-e-simples-vida-exige-para-o-conseguirmos/",
    "38": "o-tapete-vermelho-na-porta-e-para-voce-se-sentir-nas-nuvens-antes-mesmo-de-tirar-os-pes-chao/",
    "40": "ao-longo-dos-anos-1980-um-canal-esportivo-de-televisao-fracassou-em-implantar/",
    "41": "querido-sr-clemens-sei-que-o-ofendi-porque-sua-carta-nao-datada-de-outro-dia-mas-que-parece-ter/",
    "42": "ser-pai-faz-bem-para-pressao-uma-pesquisa-feita-pela-brigham-young-university-nos-eua/",
    "46": "os-direitos-civis-surgidos-na-luta-contra-o-absolutismo-real-ao-se-inscreverem-nas-primeiras/",
    "47": "primeiras-acoes-acerca-patrimonio-historico-no-brasil-datam-da-decada-de-1930/",
    "48": "em-1914-o-preco-da-borracha-despencou-no-mercado-internacional-dois-anos-depois-200-firmas-foram/",
    "51": "evolucao-na-estrutura-etaria-apresentada-influenciou-o-estado-formular-acoes-para/",
    "53": "destruicao-o-transporte-e-deposicao-de-pequenos-fragmentos-rochosos-dependem-da/",
    "54": "tecelagem-e-numa-sala-com-quatro-janelas-e-150-operarios-o-salario-e-por-obra/",
    "55": "o-rapaz-que-pretende-se-casar-nao-nasceu-com-esse-imperativo-ele-foi-insuflado/",
    "57": "expansao-da-fronteira-agricola-chega-ao-semiarido-nordeste-brasil-com-implantacao/",
    "59": "esta-cada-vez-mais-dificil-delimitar-o-que-e-rural-e-o-que-e-urbano-pode-se-dizer-que-o-rural-hoje/",
    "61": "caracteristicas-morfologicas-terreno-estao-representadas-no-bloco-diagrama/",
    "62": "enquanto-persistirem-grandes-diferencas-sociais-e-os-niveis-de-exclusao-que-conhecemos/",
    "63": "no-brasil-assim-como-em-varios-outros-paises-os-modernos-movimentos/",
    "64": "critica-e-uma-questao-de-distancia-certa-o-olhar-hoje-mais-essencial-o-olho-mercantil/",
    "65": "empreende-se-um-programa-de-investimentos-em-infraestrutura-para-oferecer-condicoes/",
    "66": "o-povo-que-exerce-o-poder-nao-e-sempre-o-mesmo-povo-sobre-quem-o-poder-e-exercido/",
    "67": "dado-que-dos-habitos-racionais-com-os-quais-captamos-verdade-alguns-sao-sempre-verdadeiros/",
    "68": "pude-entender-o-discurso-cacique-aniceto-na-assembleia-dos-bispos/",
    "69": "xi-jamais-respeito-de-coisa-alguma-digas-eu-perdi-mas-sim-eu-restitui/",
    "70": "mas-primeira-guerra-mundial-foi-seguida-por-um-tipo-de-colapso-verdadeiramente/",
    "71": "politica-de-paciflcacao-nao-resolve-todos-os-problemas-da-favela-carioca/",
    "72": "o-movimento-abolicionista-que-levou-libertacao-dos-escravos-pela-lei-aurea-em-13-de-maio-de-1888/",
    "73": "rochas-sao-desagregadas-e-decompostas-e-os-materiais-resultantes-de-sua-acao/",
    "74": "recentes-crises-entre-o-brasil-e-argentina-mostram-o-esgotamento-modelo/",
    "75": "projecao-cartografica-e-uma-transformacao-que-faz-corresponder-cada-ponto-da-superficie-terrestre/",
    "77": "luta-contra-o-racismo-no-brasil-tomou-um-rumo-contrario-ao-imaginario-nacional/",
    "78": "no-primeiro-semestre-ano-de-2009-o-supremo-tribunal-federal-stf-mais-alta-corte-judicial/",
    "79": "nos-primeiros-anos-governo-vargas-organizacoes-operarias-sob-controle-das-correntes/",
    "80": "resolucao-n-7-conselho-nacional-de-justica-cnj-passou-disciplinar-o-exercicio-n/",
    "81": "penso-pois-que-o-carnaval-poe-o-brasil-de-ponta-cabeca-num-pais-onde-liberdade-e-privilegio-de/",
    "82": "definicao-de-aristoteles-para-enigma-e-totalmente-desligada-de-qualquer-fundo-religioso/",
    "83": "art-1o-o-estrangeiro-que-por-qualquer-motivo-comprometer-seguranca-nacional/",
    "84": "conclusao-tardia-e-perversa-para-o-meio-ambiente-e-o-verdadeiro-desastre-ecologico/",
    "85": "o-padrao-da-piramide-etaria-ilustrada-apresenta-demanda-de-investimentos-socioeconomicos/",
    "87": "utilizacao-dos-metodos-da-revolucao-verde-rv-fez-com-que-aumentasse-dramaticamente/",
    "88": "intervencoes-da-urbanizacao-com-modificacao-das-formas-ou-substituicao-de-materiais/",
    "90": "em-um-governo-que-deriva-sua-legitimidade-de-eleicoes-livres-e-regulares-ativacao-de-uma-corrente/",
}

# Plataforma Assaad ("Questão NN, caderno azul do ENEM PPL 2017"): só endereços vistos em busca.
PAB = "https://plataformaassaad.com.br/"
ASSAAD = {
    "1-espanhol": "?p=22326", "1-ingles": "?p=22313", "2-ingles": "?p=22315", "3-ingles": "?p=22317",
    "4-ingles": "?p=22320", "5-espanhol": "?p=22372", "6": "?p=22614", "9": "?p=22625",
    "22": "?p=22738",
    "24": "?p=22742",
    "25": "?p=22745",
}

# Projeto Agatha (título com "enem ppl 2017"), vistos em busca
AGB = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"
AGATHA = {
    "4-ingles": "artes/arte-visual/04-enem-ppl-2017-vik-muniz-e-um-artista-plastico-brasileiro-radicado-em-nova-york.php",
}

INDICE = "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/primeiro-dia"
novo("dc17r_indice", "Enem 2017 Segunda Aplicação, 1º dia: questões com gabarito comentado (Descomplica)", INDICE,
     "comentario")


def _rotulo(q):
    n, _, lingua = q.partition("-")
    return f"{n} ({ {'ingles': 'inglês', 'espanhol': 'espanhol'}[lingua]})" if lingua else n


def dc(q, desc):
    """Registra a resolução do Descomplica da questão q e devolve (chave, url)."""
    url = DCB + DESCOMPLICA[q]
    chave = "dc17r" + q
    novo(chave, f"Enem 2017 2ª aplicação, questão {_rotulo(q)}: {desc} (gabarito comentado, Descomplica)", url,
         "comentario")
    return chave, url


def pa(q, desc):
    """Registra a resolução da Plataforma Assaad da questão q e devolve (chave, url)."""
    url = PAB + ASSAAD[q]
    chave = "pa17r" + q
    novo(chave, f"ENEM PPL 2017, questão {_rotulo(q)}: {desc} (resolução comentada, Plataforma Assaad)", url,
         "comentario")
    return chave, url


def ag(q, desc):
    """Registra a resolução do Projeto Agatha da questão q e devolve (chave, url)."""
    url = AGB + AGATHA[q]
    chave = "ag17r" + q
    novo(chave, f"ENEM PPL 2017: {desc} (resolução, Projeto Agatha)", url, "comentario")
    return chave, url


def inep(h, nivel=None, nota=None, desc=""):
    """Linha padrão com os dados do INEP mostrados por ver.py (nas questões de Humanas só a habilidade)."""
    d = f" ({desc})" if desc else ""
    if nivel is None:
        return f"**Dados do INEP:** habilidade {h}{d}; o nível de dificuldade desta questão não está no banco."
    return f"**Dados do INEP:** habilidade {h}{d}; {nivel} (cerca de {nota} pontos)."
