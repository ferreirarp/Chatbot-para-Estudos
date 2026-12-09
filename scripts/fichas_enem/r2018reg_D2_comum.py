#!/usr/bin/env python3
"""ENEM 2018, aplicação regular (1ª aplicação), 2º dia, caderno 7 azul: recursos comuns aos lotes r2018reg_D2_*.

Todas as URLs abaixo apareceram em resultados de busca desta sessão (WebSearch, dez. 2026).
Os lotes importam este módulo; ele só registra recursos com novo() e não grava nada.
"""
import ast
import json
from pathlib import Path

from base import novo

PROVA = "2018_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2018/segundo-dia/{s}/"
USP = "https://edisciplinas.usp.br/pluginfile.php/4885144/mod_resource/content/2/enem2018_2dia_vs2.pdf"
# Endereço das páginas da Plataforma Assaad: usado só para os números em ASS_VISTAS (vistos nas buscas)
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-enem-2018/"
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Página de resolução do Descomplica de cada questão do caderno azul (endereços vistos nas buscas)
SLUG = {
    91: "pesquisas-demonstram-que-nanodispositivos-baseados-em-movimentos-de-dimensoes-atomicas",
    92: "o-carro-flex-e-uma-realidade-no-brasil-estes-veiculos-estao-equipados-com-o-motor-que-tem-capacid",
    93: "em-1938-o-arqueologo-alemao-wilhelm-konig-diretor-museu-nacional-iraque-encontrou-um-objeto",
    94: "anabolismo-e-catabolismo-sao-processos-celulares-antagonicos-que-sao-controlados-principalmente",
    95: "usando-densimetro-cuja-menor-divisao-da-escala",
    96: "para-serem-absorvidos-pelas-celulas-intestino-humano-os-lipidios-ingeridos-precisam-ser-primeira",
    97: "tecnologia-de-comunicacao-de-etiqueta-rfid-chamada-de-etiqueta-inteligente",
    98: "corredores-ecologicos-visam-mitigar-os-efeitos-da-fragmentacao-dos-ecossistemas-promovendo-ligacao",
    99: "identificacao-de-riscos-de-produtos-perigosos-para-o-transporte-rodoviario-e-obrigatoria-e-realiza",
    100: "no-ciclo-celular-atuam-moleculas-reguladoras-dentre-elas-proteina-p53-e-ativada-em-resposta-mu",
    101: "o-deserto-e-um-bioma-que-se-localiza-em-regioes-de-pouca-umidade-fauna-e-predominantemente",
    102: "o-sulfeto-de-mercurioii-foi-usado-como-pigmento-vermelho-para-pinturas-de-quadros-e-murais",
    103: "o-sonorizador-e-um-dispositivo-fisico-implantado",
    104: "pessoas-que-utilizam-objetos-cujo-principio-de-funcionamento-e-o-mesmo-das-alavancas-aplicam-u",
    105: "na-mitologia-grega-niobia-era-filha-de-tantalo-dois-personagens-conhecidos-pelo-sofrimento",
    106: "o-processo-de-formacao-de-novas-especies-e-lento-e-repleto-de-nuances-e-estagios-intermediarios-ha",
    107: "o-cruzamento-de-duas-especies-da-familia-das-anonaceas-cherimoia-annona-cherimola-com-fruta-p",
    108: "ao-pesquisar-um-resistor-feito-de-um-novo-tipo-de-material",
    109: "hidroxilamina-nh2oh-e-extremamente-reativa-em-reacoes-de-substituicao-nucleofilica-justificando",
    110: "um-estudante-relatou-que-o-mapeamento-dna-da-cevada-foi-quase-todo-concluido-e-seu-codigo-geneti",
    111: "polinizacao-que-viabiliza-o-transporte-grao-de-polen-de-uma-planta-ate-o-estigma-de-outra",
    112: "muitos-smartphones-e-tablets-nao-precisam-mais-de-teclas",
    113: "companhias-que-fabricam-jeans-usam-cloro-para-o-clareamento-seguido-de-lavagem-algumas-estao-subst",
    114: "por-meio-de-reacoes-quimicas-que-envolvem-carboidratos-lipideos-e-proteinas-nossas-celulas-obtem-e",
    115: "alguns-peixes-como-o-poraque-enguia-eletrica-da-amazonia",
    118: "alguns-materiais-solidos-sao-compostos-por-atomos-que-interagem-entre-si-formando-ligacoes-que-podem",
    119: "utilizacao-de-extratos-de-origem-natural-tem-recebido-atencao-de-pesquisadores-em-todo-o-mundo",
    121: "manejo-adequado-solo-possibilita-manutencao-de-sua-fertilidade-medida-que-trocas-de-nutr",
    122: "visando-melhoria-de-um-veiculo",
    124: "o-petroleo-e-uma-fonte-de-energia-de-baixo-custo-e-de-larga-utilizacao-como-materia-prima",
    125: "figura-representa-um-prisma",
    126: "tensoativos-sao-compostos-organicos-que-possuem-comportamento-anfifilico-isto-e-possuem-duas-regio",
    127: "considere-em-um-fragmento-ambiental-uma-arvore-com-frutos-m-e-outras-cinco-que-produziam-flores",
    128: "em-desenhos-animados-e-comum",
    129: "caso-estimulassemos-retina-de-um-individuo-com-essa-caracteristica",
    130: "o-grafeno-e-uma-forma-alotropica-carbono-constituido-por-uma-folha-planar-arranjo-bidimensional",
    131: "um-projetista-deseja-construir-um-brinquedo",
    134: "talvez-voce-ja-tenha-bebido-suco",
    120: "nos-manuais-de-instalacao-de-equipamentos-de-som",
    116: "celulas-solares-base-de-tio2-sensibilizadas-por-corantes-s-sao-promissoras-e-poderao-vir-subst",
    117: "o-nivel-metabolico-de-uma-celula-pode-ser-determinado-pela-taxa-de-sintese-de-rnas-e-proteinas-proc",
    123: "celulas-e-os-organismos-precisam-realizar-trabalho",
    132: "moleculas-dos-sinalizadores-quimicos-produzidas-pelas-abelhas-rainha-e-operaria",
    136: "com-base-nessas-informacoes-o-banco-que-transferiu-maior-quantia-via-ted-e-o-banco",
    137: "primeira-das-parcelas-que-podera-ser-antecipada-junto-com-30a-e",
    138: "passando-pelo-ponto-qual-equacao-forneceria-maior-pontuacao",
    144: "um-passageiro-ao-chegar-sala-de-embarque-desse-aeroporto-no-instante-indicado-visando-esperar-o",
    146: "ordem-das-distancias-percorridas-pelas-equipes-alpha-beta-e-gama-e",
    148: "o-numero-de-pessoas-alcancadas-pela-campanha-sera-dado-pela-expressao",
    150: "com-o-objetivo-de-obter-maior-probabilidade-possivel-de-ganhar-o-premio-pessoa-deve-escolher",
    153: "dispondo-apenas-dessa-medida-o-engenheiro-calculou-corretamente-medida-da-area-passeio",
    156: "probabilidade-de-que-em-algum-dos-dias-letivos-de-fevereiro-esse-rapaz-tenha-apanhado-o-onibus",
    157: "considere-que-nesse-mapa-o-segmento-de-reta-que-liga-o-navio-marca-tesouro-meca-76-cm",
    161: "nestas-condicoes-maior-distancia-em-metro-que-dois-bombeiros-poderiam-ter-entre-eles-e",
    166: "o-minimo-de-pontos-que-esse-estudante-precisa-obter-na-quarta-avaliacao-para-ser-aprovado-e",
    173: "o-grafico-que-descreve-distancia-ponto-m-ao-ponto-o-em-funcao-tempo-entre-t0-e-tf-e",
    174: "em-que-ano-empresa-atingiu-ou-atingira-densidade-de-100-bilhoes-de-transistores",
    135: "o-alemao-fritz-haber-recebeu-o-premio-nobel-de-quimica-de-1918-pelo-desenvolvimento-de-um-processo-v",
    # Páginas encontradas na rodada de complementação de links (WebSearch, dez. 2026)
    133: "insetos-podem-apresentar-tres-tipos-de-desenvolvimento-um-deles-holometabolia-desenvolvimento-c",
    139: "para-realizar-o-percurso-mais-curto-possivel-ao-longo-da-malha-ponto-b-ate-o-ponto-um-objeto",
    140: "qual-desses-modelos-o-artesao-deve-adquirir-para-conseguir-armazenar-o-maior-numero-de-potes-por-cai",
    141: "se-prefeitura-pode-pagar-no-maximo-r-8-000-por-poste-colocado-o-maior-valor-que-podera-gastar",
    142: "intensidades-fa-f-b-e-fc-expressas-no-grafico-satisfazem-relacao",
    143: "nessas-condicoes-quantos-gramas-de-prata-e-de-cobre-respectivamente-devem-ser-fundidos-com-os-10-g",
    145: "media-numero-de-acidentes-por-funcionario-na-amostra-que-cipa-apresentara-diretoria-da",
    147: "de-acordo-com-o-resultado-segundo-exame-classificacao-da-taxa-de-ldl-paciente-e",
    149: "para-atender-normas-tecnicas-municipio-o-nivel-da-garagem-devera-ser",
    151: "sabe-se-que-ao-alterar-o-tamanho-da-fonte-o-tamanho-da-letra-e-alterado-na-mesma-proporcao-nessas",
    152: "esse-conjunto-e-dado-pelos-pares-ordenados-x-y-pertence-x-tais-que",
    154: "dimensao-minima-que-o-designer-deve-adotar-para-esse-tabuleiro-e",
    155: "o-tipo-de-triangulo-com-vertices-nos-pontos-b-e-c-no-momento-em-que-o-remador-esta-nessa-posicao",
    158: "qual-e-area-minima-em-hectare-em-que-o-produtor-precisara-comprar",
    159: "os-cubinhos-que-ainda-faltam-empilhar-para-finalizar-construcao-cubo-juntos-formam-uma",
    160: "media-anual-numero-de-carros-vendidos-pela-marca-nos-anos-representados-no-grafico-foi-de",
    162: "para-se-definir-o-campeao-desse-torneio-o-numero-de-partidas-necessarias-e-dado-por",
    163: "suponha-que-um-reu-primario-com-bons-antecedentes-criminais-foi-condenado-pelo-artigo-33-da-lei-br",
    164: "de-acordo-com-informacoes-dadas-o-ultimo-andar-edificio-e-o",
    165: "uma-expressao-que-fornece-quantidade-de-maneiras-diferentes-que-os-estandes-podem-ser-compostos-e",
    167: "com-essas-informacoes-quantidade-de-perguntas-de-nivel-facil-que-o-gerente-deve-acrescentar-urn",
    168: "qual-teria-sido-cobertura-dessa-campanha-no-ano-de-2014",
    169: "os-valores-possiveis-para-x-sao-apenas",
    170: "expressao-da-funcao-altura-e-dada-por",
    171: "qual-mudanca-de-sentido-o-controlador-deve-efetuar-para-reposicionar-camera",
    172: "poesia-vencedora-foi-de",
    175: "nessas-condicoes-qual-e-quantidade-n-de-parcelas-serem-pagas-de-acordo-com-proposta-inicial-da",
    176: "considerando-essas-condicoes-o-salto-que-o-atleta-devera-escolher-e-o-de-tipo",
    177: "qual-e-porcentagem-total-de-pessoas-desses-grupos-de-risco-ja-vacinadas",
    178: "quantos-alunos-compraram-somente-um-bilhete",
    179: "o-quebra-cabeca-quando-montado-resultara-em-um-quadrado-cuja-medida-lado-em-centimetro-e",
    180: "o-valor-da-medida-da-altura-cilindro-em-centimetro-e",
}

# Questões cuja página da Plataforma Assaad apareceu nas buscas (a da Q93 ficou de fora: o trecho
# visto termina com a letra C, em contradição com a própria análise e com o gabarito D)
ASS_VISTAS = {91, 92, 94, 95, 97}
# A partir da Q121 o endereço da Assaad muda de forma ("questao-N-caderno-azul-do-enem-2018-dia-2"); só os vistos nas buscas
ASS2 = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2018-dia-2/"
ASS2_VISTAS = {121, 124, 126, 127, 128}

# Outras resoluções que apareceram nas buscas, ligadas a cada questão: n -> [(chave, título, url)]
OUTRAS = {
    93: [("ag93", "ENEM 2018: a suposta pilha de Bagdá (Projeto Agatha)",
          AG + "quimica/eletroquimica/02-enem-2018-em-1938-o-arqueologo-alemao-wilhel-konig-diretor-do-museu-nacional-do-iraque-encontrou-um-objeto.php")],
    94: [("ag94", "ENEM 2018: anabolismo, catabolismo e glucagon (Projeto Agatha)",
          AG + "biologia/citologia-1/10-enem-2018-anabolismo-e-catabolismo-sao-processos-celulares-antagonicos-que-sao-controlados-principalmente-pela.php"),
         ("bv94", "ENEM 2018: questão sobre hipoglicemia (Blog do Vestibular)",
          "https://www.blogdovestibular.com/enem-2018/enem-2018-questao-hipoglicemia.html")],
    95: [("ag95", "ENEM 2018: densímetro em água com sal (Projeto Agatha)",
          AG + "fisica/hidrostatica/02-enem-2018-usando-um-densimetro-cuja-menor-divisao-da-escala-isto-e-a-diferenca-entre-duas-marcacoes.php"),
         ("bv95", "ENEM 2018: uso do densímetro (Blog do Vestibular)",
          "https://www.blogdovestibular.com/questoes/enem-2018-uso-do-densimetro.html")],
    96: [("ag96", "ENEM 2018: ácidos biliares e emulsificação de lipídios (Projeto Agatha)",
          AG + "biologia/fisiologia/07-enem-2018-para-serem-absorvidos-pelas-celulas-do-intestino-humano-os-lipidios-ingeridos-precisam-ser.php"),
         ("bv96", "ENEM 2018 cobra questão sobre absorção de lipídios (Blog do Vestibular)",
          "https://www.blogdovestibular.com/enem-2018/enem-2018-cobra-questao-absorcao-lipidios.html"),
         ("profez96", "ENEM 2018: emulsificação dos lipídios (Profez)",
          "https://profez.com.br/questoes-enem/2018/biologia/para-serem-absorvidos-pelas-celulas-do-intestino-humano-os-lipidios-ingeridos-precisam-ser-primeiramente-emulsificados")],
    97: [("ag97", "ENEM 2018: etiqueta RFID sem pilhas (Projeto Agatha)",
          AG + "fisica/eletromagnetismo/04-enem-2018-a-tecnologia-de-comunicacao-da-etiqueta-rfid-chamada-de-etiqueta-inteligente-e-usada-ha-anos-para.php")],
    98: [("ag98", "ENEM 2018: corredores ecológicos (Projeto Agatha)",
          AG + "biologia/citologia-1/12-enem-2018-corredores-ecologicos-visam-mitigar-os-efeitos-da-fragmentacao-dos-ecossistemas-promovendo-a-ligacao.php"),
         ("bv98", "ENEM 2018: questão sobre corredores ecológicos (Blog do Vestibular)",
          "https://www.blogdovestibular.com/enem-2018/enem-2018-questao-sobre-corredores-ecologicos.html")],
    99: [("ag99", "ENEM 2018: painel de segurança de produtos perigosos (Projeto Agatha)",
          AG + "quimica/propriedades-da-materia/02-enem-2018-a-identificacao-de-riscos-de-produtos-perigosos-para-o-transporte-rodoviario-e-obrigatoria-e.php")],
    100: [("ag100", "ENEM 2018: proteína p53 e ciclo celular (Projeto Agatha)",
           AG + "biologia/ecologia-2/19-enem-2018-no-ciclo-celular-atuam-moleculas-reguladoras-dentre-elas-a-proteina-p-53-e-ativada-em-resposta-a.php"),
          ("bv100", "ENEM 2018: questão sobre a proteína p53 (Blog do Vestibular)",
           "https://www.blogdovestibular.com/enem-2018/enem-2018-questao-proteina-p53.html")],
    101: [("ag101", "ENEM 2018: adaptações da fauna do deserto (Projeto Agatha)",
           AG + "biologia/evolucao/10-enem-2018-o-deserto-e-um-bioma-que-se-localiza-em-regioes-de-pouca-umidade-a-fauna-e-predominantemente.php")],
    103: [("ag103", "ENEM 2018: sonorizador na rodovia (Projeto Agatha)",
           AG + "fisica/ondulatoria-1/07-enem-2018-o-sonorizador-e-um-dispositivo-fisico-implantado-sobre-a-superficie-de-uma-rodovia-de-modo-que.php")],
    104: [("ag104", "ENEM 2018: em qual objeto a força potente é maior que a resistente? (Projeto Agatha)",
           AG + "fisica/estatica/01-enem-2018-as-pessoas-que-utilizam-objetos-cujo-principio-de-funcionamento-e-o-mesmo-do-das-alavancas-aplicam-uma.php")],
    105: [("ag105", "ENEM 2018: nióbio e tântalo na tabela periódica (Projeto Agatha)",
           AG + "quimica/tabela-periodica/01-enem-2018-na-mitologia-grega-nobia-era-a-filha-de-tantalo-dois-personagens-conhecidos-pelo.php")],
    107: [("ag107", "ENEM 2018: atemoia e enxertia (Projeto Agatha)",
           AG + "biologia/botanica/12-enem-2018-o-cruzamento-de-duas-especies-da-familia-das-anonaceas-a-cherimoia-annona-cherimola-com-a-fruta.php"),
          ("bv107", "ENEM 2018: questão sobre enxertia da atemoia (Blog do Vestibular)",
           "https://www.blogdovestibular.com/enem-2018/enem-2018-questao-enxertia-atemoia.html")],
    108: [("ag108", "ENEM 2018: resistor de novo material, gráfico R × i (Projeto Agatha)",
           AG + "fisica/eletricidade-1/16-enem-2018-ao-pesquisar-um-resistor-feito-de-um-novo-tipo-de-material-um-cientista-observou-o-comportamento.php"),
          ("bv108", "Questão comentada: gráfico da resistência elétrica em função da corrente (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/questao-comentada-grafico-resistencia-eletrica-corrente-enem.html")],
    111: [("bv111", "ENEM 2018: questão sobre polinização (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2018-questao-polinizacao.html"),
          ("ag111", "ENEM 2018: polinização pelo vento (Projeto Agatha)",
           AG + "biologia/ecologia-2/23-enem-2018-a-polinizacao-que-viabiliza-o-transporte-do-grao-de-polen-de-uma-planta-ate-o-estigma.php")],
    113: [("ag113", "ENEM 2018: leveduras com peroxidases e clareamento de jeans (Projeto Agatha)",
           AG + "biologia/biotecnologia-1/21-enem-2018-companhias-que-fabricam-jeans-usam-cloro-para-o-clareamento-seguido-de-lavagem-algumas-estao.php"),
          ("profez113", "ENEM 2018: clareamento de jeans e leveduras modificadas (Profez)",
           "https://profez.com.br/questoes-enem/2018/biologia/companhias-que-fabricam-jeans-usam-cloro-para-o-clareamento-seguido-de-lavagem-algumas-estao-substituindo-2")],
    118: [("ag118", "ENEM 2018: energia potencial e distância interatômica (Projeto Agatha)",
           AG + "quimica/ligacoes-quimicas/01-enem-2018-alguns-materiais-solidos-sao-compostos-por-atomos-que-interagem-entre-si-formando-ligacoes-que.php"),
          ("bv118", "Questão comentada: ligações químicas no ENEM 2018 (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/questao-comentada-ligacoes-quimicas-enem-2018.html")],
    119: [("bv119", "ENEM 2018: questão sobre doenças e inseticidas naturais (Blog do Vestibular)",
           "https://www.blogdovestibular.com/enem-2018/enem-2018-questao-doencas.html"),
          ("ag119", "ENEM 2018: extratos naturais contra insetos (Projeto Agatha)",
           AG + "biologia/programas-de-saude-1/12-enem-2018-a-utilizacao-de-extratos-de-origem-natural-tem-recebido-a-atencao-de-pesquisadores-em-todo-o-mundo.php")],
    121: [("ag121", "ENEM 2018: calagem do solo e alumínio (Projeto Agatha)",
           AG + "quimica/hidrolise-salina/01-enem-2018-o-manejo-adequado-do-solo-possibilita-a-manutencao-de-sua-fertilidade-a-medida-que-as-trocas-de.php")],
    124: [("ag124", "ENEM 2018: craqueamento do petróleo (Projeto Agatha)",
           AG + "quimica/reacoes-organicas/02-enem-2018-o-petroleo-e-uma-fonte-de-energia-de-baixo-custo-e-de-larga-utilizacao-como.php"),
          ("bv124", "ENEM 2018 cobra questão sobre craqueamento do petróleo (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2018-cobra-questao-craqueamento-do-petroleo.html")],
    126: [("ag126", "ENEM 2018: tensoativos e biodegradabilidade (Projeto Agatha)",
           AG + "quimica/compostos-organicos/02-enem-2018-tensoativos-sao-compostos-organicos-que-possuem-comportamento-anfifilico-isto-e-possuem-duas.php")],
    127: [("ag127", "ENEM 2018: marcadores de DNA e doadora de pólen (Projeto Agatha)",
           AG + "biologia/genetica-1/11-enem-2018-considere-em-um-fragmento-ambiental-uma-arvore-matriz-com-frutos-m-e-outras-cinco-que-produziram.php"),
          ("bv127", "ENEM 2018: questão sobre marcadores de DNA (Blog do Vestibular)",
           "https://www.blogdovestibular.com/enem-2018/enem-2018-questao-marcadores-dna.html"),
          ("profez127", "ENEM 2018: paternidade por marcadores de DNA em árvores (Profez)",
           "https://profez.com.br/questoes-enem/2018/biologia/considere-em-um-fragmento-ambiental-uma-arvore-matriz-com-frutos-m-e-outras-cinco-que-2")],
    128: [("ag128", "ENEM 2018: carrinho com ventoinha e vela (Projeto Agatha)",
           AG + "fisica/impulso-e-quantidade/01-enem-2018-em-desenhos-animados-e-comum-vermos-a-personagem-tentando-impulsionar-um-barco-soprando-ar-contra-a.php")],
    129: [("ag129", "ENEM 2018: visão tricromática e daltonismo (Projeto Agatha)",
           AG + "fisica/optica/05-enem-2018-muitos-primatas-incluindo-nos-humanos-possuem-visao-tricromatica-tem-tres-pigmentos-visuais-na.php"),
          ("profez129", "ENEM 2018: visão tricromática (Profez)",
           "https://profez.com.br/questoes-enem/2018/biologia/muitos-primatas-incluindo-nos-humanos-possuem-visao-tricromatica-tem-tres-pigmentos-visuais-na-retina-sensiveis-2")],
    120: [("ag120", "ENEM 2018: polaridade das caixas de som (Projeto Agatha)",
           AG + "fisica/ondulatoria-1/06-enem-2018-nos-manuais-de-instalacao-de-equipamentos-de-som-ha-o-alerta-aos-usuarios-para-que-observem-a-correta.php")],
}

# Rodada de complementação (dez. 2026): resoluções que apareceram nos resultados do WebSearch, com título ou
# resumo ligado à questão. Endereços copiados como vieram (alguns no formato ?p=N); nenhum foi montado.
AP = "https://plataformaassaad.com.br/"
ASS_EXTRA = {
    131: "?p=15053",
    132: "?p=15056",
    133: "?p=15099",
    134: "?p=15103",
    135: "?p=15105",
    136: "?p=15228",
    137: "?p=15234",
    138: "questao-138-caderno-azul-do-enem-2018-dia-2/",
    139: "?p=15264",
    144: "?p=15376",
    145: "?p=15382",
    148: "?p=15394",
    149: "?p=15401",
    150: "?p=15413",
    151: "questao-151-caderno-azul-do-enem-2018/",
    153: "questao-153-caderno-azul-do-enem-2018/",
    154: "questao-154-caderno-azul-do-enem-2018/",
    155: "questao-155-caderno-azul-do-enem-2018/",
    156: "questao-156-caderno-azul-do-enem-2018/",
    157: "questao-157-caderno-azul-do-enem-2018/",
    158: "?p=15064",
    159: "?p=15067",
    160: "?p=15071",
    161: "?p=15074",
    162: "?p=15078",
    164: "?p=15083",
    165: "?p=15085",
    166: "?p=15236",
    167: "questao-167-caderno-azul-do-enem-2018/",
    168: "?p=15249",
    169: "?p=15257",
    173: "?p=15447",
    174: "?p=15455",
    176: "?p=15590",
    177: "questao-177-caderno-azul-do-enem-2018/",
}
for _n, _u in ASS_EXTRA.items():
    OUTRAS.setdefault(_n, []).append((f"assq{_n}", f"Questão {_n}, caderno azul do ENEM 2018, dia 2 (Plataforma Assaad)", AP + _u))
OUTRAS.setdefault(133, []).append(("ag133", "ENEM 2018: holometabolia e diversidade dos insetos (Projeto Agatha)",
    AG + "biologia/ecologia-2/25-enem-2018-insetos-podem-apresentar-tres-tipos-de-desenvolvimento-um-deles-a-holometabolia.php"))
OUTRAS.setdefault(134, []).append(("ag134", "ENEM 2018: suco com dois canudinhos (Projeto Agatha)",
    AG + "fisica/hidrostatica/04-enem-2018-talvez-voce-ja-tenha-bebido-suco-usando-dois-canudinhos-iguais-entretanto-pode-se-verificar-que-se.php"))
OUTRAS.setdefault(135, []).append(("ag135", "ENEM 2018: Fritz Haber e o balanço do nitrogênio (Projeto Agatha)",
    AG + "biologia/ecologia-2/26-enem-2018-o-alemao-fritz-haber-recebeu-o-premio-nobel-de-quimica-de-1918-pelo-desenvolvimento-de.php"))
OUTRAS.setdefault(142, []).append(("profez142", "ENEM 2018: lei da gravitação e forças sobre satélites (Profez)",
    "https://profez.com.br/questoes-enem/2018/matematica/de-acordo-com-a-lei-universal-da-gravitacao-proposta-por-isaac-newton-a-intensidade-da"))
OUTRAS.setdefault(163, []).append(("abr163", "Anulada questão de Matemática do Enem por ser repetida; MEC vai apurar (Agência Brasil, nov. 2018)",
    "https://agenciabrasil.ebc.com.br/educacao/noticia/2018-11/anulada-questao-de-matematica-do-enem-por-ser-repetida-mec-vai-apurar"))

# Leituras de apoio (não são resoluções) que apareceram nas buscas
novo("prepara_alavancas", "Alavancas: tipos e exemplos (Prepara Enem)", "https://www.preparaenem.com/fisica/alavancas.htm", "artigo")
novo("fapesp_especies", "Os primeiros passos de novas espécies (Revista Pesquisa FAPESP, 2013)",
     "https://revistapesquisa.fapesp.br/2013/10/17/os-primeiros-passos-de-novas-especies/", "artigo")

for _n, _s in SLUG.items():
    novo(f"d18_{_n}", f"Questão {_n} da prova azul do 2º dia do ENEM 2018 (Descomplica)", DESC.format(s=_s), "comentario")
for _n in ASS_VISTAS:
    novo(f"ass{_n}", f"Questão {_n}, caderno azul do ENEM 2018 (Plataforma Assaad)", ASS.format(n=_n), "comentario")
for _n in ASS2_VISTAS:
    novo(f"ass{_n}", f"Questão {_n}, caderno azul do ENEM 2018, dia 2 (Plataforma Assaad)", ASS2.format(n=_n), "comentario")
for _lista in OUTRAS.values():
    for _k, _t, _u in _lista:
        novo(_k, _t, _u, "comentario")
novo("usp18", "ENEM 2018, 2º dia: prova com resolução comentada (PDF no e-Disciplinas da USP)", USP, "comentario")
novo("desc18", "Prova do ENEM 2018, 2º dia: todas as questões comentadas (Descomplica)",
     "https://descomplica.com.br/gabarito-enem/questoes/2018/segundo-dia", "comentario")


def _matriz():
    """Lê os textos das habilidades (HCN e HMT) do módulo de 2019 sem executá-lo (evita registrar os recursos de lá)."""
    arv = ast.parse((Path(__file__).parent / "r2019reg_D2_comum.py").read_text(encoding="utf-8"))
    d = {}
    for no in arv.body:
        if isinstance(no, ast.Assign) and isinstance(no.targets[0], ast.Name) and no.targets[0].id in ("HCN", "HMT"):
            d[no.targets[0].id] = ast.literal_eval(no.value)
    return d["HCN"], d["HMT"]


HCN, HMT = _matriz()

# Habilidade do INEP lida do banco (a mesma que ver.py mostra; para 2018 o banco não traz nível de dificuldade)
_RAIZ = Path(__file__).resolve().parents[2]
_s = (_RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2018-regular-D2-CD7-Q")}


def inep(n):
    """Frase final da análise com a habilidade do INEP para a questão n."""
    q = _B[f"2018-regular-D2-CD7-Q{n:03d}"]
    h = (q.get("habilidade") or {}).get("chave") or ""
    if not h:
        return "**Dados do INEP:** o banco não traz a habilidade desta questão."
    area, num = h.split()[0], int(h.split()[-1][1:])
    txt = (HCN if area == "CN" else HMT)[num]
    nivel = (q.get("dificuldade") or {}).get("nivel")
    fim = f"; {nivel.lower()}" if nivel else ""
    return f"**Dados do INEP:** H{num} ({txt}){fim}."


def chaves(n):
    """Chaves de recurso de resolução da questão n (Descomplica, Assaad e outras), para recp()."""
    ks = [f"d18_{n}"] if n in SLUG else []
    ks += [f"ass{n}"] if n in ASS_VISTAS | ASS2_VISTAS else []
    return ks + [k for k, _t, _u in OUTRAS.get(n, [])]


def fontes(n, *extra):
    """Fontes consultadas: resoluções da questão vistas nas buscas e a prova resolvida da USP."""
    out = [DESC.format(s=SLUG[n])] if n in SLUG else []
    out += [ASS.format(n=n)] if n in ASS_VISTAS else []
    out += [ASS2.format(n=n)] if n in ASS2_VISTAS else []
    out += [u for _k, _t, u in OUTRAS.get(n, [])]
    out.append(USP)
    return tuple(out) + extra


SEM_BUSCA = ("**Sem resolução específica consultada:** o limite de buscas da sessão acabou antes desta questão "
             "(só a prova resolvida do 2º dia hospedada no e-Disciplinas da USP e o índice do Descomplica apareceram nas buscas). "
             "Por isso a resposta foi refeita por dois caminhos, descritos acima, e confere com o gabarito oficial.")
SO_TITULO = ("**Fonte:** a página desta questão no Descomplica apareceu nas buscas (com o gabarito), mas o limite de buscas da "
             "sessão acabou antes de procurar outras resoluções. Por isso a resposta foi refeita por dois caminhos, descritos acima, "
             "e confere com o gabarito oficial.")
COM_RES = ("**Fonte:** resoluções publicadas desta questão (ver recursos) apareceram numa busca de complementação feita depois "
           "da redação da ficha. A resposta foi refeita por dois caminhos, descritos acima, e confere com o gabarito oficial.")
