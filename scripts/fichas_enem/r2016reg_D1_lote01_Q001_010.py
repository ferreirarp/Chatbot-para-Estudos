#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 1 a 10 (Ciências Humanas).

Resoluções publicadas vistas em buscas (WebSearch, dez. 2026); endereços copiados dos resultados.
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import FIL, GEO, HIS, SOC, PROVA, ag, ass, desc, fontes, inep, nota, recs, recsp

D = "https://descomplica.com.br/gabarito-enem/questoes/2016/primeiro-dia/"
desc(1, D + "sentimos-que-toda-satisfacao-de-nossos-desejos-advinda-do-mundo-assemelha-se-a-esmola-que-mantem/")
desc(2, D + "batizado-por-tancredo-neves-de-nova-republica/")
desc(3, D + "os-moradores-de-andalsnes-na-noruega-poderiam-se-dar-ao-luxo-de-morar-perto-do-trabalho/")
desc(4, D + "o-rio-de-janeiro-tem-projecao-imediata-no-proprio-estado-e-no-espirito-santo/")
desc(5, D + "documentos-do-seculo-xvi-algumas-vezes-se-referem-aos-habitantes-indigenas-como-os-brasis/")
desc(6, D + "ser-ou-nao-ser-eis-a-questao-morrer-dormir-dormir-talvez-sonhar-ai-esta-o-obstaculo/")
desc(7, D + "metade-da-nova-equipe-da-nasa-e-composta-por-mulheres/")
desc(8, D + "a-africa-ocidental-e-conhecida-pela-dinamica-das-suas-mulheres-comerciantes/")
desc(9, D + "quanto-mais-complicada-se-tornou-a-producao-industrial/")
desc(10, D + "o-que-ocorreu-na-bahia-de-1798/")
ass(10, "https://plataformaassaad.com.br/questao-10-caderno-azul-do-enem-2016-dia-1/")
ag(10, "Conjuração Baiana e a abolição da escravidão",
   "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/colonia-1/21-enem-2016-o-que-ocorreu-na-bahia-de-1798-ao-contraro-das-outras-situacoes-de-contestacao-politica.php")

FC = "Filosofia: períodos e temas (complemento)"
HC = "História: períodos e historiografia (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"
GC = "Geografia: conceitos e população (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
PROD = "Características e transformações das estruturas produtivas"

F = {
    "1": mc(
        "Schopenhauer: toda satisfação dos desejos que vem do mundo é como a **esmola** que mantém o mendigo vivo hoje, mas prolonga a sua fome amanhã. A **resignação**, ao contrário, é como uma **fortuna herdada**: livra o herdeiro para sempre das preocupações.\n\nA pergunta: segundo a tradição filosófica lembrada no trecho, a felicidade está ligada a quê?",
        "A esmola (satisfazer desejos com coisas de fora) nunca resolve; a fortuna (a resignação, que é uma atitude **interior**) resolve de vez. A felicidade depende de o sujeito **não depender do mundo externo** e governar os próprios desejos. É a ideia antiga, de estoicos e epicuristas, de autossuficiência (autarquia) e serenidade. Resposta **B**: **administração da independência interior**.",
        {"A": "O trecho não fala de relações afetivas; os laços com os outros também seriam \"coisas do mundo\".",
         "C": "Não se discute conhecimento empírico; o tema é desejo e satisfação.",
         "D": "Não há referência a religião ou liberdade de expressão.",
         "E": "É o contrário: os prazeres passageiros são a \"esmola\" que prolonga a fome."},
        "Compare as duas imagens do texto: a esmola vem de fora; a herança é sua para sempre. Qual das duas o autor prefere?",
        recs(1),
        [cl(FIL, FC, "Filosofia contemporânea", "Schopenhauer: desejo, sofrimento e resignação"),
         cl(FIL, FC, "Ética e moral", "Felicidade como autossuficiência (tradição estoica e epicurista)")],
        "**Objetivo:** reconhecer, num aforismo, a ideia de felicidade como domínio de si.\n\n**O que facilita:** as duas metáforas (esmola x herança) mostram a oposição exterior x interior.\n\n**O que dificulta:** o vocabulário (\"remanescente\", \"indissociavelmente\") e a palavra \"administração\", que soa econômica. Foi uma das questões de maior parâmetro de dificuldade da prova, segundo os dados do INEP."
        + nota(1) + inep(1),
        "Peça que a turma liste desejos do dia a dia (comprar, ser elogiado) e classifique: dependem de mim ou do mundo? Ligue à máxima estoica de Epicteto sobre o que está ou não em nosso poder.",
        "Livros e vídeos de \"estoicismo moderno\" voltaram a ser populares nas redes sociais como receita de controle emocional.",
        recsp(1),
        fontes(1)),
    "2": mc(
        "Jornal do Brasil, 1989: a \"Nova República\", batizada por Tancredo Neves, marca o reencontro do Brasil com os governos civis e a democracia. Em menos de cinco anos viveu a tragédia de Tancredo, o Plano Cruzado, a inflação e a hiperinflação, e chegou às primeiras eleições diretas para presidente em 29 anos.\n\nA pergunta: que **continuidade** em relação ao regime anterior (a ditadura militar) houve nesse período?",
        "A transição brasileira foi **negociada**: Tancredo foi eleito por um colégio eleitoral e o vice que assumiu, **José Sarney**, tinha presidido o partido de apoio ao regime militar (PDS). Muitos políticos que tinham feito carreira na ditadura continuaram no poder. Resposta **C**: **presença de políticos com trajetórias no regime autoritário**.",
        {"A": "O bipartidarismo (Arena x MDB) acabou em 1979; na Nova República havia vários partidos. É ruptura, não continuidade.",
         "B": "Prisões por \"subversão\" eram típicas da ditadura; com a anistia e a redemocratização elas deixaram de ocorrer.",
         "D": "Os atos institucionais foram revogados em 1978 (fim do AI-5) e a Constituição de 1988 consolidou a ruptura.",
         "E": "O texto fala justamente de inflação e hiperinflação; o congelamento do Cruzado fracassou."},
        "Quem governou o Brasil depois da morte de Tancredo? De que partido ele vinha?",
        recs(2),
        [cl(HIS, HC, "Redemocratização e Nova República", "Transição negociada: Sarney e as continuidades com a ditadura"),
         cl(HIS, HC, "Ditadura militar (1964-1985)", "Eleição indireta de 1985 e o fim do regime")],
        "**Objetivo:** distinguir continuidades e rupturas numa transição política.\n\n**O que facilita:** saber que Sarney veio da base do regime.\n\n**O que dificulta:** A, B e D descrevem a ditadura e podem confundir quem não separa \"o que mudou\" de \"o que permaneceu\"."
        + nota(2) + inep(2),
        "Monte com a turma uma tabela de duas colunas (rupturas x continuidades) da transição de 1985 a 1989.",
        "Debates sobre a Lei da Anistia de 1979 e a responsabilização por crimes da ditadura continuam no Supremo e na Comissão Nacional da Verdade.",
        recsp(2),
        fontes(2)),
    "3": mc(
        "Foto de casas-cubo sobre trilhos de trem em Andalsnes (Noruega). A proposta: os moradores morariam perto do trabalho nos dias úteis e iriam para o bosque no fim de semana, **sem sair da mesma casa**; bastaria \"estacionar o imóvel\".\n\nA pergunta: se fosse implantada, a proposta reduziria a intensidade de qual processo urbano?",
        "Se a casa vai até perto do trabalho, a pessoa não precisa mais ir e voltar todo dia entre a casa e o emprego. Esse vaivém diário é o **movimento pendular**. Resposta **B**.",
        {"A": "Êxodo rural é a mudança definitiva do campo para a cidade; a proposta não trata disso.",
         "C": "Migração de retorno é voltar à região de origem depois de ter migrado; não tem relação com casa móvel.",
         "D": "Deslocamento sazonal acontece em certas épocas do ano (colheita, férias); a ida ao bosque nos fins de semana até aumentaria um deslocamento, não o reduziria.",
         "E": "Ocupação de áreas centrais não é o foco; a casa se move por uma ferrovia entre trabalho e lazer."},
        "Qual deslocamento você faz todos os dias, ida e volta, entre casa e escola ou trabalho? Que nome ele tem?",
        recs(3),
        [cl(GEO, ORG, "Vida urbana", "Movimento pendular casa-trabalho"),
         cl(GEO, GC, "População e demografia", "Tipos de migração: pendular, sazonal, de retorno, êxodo rural")],
        "**Objetivo:** reconhecer o movimento pendular numa situação nova.\n\n**O que facilita:** o texto diz \"morar perto do trabalho\".\n\n**O que dificulta:** D (deslocamento sazonal) atrai quem se fixa nos fins de semana no bosque."
        + nota(3) + inep(3),
        "Peça que a turma calcule quanto tempo gasta por semana no trajeto casa-escola e compare com dados de mobilidade das metrópoles.",
        "O trabalho remoto, que cresceu depois de 2020, reduziu o movimento pendular em várias cidades e mudou o uso de escritórios nos centros.",
        recsp(3),
        fontes(3)),
    "4": mc(
        "Texto do IBGE: o Rio de Janeiro tem projeção imediata sobre o próprio estado, o Espírito Santo, parte do sul da Bahia e a Zona da Mata mineira (dividindo a influência com Belo Horizonte). Fazem parte da rede urbana do Rio cidades como Vitória, Juiz de Fora, Campos dos Goytacazes, Volta Redonda e Teresópolis.\n\nA pergunta: que conceito expressa a relação entre esse espaço e a cidade do Rio?",
        "Uma cidade grande que oferece serviços, comércio e empregos e atrai a influência de cidades menores em volta forma uma **região polarizada** (o Rio é o polo). O texto fala de \"projeção\", \"influência\" e \"rede urbana\". Resposta **C**.",
        {"A": "Frente pioneira é a área de expansão da ocupação sobre terras novas, como na Amazônia.",
         "B": "Zona de transição é uma faixa entre duas regiões com características misturadas, não uma área sob influência de uma metrópole.",
         "D": "Conurbação é a junção física das manchas urbanas de cidades vizinhas; Vitória e Juiz de Fora estão a centenas de km do Rio.",
         "E": "A periferia metropolitana são os municípios da própria região metropolitana (Baixada Fluminense, Niterói); a área do texto é muito maior."},
        "As cidades citadas encostam no Rio ou estão longe dele? O que as liga ao Rio, então?",
        recs(4),
        [cl(GEO, GC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Região polarizada e rede urbana"),
         cl(GEO, ORG, "Vida urbana", "Hierarquia urbana e área de influência das metrópoles (Regic/IBGE)")],
        "**Objetivo:** aplicar o conceito de região polarizada (área de influência de uma metrópole).\n\n**O que facilita:** palavras como \"projeção\" e \"influência\".\n\n**O que dificulta:** D e E também falam de metrópole; quem não lembra a distância entre as cidades pode achar que é conurbação. Os dados do INEP a classificam no nível mais alto de dificuldade (ver abaixo)."
        + nota(4) + inep(4),
        "Mostre o mapa das regiões de influência das cidades (Regic, do IBGE) e peça que cada aluno ache a metrópole que polariza a sua cidade.",
        "O IBGE atualiza periodicamente o estudo Regiões de Influência das Cidades (Regic), que define a hierarquia urbana brasileira.",
        recsp(4),
        fontes(4)),
    "5": mc(
        "Texto I (Schwartz): documentos dos séculos XVI e XVII chamavam os indígenas de \"os brasis\", \"gente brasília\" e, às vezes, \"brasileiro\"; mais comuns eram termos ligados ao status econômico e jurídico, como **\"negro da terra\"** e **\"índios\"**. Texto II (dicionário): \"índio\" é um conceito criado na conquista; desinteressados pela diversidade e com preconceito, os europeus chamaram do mesmo jeito povos tão diferentes como tupinambás e astecas.\n\nA pergunta: o que essas formas de designar os nativos revelam?",
        "Os europeus nomearam os nativos a partir de **si mesmos**: pela utilidade econômica (\"negro da terra\" = mão de obra a escravizar) e com um rótulo único (\"índio\") que apagava as diferenças entre os povos. Julgar o outro pelos valores da própria cultura é **etnocentrismo**. Resposta **C**.",
        {"A": "Os textos falam de como as **pessoas** foram nomeadas, não do território.",
         "B": "Os europeus chamavam todos de \"índios\" por desinteresse e preconceito, não por perceberem uma origem comum.",
         "D": "\"Negro da terra\" e \"índio\" vêm da experiência colonial (escravidão, conquista), não diretamente do imaginário medieval.",
         "E": "Fantasias de riqueza (Eldorado) existiram, mas os textos não falam disso; o foco é o preconceito na nomeação."},
        "O Texto II usa duas palavras-chave: \"desinteressados\" e \"preconceito\". Que conceito junta as duas?",
        recs(5),
        [cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Nomeação dos indígenas na colônia: \"índio\" e \"negro da terra\""),
         cl(HIS, DIV, "A Conquista da América", "Etnocentrismo europeu na conquista")],
        "**Objetivo:** reconhecer o etnocentrismo nas categorias criadas pelo colonizador.\n\n**O que facilita:** o Texto II quase define o conceito.\n\n**O que dificulta:** B pode atrair quem lê \"denominar da mesma forma\" como reconhecimento de ancestralidade comum."
        + nota(5) + inep(5),
        "Mostre o mapa de povos indígenas do Brasil (há mais de 300 etnias) e discuta o que se perde quando todos são chamados apenas de \"índios\".",
        "Movimentos indígenas defendem o termo \"povos indígenas\" ou o nome de cada etnia; em 2022 o Dia do Índio passou a se chamar Dia dos Povos Indígenas por lei.",
        recsp(5),
        fontes(5)),
    "6": mc(
        "Trecho do solilóquio de Hamlet (Shakespeare): \"Ser ou não ser — eis a questão. Morrer — dormir — Dormir! Talvez sonhar. Aí está o obstáculo!\" Os sonhos que viriam no sono da morte nos fazem hesitar, e essa reflexão dá à desventura uma vida tão longa.\n\nA pergunta: esse solilóquio antecipa o existencialismo ao enfatizar a tensão entre o quê?",
        "Hamlet **pensa sobre a própria existência** (viver ou morrer) e essa reflexão o paralisa e o angustia diante do desconhecido. O existencialismo (Kierkegaard, Sartre) trata exatamente disso: o ser humano consciente de si, livre para escolher, sente **angústia**. Resposta **A**: **consciência de si e angústia humana**.",
        {"B": "Hamlet não afirma que o destino é inevitável; ele hesita entre escolhas, o que é o oposto.",
         "C": "A tragédia existe, mas a tensão do trecho é interna, não entre o herói e a \"ordem do mundo\".",
         "D": "O raciocínio é claro e não há sinal de loucura neste trecho.",
         "E": "O pai de Hamlet é importante na peça, mas o trecho não fala dele; e Hamlet reflete sobre agir, não sobre a impossibilidade de agir."},
        "Quem fala no texto está pensando sobre quê? E como se sente com isso?",
        recs(6),
        [cl(FIL, FC, "Filosofia contemporânea", "Existencialismo: consciência, escolha e angústia"),
         cl(FIL, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Hamlet e o humanismo renascentista")],
        "**Objetivo:** relacionar um texto literário a um conceito filosófico.\n\n**O que facilita:** a frase \"ser ou não ser\" é conhecida e fala da existência.\n\n**O que dificulta:** B e C usam vocabulário de tragédia e atraem quem pensa no gênero literário e não no conceito filosófico."
        + nota(6) + inep(6),
        "Leia com a turma o trecho e uma passagem curta de Sartre (\"o homem está condenado a ser livre\"). Peça que identifiquem o ponto em comum.",
        "A frase \"ser ou não ser\" segue citada em memes, campanhas e títulos de reportagem, muitas vezes sem a dimensão de angústia que tem na peça.",
        recsp(6),
        fontes(6)),
    "7": mc(
        "Texto I: anúncio de 1968 de um produto de limpeza, com uma mulher de capacete de astronauta: \"As mulheres do futuro farão da Lua um lugar mais limpo para se viver\". Texto II (2016): metade da nova turma de astronautas da Nasa é de mulheres; após o anúncio, internautas fizeram comentários machistas e desrespeitosos nas redes.\n\nA pergunta: o que a comparação mostra?",
        "Em 1968, a mulher no espaço só aparece **limpando** a Lua (papel doméstico). Em 2016, mesmo com mulheres astronautas de verdade, parte do público reage com machismo. O preconceito persiste: **manutenção de estereótipos de gênero**. Resposta **D**.",
        {"A": "Não se discute se a ciência ficou mais elitizada; o tema é gênero.",
         "B": "O anúncio não valoriza o trabalho doméstico; ele reduz a mulher a ele.",
         "C": "A ambição das empresas não é o ponto comparado entre os dois textos.",
         "E": "Os comentários machistas mostram o contrário de equiparação."},
        "O que a mulher do anúncio de 1968 vai fazer na Lua? E o que os internautas de 2016 fizeram?",
        recs(7),
        [cl(SOC, SC, "Gênero e sexualidade", "Estereótipos de gênero na publicidade e nas redes sociais"),
         cl(SOC, SC, "Indústria cultural e meios de comunicação", "Publicidade como reprodutora de papéis sociais")],
        "**Objetivo:** comparar duas épocas e identificar uma permanência.\n\n**O que facilita:** a palavra \"machistas\" no Texto II.\n\n**O que dificulta:** quase nada; B pode atrair quem não percebe a ironia do anúncio."
        + nota(7) + inep(7),
        "Peça que a turma traga anúncios atuais de produtos de limpeza e observe quem aparece limpando.",
        "Em 2019 a Nasa fez a primeira caminhada espacial só com mulheres, e o programa Artemis planeja levar a primeira mulher à Lua.",
        recsp(7),
        fontes(7)),
    "8": mc(
        "Texto de Havik: a África Ocidental é conhecida pela dinâmica das suas **mulheres comerciantes**, com perícia, autonomia e mobilidade; viajantes portugueses as registram desde o século XV, e a literatura fala muito das vendedoras ambulantes.\n\nA pergunta: essa característica se relaciona a que traço marcante das cidades do Brasil escravista (séculos XVIII e XIX)?",
        "Nas cidades brasileiras, muitas **mulheres negras** (escravizadas de ganho, libertas ou livres) vendiam nas ruas doces, quitutes, frutas e outros produtos: as \"quitandeiras\" e \"negras de tabuleiro\". Essa prática tinha raízes na tradição africana descrita no texto. Resposta **C**.",
        {"A": "O comércio ambulante feito por africanos era comum (escravos de ganho); havia regras, mas não uma restrição que o impedisse.",
         "B": "O texto destaca as **mulheres** e a origem africana; a alternativa dilui esse ponto.",
         "D": "É o contrário: o comércio de rua mostra a **permanência** de hábitos africanos.",
         "E": "Imigrantes portugueses também atuavam no comércio, mas isso não se liga ao texto sobre a África Ocidental."},
        "O texto fala de mulheres africanas que vendiam na rua. Quem fazia isso nas cidades do Brasil colonial e imperial?",
        recs(8),
        [cl(HIS, DIV, "História cultural dos povos africanos", "Mulheres comerciantes da África Ocidental"),
         cl(HIS, HC, "Brasil Império", "Escravos de ganho e quitandeiras nas cidades")],
        "**Objetivo:** relacionar um traço cultural africano a práticas no Brasil escravista.\n\n**O que facilita:** o texto descreve vendedoras ambulantes.\n\n**O que dificulta:** B é parecida, mas apaga o recorte de gênero e de origem."
        + nota(8) + inep(8),
        "Mostre gravuras de Debret com vendedoras de rua no Rio de Janeiro e compare com fotos atuais de baianas de acarajé.",
        "O ofício das baianas de acarajé é registrado pelo Iphan como patrimônio cultural imaterial do Brasil.",
        recsp(8),
        fontes(8)),
    "9": mc(
        "Polanyi, *A grande transformação*: quanto mais complexa a produção industrial, mais elementos precisavam ter fornecimento garantido. Três eram fundamentais: **trabalho, terra e dinheiro**. Numa sociedade comercial, isso só podia ser feito tornando-os disponíveis à compra, organizados para a venda no mercado autorregulado.\n\nA pergunta: qual é a consequência desse processo?",
        "Se o trabalho passa a ser \"organizado para a venda no mercado\", a capacidade de trabalhar das pessoas vira algo que se compra e vende por um salário. É a **consolidação da força de trabalho como mercadoria**, típica do capitalismo industrial. Resposta **C**.",
        {"A": "É o contrário: a terra virou mercadoria, e as terras comunais foram cercadas e privatizadas (cercamentos).",
         "B": "O texto mostra o mercado se **expandindo** e se autorregulando, não sendo limitado.",
         "D": "A industrialização aumentou o comércio; o texto fala de uma sociedade comercial.",
         "E": "O dinheiro aparece como um dos três elementos que viraram mercadoria; a alternativa não descreve a mudança central do texto, que é transformar trabalho e terra em coisas à venda."},
        "Dos três elementos do texto (trabalho, terra, dinheiro), qual envolve diretamente as pessoas? O que acontece com ele quando é \"posto à venda\"?",
        recs(9),
        [cl(SOC, PROD, "Revolução Industrial", "Mercantilização do trabalho, da terra e do dinheiro"),
         cl(SOC, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Polanyi e a crítica ao mercado autorregulado")],
        "**Objetivo:** reconhecer a mercantilização do trabalho na industrialização.\n\n**O que facilita:** a frase \"organizados para a venda no mercado\".\n\n**O que dificulta:** E repete uma palavra do texto (\"dinheiro\") e atrai quem busca correspondência literal."
        + nota(9) + inep(9),
        "Relacione o texto aos cercamentos ingleses e à formação do proletariado; peça que a turma explique, com suas palavras, o que é \"vender a força de trabalho\".",
        "Debates sobre trabalho por aplicativo discutem até onde o trabalho pode ser tratado como mercadoria sem proteção social.",
        recsp(9),
        fontes(9)),
    "10": mc(
        "Jancsó e Pimenta: o que ocorreu na **Bahia de 1798**, ao contrário de outras contestações na América portuguesa, é que o projeto não tocou só na condição ou no instrumento da integração subordinada das colônias ao império. Diferente de **Minas Gerais (1789)**, a sedição \"avançou sobre a sua decorrência\".\n\nA pergunta: que pretensão diferenciava as duas sedições?",
        "As duas queriam romper com Portugal. A **Conjuração Baiana** (dos Alfaiates), com participação de soldados, artesãos, negros e mulatos, foi além: defendia igualdade e o **fim da escravidão**, a base social e econômica da colônia. A Inconfidência Mineira, liderada por elites, não propunha a abolição. Resposta **B**.",
        {"A": "A hierarquia militar não era alvo do movimento; havia soldados entre os participantes.",
         "C": "Anular o domínio de Portugal era objetivo **comum** às duas; a pergunta pede a diferença.",
         "D": "A reforma agrária não estava no programa dos conjurados.",
         "E": "Ambos os movimentos tinham ideias republicanas; isso não as diferencia."},
        "Quem participou da Conjuração Baiana? O que essas pessoas queriam que os inconfidentes mineiros, ricos, não queriam?",
        recs(10),
        [cl(HIS, ORG, "As lutas pela conquista da independência política das colônias da América", "Conjuração Baiana x Inconfidência Mineira"),
         cl(HIS, HC, "Brasil Colônia", "Revoltas coloniais do século XVIII e a questão da escravidão")],
        "**Objetivo:** comparar dois movimentos coloniais pela sua composição social e projeto.\n\n**O que facilita:** lembrar o perfil popular da Conjuração Baiana.\n\n**O que dificulta:** o texto é abstrato (\"avançou sobre a sua decorrência\"), e C atrai quem esquece que a independência era objetivo das duas."
        + nota(10) + inep(10),
        "Monte com a turma uma tabela comparando as duas revoltas: data, líderes, grupo social, propostas e punições.",
        "Os quatro conjurados baianos executados em 1799 (Lucas Dantas, Manuel Faustino, Luís Gonzaga e João de Deus) são lembrados hoje na Bahia como heróis populares da luta contra a escravidão.",
        recsp(10),
        fontes(10)),
}

salvar(PROVA, F)
