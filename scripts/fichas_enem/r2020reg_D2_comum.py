#!/usr/bin/env python3
"""ENEM 2020, aplicação regular (impressa), 2º dia, caderno 7 azul: recursos comuns aos lotes r2020reg_D2_*.

Todas as URLs abaixo apareceram em resultados de busca desta sessão (WebSearch, dez. 2026).
Os lotes importam este módulo; ele só registra recursos com novo() e não grava nada.
"""
from base import novo

PROVA = "2020_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/segundo-dia/{s}/"
ANGLO = "https://angloresolve.plurall.net/hotsite/anglo_answer/answered_questions/7027945/0/0/0/resolucao.pdf"

# Página de resolução do Descomplica de cada questão do caderno azul (endereços vistos nas buscas)
SLUG = {
    91: "por-qual-motivo-ocorre-eletrizacao-ilustrada-na-tirinha",
    92: "esses-polimeros-tem-grandes-vantagens-socioambientais-em-relacao-aos-convencionais-porque",
    93: "qual-dos-esquemas-indica-maneira-com-que-o-amperimetro-deve-ser-ligado-e-leitura-por-ele",
    94: "qual-substancia-o-empresario-devera-utilizar",
    95: "uma-medida-que-auxilia-na-conservacao-da-biodiversidade-nas-ilhas-mencionadas-no-texto-compreende",
    96: "qual-e-concentracao-de-sacarose-depois-de-400-minutos-inicio-da-reacao-hidrolise",
    97: "utilizacao-desse-recurso-energetico-acarreta-para-o-ambiente-um-desequilibrio-no-ciclo",
    98: "nessa-situacao-o-aumento-modulo-da-diferenca-de-potencial-obtida-nos-terminais-das-bobinas",
    99: "considerando-essas-condicoes-aproximadamente-quanto-tempo-depois-da-abertura-semaforo-o-os",
    100: "qual-foi-o-gas-liberado-majoritariamente-na-decomposicao-termica-desse-tipo-de-plastico",
    101: "representacao-indica-que-no-momento-d-na-situacao",
    102: "10003",
    103: "considerando-propriedades-descritas-o-aumento-atmosferico-da-substancia-afetara",
    104: "para-flutuar-essas-aves-precisam",
    105: "o-nao-atendimento-dessa-recomendacao-resulta-em-aumento-consumo",
    106: "em-minutos-qual-e-o-tempo-de-descompressao-que-o-mergulhador",
    107: "como-pressao-exercida-pela-torre-se-compara-com-pressao-exercida-pelo-prototipo",
    108: "qual-e-finalidade-uso-desse-revestimento-base-de-celulose",
    109: "ao-abaixar-o-fogo-reduz-se-chama-pois-assim-evita-se-oa",
    110: "o-exito-da-aplicacao-dessa-tecnologia-e-por-causa-da-realizacao-de-reacoes-quimicas-que-ocorrem-em",
    111: "tecnologia-redutora-de-ruido-cr-utilizada-na-producao-de-fones-de-ouvido-baseia-se-em-qual",
    112: "para-garantir-que-produtos-eletronicos-estejam-armazenados-de-forma-adequada",
    113: "qual-figura-melhor-representa-trajetoria-de-queda-da-bolinha",
    114: "se-profundidade-estiver-de-acordo-com-o-projeto-qual-sera-o-valor",
    115: "tecnica-para-gerar-essa-leguminosa-e-um-exemplo-de",
    116: "entre-quais-pontos-divisor-de-tensao-esse-equipamento-deve-ser-ligado-para-funcionar-corretamente",
    117: "com-base-nas-etapas-desenvolvimento-o-nome-apropriado-para-tecnica-descrita-e",
    118: "caracteristica-que-justifica-o-sucesso-adaptativo-desse-grupo-na-ocupacao-ambiente-terrestre-e",
    119: "qual-ponto-de-amostragem-da-agua-rio-esta-mais",
    120: "quantidade-equivalente-de-etanol-economizada-em-quilograma",
    121: "considerando-figura-faixa-microespectro-em-que-alga",
    122: "considerando-se-densidade-dos-ovos-e-da-solucao-ovos-de-quais-parasitos-podem-ser-detectados-por",
    123: "fim-de-tratar-o-residuo-recuperando-o-acetato-de-etila-o-tecnico-deve",
    124: "os-impactos-decorrentes-desse-derramamento-ocorrem-porque-os-componentes-petroleo",
    125: "porcentagem-de-doadores-compativeis-para-alguem-grupo-b-nessa-populacao-deve-ser-de",
    126: "qual-e-o-processo-envolvido-na-detonacao-dessa-bomba",
    127: "essas-plantas-sao-importantes-em-um-projeto-de-restauracao-ambiental-pois-promovem-no-solo",
    128: "se-o-sistema-de-aquecimento-desligado-por-1h-qual-o-valor-mais-proximo-para-reducao-da-2",
    129: "qual-quimioterapico-deve-ser-escolhido-para-tratamento-desse-tipo-de-tumor",
    130: "em-qual-dos-recipientes-agua-tera-maior-temperatura-ao-final-experimento",
    131: "o-perfil-de-um-processo-que-segue-todos-os-principios-desse-ramo-da-quimica-pode-ser-representado",
    132: "9776",
    133: "qual-o-motivo-fisico-da-protecao-fornecida-pelos-automoveis-conforme-citado",
    134: "9816",
    135: "alteracao-cromossomica-que-poderia-explicar-o-surgimento-cafe",
    136: "qual-medida-em-centimetro-lado-menor-quadrado-de-tecido-azul-que-devera-ser-comprado-para",
    137: "razao-entre-o-numero-de-assentos-ja-vendidos-e-o-total-de-assentos-desse-onibus-no-instante",
    138: "escala-usada-pelo-arquiteto-foi",
    139: "em-qual-dia-foi-aplicada-metodologia-mais-eficiente",
    140: "compra-que-atende-necessidades-proprietario-proporciona-menor-sobra",
    141: "qual-quantidade-minima-de-pecas-simbolizando-o-algarismo-2-necessarias-para-identificar-o-numero",
    142: "nessas-condicoes-probabilidade-de-joao-ser-setima-pessoa-grupo-receber-sua-restituicao-e",
    143: "o-ano-em-que-o-tempo-medio-de-estudo-de-pessoas-acima-de-14-anos-atingira-o-percentual-pretendido",
    144: "quanto-tempo-em-hora-sera-necessario-para-encher-completamente-o-balde-partindo-do-instante-atual",
    145: "medida-da-altura-em-centimetro-dessa-caixa-de-vidro-devera-ser-igual",
    146: "nesse-caso-o-mais-amplo-intervalo-numerico-ao-qual-profundidade-da-pisada-b-deve-pertencer",
    147: "muitos-modelos-atuais-de-veiculos-possuem-computador-de-bordo-os-computadores-informam-em-uma-tela",
    148: "de-acordo-com-informacoes-dadas-o-numero-de-jovens-entrevistados-que-trabalha-e",
    149: "com-base-nos-valores-de-x-log-r-e-y-log-f-e-possivel-estimar-valores-para-e-b",
    150: "o-fossil-mais-antigo-encontrado-nessa-expedicao-foi",
    151: "quantidades-de-cada-tipo-de-figura-plana-que-formam-esse-tronco-de-piramide-sao",
    152: "equacao-que-relaciona-medidas-das-alturas-y-e-x-e-dada-por",
    153: "fim-de-poupar-tempo-no-deslocamento-para-universidade-em-quais",
    154: "usando-notacao-cientifica-qual-e-representacao-comprimento-dessa-miniatura-em-metro",
    155: "qual-e-medida-lado-centesimo-quadrado-construido-de-acordo-com-esse-padrao",
    156: "dados-chegada-final-de-ano-e-o-aumento-das-vendas-gerencia-pretende-aumentar-quantidade",
    157: "qual-probabilidade-de-que-primeira-pessoa-revelar-o-seu-amigo-secreto-e-ultima-presenteada-s",
    158: "o-numero-de-diferentes-caminhos-que-andre-podera-utilizar-para-realizar-o-deslocamento-nas-condicoes",
    159: "se-pessoa-decidir-pela-opcao-mais-economica-o-deposito-escolhido-para-realizacao-dessa-compra",
    160: "quantidade-minima-de-combustivel-em-litro-que-esse-motociclista-deve-reabastecer-no-posto",
    161: "se-r-denota-o-raio-da-caixa-dagua-tipo-entao-o-raio-da-caixa-dagua-tipo-b-e",
    162: "prefeitura-aprovara-apenas-planta-da-casa",
    163: "nessas-condicoes-o-numero-de-anagramas-formados-e-dado-por",
    164: "nesse-dia-durante-quantas-horas-o-ruido-esteve-acima-de-55-decibeis",
    165: "qual-devera-ser-media-minima-das-estaturas-em-metro-que-ele-devera-fixar-para-o-grupo-de-tres",
    166: "qual-o-esboco-de-grafico-melhor-representa-variacao-da-altura-liquido-em-funcao-tempo",
    167: "qual-sera-porcentagem-da-reducao-da-mesada",
    168: "o-numero-minimo-de-bolinhas-necessarias-para-que-se-possa-retirar-o-objeto-que-flutua-na-agua",
    169: "dessas-pessoas-que-foram-submetidas-coleta-de-sangue-o-numero-das-que-possuem-o-tipo-sanguineo",
    170: "fracao-capital-de-cada-socio-que-antonio-devera-adquirir-e",
    171: "os-azulejos-necessarios-para-o-devido-preenchimento-das-areas-em-branco-desse-painel-sao-os-de",
    172: "para-que-ele-atinja-seu-objetivo-o-raio-em-metro-da-circunferencia-devera-ser-de",
    173: "para-atender-proposta-projeto-elaborado-pelo-arquiteto-vigas-pergolado-devem-ser",
    174: "segundo-metodologia-descrita-o-numero-estimado-de-pessoas-presentes",
    175: "o-grafico-que-representa-o-lucro-dessa-empresa-em-funcao-da-quantidade-de-itens-produzidos-e",
    176: "figura-que-apresenta-uma-possivel-posicao-desse-solido-com-suas-respectivas-projecoes-ortogonais",
    177: "figura-que-representa-planta-telhado-da-figura-2-com-o-escoamento-da-agua-de-chuva",
    178: "o-pneu-escolhido-foi",
    179: "nessas-condicoes-quantos-quilogramas-de-papel-rende-em-media-um-pe-de-eucalipto",
    180: "apos-a-analise-dos-resultados-da-pesquisa-de-satisfacao-os-executivos-da-agencia-bancaria-contratar",
}
for _n, _s in SLUG.items():
    novo(f"desc{_n}", f"Questão {_n} da prova azul do 2º dia do ENEM 2020 (Descomplica)", DESC.format(s=_s), "comentario")

novo("anglo20", "Resolução comentada do ENEM 2020, 2º dia, caderno azul (Anglo Resolve)", ANGLO, "comentario")
novo("agbr_gab", "Confira os gabaritos das provas do segundo dia do Enem 2020 (Agência Brasil)",
     "https://agenciabrasil.ebc.com.br/educacao/noticia/2021-01/confira-os-gabaritos-das-provas-do-segundo-dia-do-enem", "artigo")
# Outras resoluções que apareceram nas buscas, ligadas a questões específicas
novo("agatha128", "ENEM 2020: aquário do peixe arco-íris (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/termologia/02-enem-2020-mesmo-para-peixes-de-aquario-como-o-peixe-arco-iris-a-temperatura-da-agua-fora-da-faixa-ideal.php", "comentario")
novo("agatha129", "ENEM 2020: cinco quimioterápicos e capacidade antitumoral (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/citologia-1/04-enem-2020-em-uma-pesquisa-estao-sendo-testados-cinco-quimioterapicos-quanto-a-sua-capacidade-antitumoral-no.php", "comentario")
novo("profez129", "Cinco quimioterápicos: questão do ENEM 2020 (Profez)",
     "https://profez.com.br/questoes-enem/2020/biologia/em-uma-pesquisa-estao-sendo-testados-cinco-quimioterapicos-quanto-a-sua-capacidade-antitumoral-no-entanto-2", "comentario")
novo("ass134", "Questão 134, caderno azul do ENEM 2020 (Plataforma Assaad)",
     "https://plataformaassaad.com.br/questao-134-caderno-azul-enem-2020/", "comentario")
novo("ass173", "Questão 173, caderno azul do ENEM 2020 (Plataforma Assaad)",
     "https://plataformaassaad.com.br/questao-173-caderno-azul-do-enem-2020/", "comentario")
novo("profez173", "Pergolado: questão do ENEM 2020 (Profez)",
     "https://profez.com.br/questoes-enem/2020/matematica/pergolado-e-o-nome-que-se-da-a-um-tipo-de-cobertura-projetada-por-arquitetos-2", "comentario")
novo("profez174", "Manifestações populares de massa: questão do ENEM 2020 (Profez)",
     "https://profez.com.br/questoes-enem/2020/matematica/o-fenomeno-das-manifestacao-populares-de-massa-traz-a-discussao-como-estimar-o-numero-de", "comentario")
novo("blog_anul", "Questões anuladas do Enem 2020 (Blog Descomplica)",
     "https://descomplica.com.br/blog/questoes-anuladas-do-enem-2020/", "artigo")
novo("blogvest135", "Enem 2020 pode ter questão de Biologia anulada (Blog do Vestibular)",
     "https://www.blogdovestibular.com/enem-2020/enem-2020-pode-ter-questao-biologia-anulada.html", "artigo")
novo("vestweb_anul", "Inep anula duas questões do Enem 2020 (Vestibulandoweb)",
     "https://www.vestibulandoweb.com.br/enem/inep-anula-duas-questoes-do-enem-2020/amp/", "artigo")
novo("ass157", "Questão do amigo secreto, ENEM 2020 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=85323", "comentario")
novo("estrat134", "Moedas de cobre e densidade: questão do ENEM 2020 (Estratégia Vestibulares)",
     "https://vestibulares.estrategia.com/public/questoes/moedas-despertam1356d17f977", "comentario")


def fontes(n, *extra):
    """Fontes consultadas: a resolução do Descomplica, a do Anglo e outras passadas em extra."""
    return (DESC.format(s=SLUG[n]), ANGLO) + extra
