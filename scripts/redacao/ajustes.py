"""Correções conferidas à mão (olhando a imagem da página) sobre o rascunho
automático de extrair.py. Cada entrada diz o que muda em um texto motivador.

Campos usados em AJUSTES[id][numero_do_texto]:
- "texto": lista de parágrafos que substitui o rascunho. Em gráficos e
  infográficos é a transcrição das palavras e números que aparecem na imagem,
  em ordem de leitura (marcada com "transcrito_da_imagem": True).
- "fonte": referência correta (quando o rascunho a misturou com o gráfico).
- "visual": True/False, se o texto é (ou tem) uma imagem que precisa ser vista.
- "descricao": descrição da imagem escrita por nós (não é texto do INEP);
  a página deve mostrá-la como "Descrição da imagem".
- "prefixo": parágrafos que o rascunho perdeu no começo.
- "pular": quantos parágrafos do começo do rascunho descartar (usado junto com "prefixo").
Também é possível ajustar campos gerais da proposta com a chave "_proposta".
"""

AJUSTES: dict[str, dict[str, dict]] = {
    # 1998: texto do PDF em fonte embaralhada (letras deslocadas 29 posições; acentos ilegíveis): transcrito da
    # imagem e conferido pela decodificação. Um só texto (letra de música, versos separados por " / ", como 2007).
    # "Dê um título..." ficou nas instruções. Tema em Iniciais Maiúsculas na prova; no campo tema, letra normal.
    "1998_regular": {
        "_manual": {
        "paginas_pdf": [
            1
        ],
        "tema": "Viver e aprender",
        "instrucoes": [
            "Dê um título à sua redação, que deverá ser apresentada a tinta e desenvolvida na folha anexa ao Cartão-Resposta.",
            "Você poderá utilizar a última página deste Caderno de Questões para rascunho."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "O Que É O Que É",
                    "(...)",
                    "Viver / e não ter a vergonha de ser feliz / Cantar e cantar e cantar / a beleza de ser um eterno aprendiz / Eu sei / que a vida devia ser bem melhor / e será / Mas isso não impede que eu repita / É bonita, é bonita e é bonita",
                    "(...)"
                ],
                "fonte": "Luiz Gonzaga Jr. (Gonzaguinha)"
            }
        ],
        "proposta": "Redija um texto dissertativo, sobre o tema “Viver e Aprender”, no qual você exponha suas idéias de forma clara, coerente e em conformidade com a norma culta da língua, sem se remeter a nenhuma expressão do texto motivador “O Que É O Que É”."
    },
    },
    # 1999: página 1 do PDF, só a redação. Tirinha de Henfil (5 quadros; "cosita mas" transcrito como está no
    # balão). Prova sem "Observações": as duas frases finais viraram as instruções. Textos sem número (1-3).
    "1999_regular": {
        "_manual": {
        "paginas_pdf": [
            1
        ],
        "tema": "Cidadania e participação social",
        "instrucoes": [
            "A redação deverá ser apresentada a tinta na cor azul ou preta e desenvolvida na folha grampeada ao Cartão-Resposta.",
            "Você poderá utilizar a última página deste Caderno de Questões para rascunho."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": True,
                "transcrito_da_imagem": True,
                "texto": [
                    "Quadro 1: Graúna, tem outra cosita mas que torna inviável teu sonho de voar...",
                    "Quadro 2: Você é da geração das graúnas que já nasceu sem asas...",
                    "Quadro 3: (sem fala)",
                    "Quadro 4: (sem fala)",
                    "Quadro 5: A juventude é uma caixinha de segredos..."
                ],
                "fonte": "HENFIL. Fradim. Ed. Codecri, 1997, n. 20.",
                "descricao": "Tirinha em cinco quadros no sertão (cactos e sol): um cangaceiro diz à Graúna, pássaro pousado num cacto, que ela não vai conseguir voar; ele vai embora; no quarto quadro a Graúna abre de repente asas enormes, de ponta a ponta do quadro; no último, de novo pequena, ela faz o comentário final.",
                "regiao": {
                    "pagina": 1,
                    "x0": 71,
                    "x1": 520,
                    "top": 105,
                    "bottom": 489
                }
            },
            {
                "numero": "2",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "O encontro “Vem ser cidadão” reuniu 380 jovens de 13 Estados, em Faxinal do Céu (PR). Eles foram trocar experiências sobre o chamado protagonismo juvenil.",
                    "O termo pode até parecer feio, mas essas duas palavras significam que o jovem não precisa de adulto para encontrar o seu lugar e a sua forma de intervir na sociedade. Ele pode ser protagonista."
                ],
                "fonte": "([Adaptado de] ”Para quem se revolta e quer agir”, Folha de S. Paulo, 16/11/1998)"
            },
            {
                "numero": "3",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Depoimentos de jovens participantes do encontro:",
                    "• Eu não sinto vergonha de ser brasileiro. Eu sinto muito orgulho. Mas eu sinto vergonha por existirem muitas pessoas acomodadas. A realidade está nua e crua. (...) Tem de parar com o comodismo. Não dá para passar e ver uma criança na rua e achar que não é problema seu. (E.M.O.S., 18 anos, Minas Gerais)",
                    "• A maior dica é querer fazer. Se você é acomodado, fica esperando cair no colo, não vai acontecer nada. Existe muita coisa para fazer. Mas primeiro você precisa se interessar. (C.S.Jr., 16 anos, Paraná)",
                    "• Ser cidadão não é só conhecer os seus direitos. É participar, ser dinâmico na sua escola, no seu bairro. (H.A., 19 anos, Amazonas)"
                ],
                "fonte": "(Depoimentos extraídos de “Para quem se revolta e quer agir”, Folha de S. Paulo, 16/11/1998)"
            }
        ],
        "proposta": "Com base na leitura dos quadrinhos e depoimentos, redija um texto em prosa, do tipo dissertativo-argumentativo, sobre o tema: Cidadania e participação social. Ao desenvolver o tema proposto, procure utilizar os conhecimentos adquiridos ao longo de sua formação. Depois de selecionar, organizar e relacionar os argumentos, fatos e opiniões apresentados em defesa de seu ponto de vista, elabore uma proposta de ação social."
    },
    },
    # 2000: charge de Angeli (fala transcrita; "MÃE" em destaque); textos sem número (1-4 na ordem da página,
    # a mesma da frase da proposta). "...da língua." e "porque" (por que) estão assim na prova.
    "2000_regular": {
        "_manual": {
        "paginas_pdf": [
            2
        ],
        "tema": "Direitos da criança e do adolescente: como enfrentar esse desafio nacional?",
        "instrucoes": [
            "Observações:",
            "• Lembre-se de que a situação de produção de seu texto requer o uso da modalidade escrita culta da língua.",
            "• Espera-se que o seu texto tenha mais do que 15 (quinze) linhas.",
            "• A redação deverá ser apresentada a tinta na cor preta e desenvolvida na folha própria.",
            "• Você poderá utilizar a última folha deste Caderno de Questões para rascunho."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": True,
                "transcrito_da_imagem": True,
                "texto": [
                    "Papai Noel, coelhinho da Páscoa... Panaca! Daqui a pouco vai dizer que MÃE existe!"
                ],
                "fonte": "Angeli, Folha de S. Paulo, 14.05.2000.",
                "descricao": "Charge: numa calçada em frente a vitrines e cartazes do Dia das Mães (\"MÃE\", \"Mães\"), crianças de rua maltrapilhas dormem e conversam no chão; um menino debocha de outro com a fala transcrita.",
                "regiao": {
                    "pagina": 1,
                    "x0": 29,
                    "x1": 297,
                    "top": 166,
                    "bottom": 416
                }
            },
            {
                "numero": "2",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "“É dever da família, da sociedade e do Estado assegurar à criança e ao adolescente, com absoluta prioridade, o direito à saúde, à alimentação, à cultura, à dignidade, ao respeito, à liberdade e à convivência familiar e comunitária, além de colocá-los a salvo de toda forma de negligência, discriminação, exploração, crueldade e opressão”."
                ],
                "fonte": "Artigo 227, Constituição da República Federativa do Brasil."
            },
            {
                "numero": "3",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "(...) Esquina da Avenida Desembargador Santos Neves com Rua José Teixeira, na Praia do Canto, área nobre de Vitória. A.J., 13 anos, morador de Cariacica, tenta ganhar algum trocado vendendo balas para os motoristas. (...)",
                    "“Venho para a rua desde os 12 anos. Não gosto de trabalhar aqui, mas não tem outro jeito. Quero ser mecânico”."
                ],
                "fonte": "A Gazeta, Vitória (ES), 9 de junho de 2000."
            },
            {
                "numero": "4",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Entender a infância marginal significa entender porque um menino vai para a rua e não à escola. Essa é, em essência, a diferença entre o garoto que está dentro do carro, de vidros fechados, e aquele que se aproxima do carro para vender chiclete ou pedir esmola. E essa é a diferença entre um país desenvolvido e um país de Terceiro Mundo."
                ],
                "fonte": "Gilberto Dimenstein. O cidadão de papel. São Paulo, Ática, 2000. 19a. edição."
            }
        ],
        "proposta": "Com base na leitura da charge, do artigo da Constituição, do depoimento de A.J. e do trecho do livro O cidadão de papel, redija um texto em prosa, do tipo dissertativo-argumentativo, sobre o tema: Direitos da criança e do adolescente: como enfrentar esse desafio nacional? Ao desenvolver o tema proposto, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões para defender o seu ponto de vista, elaborando propostas para a solução do problema discutido em seu texto."
    },
    },
    # 2001: tirinha de Caulos (falas em maiúsculas na imagem, transcritas em letra normal, "ERA" mantido);
    # textos sem número (1-5 na ordem da página). A nota sobre a carta do chefe Seattle é parágrafo do texto 4.
    # "...da língua." (sem "portuguesa") está assim na prova.
    "2001_regular": {
        "_manual": {
        "paginas_pdf": [
            2
        ],
        "tema": "Desenvolvimento e preservação ambiental: como conciliar os interesses em conflito?",
        "instrucoes": [
            "Observações:",
            "• Lembre-se de que a situação de produção de seu texto requer o uso da modalidade escrita culta da língua.",
            "• O texto não deve ser escrito em forma de poema (versos) ou narrativa.",
            "• O texto deverá ter no mínimo 15 (quinze) linhas escritas.",
            "• A redação deverá ser apresentada a tinta e desenvolvida na folha própria.",
            "• O rascunho poderá ser feito na última página deste Caderno."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": True,
                "transcrito_da_imagem": True,
                "texto": [
                    "Quadro 1: Gonçalves Dias: “Nosso céu tem mais estrelas...",
                    "Quadro 2: Nossas várzeas têm mais flores...",
                    "Quadro 3: ...nossa vida mais amores",
                    "Quadro 4: Minha terra tem palmeiras onde canta o sabiá.”",
                    "Quadro 5: O sabiá sou eu.",
                    "Quadro 6: Essa ERA a palmeira."
                ],
                "fonte": "Caulos, Jornal do Brasil, Rio de Janeiro, 1978.",
                "descricao": "Tirinha em seis quadros: um pássaro voa sob um céu estrelado e sobre um campo de flores recitando versos da \"Canção do exílio\", de Gonçalves Dias; no último quadro, pousa diante de um toco de árvore cortada e conclui que ali era a palmeira.",
                "regiao": {
                    "pagina": 1,
                    "x0": 56,
                    "x1": 322,
                    "top": 85,
                    "bottom": 346
                }
            },
            {
                "numero": "2",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Conter a destruição das florestas se tornou uma prioridade mundial, e não apenas um problema brasileiro. (...) Restam hoje, em todo o planeta, apenas 22% da cobertura florestal original. A Europa Ocidental perdeu 99,7% de suas florestas primárias; a Ásia, 94%; a África, 92%; a Oceania, 78%; a América do Norte, 66%; e a América do Sul, 54%. Cerca de 45% das florestas tropicais, que cobriam originalmente 14 milhões de km quadrados (1,4 bilhão de hectares), desapareceram nas últimas décadas. No caso da Amazônia Brasileira, o desmatamento da região, que até 1970 era de apenas 1%, saltou para quase 15% em 1999. Uma área do tamanho da França desmatada em apenas 30 anos. Chega."
                ],
                "fonte": "Paulo Adário, Coordenador da Campanha da Amazônia do Greenpeace. http://greenpeace.terra.com.br"
            },
            {
                "numero": "3",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Embora os países do Hemisfério Norte possuam apenas um quinto da população do planeta, eles detêm quatro quintos dos rendimentos mundiais e consomem 70% da energia, 75% dos metais e 85% da produção de madeira mundial. (...)",
                    "Conta-se que Mahatma Gandhi, ao ser perguntado se, depois da independência, a Índia perseguiria o estilo de vida britânico, teria respondido: \"(...) a Grã-Bretanha precisou de metade dos recursos do planeta para alcançar sua prosperidade; quantos planetas não seriam necessários para que um país como a Índia alcançasse o mesmo patamar?\"",
                    "A sabedoria de Gandhi indicava que os modelos de desenvolvimento precisam mudar."
                ],
                "fonte": "O planeta é um problema pessoal - Desenvolvimento sustentável. www.wwf.org.br"
            },
            {
                "numero": "4",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "De uma coisa temos certeza: a terra não pertence ao homem branco; o homem branco é que pertence à terra. Disso temos certeza. Todas as coisas estão relacionadas como o sangue que une uma família. Tudo está associado.",
                    "O que fere a terra, fere também os filhos da terra. O homem não tece a teia da vida; é antes um de seus fios. O que quer que faça a essa teia, faz a si próprio.",
                    "Trecho de uma das várias versões de carta atribuída ao chefe Seattle, da tribo Suquamish. A carta teria sido endereçada ao presidente norte-americano, Franklin Pierce, em 1854, a propósito de uma oferta de compra do território da tribo feita pelo governo dos Estados Unidos."
                ],
                "fonte": "PINSKY, Jaime e outros (Org.). História da América através de textos. 3ª ed. São Paulo: Contexto, 1991."
            },
            {
                "numero": "5",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Estou indignado com a frase do presidente dos Estados Unidos, George Bush.",
                    "“Somos os maiores poluidores do mundo, mas se for preciso poluiremos mais para evitar uma recessão na economia americana”."
                ],
                "fonte": "R. K., Ourinhos, SP. (Carta enviada à seção Correio da Revista Galileu. Ano 10, junho de 2001)."
            }
        ],
        "proposta": "Com base na leitura dos quadrinhos e dos textos, redija um texto dissertativo-argumentativo sobre o tema: Desenvolvimento e preservação ambiental: como conciliar os interesses em conflito? Ao desenvolver o tema proposto, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões para defender o seu ponto de vista, elaborando propostas para a solução do problema discutido em seu texto. Suas propostas devem demonstrar respeito aos direitos humanos."
    },
    },
    # 2002: foto do comício das Diretas Já (legenda como fonte); textos sem número (1-5 na ordem da página);
    # Chauí e Bobbio em colunas; hifenização de fim de linha desfeita ("vota-do", "re-presentantes").
    "2002_regular": {
        "_manual": {
        "paginas_pdf": [
            2
        ],
        "tema": "O direito de votar: como fazer dessa conquista um meio para promover as transformações sociais de que o Brasil necessita?",
        "instrucoes": [
            "Observações:",
            "• Lembre-se de que a situação de produção de seu texto requer o uso da modalidade escrita culta da língua portuguesa.",
            "• O texto não deve ser escrito em forma de poema (versos) ou narração.",
            "• O texto deverá ter no mínimo 15 (quinze) linhas escritas.",
            "• A redação deverá ser apresentada a tinta e desenvolvida na folha própria.",
            "• O rascunho poderá ser feito na última página deste Caderno."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": True,
                "transcrito_da_imagem": False,
                "texto": [],
                "fonte": "Comício pelas Diretas Já, em São Paulo, 1984.",
                "descricao": "Foto aérea em preto e branco de uma praça tomada por uma multidão, com faixas (numa delas se lê \"DIRETAS JÁ\"), cercada de prédios e da lateral de uma catedral.",
                "regiao": {
                    "pagina": 1,
                    "x0": 56,
                    "x1": 327,
                    "top": 84,
                    "bottom": 327
                }
            },
            {
                "numero": "2",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Para que existam hoje os direitos políticos, o direito de votar e ser votado, de escolher seus governantes e representantes, a sociedade lutou muito."
                ],
                "fonte": "www.iarabernardi.gov.br. 01/03/02."
            },
            {
                "numero": "3",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "A política foi inventada pelos humanos como o modo pelo qual pudessem expressar suas diferenças e conflitos sem transformá-los em guerra total, em uso da força e extermínio recíproco. (...)",
                    "A política foi inventada como o modo pelo qual a sociedade, internamente dividida, discute, delibera e decide em comum para aprovar ou reiterar ações que dizem respeito a todos os seus membros."
                ],
                "fonte": "Marilena Chauí. Convite à filosofia. São Paulo: Ática, 1994."
            },
            {
                "numero": "4",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "A democracia é subversiva. É subversiva no sentido mais radical da palavra.",
                    "Em relação à perspectiva política, a razão da preferência pela democracia reside no fato de ser ela o principal remédio contra o abuso do poder. Uma das formas (não a única) é o controle pelo voto popular que o método democrático permite pôr em prática. Vox populi vox dei."
                ],
                "fonte": "Norberto Bobbio. Qual socialismo? Discussão de uma alternativa. Rio de Janeiro: Paz e Terra, 1983. Texto adaptado."
            },
            {
                "numero": "5",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Se você tem mais de 18 anos, vai ter de votar nas próximas eleições. Se você tem 16 ou 17 anos, pode votar ou não.",
                    "O mundo exige dos jovens que se arrisquem. Que alucinem. Que se metam onde não são chamados. Que sejam encrenqueiros e barulhentos. Que, enfim, exijam o impossível.",
                    "Resta construir o mundo do amanhã. Parte desse trabalho é votar. Não só cumprir uma obrigação. Tem de votar com hormônios, com ambição, com sangue fervendo nas veias. Para impor aos vitoriosos suas exigências – antes e principalmente depois das eleições."
                ],
                "fonte": "André Forastieri. Muito além do voto. Época. 6 de maio de 2002. Texto adaptado."
            }
        ],
        "proposta": "Considerando a foto e os textos apresentados, redija um texto dissertativo-argumentativo sobre o tema O direito de votar: como fazer dessa conquista um meio para promover as transformações sociais de que o Brasil necessita? Ao desenvolver o tema, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões, e elabore propostas para defender seu ponto de vista."
    },
    },
    # 2003: quadro "Números do pânico" (Época) é imagem, transcrito; dois textos em colunas; textos sem número (1-3).
    # "Ao desenvolver o tema..." aparece como item das Instruções (não depois do tema, como em 2004-2006).
    "2003_regular": {
        "_manual": {
        "paginas_pdf": [
            2
        ],
        "tema": "A violência na sociedade brasileira: como mudar as regras desse jogo?",
        "instrucoes": [
            "Instruções:",
            "• Ao desenvolver o tema proposto, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões para defender seu ponto de vista, elaborando propostas para a solução do problema discutido em seu texto. Suas propostas devem demonstrar respeito aos direitos humanos.",
            "• Lembre-se de que a situação de produção de seu texto requer o uso da modalidade escrita culta da língua portuguesa.",
            "• O texto não deve ser escrito em forma de poema (versos) ou de narrativa.",
            "• O texto deverá ter no mínimo 15 (quinze) linhas escritas.",
            "• A redação deverá ser apresentada a tinta e desenvolvida na folha própria.",
            "• O rascunho poderá ser feito na última folha deste Caderno."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": True,
                "transcrito_da_imagem": True,
                "texto": [
                    "NÚMEROS DO PÂNICO",
                    "Gastos com segurança no Brasil quase dobraram em cinco anos – em R$ bilhões: 1997: 54; 2002: 102",
                    "Os R$ 102 bilhões que o Brasil gasta por ano em segurança equivalem a...",
                    "56 vezes o que o governo pretende gastar no Fome Zero",
                    "5 vezes o orçamento do Ministério da Educação",
                    "46 vezes o que os brasileiros gastam com livros",
                    "4 vezes o que se gasta com planos de saúde",
                    "Igual ao patrimônio líquido de todos os bancos do país",
                    "Infográfico: Letícia Alves"
                ],
                "fonte": "Época, 02.06.03.",
                "descricao": "Quadro com um gráfico de duas barras (gasto com segurança em 1997 e em 2002) e, ao lado, cinco comparações ilustradas: o logotipo do Fome Zero, um estudante numa carteira escolar, livros, uma cruz de saúde e cédulas de real.",
                "regiao": {
                    "pagina": 1,
                    "x0": 126,
                    "x1": 470,
                    "top": 154,
                    "bottom": 349
                }
            },
            {
                "numero": "2",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Entender a violência, entre outras coisas, como fruto de nossa horrenda desigualdade social, não nos leva a desculpar os criminosos, mas poderia ajudar a decidir que tipo de investimentos o Estado deve fazer para enfrentar o problema: incrementar violência por meio da repressão ou tomar medidas para sanear alguns problemas sociais gravíssimos?"
                ],
                "fonte": "Maria Rita Kehl. Folha de S. Paulo."
            },
            {
                "numero": "3",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Ao expor as pessoas a constantes ataques à sua integridade física e moral, a violência começa a gerar expectativas, a fornecer padrões de respostas. Episódios truculentos e situações-limite passam a ser imaginados e repetidos com o fim de legitimar a idéia de que só a força resolve conflitos. A violência torna-se um item obrigatório na visão de mundo que nos é transmitida. O problema, então, é entender como chegamos a esse ponto.",
                    "Penso que a questão crucial, no momento, não é a de saber o que deu origem ao jogo da violência, mas a de saber como parar um jogo que a maioria, coagida ou não, começa a querer continuar jogando."
                ],
                "fonte": "Adaptado de Jurandir Costa. O medo social."
            }
        ],
        "proposta": "Para desenvolver o tema da redação, observe o quadro e leia os textos apresentados a seguir. Considerando a leitura do quadro e dos textos, redija um texto dissertativo-argumentativo sobre o tema: A violência na sociedade brasileira: como mudar as regras desse jogo?"
    },
    },
    # 2004: quadrinho de Caco Galhardo é imagem sem falas (só descrição); textos sem número (1-5 na ordem da página).
    # Texto 5 (incisos da Constituição) não tem fonte separada: a referência está no próprio texto.
    "2004_regular": {
        "_manual": {
        "paginas_pdf": [
            2
        ],
        "tema": "Como garantir a liberdade de informação e evitar abusos nos meios de comunicação?",
        "instrucoes": [
            "Observações:",
            "• Seu texto deve ser escrito na modalidade culta da língua portuguesa.",
            "• O texto não deve ser escrito em forma de poema (versos) ou narração.",
            "• O texto deverá ter no mínimo 15 (quinze) linhas escritas.",
            "• A redação deverá ser apresentada a tinta e desenvolvida na folha própria.",
            "• O rascunho poderá ser feito na última folha deste Caderno."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": True,
                "transcrito_da_imagem": False,
                "texto": [],
                "fonte": "Caco Galhardo. 2001.",
                "descricao": "Quadrinho sem falas: três pessoas afundadas num sofá, de olhos semicerrados e sorriso satisfeito, assistem a uma \"televisão\" que é uma lata de lixo tombada, com antena e ligada na tomada, despejando lixo no chão, com moscas e cheiro ruim subindo.",
                "regiao": {
                    "pagina": 1,
                    "x0": 154,
                    "x1": 440,
                    "top": 125,
                    "bottom": 213
                }
            },
            {
                "numero": "2",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Os programas sensacionalistas do rádio e os programas policiais de final da tarde em televisão saciam curiosidades perversas e até mórbidas tirando sua matéria-prima do drama de cidadãos humildes que aparecem nas delegacias como suspeitos de pequenos crimes. Ali, são entrevistados por intimidação. As câmeras invadem barracos e cortiços, e gravam sem pedir licença a estupefação de famílias de baixíssima renda que não sabem direito o que se passa: um parente é suspeito de estupro, ou o vizinho acaba de ser preso por tráfico, ou o primo morreu no massacre de fim de semana no bar da esquina. A polícia chega atirando; a mídia chega filmando."
                ],
                "fonte": "Eugênio Bucci. Sobre ética e imprensa. São Paulo: Companhia das Letras, 2000."
            },
            {
                "numero": "3",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Quem fiscaliza [a imprensa]? Trata-se de tema complexo porque remete para a questão da responsabilidade não só das empresas de comunicação como também dos jornalistas. Alguns países, como a Suécia e a Grã-Bretanha, vêm há anos tentando resolver o problema da responsabilidade do jornalismo por meio de mecanismos que incentivam a auto-regulação da mídia."
                ],
                "fonte": "http://www.eticanatv.org.br Acesso em 30/05/2004."
            },
            {
                "numero": "4",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "No Brasil, entre outras organizações, existe o Observatório da Imprensa – entidade civil, não-governamental e não-partidária –, que pretende acompanhar o desempenho da mídia brasileira. Em sua página eletrônica, lê-se:",
                    "Os meios de comunicação de massa são majoritariamente produzidos por empresas privadas cujas decisões atendem legitimamente aos desígnios de seus acionistas ou representantes. Mas o produto jornalístico é, inquestionavelmente, um serviço público, com garantias e privilégios específicos previstos na Constituição Federal, o que pressupõe contrapartidas em deveres e responsabilidades sociais."
                ],
                "fonte": "http://www.observatorio.ultimosegundo.ig.com.br (adaptado) Acesso em 30/05/04."
            },
            {
                "numero": "5",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Incisos do Artigo 5º da Constituição Federal de 1988:",
                    "IX – é livre a expressão da atividade intelectual, artística, científica e de comunicação, independentemente de censura ou licença;",
                    "X – são invioláveis a intimidade, a vida privada, a honra e a imagem das pessoas, assegurado o direito a indenização pelo dano material ou moral decorrente de sua violação."
                ],
                "fonte": ""
            }
        ],
        "proposta": "Com base nas idéias presentes nos textos acima, redija uma dissertação em prosa sobre o seguinte tema: Como garantir a liberdade de informação e evitar abusos nos meios de comunicação? Ao desenvolver o tema proposto, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões para defender seu ponto de vista e suas propostas."
    },
    },
    # 2005: infográfico do IBGE é imagem (transcrito); dois textos em colunas; textos sem número (1-4 na ordem
    # da página). Grafia original mantida ("idéias", "delinqüentes", "5.438 milhões").
    "2005_regular": {
        "_manual": {
        "paginas_pdf": [
            2
        ],
        "tema": "O trabalho infantil na realidade brasileira",
        "instrucoes": [
            "Observações:",
            "• Seu texto deve ser escrito na modalidade padrão da língua portuguesa.",
            "• O texto não deve ser escrito em forma de poema (versos) ou narração.",
            "• O texto deve ter, no mínimo, 15 (quinze) linhas escritas.",
            "• A redação deve ser desenvolvida na folha própria e apresentada a tinta.",
            "• O rascunho pode ser feito na última folha deste Caderno."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": True,
                "transcrito_da_imagem": True,
                "texto": [
                    "TRABALHO INFANTIL NO BRASIL",
                    "Onde estão as crianças trabalhadoras",
                    "Há 5.438 milhões de crianças e adolescentes entre 5 e 17 anos que trabalham no país",
                    "NORTE: 5,25% (285 mil)",
                    "NORDESTE: 42,2% (2,296 milhões)",
                    "CENTRO-OESTE: 7,02% (382 mil)",
                    "SUDESTE: 27,82% (1,513 milhão)",
                    "SUL: 17,25% (938 mil)",
                    "IBGE"
                ],
                "fonte": "O Globo. Megazine, 11/05/2004.",
                "descricao": "Mapa do Brasil dividido nas cinco regiões, cada uma com seu percentual e com desenhos de crianças: quanto mais crianças trabalhando na região, mais bonecos (o Nordeste tem o maior grupo; o Norte, um só).",
                "regiao": {
                    "pagina": 1,
                    "x0": 156,
                    "x1": 452,
                    "top": 88,
                    "bottom": 313
                }
            },
            {
                "numero": "2",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "“A crueldade do trabalho infantil é um pecado social grave em nosso País. A dignidade de milhões de crianças brasileiras está sendo roubada diante do desrespeito aos direitos humanos fundamentais que não lhes são reconhecidos: por culpa do poder público, quando não atua de forma prioritária e efetiva, e por culpa da família e da sociedade, quando se omitem diante do problema ou quando simplesmente o ignoram em decorrência da postura individualista que caracteriza os regimes sociais e políticos do capitalismo contemporâneo, sem pátria e sem conteúdo ético.”"
                ],
                "fonte": "Xisto T. de Medeiros Neto. A crueldade do trabalho infantil. Diário de Natal. 21/10/2000."
            },
            {
                "numero": "3",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "“Submetidas aos constrangimentos da miséria e da falta de alternativas de integração social, as famílias optam por preservar a integridade moral dos filhos, incutindo-lhes valores, tais como a dignidade, a honestidade e a honra do trabalhador. Há um investimento no caráter moralizador e disciplinador do trabalho, como tentativa de evitar que os filhos se incorporem aos grupos de jovens marginais e delinqüentes, ameaça que parece estar cada vez mais próxima das portas das casas.”"
                ],
                "fonte": "Joel B. Marin. O trabalho infantil na agricultura moderna. www.proec.ufg.br."
            },
            {
                "numero": "4",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "“Art. 4º. – É dever da família, da comunidade, da sociedade em geral e do Poder Público assegurar, com absoluta prioridade, a efetivação dos direitos referentes à vida, à saúde, à alimentação, à educação, ao esporte, ao lazer, à profissionalização, à cultura, à dignidade, ao respeito, à liberdade e à convivência familiar e comunitária.”"
                ],
                "fonte": "Estatuto da Criança e do Adolescente. Lei nº 8.069, de 13 de julho de 1990."
            }
        ],
        "proposta": "Com base nas idéias presentes nos textos acima, redija uma dissertação sobre o tema: O trabalho infantil na realidade brasileira. Ao desenvolver o tema proposto, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões para defender seu ponto de vista e suas propostas, sem ferir os direitos humanos."
    },
    },
    # 2006: tema em letras duplicadas no PDF ("OO PPOODDEERR..."); textos sem número (1-4 na ordem da página);
    # a foto do livro tem fonte própria e virou o texto 2. Texto das linhas do PDF, conferido na imagem.
    "2006_regular": {
        "_manual": {
        "paginas_pdf": [
            2
        ],
        "tema": "O poder de transformação da leitura",
        "instrucoes": [
            "Observações:",
            "• Seu texto deve ser escrito na modalidade padrão da língua portuguesa.",
            "• O texto não deve ser escrito em forma de poema (versos) ou narração.",
            "• O texto deve ter, no mínimo, 15 (quinze) linhas escritas.",
            "• A redação deve ser desenvolvida na folha própria e apresentada a tinta.",
            "• O rascunho pode ser feito na última página deste Caderno."
        ],
        "textos_motivadores": [
            {
                "numero": "1",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Uma vez que nos tornamos leitores da palavra, invariavelmente estaremos lendo o mundo sob a influência dela, tenhamos consciência disso ou não. A partir de então, mundo e palavra permearão constantemente nossa leitura e inevitáveis serão as correlações, de modo intertextual, simbiótico, entre realidade e ficção.",
                    "Lemos porque a necessidade de desvendar caracteres, letreiros, números faz com que passemos a olhar, a questionar, a buscar decifrar o desconhecido. Antes mesmo de ler a palavra, já lemos o universo que nos permeia: um cartaz, uma imagem, um som, um olhar, um gesto.",
                    "São muitas as razões para a leitura. Cada leitor tem a sua maneira de perceber e de atribuir significado ao que lê."
                ],
                "fonte": "Inajá Martins de Almeida. O ato de ler. Internet: <www.amigosdolivro.com.br> (com adaptações)."
            },
            {
                "numero": "2",
                "visual": True,
                "transcrito_da_imagem": False,
                "texto": [],
                "fonte": "Internet: <paineis.org>.",
                "descricao": "Foto em preto e branco de mãos folheando um livro grosso e antigo, aberto, com as páginas cheias de texto em colunas.",
                "regiao": {
                    "pagina": 1,
                    "x0": 64,
                    "x1": 212,
                    "top": 232,
                    "bottom": 336
                }
            },
            {
                "numero": "3",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Minha mãe muito cedo me introduziu aos livros. Embora nos faltassem móveis e roupas, livros não poderiam faltar. E estava absolutamente certa. Entrei na universidade e tornei-me escritor. Posso garantir: todo escritor é, antes de tudo, um leitor."
                ],
                "fonte": "Moacyr Scliar. O poder das letras. In: TAM Magazine, jul./2006, p. 70 (com adaptações)."
            },
            {
                "numero": "4",
                "visual": False,
                "transcrito_da_imagem": False,
                "texto": [
                    "Existem inúmeros universos coexistindo com o nosso, neste exato instante, e todos bem perto de nós. Eles são bidimensionais e, em geral, neles imperam o branco e o negro.",
                    "Estes universos bidimensionais que nos rodeiam guardam surpresas incríveis e inimagináveis! Viajamos instantaneamente aos mais remotos pontos da Terra ou do Universo; ficamos sabendo os segredos mais ocultos de vidas humanas e da natureza; atravessamos eras num piscar de olhos; conhecemos civilizações desaparecidas e outras que nunca foram vistas por olhos humanos.",
                    "Estou falando dos universos a que chamamos de livros. Por uns poucos reais podemos nos transportar a esses universos e sair deles muito mais ricos do que quando entramos."
                ],
                "fonte": "Internet: <www.amigosdolivro.com.br> (com adaptações)."
            }
        ],
        "proposta": "Considerando que os textos acima têm caráter apenas motivador, redija um texto dissertativo a respeito do seguinte tema: O PODER DE TRANSFORMAÇÃO DA LEITURA. Ao desenvolver o tema proposto, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões para defender seu ponto de vista e suas propostas, sem ferir os direitos humanos."
    },
    },
    # 2007: tema em letras duplicadas no PDF ("OO ddeessaaffiioo..."); letras de música em duas colunas
    # (versos de cada estrofe separados por " / "). Textos tirados das linhas do PDF, conferidos na imagem.
    "2007_regular": {
        "_manual": {
            "paginas_pdf": [
                2
            ],
            "tema": "O desafio de se conviver com a diferença",
            "instrucoes": [
                "Observações:",
                "• Seu texto deve ser escrito na modalidade padrão da língua portuguesa.",
                "• O texto não deve ser escrito em forma de poema (versos) ou narração.",
                "• O texto com até 7 (sete) linhas escritas será considerado texto em branco.",
                "• O rascunho pode ser feito na última página deste Caderno.",
                "• A redação deve ser passada a limpo na folha própria e escrita a tinta."
            ],
            "textos_motivadores": [
                {
                    "numero": "1",
                    "visual": True,
                    "transcrito_da_imagem": False,
                    "texto": [],
                    "fonte": "",
                    "descricao": "Faixa de fotos no alto da página, atrás do título: rostos de pessoas de várias idades e origens — uma jovem, um idoso de chapéu, um bebê, crianças negras, um rosto indígena e um homem de traços orientais com chapéu.",
                    "regiao": {
                        "pagina": 1,
                        "x0": 40,
                        "x1": 552,
                        "top": 24,
                        "bottom": 116
                    }
                },
                {
                    "numero": "2",
                    "visual": False,
                    "transcrito_da_imagem": False,
                    "texto": [
                        "Ninguém = Ninguém",
                        "Há tantos quadros na parede / há tantas formas de se ver o mesmo quadro / há tanta gente pelas ruas / há tantas ruas e nenhuma é igual a outra / (ninguém = ninguém) / me espanta que tanta gente sinta / (se é que sente) a mesma indiferença",
                        "há tantos quadros na parede / há tantas formas de se ver o mesmo quadro / há palavras que nunca são ditas / há muitas vozes repetindo a mesma frase / (ninguém = ninguém) / me espanta que tanta gente minta / (descaradamente) a mesma mentira",
                        "todos iguais, todos iguais / mas uns mais iguais que os outros"
                    ],
                    "fonte": "Engenheiros do Hawaii"
                },
                {
                    "numero": "3",
                    "visual": False,
                    "transcrito_da_imagem": False,
                    "texto": [
                        "Uns Iguais Aos Outros",
                        "Os homens são todos iguais / (...) / Brancos, pretos e orientais / Todos são filhos de Deus / (...) / Kaiowas contra xavantes / Árabes, turcos e iraquianos / São iguais os seres humanos / São uns iguais aos outros, são uns iguais aos outros / Americanos contra latinos / Já nascem mortos os nordestinos / Os retirantes e os jagunços / O sertão é do tamanho do mundo / Dessa vida nada se leva / Nesse mundo se ajoelha e se reza / Não importa que língua se fala / Aquilo que une é o que separa / Não julgue pra não ser julgado / (...) / Tanto faz a cor que se herda / (...) / Todos os homens são iguais / São uns iguais aos outros, são uns iguais aos outros"
                    ],
                    "fonte": "Titãs"
                },
                {
                    "numero": "4",
                    "visual": False,
                    "transcrito_da_imagem": False,
                    "texto": [
                        "A cultura adquire formas diversas através do tempo e do espaço. Essa diversidade se manifesta na originalidade e na pluralidade de identidades que caracterizam os grupos e as sociedades que compõem a humanidade. Fonte de intercâmbios, de inovação e de criatividade, a diversidade cultural é, para o gênero humano, tão necessária como a diversidade biológica para a natureza. Nesse sentido, constitui o patrimônio comum da humanidade e deve ser reconhecida e consolidada em benefício das gerações presentes e futuras."
                    ],
                    "fonte": "UNESCO. Declaração Universal sobre a Diversidade Cultural."
                }
            ],
            "proposta": "Todos reconhecem a riqueza da diversidade no planeta. Mil aromas, cores, sabores, texturas, sons encantam as pessoas no mundo todo; nem todas, entretanto, conseguem conviver com as diferenças individuais e culturais. Nesse sentido, ser diferente já não parece tão encantador. Considerando a figura e os textos acima como motivadores, redija um texto dissertativo-argumentativo a respeito do seguinte tema. O desafio de se conviver com a diferença. Ao desenvolver o tema proposto, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões para defender seu ponto de vista e suas propostas, sem ferir os direitos humanos."
        },
    },
    # 2008: só o enunciado de baixo é texto no PDF; o desenho e o texto motivador são imagem.
    # A prova não escreve um "tema": pede que se escolha uma de três ações (o campo tema resume isso).
    "2008_regular": {
        "_manual": {
            "paginas_pdf": [
                2
            ],
            "tema": "Ações para preservar a floresta amazônica: possibilidades e limitações",
            "instrucoes": [
                "Observações:",
                "• Seu texto deve ser escrito na modalidade padrão da língua portuguesa.",
                "• O texto não deve ser escrito em forma de poema (versos) ou narração.",
                "• O texto com até 7 (sete) linhas escritas será considerado texto em branco.",
                "• O rascunho pode ser feito na última página deste Caderno.",
                "• A redação deve ser passada a limpo na folha própria e escrita a tinta."
            ],
            "textos_motivadores": [
                {
                    "numero": "1",
                    "visual": True,
                    "transcrito_da_imagem": True,
                    "texto": [
                        "Pode parecer que os isótopos de oxigênio e a luta dos seringueiros no Acre tenham pouco em comum. No entanto, ambos estão relacionados ao futuro da Amazônia e a parte significativa da agroindústria e da geração de energia elétrica no Brasil.",
                        "À época em que Chico Mendes lutava para assegurar o futuro dos seringueiros e da floresta, um dos mais respeitados cientistas brasileiros, Eneas Salati, analisava proporções de isótopos de oxigênio na precipitação pluviométrica amazônica do Atlântico ao Peru. Sua conclusão foi irrefutável: a Amazônia produz a parte maior de sua própria chuva; implicação óbvia desse fenômeno: o excesso de desmatamento pode degradar o ciclo hidrológico.",
                        "Hoje, imagens obtidas por sensoriamento remoto mostram que o ciclo hidrológico não apenas é essencial para a manutenção da grande floresta, mas também garante parcela significativa da chuva que cai ao sul da Amazônia, em Mato Grosso, São Paulo e até mesmo ao norte da Argentina. Quando a umidade do ciclo, que se desloca em direção ocidental, atinge o paredão dos Andes, parte dela é desviada para o sul. Boa parte da cana-de-açúcar, da soja, de outras safras agroindustriais dessas regiões e parte significativa da geração de energia hidrelétrica dependem da máquina de chuva da Amazônia."
                    ],
                    "fonte": "T. Lovejoy e G. Rodrigues. A máquina de chuva da Amazônia. Folha de S.Paulo, 25/7/2007 (com adaptações).",
                    "descricao": "Acima do texto, desenho em corte do oceano à Cordilheira dos Andes: nuvens se formam sobre o oceano, a umidade segue para o oeste (setas) e, sobre a floresta, as árvores devolvem água às nuvens (setas curvas que sobem e descem), até a cordilheira. Rótulos: \"oceano\", \"floresta\", \"Cordilheira dos Andes\".",
                    "regiao": {
                        "pagina": 1,
                        "x0": 60,
                        "x1": 535,
                        "top": 98,
                        "bottom": 512
                    }
                }
            ],
            "proposta": "O texto acima, que focaliza a relevância da região amazônica para o meio ambiente e para a economia brasileira, menciona a “máquina de chuva da Amazônia”. Suponha que, para manter essa “máquina de chuva” funcionando, tenham sido sugeridas as ações a seguir: 1 suspender completa e imediatamente o desmatamento na Amazônia, que permaneceria proibido até que fossem identificadas áreas onde se poderia explorar, de maneira sustentável, madeira de florestas nativas; 2 efetuar pagamentos a proprietários de terras para que deixem de desmatar a floresta, utilizando-se recursos financeiros internacionais; 3 aumentar a fiscalização e aplicar pesadas multas àqueles que promoverem desmatamentos não-autorizados. Escolha uma dessas ações e, a seguir, redija um texto dissertativo, ressaltando as possibilidades e as limitações da ação escolhida. Ao desenvolver seu texto, procure utilizar os conhecimentos adquiridos e as reflexões feitas ao longo de sua formação. Selecione, organize e relacione argumentos, fatos e opiniões para defender seu ponto de vista, sem ferir os direitos humanos."
        },
    },
    # 2009: a página da proposta é uma imagem escaneada (sem texto no PDF). Tudo transcrito à mão
    # da imagem em 220 dpi; textos sem número na prova (1, 2, 3 na ordem da página).
    "2009_regular": {
        "_manual": {
            "paginas_pdf": [
                2
            ],
            "tema": "O indivíduo frente à ética nacional",
            "instrucoes": [
                "• Seu texto tem de ser escrito à tinta, na folha própria.",
                "• Desenvolva seu texto em prosa: não redija narração, nem poema.",
                "• O texto com até 7 (sete) linhas escritas será considerado texto em branco.",
                "• O texto deve ter, no máximo, 30 linhas.",
                "• O rascunho da redação deve ser feito no espaço apropriado."
            ],
            "textos_motivadores": [
                {
                    "numero": "1",
                    "visual": True,
                    "transcrito_da_imagem": True,
                    "texto": [
                        "SÓ LIDAR COM GENTE HONESTA, MEU DEUS, QUE SOLIDÃO!"
                    ],
                    "fonte": "Millôr Fernandes. Disponível em http://www2.uol.com.br/millor. Acesso em 14 jul.2009.",
                    "descricao": "Desenho a traço de Millôr Fernandes: uma pequena figura humana sozinha no alto de um morro, numa paisagem de colinas riscadas; a frase está escrita à mão no céu.",
                    "regiao": {
                        "pagina": 1,
                        "x0": 0,
                        "x1": 566,
                        "top": 140,
                        "bottom": 386
                    }
                },
                {
                    "numero": "2",
                    "visual": False,
                    "transcrito_da_imagem": True,
                    "texto": [
                        "Andamos demais acomodados, todo mundo reclamando em voz baixa como se fosse errado indignar-se.",
                        "Sem ufanismo, porque dele estou cansada, sem dizer que este é um país rico, de gente boa e cordata, com natureza (a que sobrou) belíssima e generosa, sem fantasiar nem botar óculos cor-de-rosa, que o momento não permite, eu me pergunto o que anda acontecendo com a gente.",
                        "Tenho medo disso que nos tornamos ou em que estamos nos transformando, achando bonita a ignorância eloqüente, engraçado o cinismo bem-vestido, interessante o banditismo arrojado, normal o abismo em cuja beira nos equilibramos — não malabaristas, mas palhaços."
                    ],
                    "fonte": "LUFT, L. Ponto de vista. Veja. Ed. 1988, 27 dez. 2006 (adaptado).",
                    "regiao": {
                        "pagina": 1,
                        "x0": 0,
                        "x1": 566,
                        "top": 389,
                        "bottom": 500
                    }
                },
                {
                    "numero": "3",
                    "visual": False,
                    "transcrito_da_imagem": True,
                    "texto": [
                        "Qual é o efeito em nós do \"eles são todos corruptos\"?",
                        "As denúncias que assolam nosso cotidiano podem dar lugar a uma vontade de transformar o mundo só se nossa indignação não afetar o mundo inteiro. \"Eles são TODOS corruptos\" é um pensamento que serve apenas para \"confirmar\" a \"integridade\" de quem se indigna.",
                        "O lugar-comum sobre a corrupção generalizada não é uma armadilha para os corruptos: eles continuam iguais e livres, enquanto, fechados em casa, festejamos nossa esplendorosa retidão.",
                        "O dito lugar-comum é uma armadilha que amarra e imobiliza os mesmos que denunciam a imperfeição do mundo inteiro."
                    ],
                    "fonte": "CALLIGARIS, C. A armadilha da corrupção. Disponível em: http://www1.folha.uol.com.br (adaptado).",
                    "regiao": {
                        "pagina": 1,
                        "x0": 0,
                        "x1": 566,
                        "top": 502,
                        "bottom": 637
                    }
                }
            ],
            "proposta": "Com base na leitura dos textos motivadores seguintes e nos conhecimentos construídos ao longo de sua formação, redija texto dissertativo-argumentativo em norma culta escrita da língua portuguesa sobre o tema O indivíduo frente à ética nacional, apresentando proposta de ação social, que respeite os direitos humanos. Selecione, organize e relacione coerentemente argumentos e fatos para defesa de seu ponto de vista."
        },
    },
    # 2010: textos sem número; páginas mais estreitas (614 e 595 pt).
    "2010_regular": {
        "_proposta": {"tema": "O trabalho na construção da dignidade humana"},
        "_blocos": [
            ("1", 164, 381, 42, 572),     # "O que é trabalho escravo" + foto à direita
            ("2", 389, 690, 42, 572),     # "O futuro do trabalho" + infográfico
        ],
        # parágrafos sem recuo (só espaço entre eles): divididos à mão, conferidos na imagem
        "1": {
            "visual": True,
            "texto": [
                "O que é trabalho escravo",
                "Escravidão contemporânea é o trabalho degradante que envolve cerceamento da liberdade",
                "A assinatura da Lei Áurea, em 13 de maio de 1888, representou o fim do direito de propriedade de uma pessoa sobre a outra, acabando com a possibilidade de possuir legalmente um escravo no Brasil. No entanto, persistiram situações que mantêm o trabalhador sem possibilidade de se desligar de seus patrões. Há fazendeiros que, para realizar derrubadas de matas nativas para formação de pastos, produzir carvão para a indústria siderúrgica, preparar o solo para plantio de sementes, entre outras atividades agropecuárias, contratam mão de obra utilizando os contratadores de empreitada, os chamados “gatos”. Eles aliciam os trabalhadores, servindo de fachada para que os fazendeiros não sejam responsabilizados pelo crime.",
                "Trabalho escravo se configura pelo trabalho degradante aliado ao cerceamento da liberdade. Este segundo fator nem sempre é visível, uma vez que não mais se utilizam correntes para prender o homem à terra, mas sim ameaças físicas, terror psicológico ou mesmo as grandes distâncias que separam a propriedade da cidade mais próxima.",
            ],
            "descricao": "À direita do texto, foto em preto e branco das costas e da nuca de um trabalhador, "
                         "com a camisa rasgada e suja.",
        },
        "2": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "O futuro do trabalho",
                "Esqueça os escritórios,os salários fixos e a aposentadoria. Em 2020, você trabalhará em casa, seu chefe terá menos de 30 anos e será uma mulher",
                "Felizmente, nunca houve tantas ferramentas disponíveis para mudar o modo como trabalhamos e, consequentemente, como vivemos. E as transformações estão acontecendo. A crise despedaçou companhias gigantes tidas até então como modelos de administração. Em vez de grandes conglomerados, o futuro será povoado de empresas menores reunidas em torno de projetos em comum. Os próximos anos também vão consolidar mudanças que vêm acontecendo há algum tempo: a busca pela qualidade de vida, a preocupação com o meio ambiente, e a vontade de nos realizarmos como pessoas também em nossos trabalhos. “Falamos tanto em desperdício de recursos naturais e energia, mas e quanto ao desperdício de talentos?”, diz o filósofo e ensaísta suíço Alain de Botton em seu novo livro The Pleasures and Sorrows of Works (Os prazeres e as dores do trabalho, ainda inédito no Brasil).",
                "Infográfico: T = (ma + Qv + I) × g — o seu trabalho em 2020 = (preocupação com o meio ambiente + busca de qualidade de vida + inovação) × globalização.",
            ],
            "descricao": "Abaixo do texto, a fórmula \"T=(ma+Qv+I)×g\" em letras grandes, com balões cinza "
                         "que explicam cada letra: o seu trabalho em 2020, preocupação com o meio ambiente, "
                         "busca de qualidade de vida, inovação e globalização.",
        },
    },
    "2010_reaplicacao": {
        "_proposta": {"tema": "Ajuda humanitária"},
        "_blocos": [
            ("1", 172, 300, 0, 595),      # notícia do Comitê de Ajuda Humanitária da UEPB
            ("2", 366, 572, 30, 335),     # "Terremoto no Haiti"
            ("3", 318, 644, 335, 595),    # cartaz "O Rio precisa da sua ajuda!"
        ],
        "1": {"texto": [
                "Comitê de Ajuda Humanitária da UEPB treina voluntários para atuar junto às vítimas de Palmares",
                "Quinta, 01 de julho de 2010 16:19",
                "Na manhã desta quinta-feira, cerca de 50 pessoas, entre alunos e professores da Universidade Estadual da Paraíba, participaram do 1º Treinamento de Equipe Multidisciplinar para Atuação em Situação de Emergência, oferecido pelo Comitê de Ajuda Humanitária, Social e da Saúde, criado recentemente pela Instituição.",
                "A primeira atividade da equipe terá início já neste domingo, data em que viajarão para a cidade de Palmares (AL), onde permanecerão por uma semana, para oferecer apoio humanitário aos moradores daquela localidade, uma das tantas atingidas pelas chuvas e enchentes que assolaram os estados de Pernambuco e Alagoas nas últimas semanas.",
            ]},
        "2": {"texto": [
                "TERREMOTO NO HAITI",
                "Redes Sociais da Internet foram o principal meio de comunicação",
                "14/01/2010 00:01h",
                "Durante todo o dia de ontem, a Internet foi o principal meio usado pelo Haiti para se comunicar com o mundo. Mensagens ao exterior foram encaminhadas por estrangeiros no país e por moradores locais. Apesar da instabilidade na rede – os sistemas de luz e telefone também estavam intermitentes –, os sites de relacionamento foram usados para acalmar familiares e clamar por auxílio internacional.",
                "No Brasil, usuários do Twitter divulgavam a ação da ONG Viva Rio, que abriu uma conta para receber doações aos desabrigados no Haiti. (OT, com Agência Estado)",
            ]},
        "3": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "O RIO PRECISA DA SUA AJUDA!",
                "FAÇA AQUI A SUA DOAÇÃO PARA AS VÍTIMAS DAS CHUVAS NO RIO DE JANEIRO.",
                "PRODUTOS DE PRIMEIRA NECESSIDADE: LIMPEZA E HIGIENE PESSOAL | LEITE EM PÓ | ALIMENTOS INFANTIS | "
                "FRALDAS DESCARTÁVEIS (GERIÁTRICAS E INFANTIS)",
            ],
            "fonte": "Disponível em: http://gcmandretavares.blogspot.com. Acesso em: 23 ago. 2010.",
            "descricao": "Cartaz de campanha de doação: o título dentro de um grande círculo; no rodapé, "
                         "logotipos dos apoiadores e da Prefeitura de Ribeirão Preto.",
        },
    },
    # 2011: textos sem número; o tema da regular está em versalete no PDF ("vivER Em REDE nO..."),
    # por isso tema e parágrafo da proposta são escritos aqui, conferidos na imagem.
    "2011_regular": {
        "_proposta": {
            "tema": "Viver em rede no século XXI: os limites entre o público e o privado",
            "proposta": "Com base na leitura dos textos motivadores seguintes e nos conhecimentos construídos ao "
                        "longo de sua formação, redija texto dissertativo-argumentativo em norma padrão da língua "
                        "portuguesa sobre o tema VIVER EM REDE NO SÉCULO XXI: OS LIMITES ENTRE O PÚBLICO E O "
                        "PRIVADO, apresentando proposta de conscientização social que respeite os direitos humanos. "
                        "Selecione, organize e relacione, de forma coerente e coesa, argumentos e fatos para defesa "
                        "de seu ponto de vista.",
        },
        "_blocos": [
            ("1", 190, 263, 58, 628.1),   # "Liberdade sem fio"
            ("2", 268, 457, 58, 628.1),   # "A internet tem ouvidos e memória"
            ("3", 460, 632, 58, 628.1),   # tirinha "Quadrinhos dos anos 10"
        ],
        "3": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "QUADRINHOS DOS ANOS 10",
                "1º quadro: — Malditas câmeras, somos monitorados o tempo todo!",
                "2º quadro: — Se você está me ouvindo, saiba que podemos lutar contra a Sociedade do Controle juntos!",
                "3º quadro: sem fala.",
            ],
            "fonte": "DAHMER, A. Disponível em: http://malvados.wordpress.com. Acesso em: 30 jun. 2011.",
            "descricao": "Tirinha em três quadros. Nos dois primeiros, um homem fala olhando para uma câmera de "
                         "vigilância presa no alto; no terceiro, um vigia de quepe o observa por um monitor de "
                         "computador.",
        },
    },
    "2011_reaplicacao": {
        "_proposta": {"tema": "Cultura e mudança social"},
        "_blocos": [
            ("1", 180, 328, 58, 628.1),   # texto do AfroReggae (sem título)
            ("2", 335, 523, 58, 628.1),   # foto de Betinho com citação e assinatura
            ("3", 535, 640, 58, 628.1),   # "Betinho: uma trajetória de luta"
        ],
        "2": {
            "visual": True,
            # citação centralizada: o rascunho a partia em duas linhas
            "texto": ["“Um país não muda pela sua economia, sua política e nem mesmo sua ciência; muda sim, "
                      "pela sua cultura.”"],
            "descricao": "À esquerda, foto em preto e branco de Betinho, homem idoso de óculos, falando ao "
                         "microfone; à direita, a citação e, abaixo dela, a assinatura \"Betinho\" à mão.",
        },
    },
    # 2012: textos sem número, como em 2013. A prova imprime o tema em MAIÚSCULAS;
    # o campo "tema" fica em letra normal (o parágrafo "proposta" mantém o original).
    "2012_regular": {
        "_proposta": {"tema": "O movimento imigratório para o Brasil no século XXI"},
        "_blocos": [
            ("1", 155, 240, 0, 628.1),    # texto do Museu da Imigração
            ("2", 258, 540, 58, 255),     # mapa "Novo lar" (rota dos haitianos)
            ("3", 262, 540, 255, 628.1),  # notícia; o título, centrado sobre o mapa e a notícia, vem no "prefixo"
            ("4", 545, 664, 0, 628.1),    # "Trilha da Costura"
        ],
        "2": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "NOVO LAR",
                "Rota de migração dos haitianos para o Brasil: Porto Príncipe (Haiti) → Panamá → Quito (Equador) "
                "→ Lima (Peru) → Brasileia (AC) → Porto Velho (RO).",
                "De Porto Velho, os haitianos seguem para São Paulo, Minas Gerais e Paraná.",
                "Fonte: Ministério da Justiça",
            ],
            "fonte": "Disponível em: http://mg1.com.br. Acesso em: 19 jul. 2012.",
            "descricao": "Mapa do norte da América do Sul e do Caribe com uma linha de setas que sai do Haiti, "
                         "passa pelo Panamá, desce pelo litoral do Pacífico até Lima e entra no Brasil pelo Acre; "
                         "de Porto Velho saem duas setas para o interior do país. No canto, a silhueta de uma pessoa.",
        },
        "3": {"prefixo": ["Acre sofre com invasão de imigrantes do Haiti"]},
    },
    "2012_reaplicacao": {
        "_proposta": {"tema": "O grupo fortalece o indivíduo?"},
        "_blocos": [
            ("1", 153, 428, 58, 628.1),   # "Nasce um grande movimento" + foto da greve (58: sem a moldura da página)
            ("2", 433, 520, 0, 628.1),    # "Corinthians Campeão da Libertadores..."
            ("3", 525, 652, 0, 628.1),    # "Marcha das vadias"
        ],
        "1": {
            "visual": True,
            "descricao": "Abaixo do texto, foto em preto e branco de bancárias sentadas na calçada, em frente a "
                         "uma agência, sob uma faixa com os dizeres \"ESTAMOS EM GREVE\" e cartazes iguais "
                         "colados na fachada.",
        },
    },
    # 2013: textos sem número na prova; numerados 1, 2, 3... na ordem da página.
    # "_blocos" = (numero, top, bottom, x0, x1) de cada texto, em pontos (ver .cache/redacao/<id>.txt).
    "2013_regular": {
        "_blocos": [
            ("1", 158, 281, 0, 628.1),    # "Qual o objetivo da 'Lei Seca ao volante'?"
            ("2", 286, 485, 0, 330),      # cartaz "Não deixe a bebida mudar o seu destino"
            ("3", 286, 485, 330, 628.1),  # quadro "Lei Seca em números"
            ("4", 487, 648, 0, 628.1),    # "Repulsão magnética a beber e dirigir"
        ],
        "2": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "NÃO DEIXE A BEBIDA MUDAR O SEU DESTINO",
                "DIRIGIR ALCOOLIZADO É CRIME E PODE DAR CADEIA",
                "EMERGÊNCIA: 191 · Polícia Rodoviária Federal · Ministério da Justiça · Governo Federal",
            ],
            "fonte": "Disponível em: www.brasil.gov.br. Acesso em: 20 jun. 2013.",
            "descricao": "Cartaz de campanha: um carro com a frente amassada encostado num grande copo de "
                         "chope, como se tivesse batido nele, numa estrada sob céu escuro.",
        },
        "3": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "LEI SECA EM NÚMEROS",
                "-13%: atendimento hospitalar (Fonte: Secretaria Municipal de Saúde (RJ)).",
                "97%: aprovaram o uso dos bafômetros (Fonte: IBPS).",
                "-27%: vítimas de acidente no Grande Rio (Fonte: ISP - RJ).",
                "-6,2%: média nacional de redução de vítimas fatais (Fonte: DataSUS).",
            ],
            "fonte": "Disponível em: www.operacaoleisecarj.rj.gov.br. Acesso em: 20 jun. 2013 (adaptado).",
            "descricao": "Quadro com quatro ícones, cada um sobre o seu número: cruz de hospital, garrafa e "
                         "taça cortadas por um traço de proibido, ambulância e lápides.",
        },
    },
    "2013_reaplicacao": {
        "_blocos": [
            ("1", 172, 320, 0, 628.1),    # "Cooperativas e desenvolvimento sustentável"
            ("2", 325, 388, 0, 628.1),    # faixa "As cooperativas ajudam a construir um mundo melhor"
            ("3", 395, 550, 0, 215),      # cartaz "Doe seu lixo"
            ("4", 395, 550, 215, 628.1),  # depoimento de Marli
        ],
        "2": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["AS COOPERATIVAS AJUDAM A CONSTRUIR UM MUNDO MELHOR"],
            "descricao": "Faixa com o título escrito sobre uma linha horizontal, com pequenas figuras humanas "
                         "que parecem empurrar e sustentar a linha.",
        },
        "3": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["DOE SEU LIXO"],
            "fonte": "Disponível em: www.doeseulixo.org.br. Acesso em: 20 jun. 2013.",
            "descricao": "Cartaz em preto e branco: silhueta de uma pessoa com a mão sobre uma lixeira onde "
                         "está escrito \"DOE SEU LIXO\".",
        },
        "4": {
            "texto": [
                "“Porque nós somos os médicos do planeta, o planeta está doente e o ser humano está adoecendo "
                "cada vez mais. Quanto menos ele trata o lixo, mais ele adoece o planeta. E nós estamos aqui "
                "fazendo um trabalho digno. De fazer com que aquelas pessoas que ainda não têm consciência, bem, "
                "vamos esperar que elas tenham, mas enquanto isso nós vamos fazendo esse trabalho”.",
                "Marli, membro de uma cooperativa de catadores de lixo instalada no centro de São Paulo.",
            ],
        },
    },
    "2014_regular": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "A PUBLICIDADE PARA CRIANÇAS NO MUNDO",
                "Proibido (não é permitido nenhum tipo de publicidade para crianças): Québec (Canadá), Noruega.",
                "Proibição parcial (comerciais são proibidos em certos horários ou para determinadas faixas "
                "etárias): Reino Unido, Suécia, Irlanda, Dinamarca, Bélgica, Itália, Coreia do Sul, Chile.",
                "Personagens (famosos e personagens de desenhos não podem aparecer em anúncios de alimentos "
                "infantis): Reino Unido, Suécia.",
                "Alerta (mensagens recomendam consumo moderado e alimentação saudável): França, Chile.",
                "Autorregulamentação (não há leis nacionais, o setor cria normas e faz acordos com o governo): "
                "Estados Unidos, Brasil, Austrália.",
                "Fontes: OMS e Conar/2013",
            ],
            "fonte": "Disponível em: www1.folha.uol.com.br. Acesso em: 24 jun. 2014 (adaptado).",
            "descricao": "Mapa-múndi com etiquetas nos países citados; cada etiqueta tem um ou dois ícones "
                         "(mão aberta = proibido; dedo apontando = proibição parcial; orelhas de camundongo = "
                         "personagens; sinal de alerta; aperto de mãos = autorregulamentação), explicados na "
                         "legenda abaixo do mapa.",
        },
    },
    "2014_reaplicacao": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "É UM NOVO PROCEDIMENTO PARA EVITAR O “ROLEZINHO” NO SHOPPING. POR FAVOR, A CARTEIRA DE "
                "IDENTIDADE E O EXTRATO BANCÁRIO!!!",
            ],
            "fonte": "Disponível em: http://altamiroborges.blogspot.com.br. Acesso em: 16 jun. 2014.",
            "descricao": "Charge assinada por Duke: na porta de vidro de um shopping, um segurança de uniforme, "
                         "óculos escuros e rádio na mão fala a frase do balão para dois rapazes, um de mochila e "
                         "outro de boné e camiseta listrada, que o olham surpresos.",
        },
    },
    "2015_regular": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "TIPO DE VIOLÊNCIA RELATADA",
                "Violência física: 51,68%; violência psicológica: 31,81%; violência moral: 9,68%; "
                "violência sexual: 2,86%; violência patrimonial: 1,94%; cárcere privado: 1,76%; "
                "tráfico de pessoas: 0,26%.",
            ],
            "descricao": "Gráfico de barras com os sete tipos de violência, da maior para a menor; "
                         "a barra da violência física é bem mais alta que as outras.",
        },
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["FEMINICÍDIO", "BASTA"],
            "fonte": "Disponível em: www.compromissoeatitude.org.br. Acesso em: 24 jun. 2015 (adaptado).",
            "descricao": "Cartaz em preto e branco: a palavra \"FEMINICÍDIO\" no alto e \"BASTA\" embaixo; "
                         "no meio, a marca de uma mão espalmada com um alvo de tiro na palma e o símbolo feminino (♀) no centro do alvo.",
        },
        "IV": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "O IMPACTO EM NÚMEROS",
                "Com base na Lei Maria da Penha, mais de 330 mil processos foram instaurados apenas nos "
                "juizados e varas especializados",
                "332.216 processos que envolvem a Lei Maria da Penha chegaram, entre setembro de 2006 e março "
                "de 2011, aos 52 juizados e varas especializados em Violência Doméstica e Familiar contra a "
                "Mulher existentes no País. O que resultou em:",
                "33,4% de processos julgados",
                "9.715 prisões em flagrante",
                "1.577 prisões preventivas decretadas",
                "58 mulheres e 2.777 homens enquadrados na Lei Maria da Penha estavam presos no País em "
                "dezembro de 2010. Ceará, Rio de Janeiro e Rio Grande do Sul não constam desse levantamento "
                "feito pelo Departamento Penitenciário Nacional",
                "237 mil relatos de violência foram feitos ao Ligue 180, serviço telefônico da Secretaria de "
                "Políticas para as Mulheres",
                "Sete de cada dez vítimas que telefonaram para o Ligue 180 afirmaram ter sido agredidas pelos "
                "companheiros",
            ],
            "descricao": "Infográfico em três colunas, com ícones ao lado dos números: gráfico de pizza "
                         "(processos julgados), algemas (prisões em flagrante), martelo de juiz (prisões "
                         "preventivas), silhueta com alvo (presos), telefone (Ligue 180) e dez figuras de "
                         "mulher, sete escuras e três claras (sete de cada dez vítimas).",
        },
    },
    "2015_reaplicacao": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["Em Educação não tem mágica", "tem trabalho de Professor"],
            "fonte": "Disponível em: http://www.sinpro-rs.org.br. Acesso em: 26 jun. 2015 (adaptado).",
            "descricao": "Cartaz: um homem de terno e barba, em pose de mágico, segura um livro aberto "
                         "com uma das mãos e mantém a outra aberta embaixo dele.",
        },
        "IV": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "FELIZ DIA DAS(OS) PROFESSORAS(ES)",
                "#SOUPROFESSORAEMUITO+ #SOUPROFESSOREMUITO+",
                "UMA HOMENAGEM AOS MESTRES QUE SEMPRE VÃO ALÉM",
            ],
            "fonte": "Disponível em: http://www.sinprodf.org.br. Acesso em: 26 jun.2015.",
            "descricao": "Faixa com quatro professores e professoras sorrindo, lado a lado, cada um com um "
                         "objeto da sua área (violão, pincel, máquina fotográfica, máscaras de teatro), diante "
                         "de um fundo com linhas horizontais, como uma régua de altura.",
        },
    },
    "2016_regular": {
        "IV": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Intolerância Religiosa no Brasil",
                "Fiéis de religiões afro-brasileiras são as principais vítimas de discriminação",
                "Número de denúncias por religião (2011 a 2014*): Afro-brasileira 75; Evangélica 58; Espírita 27; "
                "Católica 22; Ateus 8; Judaica 6; Islâmica 5; Outras 15.",
                "1 denúncia a cada 3 dias. 213 denúncias com religião não informada.",
                "20% dos episódios relatados em 2013 envolveram violência física. "
                "12% dos episódios relatados até jul. 2014 envolveram violência física.",
                "*Até jul. 2014",
            ],
            "fonte": "Fonte: Secretaria de Direitos Humanos da Presidência da República. "
                     "Disponível em: www1.folha.uol.com.br. Acesso em: 31 maio 2016 (adaptado).",
        },
    },
    "2016_reaplicacao": {
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "O CAMINHO DO DESPERDÍCIO NO BRASIL",
                "10% de todo o desperdício ocorre ainda na colheita; 50% ocorre no manuseio e transporte; "
                "30% ocorre nas centrais de abastecimento (CEASAS); 10% são diluídos entre supermercados e consumidores.",
            ],
        },
    },
    "2017_regular": {
        "I": {"prefixo": ["CAPÍTULO IV"]},
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Matrículas de Surdos na Educação Básica - Educação Especial",
                "Gráfico de linhas, de 2011 a 2016, com o total de matrículas (em milhar) em duas séries: "
                "“classes comuns (alunos incluídos)” e “classes especiais/escolas exclusivas”.",
            ],
            "descricao": "A linha das classes comuns fica sempre acima de 20 mil matrículas (entre cerca de 21 e 27 mil, caindo a partir de 2012); "
                         "a das classes especiais/escolas exclusivas fica abaixo de 10 mil e cai ao longo do período.",
        },
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "SOU SURDO E PÓS-GRADUADO EM MARKETING.",
                "E NA SUA EMPRESA, TEM ESPAÇO PARA MIM?",
                "TRABALHO NÃO TOLERA PRECONCEITO. VALORIZE AS DIFERENÇAS.",
            ],
            "descricao": "Peça de campanha com a foto de um homem de óculos, em close, ao lado das frases.",
            "fonte": "Disponível em: http://servicos.prt4.mpt.mp.br. Acesso em: 3 jun. 2017 (adaptado).",
        },
    },
    "2017_reaplicacao": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "NAYANA JÁ OUVIU QUE QUANDO A MULHER É MAIS ALTA DO QUE O HOMEM, O CASAL FICA “FEIO”.",
                "A NAYANA E O BETO TRANSBORDAM FELICIDADE, E NÃO ENTENDEM COMO ALGUÉM PODE ACHAR O AMOR ALGO FEIO.",
            ],
            "descricao": "Ilustração de um casal abraçado e sorridente, em que a mulher é mais alta que o homem.",
            "fonte": "ROSSETTI, C. Disponível em: www.carolrossetti.com.br. Acesso em: 21 jul. 2017.",
        },
    },
    "2018_regular": {
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Utilização da Internet",
                "64,7% das pessoas de 10 anos ou mais de idade utilizaram a internet (homens: 63,8%; mulheres: 65,5%).",
                "Cerca de 85% dos jovens de 18 a 24 anos de idade e 25% das pessoas de 60 anos ou mais de idade utilizaram a internet.",
                "Finalidade do acesso à Internet (%): 94,2 – enviar ou receber mensagens de texto, voz ou imagens por "
                "aplicativos diferentes de e-mail; 76,4 – assistir a vídeos, inclusive programas, séries e filmes; "
                "73,3 – conversar por chamada de voz ou vídeo; 69,3 – enviar ou receber e-mails (correio eletrônico).",
            ],
        },
    },
    "2018_reaplicacao": {
        "I": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Evolução do mercado de trabalho",
                "Veja o número de pessoas segundo a forma de trabalho (em milhões)",
                "Gráfico de linhas de 2012 a 2017. Valores de 2017: ocupados com carteira de trabalho 33,3; "
                "conta própria (autônomos e informais) 23,2; desocupados 12,3; ocupados sem carteira de trabalho 11,1.",
            ],
            "descricao": "A linha dos ocupados com carteira de trabalho fica perto de 35 milhões até 2014 e cai até 33,3 em 2017; "
                         "a dos desocupados fica abaixo de 10 milhões até 2014 e sobe para 12,3 milhões em 2017, "
                         "passando a linha dos ocupados sem carteira.",
            "fonte": "FONTE: Portal G1 com dados do IBGE. Disponível em: https://g1.globo.com. Acesso em: 7 maio 2018 (adaptado).",
        },
        "III": {"descricao": "Acima do texto, foto de pessoas indígenas coletando sementes em área de mata.",
                "visual": True},
    },
    "2019_regular": {
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "DA TELONA PARA AS TELINHAS",
                "CRESCE O PERCENTUAL DE BRASILEIROS QUE FREQUENTAM SALAS DE CINEMA E O INTERESSE POR FILMES TEM "
                "DESTAQUE NO CONSUMO DE TV. ENTENDA!",
                "Nos últimos cinco anos, a penetração do cinema cresceu 43% entre os brasileiros.",
                "88% dos telespectadores assistem a filmes na TV, regularmente.",
                "17% da população frequenta o cinema*, no total.",
                "19% dos telespectadores de filmes na TV vão ao cinema.",
                "95% dos que foram ao cinema assistem a filmes na TV.",
                "*assistiu nos últimos 30 dias",
            ],
            "fonte": "Disponível em: www.meioemensagem.com. Acesso em: 12 jun. 2019 (adaptado).",
            "descricao": "Infográfico em fundo cinza com ícones de televisão, pipoca e claquete ao lado de cada percentual.",
        },
    },
    "2019_reaplicacao": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Riscos e benefícios das novas tecnologias para crianças",
                "Segundo a Academia Americana de Pediatria (AAP), há claras evidências de que as mídias digitais "
                "contribuem substancialmente para diferentes problemas de saúde, como a obesidade e comportamentos "
                "agressivos e/ou alienados. Por outro lado, a AAP reconhece os benefícios da tecnologia na aprendizagem "
                "e nos relacionamentos sociais, a partir da interatividade possibilitada pelos diferentes dispositivos "
                "de mídia digital.",
                "As novas tecnologias de comunicação alteraram a forma de acesso e armazenamento da memória, pois, "
                "através de imagens, sons e movimentos apresentados nos dispositivos eletrônicos de comunicação é "
                "possível fixar conteúdos, armazenar sentimentos, aprendizagens e lembranças que não necessariamente "
                "foram vivenciadas presencialmente pelos espectadores. As mídias digitais propiciam experiências "
                "culturais através de interações diversificadas, permitindo às crianças apropriarem-se do conteúdo e "
                "da comunicação baseados em suas necessidades, motivações e interesse.",
                "COMO AS CRIANÇAS SE COMPORTAM NA INTERNET: 47% disseram ter visto imagens e vídeos com conteúdo "
                "sexual em redes sociais nos últimos 12 meses; 82% navegam pelo celular diariamente; 9% receberam "
                "pedidos de foto de partes íntimas ou conversas de conteúdo sexual pela internet.",
                "COMO AS CRIANÇAS SE COMPORTAM NAS REDES SOCIAIS: 43% das crianças entre 9 e 10 anos têm perfil em "
                "alguma rede social; 68% das crianças entre 11 e 12 anos têm perfil em alguma rede social; 52% "
                "informaram que seus perfis são públicos; 30% informaram o telefone; 46% informaram a escola onde "
                "estudam; 17% informaram o endereço; 32% mentem a idade no Facebook*; 13% adicionam desconhecidos "
                "nas redes sociais; 13% encontraram-se com alguém que conheceram na internet; 29% tiveram contato "
                "pela internet com desconhecidos.",
                "* O Facebook permite a inscrição apenas para maiores de 13 anos",
            ],
            "descricao": "À esquerda, texto em coluna; à direita, infográfico com desenhos de duas crianças e os percentuais.",
        },
    },
    "2020_reaplicacao": {
        "I": {
            "visual": True,
            "texto": ["empatia (s.f.)",
                      "não é sentir pelo outro, mas sentir com o outro, quando a gente lê o roteiro de outra vida. "
                      "é ser ator em outro palco. é com-preender. é não dizer ‘eu sei como você se sente’. "
                      "é quando a gente não diminui a dor do outro. é descer até o fundo do poço e fazer companhia "
                      "para quem não precisa. não é ser herói, é ser amigo.",
                      "é saber abraçar a alma."],
            "descricao": "Verbete em forma de cartão, com a palavra “empatia” em letras grandes sobre fundo amarelo-claro.",
        },
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "CRIMES DE ÓDIO POR ESTADO EM 2018",
                "Feminicídio foi único crime registrado em todas as unidades federativas (UFs), enquanto preconceito "
                "por origem aparece em apenas dois estados.",
                "UFs que registraram cada tipo de crime de ódio: gênero; raça; orientação sexual; religião; origem.",
                "FONTE: MAPA DO ÓDIO 2018.",
            ],
            "fonte": "Disponível em: http://www.generonumero.media. Acesso em: 24 jul. 2020.",
            "descricao": "Cinco mapas do Brasil lado a lado, um para cada tipo de crime de ódio; os estados que "
                         "registraram o crime aparecem em verde. O mapa de gênero está todo verde; o de origem tem só dois estados verdes.",
        },
    },
    "2020_regular": {
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "SOCORRO, BRASIL! Saiba mais sobre o problema de saúde que afeta mais de 1 em cada 20 pessoas, "
                "mas que continuamos ignorando!",
                "322 milhões de pessoas vivem com depressão em todo o mundo.",
                "Mais de 11,5 milhões de brasileiros têm depressão.",
                "O Brasil é o país mais depressivo da América Latina.",
                "Hoje a depressão é a doença mais incapacitante do mundo.",
                "Depressão é a 2ª causa de afastamento do trabalho no mundo.",
                "1 trilhão de dólares é o valor da perda econômica mundial gerada pelas consequências dos transtornos mentais.",
                "O número de mulheres afetadas pela depressão é 30% mais elevado que o dos homens.",
                "Todos os dados foram divulgados pela Organização Mundial da Saúde (OMS) em fevereiro de 2017.",
                "Se você precisa de ajuda, ligue para o Centro de Valorização da Vida (CVV): 188.",
            ],
            "fonte": "Disponível em: https://zenklub.com.br. Acesso em: 27 jul. 2020 (adaptado).",
            "descricao": "Infográfico sobre depressão: mapa do Brasil com um rosto triste no centro, "
                         "ícones de globo, coração, cédulas e pessoas ao lado de cada número.",
        },
    },
    "2021_reaplicacao": {
        "III": {"prefixo": ["A vida de uma médica entre seis hospitais e três filhos durante a pandemia"], "pular": 2},
        "IV": {
            "visual": True,
            "texto": [],
            "fonte": "BANKSY. Disponível em: www.banksy.co.uk. Acesso em: 22 jul. 2021.",
            "descricao": "Pintura em tons de cinza: um menino ajoelhado ergue um boneco de enfermeira com capa, "
                         "como um super-herói; ao lado, num cesto, bonecos de super-heróis conhecidos foram deixados de lado.",
        },
    },
    "2021_regular": {
        "I": {"fonte": "ESCÓSSIA, F. M. Invisíveis: uma etnografia sobre identidade, direitos e cidadania nas trajetórias "
                       "de brasileiros sem documento. Tese (Doutorado em História, Política e Bens Culturais). "
                       "Fundação Getúlio Vargas. Rio de Janeiro, 2019."},
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "A Lei Nº 9 534 de 1997 tornou o registro de nascimento gratuito no Brasil. Só que o problema persiste, "
                "mostrando que essa exclusão é complexa e não se explica apenas pela dificuldade financeira em pagar pelo "
                "registro, por exemplo.",
                "MAPA DA INVISIBILIDADE NO BRASIL – Estimativa do número de pessoas sem registro de nascimento: "
                "Norte 320 mil; Nordeste 828 mil; Centro-Oeste 243 mil; Sudeste 1,15 milhão; Sul 399 mil. "
                "Fonte: IBGE (Dados de 2015).",
            ],
            "descricao": "Abaixo do texto, mapa do Brasil desenhado à mão, dividido nas cinco regiões, com os números em círculos pretos.",
        },
        "IV": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["ONDE EXISTEM PESSOAS, NÓS ENXERGAMOS cidadãos.",
                      "DEFENSORAS E DEFENSORES PÚBLICOS PELO DIREITO À DOCUMENTAÇÃO PESSOAL."],
            "descricao": "Cartaz com o rosto de uma pessoa coberto em parte por uma impressão digital ampliada.",
        },
    },
    "2022_reaplicacao": {
        "I": {"prefixo": ["Fragmento do livro Geografia da Fome, de Josué de Castro, publicado em 1946"], "pular": 2},
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["QUEM TEM FOME TEM PRESSA"],
            "fonte": "Disponível em: https://atalmineira.com. Acesso em: 15 jun. 2022.",
            "descricao": "Cartaz em preto e branco com o desenho do rosto de um homem idoso (Herbert de Souza, o Betinho, "
                         "citado no Texto II) sobre a frase em letras grandes e o selo \"Ação da Cidadania\".",
        },
    },
    "2022_regular": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Povos tradicionais do Brasil",
                "Estados com a maior concentração de famílias",
                "Indígena: AM 43.264; MS 21.507; RR 15.316. Quilombola: BA 43.009; MA 39.316; PA 15.282. "
                "Cigano: BA 1.538; GO 643; MG 556. Extrativista: PA 11.826; AM 9.772; MA 7.190.",
                "Pescador: PA 40.123; MA 33.085; BA 30.920. Povos de terreiro: BA 1.883; PI 856; CE 603. "
                "Ribeirinho: PA 50.314; AM 16.507; BA 9.670.",
                "Fonte: Ministério Público Federal. Infográfico elaborado em: 25/10/2019.",
            ],
            "fonte": "Disponível em: https://g1.globo.com. Acesso em: 17 jun. 2022 (adaptado).",
            "descricao": "Infográfico com gráficos de barras horizontais, um para cada povo, com os três estados de maior número de famílias.",
        },
        "IV": {"prefixo": ["Carta da Amazônia 2021",
                           "Aos participantes da 26ª Conferência das Nações Unidas sobre Mudanças Climáticas (COP26)"],
               "pular": 1},
    },
    "2023_reaplicacao": {
        "II": {
            "visual": True,
            "texto": [],
            "fonte": "Disponível em: https://archtrends.com/arquitetura-hostil/. Acesso em: 19 de jul. 2023.",
            "descricao": "Foto sem texto: uma pessoa deitada no chão da calçada, coberta por um pano, ao lado de um banco "
                         "de praça com divisórias de metal que impedem que alguém se deite nele.",
        },
        "V": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "População em situação de rua no Brasil",
                "Números estimados ao longo dos últimos dez anos",
                "Gráfico de linha: 2012: 90 480; 2013: 96 246; 2014: 106 650; 2015: 123 104; 2016: 138 785; "
                "2017: 160 614; 2018: 184 749; 2019: 204 660; 2020: 214 451; 2021: 232 147; 2022: 281 472.",
                "Fonte: Instituto de Pesquisa Econômica Aplicada (Ipea)",
            ],
            "fonte": "Disponível em: https://g1.globo.com. Acesso em: 30 jun. 2023 (adaptado).",
        },
    },
    "2023_regular": {
        "I": {"prefixo": ["O trabalho de cuidado não remunerado e mal pago e a crise global da desigualdade"], "pular": 2},
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Média de horas dedicadas pelas pessoas de 14 anos ou mais de idade aos afazeres domésticos e/ou "
                "às tarefas de cuidado de pessoas, por sexo",
                "Tabela – Brasil - 2019. Horas semanais: Homens 11,0; Mulheres 21,4.",
                "Fonte: IBGE - Pnad contínua anual",
            ],
            "fonte": "Disponível em: https://agenciadenoticias.ibge.gov.br. Acesso em: 18 de jul. 2023 (adaptado).",
        },
        "IV": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Pesquisa FAPESP – Janeiro de 2021 | Ano 22, n. 299",
                "DESAFIOS DO CUIDADO",
                "Aumenta o número de pessoas que demandam serviços de assistência, obrigando os países a repensar "
                "seus sistemas de atenção; no Brasil, protagonismo continua familiar",
            ],
            "fonte": "Capa da revista Pesquisa. Disponível em: https://revistapesquisa.fapesp.br. Acesso em: 23 maio 2023 (adaptado).",
            "descricao": "Capa de revista com a ilustração de uma mulher adulta de mãos dadas com uma criança e com uma "
                         "mulher idosa de bengala, caminhando de costas. As outras chamadas da capa estão cobertas por faixas brancas.",
        },
    },
    "2024_reaplicacao": {
        "II": {
            "visual": True,
            "prefixo": [
                "Manifesto da Antropofagia Periférica",
                "A Periferia nos une pelo amor, pela dor e pela cor.",
                "Dos becos e vielas há de vir a voz que grita contra o silêncio que nos pune. Eis que surge das ladeiras "
                "um povo lindo e inteligente galopando contra o passado. A favor de um futuro limpo, para todos os brasileiros.",
                "A favor de um subúrbio que clama por arte e cultura, e universidade para a diversidade. Agogôs e tamborins "
                "acompanhados de violinos, só depois da aula.",
            ],
            "pular": 14,
            "descricao": "Ao lado do texto, cartaz com as palavras \"SEMANA DE ARTE MODERNA DA PERIFERIA\", "
                         "o desenho de uma árvore escura e a inscrição \"ANTROPOFAGIA PERIFÉRICA – S. PAULO 2007\".",
        },
        "III": {"visual": True,
                "descricao": "Entre os parágrafos, foto de um muro grafitado: uma figura vermelha envolta em ramos e "
                             "uma mulher de cabelos azuis, com símbolos femininos e flores."},
        "IV": {"prefixo": ["Nascida na periferia da Grande Belo Horizonte (BH), produtora completa 15 anos de história: "
                           "“Não queremos ser uma exceção”"], "pular": 3},
    },
    "2024_regular": {
        "I": {"visual": False},
        "III": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["CAPÍTULO OITO", "Quando não souberes para onde ir, olha para trás e saiba pelo menos de onde vens.",
                      "Provérbio africano"],
            "fonte": "PAULINO, R. Ainda a lamentar. In: GONÇALVES, A. M. Um defeito de cor: romance. "
                     "Rio de Janeiro: Record, 2024 (adaptado).",
            "descricao": "Obra de arte em forma de livro aberto: na página da esquerda, uma pequena escultura de figura "
                         "humana negra presa por fios a um feixe de gravetos; na da direita, o texto do provérbio.",
        },
        "IV": {"prefixo": ["História afro-brasileira nas escolas: professoras comentam avanços e dificuldades"], "pular": 2},
        "V": {
            "texto": [
                "Histórias para ninar gente grande",
                "G.R.E.S. Estação Primeira de Mangueira (samba-enredo de 2019)",
                "Brasil, meu nego / Deixa eu te contar / A história que a história não conta / O avesso do mesmo lugar / "
                "Na luta é que a gente se encontra / Brasil, meu dengo / A Mangueira chegou / Com versos que o livro apagou / "
                "Desde 1500 tem mais invasão do que descobrimento / Tem sangue retinto pisado / Atrás do herói emoldurado / "
                "Mulheres, tamoios, mulatos / Eu quero um país que não está no retrato / Brasil, o teu nome é Dandara / "
                "E a tua cara é de cariri / Não veio do céu / Nem das mãos de Isabel / "
                "A liberdade é um dragão no mar de Aracati / Salve os caboclos de julho / Quem foi de aço nos anos de chumbo / "
                "Brasil, chegou a vez / De ouvir as Marias, Mahins, Marielles, malês",
            ],
        },
        "VI": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["Alunos de escola municipal conhecem pontos do Rio que retratam relação com a África",
                      "Legenda: Alunos admiram grafite de Zumbi dos Palmares na Pedra do Sal. (Foto: Brenno Carvalho / O Globo)"],
            "fonte": "Disponível em: www.oglobo.com. Acesso em: 29 maio 2024 (adaptado).",
            "descricao": "Foto de estudantes de uniforme, de costas, sentados diante de um muro com grafite do rosto de Zumbi dos Palmares.",
        },
    },
    "2025_regular": {
        "II": {"visual": True,
               "descricao": "Abaixo do texto, dois pictogramas em placas azuis: à esquerda, o antigo, uma pessoa curvada "
                            "apoiada em uma bengala; à direita, o novo, uma pessoa de pé, ereta, com a inscrição \"60+\"."},
        "IV": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Um novo estereótipo: o “velho ativo”, saudável e com recursos pressiona o “velho inativo”, doente e pobre. "
                "Nem todos os idosos têm recursos à disposição para aderir a essa corrida.",
                "Idosos são os principais mantenedores dos lares",
                "65 A 74 ANOS: 34% contribuem para os gastos, mas não são os mantenedores principais; "
                "28% sustentam a casa sozinhos; 38% são a principal renda, mas contam com outras rendas.",
            ],
            "descricao": "O título e os números formam um gráfico de rosca (círculo dividido em três partes) "
                         "com \"65 A 74 ANOS\" no centro.",
        },
    },
    "2025_belem": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Mão de obra do agronegócio no 1º trimestre de 2025",
                "Posição na ocupação e categoria de emprego: Empregados c/ carteira 9 957 762; "
                "Empregados s/ carteira 4 172 688; Empregador 1 084 216; Conta própria 6 862 914; "
                "Familiar auxiliar 1 388 285; Autoconsumo 5 036 399.",
                "Níveis de instrução: Até o Fundamental completo 12 206 313; Médio 11 512 822; Superior 4 783 129.",
                "Gênero: Masculino 17 698 076; Feminino 10 804 188.",
            ],
            "descricao": "Tabela.",
        },
        "V": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": ["A força que movimenta a enxada é a mesma que impulsiona o País", "25 | MAIO DIA DO TRABALHADOR RURAL"],
            "fonte": "Disponível em: www.catendarr.com. Acesso em: 11 jul. 2025 (adaptado).",
            "descricao": "Cartaz com a foto de um homem idoso, de chapéu, trabalhando com uma enxada em uma plantação de milho; "
                         "ao fundo, outra pessoa trabalha na lavoura.",
        },
        "VII": {
            "visual": True,
            "texto": [
                "Epígrafe",
                "Este livro é uma homenagem aos trabalhadores, um adeus ao mundo do trabalho manual, "
                "que está lentamente desaparecendo. E também um tributo aos homens e às mulheres que continuam "
                "a trabalhar como trabalharam durante séculos.",
            ],
            "fonte": "SALGADO, S. Trabalhadores. São Paulo: Cia. das Letras, 1996.",
            "descricao": "Abaixo do texto, fotografia em preto e branco de trabalhadores cortando cana com facão.",
        },
    },
    "2025_reaplicacao": {
        "II": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Número de crianças e adolescentes em situação de trabalho infantil (em milhão de pessoas)",
                "Gráfico de barras: 2016: 2,112; 2017: 1,945; 2018: 1,905; 2019: 1,758; 2020 e 2021: sem dado "
                "(O IBGE interrompeu a coleta dessas estatísticas em 2020 e 2021 devido à pandemia); 2022: 1,881; 2023: 1,607.",
                "GÊNERO – dados de 2023: Meninos: 63,8%; Meninas: 36,2%.",
            ],
        },
        "III": {
            "texto": [
                "Sementes",
                "Se tem muita pressão / Não desenvolve a semente / É a mesma coisa com a gente / Que é pra ser gentil / "
                "Como flor é pra florir / Mas sem água, Sol e tempo / Que botão vai se abrir? / É muito triste, muito cedo / "
                "É muito covarde / Cortar infâncias pela metade / Pra ser um adulto, sem tumulto, não existe atalho.",
            ],
        },
        "IV": {
            "visual": True,
            "texto": [],
            "fonte": "Disponível em: www.trt24.jus.br. Acesso em: 11 jul. 2025.",
            "descricao": "Ilustração sem palavras: uma menina carrega na cabeça uma bacia cheia de pedras; "
                         "na parede atrás dela, sua sombra aparece brincando com uma bola.",
        },
        "V": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Relação entre trabalho infantil e pobreza",
                "Esquema em ciclo, com setas: Pobreza → Trabalho infantil → Evasão escolar ou baixo aproveitamento escolar "
                "→ Insuficiência ou falta de qualificação profissional → Acesso a trabalhos precarizados ou mal remunerados "
                "→ Pobreza.",
            ],
            "fonte": "Disponível em: www.gov.br/trabalho-e-emprego. Acesso em: 15 maio 2025 (adaptado).",
        },
        "VI": {
            "prefixo": ["Manifesto contra a redução da idade mínima para o trabalho"],
            "pular": 2,
        },
    },
    "2026_regular": {
        "3": {
            "visual": True,
            "transcrito_da_imagem": True,
            "texto": [
                "Porcentagem da população que utilizou exclusivamente o SUS, por UF, em 2024",
                "Mapa do Brasil com os estados coloridos por faixa (> 90%; 90%-80%; 80%-70%; 70%-60%; < 60%). "
                "Valores: RR 95%; AC 94%; MA 92%; AP 91%; TO 91%; RO 89%; PA 88%; PB 88%; PI 87%; AL 87%; BA 87%; "
                "SE 84%; CE 83%; PE 83%; AM 82%; RN 81%; MT 81%; SC 77%; RS 76%; MS 75%; GO 72%; PR 72%; MG 71%; "
                "DF 65%; ES 65%; RJ 65%; SP 59%.",
                "84% da população é exclusivamente usuária do SUS. A outra parte é beneficiária de plano de saúde "
                "e o utiliza ocasionalmente.",
            ],
            "descricao": "Os estados do Norte e do Nordeste têm as maiores porcentagens (acima de 80%); "
                         "os do Sudeste, Sul e Centro-Oeste, as menores, com São Paulo abaixo de 60%. "
                         "No canto, o logotipo do SUS – Sistema Único de Saúde.",
        },
        "4": {
            "visual": True,
            "descricao": "Abaixo do texto, infográfico \"5 razões para defender o SUS\": 1. Vacinação; "
                         "2. Transplantes; 3. Tratamentos; 4. Vigilância sanitária; 5. Vigilância epidemiológica.",
        },
        "5": {"visual": True, "descricao": "Abaixo do texto, foto dos pés de um bebê."},
    },
}

# Propostas já comparadas, texto a texto, com a imagem da página.
CONFERIDOS: set[str] = {
    "1998_regular", "1999_regular", "2000_regular", "2001_regular", "2002_regular", "2003_regular", "2004_regular", "2005_regular", "2006_regular", "2007_regular", "2008_regular", "2009_regular",
    "2010_regular", "2010_reaplicacao", "2011_regular", "2011_reaplicacao",
    "2012_regular", "2012_reaplicacao", "2013_regular", "2013_reaplicacao",
    "2014_regular", "2014_reaplicacao", "2015_regular", "2015_reaplicacao",
    "2016_regular", "2016_reaplicacao", "2017_regular", "2017_reaplicacao",
    "2018_regular", "2018_reaplicacao",
    "2019_regular", "2019_reaplicacao",
    "2020_regular", "2020_reaplicacao",
    "2021_regular", "2021_reaplicacao",
    "2022_regular", "2022_reaplicacao",
    "2023_regular", "2023_reaplicacao",
    "2024_regular", "2024_reaplicacao",
    "2025_regular", "2025_belem", "2025_reaplicacao", "2026_regular",
}
