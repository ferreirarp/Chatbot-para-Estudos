#!/usr/bin/env python3
"""ENEM 2019, aplicação regular (1ª aplicação), 2º dia, caderno 7 azul: recursos comuns aos lotes r2019reg_D2_*.

Todas as URLs abaixo apareceram em resultados de busca desta sessão (WebSearch, dez. 2026).
Os lotes importam este módulo; ele só registra recursos com novo() e não grava nada.
"""
import json
from pathlib import Path

from base import novo

PROVA = "2019_regular_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2019/segundo-dia/{s}/"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2019/2dia/enem2019_2dia.pdf"

# Página de resolução do Descomplica de cada questão do caderno azul (endereços vistos nas buscas)
SLUG = {
    91: "qual-e-outra-especie-que-esta-presente-na-composicao-da-mistura-solida-comercial",
    92: "para-minimizar-este-tipo-de-problema-deve-se",
    93: "uma-vantagem-da-vacina-em-relacao-ao-tratamento-tradicional-e-que-ela-podera",
    94: "para-solucionar-essa-incorrecoes-deve-se-associar-porta-e-aos-cobertores-respectivamente",
    95: "o-processo-anaerobico-e-menos-vantajoso-energeticamente-porque",
    96: "na-recuperacao-de-uma-area-desmatada-deveriam-ser-reintroduzidas-primeiramente-especies-que",
    97: "cutias-pequenos-roedores-das-zonas-tropicais-transportam-pela-boca-sementes-que-caem-das",
    98: "para-qual-cartao-os-dois-voluntarios-identificarao-mesma-cor",
    99: "esse-residuo-contribui-para-fertilidade-solo-pois",
    100: "nesse-sistema-de-producao-de-alimentos-vegetais-o-controle-de-insetos-e-manejado-por-meio-doa",
    101: "uma-influencia-que-esse-doping-podera-exercer-na-melhoria-da-capacidade",
    102: "razao-kakb-e-mais-proxima-de",
    103: "o-tipo-de-reacao-que-ocorre-na-superficie-biochip-nas-duas-reacoes-processo-e",
    104: "qual-acao-minimiza-permanencia-desses-contaminantes-nos-recursos-hidricos",
    105: "cor-observada-e-proveniente-da-emissao-de-radiacao-eletromagnetica-ao-ocorrer",
    106: "qual-e-forca-que-fita-exerce-em-cada-uma-das-arvores-por-causa-da-presenca-da-atleta",
    107: "esse-comportamento-das-artemias-e-chamado-de",
    108: "ao-se-escrever-formula-de-lewis-composto-de-xenonio-citado-quantos-eletrons-na-camada-de",
    109: "de-acordo-com-os-fatos-relatados-velocidade-angular-foguete-em-relacao-terra-no-ponto-de",
    110: "hoje-sabe-se-que-isso-nem-sempre-e-verdade-por-que",
    111: "forca-impulsiva-media-gerada-por-esse-impacto-equivale-ao-peso-de-quantos-tijolos-iguais",
    112: "na-fracao-4-separacao-dos-compostos-ocorre-em-temperaturas-mais-eladas-porque",
    113: "massa-ion-medida-por-esse-dispositivo-sera",
    114: "que-avancos-tecnologicos-tem-contribuido-para-o-tratamento-dessas-infeccoes-virais",
    115: "o-beneficio-ambiental-gerado-nessa-proposta-e-reducao-doa",
    116: "qual-das-bicamadas-lipidicas-apresentadas-possui-maior-fluidez",
    117: "qual-foi-temperatura-da-agua-em-grau-celsius-medida-ao-final-experimento",
    118: "no-funcionamento-da-bacteria-especie-quimica-formada-no-anodo-e",
    119: "comparando-pressoes-e-massas-de-ar-comprimido-nos-pneus-das-bicicletas-temos",
    120: "propriedade-comum-estruturas-que-confere-cor-esses-compostos-e-presenca-de",
    121: "o-resultado-calculo-da-etapa-2-em-joule-e",
    138: "nessas-condicoes-o-percentual-sobre-o-valor-objeto-dado-como-recompensa-que-ela",
    139: "o-grafico-que-melhor-descreve-o-valor-de-p-em-real-ser-pago-por-mes-em-funcao-volume-v",
    140: "em-notacao-cientifica-o-diametro-interno-virus-influenza-em-mm-e",
    143: "qual-dessas-atividades-fisicas-proporcionam-o-maior-consumo-de-quilo-calorias-por-minuto",
    145: "o-valor-mais-proximo-da-medida-diametro-da-segunda-catraca-em-centimetro",
    146: "em-qualis-desses-dias-os-avisos-foiram-emitidos-corretamente",
    158: "em-uma-eventual-falta-de-agua-o-reservatorio-cheio-sera-suficiente-para-abastecer-o-condominio-por",
    164: "qual-menor-quantidade-de-caminhoes-utilizando-suas-capacidades-maximas-que-o-mestre",
    165: "expressao-relacionada-q-e-m-que-representa-concentracao-alcoolica-prejudicial-saude",
    179: "sequencia-de-deslocamentos-pelos-comodos-conforme-o-consumo-de-energia-apresentado-no",
    122: "na-conversao-de-em-ii-o-sabonete-atuara-como-um",
    123: "ao-entrar-numa-cadeia-alimentar-da-qual-o-homem-faz-parte-em-qual-tecido-organismo-humano-o",
    124: "o-composto-representado-no-esquema-de-reacao-e-o",
    125: "aquisicao-evolutiva-que-permitiu-conquista-definitiva-ambiente-terrestre-pelas-plantas-esta",
    126: "o-numero-maximo-de-lampadas-que-podem-ser-ligadas-sem-que",
    127: "o-efeito-emagrecedor-desse-composto-esta-relacionado-aoa",
    128: "com-base-no-modelo-atual-que-descreve-o-atomo-qual-dos-postulados-de-dalton-ainda-e",
    129: "entre-listadas-amostra-analisada-pode-ser-de-qual-polpa-de-fruta",
    130: "o-sal-foi-absolvido-pelas-batatas-por",
    131: "com-que-intervalo-de-tempo-o-operador-deve-adquirir-duas-imagens-consecutivas",
    132: "acuidade-visual-associada-reducao-das-pupilas-e-fisicamente-explicada-pela-diminuicao",
    133: "o-dispositivo-criado-promovera-diretamente",
    134: "ponto-de-vista-cientifico-o-que-explica-o-movimento-liquido-e",
    135: "o-texto-contesta-que-concepcao-acerca-comportamento-da-luz",
    136: "sombra-projetada-no-solo-e",
    137: "para-produzir-hydrangea-cor-de-rosa-de-maior-valor-comercial-deve-se-preparar-o-solo-de-modo-que",
}

# Outras resoluções que apareceram nas buscas, ligadas a cada questão: n -> [(chave, título, url)]
OUTRAS = {
    92: [("ass92", "Questão 92, caderno azul do ENEM 2019, dia 2 (Plataforma Assaad)",
          "https://plataformaassaad.com.br/questao-92-caderno-azul-do-enem-2019-dia-2/"),
         ("agatha92", "ENEM 2019: redes de alta tensão e cercas (Projeto Agatha)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletromagnetismo/03-enem-2019-as-redes-de-alta-tensao-para-transmissao-de-energia-eletrica-geram-campo-magnetico-variavel-o.php"),
         ("bv92", "ENEM 2019: aterramento (Blog do Vestibular)",
          "https://www.blogdovestibular.com/questoes/enem-2019-aterramento.html")],
    93: [("bv93", "ENEM 2019: esquistossomose (Blog do Vestibular)",
          "https://www.blogdovestibular.com/questoes/enem-2019-esquistossomose.html"),
         ("agatha93", "ENEM 2019: esquistossomose e vacina (Projeto Agatha)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/programas-de-saude-1/11-enem-2019-a-esquistossomose-barriga-d-agua-caracteriza-se-pela-inflamacao-do-figado-e-do-baco-causada-pelo.php")],
    94: [("ass94", "Questão 94, caderno azul do ENEM 2019, dia 2 (Plataforma Assaad)",
          "https://plataformaassaad.com.br/questao-94-caderno-azul-do-enem-2019-dia-2/"),
         ("agatha94", "ENEM 2019: o jingle do frio (Projeto Agatha)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/termologia/07-enem-2019-em-1962-um-jingle-vinheta-musical-criado-por-heitor-carillo-fez-tanto-sucesso-que-extrapolou-as.php")],
    96: [("profez96", "Estratégias de sobrevivência: questão do ENEM 2019 (Profez)",
          "https://profez.com.br/questoes-enem/2019/biologia/no-quadro-estao-apresentadas-informacoes-sobre-duas-estrategias-de-sobrevivencia-que-podem-ser-adotadas-por-2"),
         ("agatha96", "ENEM 2019: estratégias de sobrevivência (Projeto Agatha)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/13-enem-2019-no-quadro-estao-apresentadas-informacoes-sobre-duas-estrategias-de-sobrevivencia-que-podem-ser.php"),
         ("bv96", "ENEM 2019: recolonização de área desmatada (Blog do Vestibular)",
          "https://www.blogdovestibular.com/questoes/enem-2019-questao-comentada-recolonizacao-area-desmatada.html")],
    97: [("bv97", "ENEM 2019: relações ecológicas (Blog do Vestibular)",
          "https://www.blogdovestibular.com/questoes/enem-2019-relacoes-ecologicas.html")],
    98: [("profez98", "Cones e percepção das cores: questão do ENEM 2019 (Profez)",
          "https://profez.com.br/questoes-enem/2019/biologia/os-olhos-humanos-normalmente-tem-tres-tipos-de-cones-responsaveis-pela-percepcao-das-cores-um-2"),
         ("agatha98", "ENEM 2019: cones e daltonismo (Projeto Agatha)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/optica/02-enem-2019-os-olhos-humanos-normalmente-tem-tres-tipos-de-cones-responsaveis-pela-percepcao-das-cores-um-tipo.php"),
         ("bv98", "ENEM 2019 cobra questão sobre daltonismo (Blog do Vestibular)",
          "https://www.blogdovestibular.com/questoes/enem-2019-cobra-questao-sobre-daltonismo.html")],
    99: [("bv99", "ENEM 2019: fertilidade do solo (Blog do Vestibular)",
          "https://www.blogdovestibular.com/questoes/enem-2019-fertilidade-solo.html"),
         ("agatha99", "ENEM 2019: resíduo do café (Projeto Agatha)",
          "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/15-enem-2019-a-cada-safra-a-quantidade-de-cafe-beneficiado-e-igual-a-quantidade-de-residuos-gerados-pelo-seu.php")],
    100: [("agatha100", "ENEM 2019: alimento orgânico (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/16-enem-2019-um-alimento-organico-deve-apresentar-em-sua-embalagem-o-selo-de-uma-instituicao-certificadora.php"),
          ("bv100", "ENEM 2019: alimento orgânico (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-alimento-organico.html")],
    101: [("ass101", "Questão 101, caderno azul do ENEM 2019, dia 2 (Plataforma Assaad)",
           "https://plataformaassaad.com.br/questao-101-caderno-azul-do-enem-2019-dia-2/"),
          ("agatha101", "ENEM 2019: eritropoetina (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/fisiologia/04-enem-2019-a-eritropoetina-epo-e-um-hormonio-endogeno-secretado-pelos-rins-que-influencia-a-maturacao-dos.php")],
    102: [("agatha102", "ENEM 2019: recipientes isolantes térmicos (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/termologia/08-enem-2019-o-objetivo-de-recipientes-isolantes-termicos-e-minimizar-as-trocas-de-calor-com-o-ambiente-externo.php")],
    103: [("profez103", "Biochips e diabetes: questão do ENEM 2019 (Profez)",
           "https://profez.com.br/questoes-enem/2019/quimica/estudos-mostram-o-desenvolvimento-de-biochips-utilizados-para-auxiliar-o-diagnostico-de-diabetes-melito-doenca"),
          ("agatha103", "ENEM 2019: biochips (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/reacoes-inorganicas/01-enem-2019-estudos-mostram-o-desenvolvimento-de-biochips-utilizados-para-auxiliar-o.php")],
    104: [("agatha104", "ENEM 2019: fármacos no ambiente (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/17-enem-2019-algumas-toneladas-de-medicamentos-para-uso-humano-e-veterinario-sao-produzidas-por-ano.php")],
    106: [("agatha106", "ENEM 2019: slackline (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/dinamica/02-enem-2019-slackline-e-um-esporte-no-qual-o-atleta-deve-se-equilibrar-e-executar-manobras-estando-sobre-uma-fita.php"),
          ("bv106", "ENEM 2019: força no slackline (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-forca-slackline.html")],
    107: [("agatha107", "ENEM 2019: larvas de Artemia (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/18-enem-2019-na-piscicultura-costumam-se-usar-larvas-de-artemia-crustaceo-para-alimentar-larvas-de-peixes.php"),
          ("bv107", "ENEM 2019: fototropismo (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-fototropismo.html")],
    109: [("agatha109", "ENEM 2019: reentrada do foguete soviético (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/gravitacao/02-enem-2019-na-madrugada-de-11-de-marco-de-1978-partes-de-um-foguete-sovietico-reentraram-na-atmosfera-acima-da.php"),
          ("vweb_mcu", "Questões do ENEM sobre movimento circular uniforme (Vestibulando Web)",
           "https://www.vestibulandoweb.com.br/fisica/questoes-enem-movimento-circular-uniforme/")],
    110: [("profez110", "Leis de Mendel: questão do ENEM 2019 (Profez)",
           "https://profez.com.br/questoes-enem/2019/biologia/com-base-nos-experimentos-de-plantas-de-mendel-foram-estabelecidos-tres-principios-basicos-que-sao-2"),
          ("bv110", "ENEM 2019 cobra questão sobre lei de Mendel (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-cobra-questao-sobre-lei-de-mendel.html")],
    111: [("agatha111", "ENEM 2019: tijolo e capacete (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/dinamica/03-enem-2019-em-qualquer-obra-de-construcao-civil-e-fundamental-a-utilizacao-de-equipamentos-de-protecao-individual.php")],
    112: [("agatha112", "ENEM 2019: frações do petróleo (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/compostos-organicos/01-enem-2019-os-hidrocarbonetos-sao-moleculas-organicas-com-uma-serie-de-aplicacoes-industriais-por-exemplo.php")],
    113: [("bv113", "ENEM 2019 cobra questão sobre espectrômetro de massa (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-cobra-questao-sobre-espectrometro-de-massa.html")],
    114: [("profez114", "Retrovírus: questão do ENEM 2019 (Profez)",
           "https://profez.com.br/questoes-enem/2019/biologia/na-familia-retroviridae-encontramse-diversos-virus-que-infectam-aves-e-mamiferos-sendo-caracterizada-pela-producao-2"),
          ("agatha114", "ENEM 2019: família Retroviridae (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/biotecnologia-1/19-enem-2019-na-familia-retroviridae-encontram-se-diversos-virus-que-infectam-aves-e-mamiferos-sendo.php")],
    116: [("profez116", "Fluidez da membrana: questão do ENEM 2019 (Profez)",
           "https://profez.com.br/questoes-enem/2019/biologia/a-fluidez-da-membrana-celular-e-caracterizada-pela-capacidade-de-movimento-das-moleculas-componentes-dessa-2"),
          ("agatha116", "ENEM 2019: fluidez da membrana celular (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/citologia-1/06-enem-2019-a-fluidez-da-membrana-celular-e-caracterizada-pela-capacidade-de-movimento-das-moleculas-componentes.php")],
    117: [("ass117", "Questão 117 do ENEM 2019: calorimetria, resolução comentada (Plataforma Assaad)",
           "https://plataformaassaad.com.br/questao-117-caderno-azul-do-enem-2019-dia-2/"),
          ("agatha117", "ENEM 2019: castanha-de-caju e calorimetria (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/termologia/09-enem-2019-em-uma-aula-experimental-de-calorimetria-uma-professora-queimou-2-5-g-de-castanha-de-caju-crua-para.php")],
    118: [("bv118", "ENEM 2019 cobra questão sobre pilhas (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-cobra-questao-sobre-pilhas.html")],
    119: [("bv119", "ENEM 2019: pressão e massa de gases (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-pressao-massa-gases.html")],
    120: [("bv120", "ENEM 2019: cores e conjugação da cadeia (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-cores-conjugacao-cadeia.html")],
    121: [("agatha121", "ENEM 2019: disco de Maxwell (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/energia-e-trabalho/03-enem-2019-numa-feira-de-ciencias-um-estudante-utilizara-o-disco-de-maxwell-ioio-para-demonstrar-o-principio.php")],
    122: [("agatha122", "ENEM 2019: sabonete de aço inoxidável e odor de alho (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/reacoes-organicas/01-enem-2019-o-odor-que-permanece-nas-maos-apos-o-contato-com-o-alho-pode-ser-eliminado-pela.php")],
    123: [("bv123", "ENEM 2019 cobra questão sobre poluição radioativa (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-cobra-questao-sobre-poluicao-radioativa.html"),
          ("agatha123", "ENEM 2019: poluição radioativa e estrôncio-90 (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/fisiologia/05-enem-2019-a-poluicao-radioativa-compreende-mais-de-200-nuclideos-sendo-que-do-ponto-de-vista-de-impacto.php")],
    125: [("profez125", "Evolução das plantas: questão do ENEM 2019 (Profez)",
           "https://profez.com.br/questoes-enem/2019/biologia/durante-sua-evolucao-as-plantas-apresentaram-grande-diversidade-de-caracteristicas-as-quais-permitiram-sua-sobrevivencia-2"),
          ("bv125", "ENEM 2019 cobra questão sobre grupos vegetais (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-cobra-questao-sobre-grupos-vegetais.html"),
          ("agatha125", "ENEM 2019: evolução das plantas (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/evolucao/09-enem-2019-durante-sua-evolucao-as-plantas-apresentaram-grande-diversidade-de-caracteristicas-as-quais.php")],
    126: [("agatha126", "ENEM 2019: cabo mal dimensionado, lâmpadas e televisão (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletricidade-1/10-enem-2019-uma-casa-tem-um-cabo-eletrico-mal-dimensionado-de-resistencia-igual-a-10-que-a-conecta-a-rede.php")],
    128: [("ass128", "Questão 128, caderno azul do ENEM 2019, dia 2 (Plataforma Assaad)",
           "https://plataformaassaad.com.br/questao-128-caderno-azul-do-enem-2019-dia-2/"),
          ("bv128", "ENEM 2019: questão sobre modelo atômico (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-questao-modelo-atomico.html")],
    130: [("ass130", "Questão 130, caderno azul do ENEM 2019, dia 2 (Plataforma Assaad)",
           "https://plataformaassaad.com.br/questao-130-caderno-azul-do-enem-2019-dia-2/"),
          ("profez130", "Sal no feijão e batatas: questão do ENEM 2019 (Profez)",
           "https://profez.com.br/questoes-enem/2019/biologia/uma-cozinheira-colocou-sal-a-mais-no-feijao-que-estava-cozinhando-para-solucionar-o-problema"),
          ("bv130", "ENEM 2019 cobra questão sobre retirar sal do feijão (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-cobra-questao-sobre-retirar-sal-do-feijao.html")],
    131: [("agatha131", "ENEM 2019: agricultura de precisão e vant (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica/07-enem-2019-a-agricultura-de-precisao-reune-tecnicas-agricolas-que-consideram-particularidades-locais-do-solo-ou.php")],
    132: [("agatha132", "ENEM 2019: visão debaixo d'água do povo moken (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/optica/03-enem-2019-a-maioria-das-pessoas-fica-com-a-visao-embacada-ao-abrir-os-olhos-debaixo-d-agua-mas-ha-uma-excecao.php")],
    133: [("agatha133", "ENEM 2019: The Kidney Project (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/fisiologia/06-enem-2019-o-the-kidney-project-e-um-projeto-realizado-por-cientistas-que-pretendem-desenvolver-um-rim-bionico.php"),
          ("vweb_excretor", "Questões sobre sistema excretor (Vestibulando Web)",
           "https://www.vestibulandoweb.com.br/biologia/questoes-sistema-excretor/")],
    134: [("bv134", "ENEM 2019 cobra questão sobre capilaridade (Blog do Vestibular)",
           "https://www.blogdovestibular.com/questoes/enem-2019-cobra-questao-sobre-capilaridade.html")],
    135: [("agatha135", "ENEM 2019: Huygens e a natureza da luz (Projeto Agatha)",
           "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/optica/04-enem-2019-quando-se-considera-a-extrema-velocidade-com-que-a-luz-se-espalha-por-todos-os-lados-e-que-quando-vem.php")],
}

for _n, _s in SLUG.items():
    novo(f"desc{_n}", f"Questão {_n} da prova azul do 2º dia do ENEM 2019 (Descomplica)", DESC.format(s=_s), "comentario")
for _lista in OUTRAS.values():
    for _k, _t, _u in _lista:
        novo(_k, _t, _u, "comentario")
novo("obj19", "Resolução comentada do ENEM 2019, 2º dia (Curso Objetivo)", OBJ, "comentario")
novo("desc19", "Prova do ENEM 2019, 2º dia: todas as questões comentadas (Descomplica)",
     "https://descomplica.com.br/gabarito-enem/questoes/2019/segundo-dia", "comentario")

# Matriz de referência do ENEM: texto das habilidades citadas na análise do professor
HCN = {
    1: "reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios",
    2: "associar a solução de problemas de comunicação, transporte, saúde ou outro ao desenvolvimento científico e tecnológico",
    3: "confrontar interpretações científicas com interpretações baseadas no senso comum",
    4: "avaliar propostas de intervenção no ambiente, considerando a qualidade de vida ou a conservação da biodiversidade",
    5: "dimensionar circuitos ou dispositivos elétricos de uso cotidiano",
    6: "relacionar informações para compreender manuais de instalação ou utilização de aparelhos ou sistemas tecnológicos",
    7: "selecionar testes de controle, parâmetros ou critérios para a comparação de materiais e produtos",
    8: "identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais",
    9: "compreender a importância dos ciclos biogeoquímicos ou do fluxo de energia para a vida",
    10: "analisar perturbações ambientais, identificando fontes, transporte e destino dos poluentes",
    11: "reconhecer benefícios, limitações e aspectos éticos da biotecnologia",
    12: "avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas",
    13: "reconhecer mecanismos de transmissão da vida, prevendo ou explicando a manifestação de características",
    14: "identificar padrões em fenômenos e processos vitais dos organismos",
    15: "interpretar modelos e experimentos para explicar fenômenos ou processos biológicos",
    16: "compreender o papel da evolução na produção de padrões e processos biológicos",
    17: "relacionar informações apresentadas em diferentes formas de linguagem e representação usadas nas ciências",
    18: "relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às suas finalidades",
    19: "avaliar métodos, processos ou procedimentos das ciências naturais que contribuam para diagnosticar ou solucionar problemas",
    20: "caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes",
    21: "utilizar leis físicas e/ou químicas para interpretar processos naturais ou tecnológicos (termodinâmica e/ou eletromagnetismo)",
    22: "compreender fenômenos decorrentes da interação entre a radiação e a matéria",
    23: "avaliar possibilidades de geração, uso ou transformação de energia em ambientes específicos",
    24: "utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações",
    25: "caracterizar materiais ou substâncias, identificando etapas, rendimentos ou implicações de sua obtenção ou produção",
    26: "avaliar implicações sociais, ambientais e/ou econômicas na produção ou no consumo de recursos energéticos ou minerais",
    27: "avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos",
    28: "associar características adaptativas dos organismos com seu modo de vida ou limites de distribuição",
    29: "interpretar experimentos ou técnicas que utilizam seres vivos",
    30: "avaliar propostas que visem à preservação e à implementação da saúde individual, coletiva ou do ambiente",
}
HMT = {
    1: "reconhecer, no contexto social, diferentes significados e representações dos números e operações",
    2: "identificar padrões numéricos ou princípios de contagem",
    3: "resolver situação-problema envolvendo conhecimentos numéricos",
    4: "avaliar a razoabilidade de um resultado numérico na construção de argumentos",
    5: "avaliar propostas de intervenção na realidade utilizando conhecimentos numéricos",
    6: "interpretar a localização e a movimentação de pessoas/objetos no espaço tridimensional e sua representação no bidimensional",
    7: "identificar características de figuras planas ou espaciais",
    8: "resolver situação-problema que envolva conhecimentos geométricos de espaço e forma",
    9: "utilizar conhecimentos geométricos de espaço e forma na seleção de argumentos",
    10: "identificar relações entre grandezas e unidades de medida",
    11: "utilizar a noção de escalas na leitura de representação de situação do cotidiano",
    12: "resolver situação-problema que envolva medidas de grandezas",
    13: "avaliar o resultado de uma medição na construção de um argumento consistente",
    14: "avaliar proposta de intervenção na realidade utilizando conhecimentos geométricos relacionados a grandezas e medidas",
    15: "identificar a relação de dependência entre grandezas",
    16: "resolver situação-problema envolvendo a variação de grandezas, direta ou inversamente proporcionais",
    17: "analisar informações envolvendo a variação de grandezas como recurso para a construção de argumentação",
    18: "avaliar propostas de intervenção na realidade envolvendo variação de grandezas",
    19: "identificar representações algébricas que expressem a relação entre grandezas",
    20: "interpretar gráfico cartesiano que represente relações entre grandezas",
    21: "resolver situação-problema cuja modelagem envolva conhecimentos algébricos",
    22: "utilizar conhecimentos algébricos/geométricos como recurso para a construção de argumentação",
    23: "avaliar propostas de intervenção na realidade utilizando conhecimentos algébricos",
    24: "utilizar informações expressas em gráficos ou tabelas para fazer inferências",
    25: "resolver problema com dados apresentados em tabelas ou gráficos",
    26: "analisar informações expressas em gráficos ou tabelas como recurso para a construção de argumentos",
    27: "calcular medidas de tendência central ou de dispersão de dados em tabela de frequências ou gráficos",
    28: "resolver situação-problema que envolva conhecimentos de estatística e probabilidade",
    29: "utilizar conhecimentos de estatística e probabilidade como recurso para a construção de argumentação",
    30: "avaliar propostas de intervenção na realidade utilizando conhecimentos de estatística e probabilidade",
}

# Habilidade e nível de dificuldade do INEP lidos do banco (os mesmos que ver.py mostra)
_RAIZ = Path(__file__).resolve().parents[2]
_s = (_RAIZ / "data/banco_questoes.js").read_text(encoding="utf-8")
_i = _s.index("window.BANCO_QUESTOES") + len("window.BANCO_QUESTOES")
_B = {q["id"]: q for q in json.JSONDecoder().raw_decode(_s[_i:].lstrip(" ="))[0]
      if q["id"].startswith("2019-regular-D2-CD7-Q")}


def inep(n):
    """Frase final da análise com os dados do INEP para a questão n."""
    q = _B[f"2019-regular-D2-CD7-Q{n:03d}"]
    h = (q.get("habilidade") or {}).get("chave") or ""
    nivel = (q.get("dificuldade") or {}).get("nivel")
    area, num = h.split()[0], int(h.split()[-1][1:])
    txt = (HCN if area == "CN" else HMT)[num]
    fim = f"; {nivel.lower()}" if nivel else ""
    return f"**Dados do INEP:** H{num} ({txt}){fim}."


def fontes(n, *extra):
    """Fontes consultadas: Descomplica (quando achada), outras resoluções da questão e a do Objetivo."""
    out = []
    if n in SLUG:
        out.append(DESC.format(s=SLUG[n]))
    out += [u for _k, _t, u in OUTRAS.get(n, [])]
    out.append(OBJ)
    return tuple(out) + extra


SEM_BUSCA = ("**Sem resolução específica consultada:** o limite de buscas da sessão acabou antes desta questão "
             "(só a resolução geral do 2º dia do Curso Objetivo e o índice do Descomplica foram vistos nas buscas). "
             "Por isso a resposta foi refeita por dois caminhos, descritos acima, e confere com o gabarito oficial.")


def chaves(n):
    """Chaves de recurso de resolução da questão n (Descomplica e outras), para recp()."""
    ks = [f"desc{n}"] if n in SLUG else []
    return ks + [k for k, _t, _u in OUTRAS.get(n, [])]

IDX = "https://descomplica.com.br/gabarito-enem/questoes/2019/segundo-dia"
SO_TITULO = ("**Fonte:** a página desta questão no Descomplica apareceu nas buscas, mas sem trecho da resolução, e o limite "
             "de buscas da sessão acabou em seguida. Por isso a resposta foi refeita por dois caminhos, descritos acima, "
             "e confere com o gabarito oficial.")
