#!/usr/bin/env python3
"""ENEM 2009, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 10 (Ciências da Natureza)."""
import json

from base import cl, mc, salvar
from r2009reg_D1_comum import BIO, FIS, PROVA, QUI, RAIZ, fontes, prof, recs, recsp, registrar

# Firecrawl sem créditos em 31/12/2026: os endereços das páginas do Descomplica vêm do WebSearch (31/12), não do índice
# aberto. A letra apareceu só em resumo automático da busca (Q1 C, Q3 A, Q5 E, Q6 D, Q8 B, Q7 e Q10 por descrição),
# não no texto da página aberta; por isso todas ficam com sem_letra=True e a resposta foi refeita por dois caminhos.
# Q2 e Q9: nenhuma página apareceu em 4 buscas; os endereços vieram depois (pedido da Roberta, 31/12) e as páginas
# foram abertas. Letras lidas nas páginas em 31/12 e iguais ao gabarito: ver LETRA_LIDA no comum.
for _k, _f in (("1", "a-atmosfera-terrestre-e-composta-pelos-gases-nitrogenio-n2-e-oxigenio-o2-que-somam-cerca-de-99/"),
               ("2", "supondo-que-seja-necessario-dar-um-titulo-para-essa-figura/"),
               ("3", "estima-se-que-haja-atualmente-no-mundo-40-milhoes-de-pessoas-infectadas-pelo-hiv/"),
               ("4", "em-um-experimento-preparou-se-um-conjunto-de-plantas-por-tecnica-de-clonagem/"),
               ("5", "na-linha-de-uma-tradicao-antiga-o-astronomo-grego-ptolomeu-100-170-d-c-afirmou-tese/"),
               ("6", "o-ciclo-biogeoquimico-carbono-compreende-diversos-compartimentos/"),
               ("7", "um-novo-metodo-para-produzir-insulina-artificial-que-utiliza-tecnologia-de-dna-recombinante/"),
               ("8", "2507/"),
               ("9", "as-mudancas-climaticas-e-da-vegetacao-ocorridas-nos-tropicos-da-america-do-sul-tem-sido/"),
               ("10", "fotossintese-e-importante-para-vida-na-terra-nos-cloroplastos/")):
    registrar(_k, _f, sem_letra=True)


def _topico(prefixo):
    """Nome completo de um tópico de Ciências da Natureza em data/enem/taxonomia.json, achado pelo começo do nome."""
    t = json.loads((RAIZ / "data/enem/taxonomia.json").read_text(encoding="utf-8"))
    achados = [x["nome"] for c in t["areas"]["CN"]["conteudos"] for x in c["topicos"] if x["nome"].startswith(prefixo)]
    assert len(achados) == 1, f"tópico ambíguo ou inexistente: {prefixo} -> {achados}"
    return achados[0]


ECO = "Ecologia e ciências ambientais"
MOL = "Moléculas, células e tecidos"
HERED = "Hereditariedade e diversidade da vida"
IDENT = "Identidade dos seres vivos"
QVIDA = "Qualidade de vida das populações humanas"
QAMB = "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente"
QCOT = "Energias Químicas no Cotidiano"
BASE = "Conhecimentos básicos e fundamentais"
UNIV = "A Mecânica e o funcionamento do Universo"

PROB_AMB = _topico("Problemas ambientais")
DROGAS = _topico("Aspectos sociais da biologia")
FUNC_VITAIS = _topico("Funções vitais dos seres vivos")
HERANCA = _topico("Princípios básicos que regem")
CLONAGEM = _topico("Noções sobre células-tronco")
BIOTEC = _topico("Aplicações de biotecnologia na produção")

F = {
    "1": mc(
        "Texto de Brown e Alechandre (2000): a atmosfera tem cerca de 99% de nitrogênio (N₂) e oxigênio (O₂); o 1% restante são gases traços, como gás carbônico (CO₂), vapor de água, metano, ozônio e óxido nitroso. Esses gases, por terem pelo menos três átomos, absorvem o calor irradiado pela Terra e aquecem o planeta: é o efeito estufa. Desde a Revolução Industrial, a concentração de CO₂ aumentou muito, e mais recentemente o desmatamento também passou a contribuir para esse aumento.\n\nA pergunta: considerando o texto, qual é uma alternativa viável para combater o efeito estufa?",
        "O texto aponta o **desmatamento** como um dos fatores que aumentam o CO₂ na atmosfera. As plantas retiram CO₂ do ar na fotossíntese e guardam o carbono na sua biomassa; quando a floresta é derrubada e queimada, esse carbono volta para a atmosfera e deixa de ser absorvido.\n\nPor isso, **reduzir o desmatamento** mantém a capacidade da vegetação de absorver CO₂. Resposta **C**.",
        {"A": "Não existe \"industrialização refrigerada\" que diminua o calor irradiado pela Terra; a própria indústria emite CO₂.",
         "B": "Queimar biomassa libera CO₂ e outros gases estufa: aumenta o efeito estufa em vez de combatê-lo.",
         "D": "O vapor de água também é um gás estufa; aumentar sua concentração reforçaria o aquecimento.",
         "E": "O texto liga a retenção de calor a moléculas com pelo menos três átomos, não a moléculas orgânicas polares; além disso, não há como removê-las da atmosfera."},
        "Procure no texto qual atividade humana recente aumenta o CO₂. Combater essa atividade é a saída.",
        recs("1"),
        [cl(BIO, ECO, PROB_AMB, "Efeito estufa e desmatamento"),
         cl(QUI, QAMB, "Poluição atmosférica", "Gases traços e absorção de calor")],
        prof("1",
             "relacionar o desmatamento ao aumento do CO₂ e identificar a medida que combate o efeito estufa.",
             "o próprio texto termina citando o desmatamento como fator de aumento do CO₂.",
             "D e E usam termos químicos (absorção de calor, moléculas polares) que soam técnicos, mas não resolvem o problema."),
        "Peça que os alunos comparem, em grupos, duas medidas contra o aquecimento global (reduzir o desmatamento e trocar combustíveis fósseis) e expliquem como cada uma diminui o CO₂ na atmosfera.",
        "O Acordo de Paris, de 2015, estabeleceu a meta de limitar o aquecimento global a bem menos de 2 °C acima dos níveis pré-industriais.",
        recsp("1"),
        fontes("1")),
    "2": mc(
        "Um gráfico (site *alcoologia.net*) mostra a concentração de álcool no sangue (em mg%) ao longo do tempo (de 0 a 8 horas) em quatro curvas. Todas sobem rápido na primeira hora e depois descem até zero; as curvas que chegam mais alto demoram mais para voltar a zero. Uma linha tracejada marca 50 mg%.\n\nA pergunta: qual título melhor traduziria o processo representado na figura?",
        "Cada curva corresponde a uma **quantidade diferente de álcool ingerida**: quanto mais álcool, mais alto o pico. Depois do pico, o corpo vai eliminando o álcool (o fígado o metaboliza), e a curva desce até **zero**.\n\nO ponto em que cada curva chega a zero mostra **quanto tempo o corpo leva para metabolizar aquela quantidade**: cerca de 2 horas na curva mais baixa e cerca de 7 horas na mais alta. Resposta **D**.",
        {"A": "O gráfico cobre 8 horas, não o dia inteiro, e mostra quatro curvas separadas, não uma média.",
         "B": "O eixo vertical é a concentração de álcool no sangue, não a frequência com que se bebe.",
         "C": "As curvas mostram como a concentração sobe e desce com o tempo, não um valor mínimo.",
         "E": "O gráfico acompanha a concentração ao longo do tempo, não a distribuição de frequência numa hora fixa."},
        "Leia os dois eixos: o que está no vertical e o que está no horizontal? Por que há quatro curvas?",
        recs("2"),
        [cl(BIO, QVIDA, DROGAS, "Álcool no sangue e tempo de metabolização"),
         cl(FIS, BASE, "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico de várias curvas")],
        prof("2",
             "interpretar um gráfico de concentração em função do tempo e escolher um título que o descreva.",
             "os eixos estão rotulados com clareza, e todas as curvas chegam a zero.",
             "o aluno precisa perceber que as quatro curvas representam doses diferentes, informação que não está escrita no gráfico."),
        "Peça que os alunos escrevam um título e uma legenda para as quatro curvas e depois comparem com o título das alternativas.",
        "A Lei Seca (Lei 11.705, de 2008) endureceu as punições para quem dirige depois de beber.",
        recsp("2"),
        fontes("2")),
    "3": mc(
        "Texto da *Ciência Hoje* (2009): estima-se que haja 40 milhões de pessoas infectadas pelo HIV, o vírus que causa a aids, e as novas infecções continuam crescendo, sobretudo na África, na Ásia e na Rússia. Uma vacina contra o HIV salvaria milhões de vidas e seria uma esperança para quem não tem acesso a tratamento antiviral.\n\nA pergunta: o que uma vacina eficiente contra o HIV deveria fazer?",
        "Uma vacina contém o antígeno (o vírus morto, enfraquecido ou só partes dele) e **induz o organismo a produzir anticorpos e células de memória**. Assim, quando o vírus de verdade entrar, o corpo já está preparado para combatê-lo antes que a infecção se instale.\n\nÉ isso que a alternativa A descreve: **induzir a imunidade para proteger o organismo da contaminação**. Resposta **A**.",
        {"B": "A vacina não altera o genoma de quem a recebe; ela estimula o sistema imune.",
         "C": "Quem se liga ao vírus são os anticorpos, produzidos pelo corpo; a vacina leva antígenos, que não se ligam ao vírus.",
         "D": "O HIV é transmitido entre pessoas (relações sexuais, sangue, gestação e amamentação), e não por animais.",
         "E": "O HIV não é transmitido por gotículas de saliva."},
        "Lembre o que a vacina coloca no corpo e o que o corpo produz em resposta.",
        recs("3"),
        [cl(BIO, HERED, "Antígenos e anticorpos", "Como a vacina induz a imunidade"),
         cl(BIO, QVIDA, "Doenças sexualmente transmissíveis", "HIV e aids")],
        prof("3",
             "reconhecer o mecanismo de ação de uma vacina e as formas de transmissão do HIV.",
             "D e E trazem erros conhecidos sobre a transmissão do HIV.",
             "C troca antígeno por anticorpo, confusão comum entre os alunos."),
        "Peça que os alunos montem um esquema com setas: vacina (antígeno) → produção de anticorpos e células de memória → resposta rápida quando o vírus aparece.",
        "No Brasil, a Lei 9.313, de 1996, garante a distribuição gratuita dos medicamentos antirretrovirais pelo SUS.",
        recsp("3"),
        fontes("3")),
    "4": mc(
        "Num experimento, plantas foram clonadas a partir de uma planta de folhas verdes e divididas em dois grupos tratados da mesma forma, exceto pela luz: um grupo recebeu luz solar e o outro ficou no escuro. Depois de alguns dias, o grupo da luz tinha folhas verdes, e o do escuro, folhas amareladas.\n\nA pergunta: ao final do experimento, o que os dois grupos apresentaram?",
        "As plantas são **clones**: vieram da mesma planta original e têm o **mesmo genótipo** (o mesmo material genético).\n\nMas a aparência (o **fenótipo**) depende do genótipo e do **ambiente**. Sem luz, a planta não produz clorofila, e as folhas ficam amareladas. Então os grupos têm **genótipos idênticos e fenótipos diferentes**. Resposta **B**.",
        {"A": "Os fenótipos são diferentes: um grupo tem folhas verdes e o outro, amareladas.",
         "C": "Os clones têm o mesmo genótipo; só o fenótipo mudou.",
         "D": "O fenótipo é diferente entre os grupos, e os clones não têm dois genótipos diferentes.",
         "E": "Clones não têm variedade de genótipos, e os fenótipos dos dois grupos são diferentes."},
        "Clones têm o mesmo material genético. O que mudou entre os grupos: os genes ou o ambiente?",
        recs("4"),
        [cl(BIO, HERED, HERANCA, "Genótipo, fenótipo e ambiente"),
         cl(BIO, MOL, CLONAGEM, "Clones de plantas")],
        prof("4",
             "distinguir genótipo de fenótipo e reconhecer a influência do ambiente sobre o fenótipo.",
             "o texto diz que as plantas são clones e que só a luz mudou.",
             "o aluno precisa saber que fenótipo é a característica observável, que depende do ambiente."),
        "Peça que os alunos cultivem duas mudas iguais (de feijão, por exemplo), uma no claro e outra no escuro, e registrem a cor das folhas por uma semana.",
        "A ovelha Dolly, nascida em 1996 na Escócia, foi o primeiro mamífero clonado a partir de uma célula adulta.",
        recsp("4"),
        fontes("4")),
    "5": mc(
        "O texto resume três teorias: Ptolomeu (100-170 d.C.) defendeu o geocentrismo, com a Terra no centro do universo e os astros em órbitas circulares; Copérnico (1473-1543), ao achar inexatidões nessa teoria, propôs o heliocentrismo, com o Sol no centro; Kepler (1571-1630), depois de estudar Marte por cerca de trinta anos, verificou que sua órbita é elíptica, e esse resultado se generalizou para os demais planetas.\n\nA pergunta: o que é correto afirmar sobre os estudiosos citados no texto?",
        "O texto diz que Kepler **estudou Marte por cerca de trinta anos**, chegou à órbita elíptica e que **esse resultado se generalizou para os demais planetas**.\n\nOu seja, a teoria de Kepler foi construída com observação e medidas, **pôde ser testada** e depois **generalizada**. Resposta **E**.",
        {"A": "O texto mostra o contrário: a teoria de Ptolomeu, mais antiga, foi corrigida pelas seguintes. Ser antiga não torna uma ideia mais valiosa.",
         "B": "O \"Rei Sol\" foi Luís XIV, da França, que reinou no século XVII, depois da morte de Copérnico (1543).",
         "C": "Na época, ideias contrárias à visão aceita pela Igreja podiam ser censuradas; o próprio Galileu foi julgado em 1633 por defender o heliocentrismo.",
         "D": "O texto não fala em interesses econômicos, e a Alemanha nem existia como país unificado na época de Kepler (a unificação é de 1871)."},
        "Releia o que o texto diz sobre o trabalho de Kepler e o que aconteceu com o resultado dele.",
        recs("5"),
        [cl(FIS, UNIV, "Leis de Kepler", "Órbitas elípticas"),
         cl(FIS, UNIV, "Concepções históricas sobre a origem do universo e sua evolução", "Do geocentrismo ao heliocentrismo")],
        prof("5",
             "reconhecer o caráter testável e generalizável do conhecimento científico na história da astronomia.",
             "a resposta está quase literal no fim do texto.",
             "B e D misturam fatos históricos reais com relações falsas; o aluno precisa de alguma cronologia para descartá-las."),
        "Peça que os alunos desenhem, lado a lado, os modelos de Ptolomeu, Copérnico e Kepler e escrevam o que cada um mudou em relação ao anterior.",
        "O telescópio espacial Kepler, da NASA, lançado em 2009, levou o nome do astrônomo e procurou planetas fora do Sistema Solar.",
        recsp("5"),
        fontes("5")),
    "6": mc(
        "O ciclo do carbono envolve vários reservatórios (a Terra, a atmosfera e os oceanos) e processos que transferem compostos entre eles. Os estoques de carbono na forma de recursos não renováveis, como o petróleo, são limitados, e por isso é importante substituir os combustíveis fósseis por fontes renováveis.\n\nA pergunta: como a utilização de combustíveis fósseis interfere no ciclo do carbono?",
        "O petróleo, o carvão e o gás natural guardam carbono **retirado da atmosfera há milhões de anos** e armazenado no subsolo.\n\nQuando esses combustíveis são queimados, o carbono volta para o ar na forma de CO₂, muito mais rápido do que a natureza consegue reabsorvê-lo. O resultado é o **aumento da quantidade de carbono na atmosfera**. Resposta **D**.",
        {"A": "O carbono sai do subsolo para a atmosfera; a porcentagem guardada na Terra diminui.",
         "B": "A queima de combustíveis fósseis não reduz a fotossíntese; o CO₂ é justamente a matéria-prima dela.",
         "C": "A queima não aumenta a produção de carboidratos pelas plantas; o efeito principal é o acúmulo de CO₂ no ar.",
         "E": "Os oceanos absorvem parte do CO₂ extra do ar; o carbono armazenado neles não diminui por causa da queima."},
        "Onde o carbono do petróleo estava guardado? Para onde ele vai quando o combustível é queimado?",
        recs("6"),
        [cl(BIO, ECO, "Ciclos biogeoquímicos", "Ciclo do carbono"),
         cl(QUI, QCOT, "Impactos ambientais de combustíveis fosseis", "Queima de combustíveis fósseis e CO₂")],
        prof("6",
             "identificar o efeito da queima de combustíveis fósseis sobre a distribuição do carbono entre os reservatórios.",
             "a ideia de que a queima libera CO₂ é bem conhecida dos alunos.",
             "A e E falam de outros reservatórios; o aluno precisa acompanhar para onde o carbono vai."),
        "Peça que os alunos desenhem o ciclo do carbono com setas e marquem com outra cor a seta acrescentada pela queima de combustíveis fósseis.",
        "Os relatórios do IPCC, o painel de cientistas do clima da ONU, apontam a queima de combustíveis fósseis como a principal causa do aumento do CO₂ na atmosfera.",
        recsp("6"),
        fontes("6")),
    "7": mc(
        "Notícia da *Ciência Hoje* (2001): pesquisadores da Universidade de Brasília (UnB), com a iniciativa privada, modificaram geneticamente a bactéria *Escherichia coli* para que ela produza insulina, usando DNA recombinante. O método produz mais insulina e em apenas 30 dias, um terço do tempo do método tradicional, que extrai o hormônio do pâncreas de animais abatidos.\n\nA pergunta: qual é uma consequência da produção de insulina pela técnica do DNA recombinante?",
        "A **insulina** é o hormônio que controla o açúcar no sangue, e muitas pessoas com **diabetes** precisam tomá-la todos os dias.\n\nCom o novo método, a insulina é produzida **em maior quantidade e mais rápido**, o que amplia o acesso ao medicamento. Por isso, a consequência é um **impacto favorável na saúde de indivíduos diabéticos**. Resposta **D**.",
        {"A": "O novo método substitui a extração do pâncreas animal; não aperfeiçoa essa extração.",
         "B": "O texto não trata de resistência a antibióticos; a bactéria foi modificada para produzir insulina.",
         "C": "A insulina é produzida por uma bactéria viva, e não por síntese química em laboratório.",
         "E": "O organismo modificado é uma bactéria, não um animal."},
        "Quem usa insulina? O que muda para essas pessoas se ela puder ser produzida em mais quantidade e mais rápido?",
        recs("7"),
        [cl(BIO, MOL, CLONAGEM, "DNA recombinante em bactérias"),
         cl(BIO, MOL, BIOTEC, "Produção de insulina")],
        prof("7",
             "relacionar uma aplicação da biotecnologia (DNA recombinante) a um benefício para a saúde.",
             "o texto descreve as vantagens do método, o que leva à consequência para os pacientes.",
             "A e C usam termos parecidos com os do texto (extração, síntese), mas descrevem outros processos."),
        "Peça que os alunos façam uma linha do tempo de como a insulina foi obtida: do pâncreas de animais à produção por bactérias modificadas.",
        "A insulina humana produzida por bactérias geneticamente modificadas é usada no tratamento do diabetes desde a década de 1980.",
        recsp("7"),
        fontes("7")),
    "8": mc(
        "Texto do *Almanaque Brasil Socioambiental* (2007): no Brasil, o consumo de energia pelas indústrias cresceu mais de quatro vezes entre 1970 e 2005. Ao avaliar a instalação de usinas, é preciso considerar os impactos sobre o ambiente e as populações locais. Numa situação hipotética, optou-se por uma usina hidrelétrica numa região de quedas d'água em rios cercados por mata, alegando-se que o impacto seria menor que o de uma termelétrica.\n\nA pergunta: qual é um dos possíveis impactos da instalação de uma usina hidrelétrica nessa região?",
        "Para formar o reservatório, a barragem **alaga uma grande área** ao redor do rio. Nessa região há mata, e a área inundada deixa de existir como ambiente terrestre.\n\nOs animais que viviam ali perdem o lugar onde se abrigavam e se alimentavam: é a **destruição do habitat de animais terrestres**. Resposta **B**.",
        {"A": "A usina não despeja metais na água como parte do funcionamento normal; esse não é um impacto típico de hidrelétrica.",
         "C": "O aumento expressivo de CO₂ é característico das termelétricas, que queimam combustíveis.",
         "D": "A água passa pelas turbinas e segue pelo rio; ela não é consumida.",
         "E": "A barragem segura os sedimentos no reservatório: a deposição aumenta antes da represa, e não diminui."},
        "O que acontece com a mata em volta do rio quando a barragem forma o lago da usina?",
        recs("8"),
        [cl(BIO, ECO, "Habitat e nicho ecológico", "Alagamento e perda de habitat"),
         cl(BIO, ECO, "Exploração e uso de recursos naturais", "Impactos de usinas hidrelétricas")],
        prof("8",
             "identificar um impacto ambiental próprio das usinas hidrelétricas.",
             "o enunciado destaca que os rios são cercados por mata.",
             "C atrai quem não distingue os impactos da hidrelétrica dos da termelétrica; E exige saber como a barragem retém sedimentos."),
        "Peça que os alunos comparem, numa tabela, os principais impactos de uma hidrelétrica e de uma termelétrica.",
        "A usina de Belo Monte, no rio Xingu, no Pará, foi alvo de debates sobre os impactos para a floresta e para povos indígenas e ribeirinhos.",
        recsp("8"),
        fontes("8")),
    "9": mc(
        "Texto (UFPR): há muitas evidências de que o clima e a vegetação dos trópicos da América do Sul mudaram durante o Quaternário. Nos períodos áridos (glaciais), as florestas pluviais ficaram restritas e os habitats não florestais se expandiram; nos períodos úmidos (interglaciais), as florestas pluviais voltaram a se expandir e as áreas não florestais se restringiram.\n\nA pergunta: o que aconteceu durante os períodos glaciais?",
        "O texto diz que os períodos glaciais eram **áridos** (secos) e que, neles, os **habitats não florestais se expandiram**.\n\nPlantas com **adaptações ao clima seco** (como estruturas que reduzem a perda de água) são justamente as que ocupam esses ambientes. Por isso, devem ter tido **maior área de distribuição**. Resposta **D**.",
        {"A": "O texto diz o contrário: nos períodos glaciais as áreas não florestais se expandiram.",
         "B": "O texto fala em mudança na distribuição da vegetação, e não numa redução geral da diversidade de plantas.",
         "C": "O cerrado é uma vegetação não florestal; nos períodos secos ele se expandiu, em vez de ficar limitado.",
         "E": "Nos períodos glaciais as florestas pluviais, como a amazônica, ficaram restritas."},
        "O texto diz se os períodos glaciais eram secos ou úmidos. Que tipo de planta se dá bem nesse clima?",
        recs("9"),
        [cl(BIO, ECO, "Biogeografia", "Mudanças da vegetação no Quaternário"),
         cl(BIO, IDENT, FUNC_VITAIS, "Adaptações de plantas ao clima seco")],
        prof("9",
             "relacionar as mudanças climáticas do passado à distribuição de plantas adaptadas a cada clima.",
             "o texto descreve com clareza o que acontece em cada período.",
             "o aluno precisa ler com atenção a relação entre \"glacial\" e \"árido\", que contraria a ideia comum de que glacial significa apenas frio."),
        "Peça que os alunos montem uma tabela com duas colunas (glacial e interglacial) e preencham o clima, o tipo de vegetação que se expande e o que se restringe.",
        "Plantas do cerrado, como muitas árvores de casca grossa e raízes profundas, têm adaptações para atravessar a estação seca.",
        recsp("9"),
        fontes("9")),
    "10": mc(
        "O texto explica que, nos cloroplastos, a energia solar é convertida em energia química, que, com água e CO₂, é usada para produzir carboidratos. A fotossíntese é o único processo biológico capaz dessa conversão. Todos os organismos, inclusive os produtores, usam a energia dos carboidratos na respiração celular, liberando CO₂ e água. Grande parte dos recursos energéticos do planeta (biomassa e combustíveis fósseis) resulta da atividade fotossintética.\n\nA pergunta: o que as informações do texto sobre fotossíntese e respiração permitem concluir?",
        "Segundo o texto, a energia que todos os seres vivos usam vem dos carboidratos, e os carboidratos são produzidos na fotossíntese **com a energia do Sol**. Até a biomassa e os combustíveis fósseis vêm da fotossíntese.\n\nLogo, **a vida na Terra depende, em última análise, da energia proveniente do Sol**. Resposta **C**.",
        {"A": "O CO₂ e a água são moléculas de baixo teor energético; a energia fica guardada nos carboidratos.",
         "B": "Quem converte energia solar em energia química é a fotossíntese, nos cloroplastos; os carboidratos apenas armazenam a energia.",
         "D": "A respiração libera CO₂ para a atmosfera; quem retira carbono do ar é a fotossíntese.",
         "E": "A produção de biomassa retira CO₂ do ar; o aumento do CO₂ vem da queima desses materiais, não da sua produção."},
        "Siga a energia pelo texto: de onde vem a energia dos carboidratos? E a dos combustíveis?",
        recs("10"),
        [cl(BIO, MOL, "Metabolismo energético: fotossíntese e respiração", "Energia solar e carboidratos"),
         cl(BIO, ECO, "Fluxo de energia no ecossistema", "O Sol como fonte de energia")],
        prof("10",
             "concluir, a partir da fotossíntese e da respiração, que a energia dos seres vivos vem do Sol.",
             "o texto apresenta todas as etapas do raciocínio.",
             "B e D trocam os papéis dos processos e das substâncias; o aluno precisa ler cada alternativa com cuidado."),
        "Peça que os alunos montem uma cadeia alimentar simples e indiquem, com setas, o caminho da energia desde o Sol até o último consumidor.",
        "Os painéis solares fotovoltaicos convertem a luz do Sol diretamente em eletricidade, sem passar pela fotossíntese.",
        recsp("10"),
        fontes("10")),
}

if __name__ == "__main__":
    salvar(PROVA, F)
