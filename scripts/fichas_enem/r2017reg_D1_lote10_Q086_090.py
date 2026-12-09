#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 86 a 90."""
from base import cl, mc, salvar
from r2017reg_D1_fontes import PROVA, fontes, inep, recs, recsp, registrar, sem_fonte

registrar()
HIS, GEO, FIL, SOC = "História", "Geografia", "Filosofia", "Sociologia"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
EST = "Características e transformações das estruturas produtivas"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
HC = "História: períodos e historiografia (complemento)"
FC = "Filosofia: períodos e temas (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"

F = {
    "86": mc(
        "Texto da *Revista InfoGNSS* (2010): o terremoto de magnitude 8,8 que atingiu a costa oeste do Chile em fevereiro mudou o mapa da região. Concepción se deslocou pelo menos 3 m para oeste; Buenos Aires, cerca de 2,5 cm; Santiago, quase 30 cm; Valparaíso e Mendoza, 13,4 cm e 8,8 cm.\n\nA pergunta: esse tipo de evento geológico se concentra em quais áreas?",
        "Terremotos fortes acontecem onde placas tectônicas se encontram. No Chile, a placa de Nazca mergulha sob a Sul-Americana, e esse choque também ergueu a Cordilheira dos Andes (dobramento moderno). Os sismos se concentram em **estreitas faixas de intensidade sísmica, no contato das placas, próximas a dobramentos modernos**. Resposta **C**.",
        {"A": "Vulcões também ficam nos limites de placas, mas a alternativa explica a formação de cordilheiras pela subida de magma, e o evento do texto é um terremoto.",
         "B": "Tsunamis podem ser consequência de terremotos no mar, mas não são causados por sedimentos no assoalho oceânico.",
         "D": "Escudos cristalinos são terrenos antigos e estáveis, com poucos terremotos; intemperismo não provoca sismos.",
         "E": "Bacias sedimentares no meio das placas são áreas estáveis; pontos quentes (*hot spots*) estão ligados a vulcões, não a esses grandes sismos."},
        "Por que o Chile tem tantos terremotos e o Brasil quase nenhum? Pense na posição de cada um em relação às placas tectônicas.",
        recs(86),
        [cl(GEO, DOM, "Estrutura interna da terra", "Tectônica de placas e terremotos no Chile"),
         cl(GEO, DOM, "Estrutura interna da terra", "Dobramentos modernos: Cordilheira dos Andes")],
        "**Objetivo:** relacionar terremotos aos limites entre placas tectônicas.\n\n**O que facilita:** o Chile é exemplo clássico de área sísmica.\n\n**O que dificulta:** A mistura um fato real (vulcões nos Andes) com o tema; o aluno precisa focar no tipo de evento (terremoto)."
        + inep(86)
        + sem_fonte("pela causa do sismo: o Chile está no contato entre as placas de Nazca e Sul-Americana, onde a subducção gera terremotos e ergueu os Andes, um dobramento moderno",
                    "por eliminação: escudos cristalinos e bacias no interior das placas são estáveis (D, E), e A e B descrevem vulcanismo e sedimentação, não a origem dos terremotos",
                    "C", abre="há resolução publicada desta questão (Descomplica, nos recursos), que aponta a mesma letra."),
        "Mostre um mapa-múndi com os epicentros de terremotos e os limites das placas e peça que a turma observe a coincidência.",
        "Terremotos fortes continuam atingindo o Chile, o Japão e outros países do \"Círculo de Fogo\" do Pacífico, que concentra boa parte dos sismos do planeta.",
        recsp(86),
        fontes(86)),
    "87": mc(
        "Figura 1: mapa do Brasil com as temperaturas mínimas de 28/08/2014 (CPTEC/Inpe): 4 °C a 9 °C no Sul; 11 °C a 20 °C no Sudeste e Centro-Oeste; 18 °C a 24 °C no Norte e no Nordeste (21 °C a 23 °C no litoral nordestino). Figura 2: umidade relativa do ar no mesmo dia: Norte 60-70%; **Nordeste 90-100%**; Centro-Oeste 55-65%; Sudeste 65-75%; **Sul 90-100%**.\n\nA pergunta: que fator climático foi determinante para explicar a umidade do Nordeste e do Sul nesse dia?",
        "Umidade de 90 a 100% indica chuva ou ar saturado. No Sul, as temperaturas muito baixas mostram a chegada de uma massa de ar polar com frente fria, que provoca chuva. No litoral do Nordeste, no inverno, massas de ar vindas do Atlântico trazem umidade e chuvas. O fator comum são as **massas de ar, que provocam precipitações**. Resposta **C**.",
        {"A": "Nem o litoral do Nordeste nem o Sul têm altitudes que expliquem a umidade tão alta nas duas regiões.",
         "B": "A vegetação não muda de um dia para o outro e não explica o mesmo índice em regiões tão diferentes.",
         "D": "Correntes marítimas influenciam o clima do litoral, mas não explicam por que a umidade chegou a 90-100% justamente nesse dia.",
         "E": "A continentalidade ajuda a explicar o ar mais seco do Centro-Oeste, não a umidade alta no litoral do Nordeste e no Sul."},
        "O que muda de um dia para o outro e pode trazer chuva ao mesmo tempo ao Sul (frio) e ao Nordeste (quente)?",
        recs(87),
        [cl(GEO, DOM, "Situação geral da atmosfera e classificação climática", "Massas de ar e frentes frias no inverno brasileiro"),
         cl(GEO, DOM, "Situação geral da atmosfera e classificação climática", "Leitura de mapa de temperaturas e tabela de umidade")],
        "**Objetivo:** identificar o fator climático que explica dados de um dia específico.\n\n**O que facilita:** o frio intenso no Sul indica massa polar.\n\n**O que dificulta:** Nordeste e Sul têm climas muito diferentes; o aluno precisa perceber que o fator é dinâmico (massas de ar), e não fixo (altitude, vegetação, continentalidade)."
        + inep(87),
        "Peça que a turma acompanhe por uma semana a previsão do tempo e anote quando entra uma frente fria e o que acontece com a temperatura e a chuva.",
        "As frentes frias que trazem chuva ao Sul e ao litoral do Sudeste e Nordeste são acompanhadas diariamente pelo Inpe e pelo Inmet nos boletins de previsão do tempo.",
        recsp(87),
        fontes(87)),
    "88": mc(
        "Trecho da *Ética a Nicômaco*, de Aristóteles: se existe um fim que desejamos por ele mesmo, ele é o **sumo bem**. Seu estudo pertence à \"arte mais prestigiosa\", a \"arte mestra\". \"Ora, a **política** mostra ser dessa natureza, pois é ela que determina quais as ciências que devem ser estudadas num Estado [...]; e vemos que até as faculdades tidas em maior apreço, como a estratégia, a economia e a retórica, estão sujeitas a ela.\" Como a política usa as demais ciências e legisla, sua finalidade abrange as das outras: \"o bem humano\".\n\nA pergunta: para Aristóteles, a relação entre o sumo bem e a organização da pólis pressupõe o quê?",
        "Aristóteles diz que a política é a \"arte mestra\": ela decide o que cada cidadão deve aprender, comanda a estratégia, a economia e a retórica, e visa o bem de todos. Ou seja, **a política é a ciência que precede todas as demais na organização da cidade**. Resposta **C**.",
        {"A": "Para Aristóteles, o bem humano é coletivo e organizado pela política, não a soma de interesses individuais.",
         "B": "O texto não fala de fé nem de deuses; o sumo bem é investigado pela razão.",
         "D": "A política decide o que se estuda, mas o texto não diz que o objetivo é formar a consciência individual; fala do bem comum da cidade.",
         "E": "Aristóteles não diz que a democracia protege a política; aliás, ele não considerava a democracia a melhor forma de governo."},
        "Que palavra Aristóteles usa para a política: \"arte\" o quê? O que ela faz com as outras ciências?",
        recs(88),
        [cl(FIL, FC, "Filosofia antiga", "Aristóteles: política como ciência arquitetônica"),
         cl(FIL, FC, "Ética e moral", "Sumo bem e bem comum na Ética a Nicômaco")],
        "**Objetivo:** compreender a primazia da política na ética aristotélica.\n\n**O que facilita:** o texto diz que as outras faculdades \"estão sujeitas\" à política.\n\n**O que dificulta:** D usa uma informação verdadeira do texto (a política decide o que se estuda) e a transforma em finalidade."
        + inep(88),
        "Peça que a turma liste decisões políticas que afetam a escola (currículo, merenda, transporte) e discuta se a política é mesmo \"arte mestra\".",
        "O debate sobre a Base Nacional Comum Curricular e o novo ensino médio mostra como decisões políticas definem o que se estuda, como dizia Aristóteles.",
        recsp(88),
        fontes(88)),
    "89": mc(
        "Texto de Lucia Santaella: o comércio soube tirar proveito da **interatividade** do meio tecnológico. A possibilidade de obter \"um alto **desenho do perfil de interesses do usuário**\", que leva às últimas consequências \"o princípio da oferta como isca para o desejo consumista\", foi o principal deles.\n\nA pergunta: do ponto de vista comercial, a que está associado o avanço das novas tecnologias?",
        "Na internet, as empresas registram o que cada pessoa busca, clica e compra, e montam um perfil dela. Com isso, mostram a cada um a propaganda que tem mais chance de fisgá-lo. É a **individualização das mensagens publicitárias**. Resposta **D**.",
        {"A": "O texto fala do uso comercial dos dados dos consumidores, não de consumidores fiscalizando a produção.",
         "B": "A tecnologia é usada para despertar o \"desejo consumista\", não para formar consumidores conscientes.",
         "C": "A interatividade é aproveitada para traçar perfis e dirigir ofertas; o texto não fala de contato direto entre fabricante e consumidor.",
         "E": "Conhecer o perfil serve para oferecer coisas novas e estimular o consumo, não para manter as mesmas preferências."},
        "Por que o anúncio que aparece para você nas redes é diferente do que aparece para seu colega?",
        recs(89),
        [cl(SOC, SC, "Indústria cultural e meios de comunicação", "Publicidade direcionada e perfil de usuário"),
         cl(GEO, EST, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Comércio digital e uso de dados")],
        "**Objetivo:** relacionar tecnologia digital e publicidade personalizada.\n\n**O que facilita:** a expressão \"perfil de interesses do usuário\".\n\n**O que dificulta:** C parece consequência natural da interatividade, mas não é o que o texto destaca."
        + inep(89),
        "Peça que dois alunos pesquisem o mesmo produto em celulares diferentes e comparem os anúncios que aparecem depois.",
        "A Lei Geral de Proteção de Dados (LGPD), em vigor desde 2020, regula a coleta e o uso de dados pessoais, inclusive para publicidade direcionada.",
        recsp(89),
        fontes(89)),
    "90": mc(
        "Figura 1: recorte de fotografia de Maria Bonita, cangaceira, na década de 1930, com chapéu de abas largas, vestido estampado e acessórios do cangaço. Figura 2: traje de coleção da estilista Zuzu Angel (1969): modelo com chapéu de cangaceiro, macacão estampado com calça larga, faixas cruzadas no peito que lembram cartucheiras, cinto largo e botas.\n\nA pergunta: elaborada em 1969, a releitura da Figura 2 revela aspectos de uma trajetória e obra dedicadas a quê?",
        "Zuzu Angel levou para a alta-costura elementos brasileiros pouco valorizados, como o cangaço e a figura de uma mulher rebelde (Maria Bonita), em plena ditadura. Mais tarde, depois que seu filho Stuart foi morto por agentes da repressão, ela transformou a moda em denúncia. Sua obra é marcada pela **criação de uma estética de resistência**. Resposta **E**.",
        {"A": "Maria Bonita, uma cangaceira armada, não é representação tradicional da mulher.",
         "B": "Zuzu valoriza o cangaço e o Nordeste na moda; ela não os descaracteriza.",
         "C": "A proposta dela era afirmar uma moda brasileira, e não adaptar o Brasil à moda europeia.",
         "D": "A releitura foi feita para a alta-costura, não para o consumo em massa."},
        "Quem foi Maria Bonita e o que ela representava? Por que uma estilista escolheria essa figura em 1969, durante a ditadura?",
        recs(90),
        [cl(HIS, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Zuzu Angel: moda e resistência à ditadura"),
         cl(HIS, HC, "Ditadura militar (1964-1985)", "Cultura e resistência nos anos de chumbo")],
        "**Objetivo:** relacionar uma obra de moda ao seu contexto político e cultural.\n\n**O que facilita:** a data (1969) e a escolha de uma figura rebelde.\n\n**O que dificulta:** C atrai quem pensa na moda como imitação europeia; é preciso conhecer a trajetória de Zuzu Angel."
        + inep(90),
        "Exiba trechos do filme *Zuzu Angel* (2006) e peça que a turma discuta como a moda pode ser forma de protesto.",
        "A morte de Zuzu Angel, em 1976, foi reconhecida pela Comissão Especial sobre Mortos e Desaparecidos Políticos como causada por agentes do Estado.",
        recsp(90),
        fontes(90)),
}

salvar(PROVA, F)
