#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 66 a 75."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
SOC, GEO, HIS, FIL = "Sociologia", "Geografia", "História", "Filosofia"
SOCC = "Sociologia: conceitos e temas (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
FORM = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
EST = "Características e transformações das estruturas produtivas"
HISC = "História: períodos e historiografia (complemento)"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"
REL = "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo"
AS = "https://plataformaassaad.com.br/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"

# URLs que apareceram nas buscas desta sessão (Plataforma Assaad, caderno azul do PPL 2022, dia 1)
for n in range(66, 76):
    novo(f"as{n}", f"Questão {n} do caderno azul do ENEM 2022 PPL (dia 1), resolução comentada (Plataforma Assaad)",
         AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", "comentario")


def fx(n):
    return (AS + f"questao-{n}-caderno-azul-do-enem-2022-ppl-dia-1/", GAB)


F = {
    "66": mc(
        "Cabeçalho do jornal **A Vóz da Raça** (São Paulo, 18 de março de 1933, ano I, nº 1), \"órgão oficial da **Frente Negra Brasileira**\". Abaixo do título: **\"O preconceito de côr no Brasil só nós os negros podemos sentir\"**. No canto, o lema \"Deus, Pátria, Raça e Família\".\n\nA pergunta: segundo a capa, qual era o objetivo da Frente Negra Brasileira?",
        "A frase em destaque denuncia o **preconceito de cor** vivido pelos negros. A Frente Negra Brasileira (1931) foi a maior organização negra do período e lutava contra o racismo, por educação e por emprego. O objetivo era **combater as discriminações**. Resposta **D**.",
        {"A": "O lema cita \"Deus\", mas não há proposta de restringir religiões.",
         "B": "Não há nada sobre padronizar manifestações.",
         "C": "A Frente Negra não era socialista; o jornal não trata disso.",
         "E": "O lema \"Deus, Pátria, Raça e Família\" lembra o integralismo da época, e de fato parte da Frente tinha simpatia por essas ideias, mas a capa apresenta como objetivo a denúncia do preconceito, não a propaganda de um regime totalitário."},
        "Em capas de jornal, leia o **subtítulo** ou a frase em destaque: costuma resumir a missão do veículo.",
        [rec("as66", "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Frente Negra Brasileira e o jornal A Vóz da Raça (1933)"),
         cl(HIS, HISC, "Era Vargas", "Imprensa negra e luta contra o preconceito de cor")],
        "**Objetivo:** identificar o papel de um meio de comunicação na organização de um movimento social.\n\n**O que facilita:** a frase sobre o preconceito de cor está em destaque.\n\n**O que dificulta:** quase nada; E pode atrair quem conhece a proximidade da Frente com o integralismo. Foi uma das questões mais fáceis da prova (faixa \"para não zerar\").\n\n**Dados do INEP:** habilidade H21 (identificar o papel dos meios de comunicação na construção da vida social); cerca de 428 pontos.",
        "Apresente a imprensa negra paulista (O Clarim d'Alvorada, A Vóz da Raça) e peça que os alunos comparem as pautas de 1930 com as do movimento negro atual (cotas, combate à violência policial).",
        "A Frente Negra Brasileira foi registrada como partido em 1936 e fechada pelo Estado Novo em 1937; sua história é lembrada no Dia da Consciência Negra, feriado nacional desde 2024.",
        recp("as66"), fx(66)),
    "67": mc(
        "Reportagem da BBC: perto de Poções, no Semiárido baiano, uma **mancha verde** contrasta com pastos e solos nus. O engenheiro aposentado Nelson Araújo Filho conta que o solo, usado por anos com milho, aipim e depois pasto, estava **compactado e quase virando deserto** (problema que atinge cerca de 13% do Semiárido). Há três anos ele implantou um **sistema agroflorestal** em 1,8 hectare, técnica que **imita o funcionamento dos ecossistemas originais** da região.\n\nA pergunta: o que essa iniciativa promove?",
        "O sistema agroflorestal combina cultivos com árvores e plantas nativas (cactos e árvores da Caatinga, umbuzeiro), imitando o ambiente original. Assim, o solo que estava esgotado volta a produzir e a vegetação volta: é a **recuperação de um bioma degradado**. Resposta **C**.",
        {"A": "O sistema **restabelece** o equilíbrio ecológico, não o inverte.",
         "B": "O texto não fala em cultivos orgânicos já existentes a preservar; fala de recuperar uma área degradada.",
         "D": "Agrofloresta usa manejo manual e diversidade de plantas, não mecanização.",
         "E": "Lavouras itinerantes (derrubar, queimar, plantar e mudar de lugar) são o contrário do que se faz: a recuperação de uma mesma área."},
        "Ligue \"solo esgotado\" + \"técnica que imita o ecossistema original\" a **recuperação ambiental**.",
        [rec("as67", "correta", "Plataforma Assaad")],
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Sistema agroflorestal contra a desertificação na Caatinga"),
         cl(GEO, EST, "Produção e transformação dos espaços agrários", "Agrofloresta e recuperação de solos")],
        "**Objetivo:** relacionar uma técnica agrícola a impactos socioambientais positivos.\n\n**O que facilita:** o contraste entre a \"mancha verde\" e o solo nu.\n\n**O que dificulta:** quase nada; E usa um termo técnico (itinerante) que confunde.\n\n**Dados do INEP:** habilidade H28 (relacionar o uso das tecnologias com os impactos socioambientais em diferentes contextos histórico-geográficos); facílima (cerca de 522 pontos).",
        "Em parceria com Biologia, compare a foto de uma monocultura com a de uma agrofloresta e liste as diferenças (sombra, diversidade, cobertura do solo). Se possível, visite uma horta escolar ou comunitária.",
        "Iniciativas de agrofloresta e de restauração da Caatinga crescem no Semiárido, e a ONU declarou 2021-2030 a Década da Restauração de Ecossistemas.",
        recp("as67"), fx(67)),
    "68": mc(
        "Texto sobre memória: o **testemunho nunca é um relato exato**; ao contar o passado, a pessoa faz uma **reelaboração** em que memórias negativas podem ser **esquecidas**, de forma consciente ou não. Às vezes, para seguir em frente, é preciso esquecer.\n\nA pergunta: que aspecto da produção da memória o texto ressalta?",
        "Se lembramos de umas coisas e esquecemos outras, a memória **seleciona**. O texto destaca a **seletividade das lembranças**. Resposta **C**.",
        {"A": "O texto fala de reelaboração e esquecimento, não de intuição.",
         "B": "A memória é reelaborada **a partir** do presente e do contexto de quem lembra; o texto não a separa do contexto.",
         "D": "Se cada um reelabora e esquece coisas diferentes, os relatos **não** são uniformes.",
         "E": "O texto trata do testemunho de um sujeito, não do compartilhamento de vivências."},
        "Palavras-chave: \"reelaboração\" + \"esquecidas\" → a memória **escolhe** o que guarda: seletividade.",
        [rec("as68", "correta", "Plataforma Assaad")],
        [cl(HIS, HISC, "Historiografia e fontes históricas", "Memória, testemunho e esquecimento"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Seletividade da memória como fonte histórica")],
        "**Objetivo:** analisar a produção da memória pelas pessoas e sociedades.\n\n**O que facilita:** a ideia de esquecimento está explícita.\n\n**O que dificulta:** pouca coisa; B pode confundir quem não lê com atenção.\n\n**Dados do INEP:** habilidade H2 (analisar a produção da memória pelas sociedades humanas); fácil (cerca de 527 pontos).",
        "Peça que dois alunos contem, separadamente, um acontecimento que viveram juntos (uma excursão, um jogo). Compare os relatos e discuta o que cada um lembrou e esqueceu. Relacione com o uso de entrevistas na história oral.",
        "Projetos de história oral e de preservação de testemunhos, como os de sobreviventes de tragédias e de vítimas da ditadura, lidam diretamente com a seletividade da memória.",
        recp("as68"), fx(68)),
    "69": mc(
        "Trecho de Antonio Candido (*Os parceiros do Rio Bonito*): o equilíbrio ecológico e social do **caipira** dependia de condições primitivas do meio: terra virgem fácil de trabalhar, muita caça, pesca e coleta, pouca gente. Quando um lugar se esgotava (para seus recursos técnicos precários), ele resolvia a situação pela **mobilidade**: mudava-se, e isso **recriava o meio** e garantia o equilíbrio.\n\nA pergunta: que relação a construção desse sujeito histórico problematiza?",
        "O caipira planta num lugar até a terra cansar e então muda para outra área virgem: são **cultivos itinerantes**. Esse modo de vida só funciona enquanto houver **riquezas naturais disponíveis** (terra nova, caça, pesca). A relação problematizada é entre os dois. Resposta **C**.",
        {"A": "O texto não fala de mercado local; o caipira vivia de subsistência.",
         "B": "Direitos sociais não aparecem no texto.",
         "D": "O cercamento das terras pelo latifúndio aparece em outras partes do livro, mas não neste trecho, que trata do equilíbrio pela mobilidade.",
         "E": "Competitividade e agroindústria moderna não são tratadas."},
        "Troque as palavras do autor por termos técnicos: \"mobilidade\" na agricultura = **cultivo itinerante**; \"terra virgem, caça abundante\" = **disponibilidade de recursos naturais**.",
        [rec("as69", "correta", "Plataforma Assaad")],
        [cl(GEO, AMB, REL, "Antonio Candido: o caipira, a mobilidade e os recursos naturais"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Modo de vida caipira e agricultura itinerante")],
        "**Objetivo:** identificar a relação entre ocupação do meio e modo de vida tradicional.\n\n**O que facilita:** as palavras \"mobilidade\" e \"terra virgem\".\n\n**O que dificulta:** o texto não usa a expressão \"itinerante\"; D atrai quem conhece o resto do livro, que trata da expulsão do caipira. Foi uma questão muito difícil.\n\n**Dados do INEP:** habilidade H26 (identificar em fontes diversas o processo de ocupação dos meios físicos e as relações da vida humana com a paisagem); dificílima (cerca de 718 pontos).",
        "Discuta o que acontece com esse modo de vida quando as terras livres acabam (cercas, latifúndio, crescimento da população). Em parceria com Literatura, leia um trecho de \"Jeca Tatu\", de Monteiro Lobato, e compare a visão de Lobato com a de Candido.",
        "Comunidades tradicionais que dependem do acesso à terra e à água, como caiçaras, ribeirinhos e quilombolas, continuam em disputa com a expansão de fazendas, condomínios e obras.",
        recp("as69"), fx(69)),
    "70": mc(
        "Trecho de Bertha Becker (*Geopolítica da Amazônia*): as tecnologias avançadas estão nos centros de poder, e as **reservas naturais** estão nos países periféricos ou em áreas sem regulação jurídica: \"esta é a base da disputa\". Há três grandes **\"eldorados naturais\"**: a **Antártida** (dividida entre as potências), os **fundos marinhos** (sem regulação) e a **Amazônia** (sob soberania de Estados, entre eles o Brasil).\n\nA pergunta: que problema geopolítico está em pauta?",
        "Os três eldorados mostram a mesma questão: **quem controla e como se administra** um território rico em recursos. Na Antártida, há divisão entre potências; nos fundos marinhos, falta regulação; na Amazônia, há soberania nacional sob pressão. O problema é a **gestão e o controle de territórios**. Resposta **A**.",
        {"B": "As fronteiras da Amazônia já estão definidas; o problema não é traçar limites.",
         "C": "Acordos militares não são mencionados.",
         "D": "O texto não trata de assentamentos populacionais.",
         "E": "Blocos econômicos não são mencionados."},
        "\"Disputa\" por recursos + \"soberania\" + áreas \"não regulamentadas\" = problema de **controle do território**.",
        [rec("as70", "correta", "Plataforma Assaad")],
        [cl(GEO, FORM, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Bertha Becker: Antártida, fundos marinhos e Amazônia como eldorados naturais"),
         cl(GEO, AMB, REL, "Disputa geopolítica por recursos naturais")],
        "**Objetivo:** identificar relações de poder entre nações na disputa por recursos naturais.\n\n**O que facilita:** a palavra \"disputa\" e os três exemplos de territórios.\n\n**O que dificulta:** quase nada; B atrai pela palavra \"juridicamente\".\n\n**Dados do INEP:** habilidade H7 (identificar os significados histórico-geográficos das relações de poder entre as nações); facílima (cerca de 506 pontos).",
        "Mostre no mapa a Antártida (Tratado da Antártida), as áreas marinhas internacionais e a Pan-Amazônia. Peça que os alunos discutam, em grupos, quem decide sobre cada uma.",
        "A ONU aprovou em 2023 o Tratado do Alto-Mar para proteger a biodiversidade em águas internacionais, e a mineração em fundos marinhos está em debate na Autoridade Internacional dos Fundos Marinhos.",
        recp("as70"), fx(70)),
    "71": mc(
        "Foto de um **acampamento do Movimento dos Trabalhadores Sem-Teto (MTST)** em São Bernardo do Campo (SP), em 2017: uma grande área com barracas de lona.\n\nA pergunta: considerando os direitos constitucionais, que medidas governamentais a estratégia do movimento cobra?",
        "O MTST ocupa terrenos vazios para pressionar o poder público a cumprir o **direito à moradia**, previsto no artigo 6º da Constituição, e a função social da propriedade. A estratégia cobra o **acesso a moradias adequadas**. Resposta **B**.",
        {"A": "O movimento não trata de emigração (saída de pessoas do país).",
         "C": "A Constituição garante a propriedade, desde que cumpra sua função social; o movimento pede moradia, não o fim da propriedade privada.",
         "D": "O foco é moradia, não lazer.",
         "E": "A verticalização (construção de prédios) não é o alvo; muitas vezes a moradia popular é feita em prédios."},
        "Movimento \"sem-teto\" → direito à **moradia**, garantido na Constituição de 1988 (art. 6º).",
        [rec("as71", "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Movimentos sociais", "Ocupações do MTST e o direito à moradia"),
         cl(GEO, FORM, "Vida urbana", "Déficit habitacional e função social da propriedade")],
        "**Objetivo:** identificar estratégias de movimentos sociais urbanos e os direitos que elas reivindicam.\n\n**O que facilita:** o nome do movimento.\n\n**O que dificulta:** quase nada; C atrai quem vê ocupações como ataque à propriedade.\n\n**Dados do INEP:** habilidade H25 (identificar estratégias que promovam formas de inclusão social); facílima (cerca de 520 pontos).",
        "Leia com a turma o artigo 6º e o artigo 182 da Constituição (função social da propriedade urbana). Pesquise o déficit habitacional da cidade (Fundação João Pinheiro) e o número de imóveis vazios.",
        "O programa Minha Casa, Minha Vida foi retomado em 2023 com faixas para famílias de baixa renda, e o déficit habitacional brasileiro segue na casa de milhões de moradias.",
        recp("as71"), fx(71)),
    "72": mc(
        "Texto de Chiara Frugoni: **São Nicolau**, bispo de Mira no século IV, ficou conhecido como protetor das crianças. Na Idade Média, no dia 6 de dezembro, em Flandres, na Lorena e nos Países Baixos, um menino fantasiado de bispo levava presentes às crianças. O nome holandês **Sinter Klaas** foi levado à América pelos imigrantes e virou **Santa Claus**. O Papai Noel é o que restou de São Nicolau antes da **transformação feita pela publicidade**, que o vestiu de calças vermelhas.\n\nA pergunta: que tipos de elemento são mobilizados na produção dessa tradição?",
        "A tradição tem uma parte **histórica** (o bispo do século IV, as festas medievais, a imigração) e uma parte **midiática** (a publicidade que criou a imagem atual do Papai Noel). Resposta **B**.",
        {"A": "Não há obra literária nem discussão ética no texto.",
         "C": "Nada de botânica; e a tradição tem origem localizada, não universal.",
         "D": "Ciência e astrologia não aparecem.",
         "E": "Não há elementos astronômicos; a data é a de um santo, não de um fenômeno do céu."},
        "Divida o texto em duas partes: **passado** (bispo, Idade Média, imigrantes) e **hoje** (publicidade). Cada parte corresponde a um tipo de elemento.",
        [rec("as72", "correta", "Plataforma Assaad")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "De São Nicolau ao Papai Noel: tradição e publicidade"),
         cl(HIS, HISC, "Idade Média", "Festas medievais e circulação de tradições pela imigração")],
        "**Objetivo:** analisar a produção de uma tradição cultural ao longo do tempo.\n\n**O que facilita:** o texto cita explicitamente a publicidade.\n\n**O que dificulta:** quase nada; as outras alternativas trazem elementos ausentes do texto.\n\n**Dados do INEP:** habilidade H2 (analisar a produção da memória pelas sociedades humanas); facílima (cerca de 519 pontos).",
        "Mostre imagens de São Nicolau como bispo e propagandas do Papai Noel do século XX. Peça que os alunos identifiquem o que mudou e discutam o papel da publicidade nas festas.",
        "O Natal movimenta o comércio brasileiro, e personagens como o Papai Noel continuam sendo usados em campanhas publicitárias, inclusive em adaptações ao clima tropical.",
        recp("as72"), fx(72)),
    "73": mc(
        "Letra de \"Admirável chip novo\", de Pitty, inspirada em *Admirável mundo novo*, de Aldous Huxley. O eu lírico descobre que é um robô (\"Pane no sistema / alguém me desconfigurou\"; \"Nada é orgânico, é tudo programado\"). Achava que tinha se libertado, mas \"lá vêm eles novamente\" para **reinstalar o sistema**, com ordens: \"Pense, fale, compre, beba / Leia, vote, não se esqueça / Use, seja, ouça, diga\", e o refrão **\"Não, senhor, sim, senhor\"**.\n\nA pergunta: que modelo de sociedade distópica a letra critica?",
        "O eu lírico é uma máquina **programada** por outros, que recebe ordens para tudo (pensar, comprar, votar) e só responde \"sim, senhor\". A sociedade criticada é de **dependência tecnológica e ausência de autonomia individual**. Resposta **A**.",
        {"B": "Não há referência à pobreza nem ao Estado como aparato.",
         "C": "\"Vote\" aparece na lista de ordens, mas a canção não fala de corrupção.",
         "D": "Não há tema ambiental.",
         "E": "\"Compre\" e \"gaste\" aparecem, mas o consumo é só uma das ordens; o centro é a falta de autonomia de quem é programado para tudo."},
        "Nas distopias (Huxley, Orwell), o tema central costuma ser o **controle** sobre as pessoas. Procure quem dá as ordens e quem obedece.",
        [rec("as73", "correta", "Plataforma Assaad")],
        [cl(FIL, FILC, "Ética e moral", "Distopia e falta de autonomia em Admirável chip novo"),
         cl(SOC, SOCC, "Ciência, tecnologia e sociedade", "Controle tecnológico e indivíduo programado")],
        "**Objetivo:** selecionar argumentos sobre as modificações impostas pelas tecnologias à vida social.\n\n**O que facilita:** as imagens de robô, sistema e programação.\n\n**O que dificulta:** E atrai porque a lista inclui \"compre\" e \"gaste\".\n\n**Dados do INEP:** habilidade H20 (selecionar argumentos favoráveis ou contrários às modificações impostas pelas novas tecnologias à vida social e ao mundo do trabalho); fácil (cerca de 544 pontos).",
        "Ouça a canção com a turma e leia um resumo de *Admirável mundo novo*. Peça que os alunos comparem os imperativos da letra com notificações que recebem dos aplicativos todos os dias.",
        "O debate sobre algoritmos que influenciam o que compramos, vemos e em quem votamos aproxima a canção de 2003 das discussões atuais sobre redes sociais e inteligência artificial.",
        recp("as73"), fx(73)),
    "74": mc(
        "Trecho de Marilena Chaui (*Simulacro e poder*): uma rede de TV brasileira conseguiu, com exclusividade, entrevistar o presidente da Líbia, **Kadafi**, logo após o bombardeio de sua casa pelos EUA, em 1986. As perguntas foram: \"**O que o senhor sentiu** quando percebeu o bombardeio? [...] quando viu sua família ameaçada?\". **Nenhuma** pergunta sobre o significado político e geopolítico do ataque, nem que permitisse **furar o bloqueio de informações** das agências de notícias dos EUA.\n\nA pergunta: que crítica o texto faz à imprensa brasileira?",
        "Ao fazer só perguntas sobre **sentimentos**, a TV parece neutra e próxima do entrevistado, mas na prática deixa de lado a versão política dos fatos e mantém o enquadramento das agências americanas. A emissora **dissimula a parcialidade** do conteúdo. Resposta **B**.",
        {"A": "É o contrário: a imprensa **não** problematizou os acontecimentos; evitou perguntas políticas.",
         "C": "A imprensa não **defendeu abertamente** um lado; a crítica é justamente que a parcialidade ficou escondida.",
         "D": "As perguntas não julgaram o discurso de Kadafi.",
         "E": "A Guerra Fria (lógica bipolar) não foi explorada na entrevista; nenhuma questão geopolítica foi feita."},
        "Quando a crítica diz que a mídia trocou o **político** pelo **emocional**, pense em como isso esconde um ponto de vista: parcialidade disfarçada.",
        [rec("as74", "correta", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Indústria cultural e meios de comunicação", "Chaui: a entrevista com Kadafi e a parcialidade disfarçada"),
         cl(FIL, FILC, "Filosofia contemporânea", "Crítica à mídia e ideologia")],
        "**Objetivo:** identificar o papel dos meios de comunicação na construção da visão dos fatos.\n\n**O que facilita:** a lista de perguntas sobre sentimentos.\n\n**O que dificulta:** C atrai quem entende \"parcialidade\" como defesa explícita; é preciso perceber a ideia de **dissimular**.\n\n**Dados do INEP:** habilidade H21 (identificar o papel dos meios de comunicação na construção da vida social); dificuldade mediana (cerca de 613 pontos).",
        "Escolha uma entrevista recente com uma autoridade e peça que os alunos classifiquem as perguntas em \"emocionais\", \"informativas\" e \"políticas\". Discuta o que cada tipo revela ou esconde.",
        "Coberturas de guerras recentes, como na Ucrânia e em Gaza, reacendem o debate sobre o uso de fontes de um só lado e sobre o enquadramento emocional das notícias.",
        recp("as74"), fx(74)),
    "75": mc(
        "Imagem do **símbolo da ONU**: um mapa-múndi circular visto **a partir do Polo Norte** (projeção azimutal), com linhas de latitude e longitude, cercado por ramos de oliveira.\n\nA pergunta: por que há intencionalidade geopolítica no símbolo?",
        "Na projeção usada, o **Polo Norte fica no centro**, e os países do hemisfério norte (Estados Unidos, Europa, Rússia, China) aparecem no meio do mapa e com menos deformação. Os continentes do sul ficam nas bordas, esticados. A imagem **centraliza a posição dos países do norte**. Resposta **B**.",
        {"A": "O mapa não inverte os países (não coloca o sul em cima); ele os organiza em torno do Polo Norte.",
         "C": "Nas bordas da projeção azimutal, as áreas do sul aparecem **esticadas e deformadas**, não reduzidas.",
         "D": "América do Sul, África e Oceania aparecem no símbolo, na borda; só a Antártida fica de fora, o que não explica a intencionalidade geopolítica.",
         "E": "A continuidade entre as terras não é o que dá sentido político à imagem; o que importa é quem fica no centro."},
        "Em mapas, pergunte sempre: **quem está no centro?** O centro dá destaque e menor deformação; as bordas ficam distorcidas.",
        [rec("as75", "correta", "Plataforma Assaad")],
        [cl(GEO, "Representação espacial", "Projeções cartográficas", "Projeção azimutal polar no símbolo da ONU"),
         cl(GEO, FORM, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Visão de mundo centrada no norte")],
        "**Objetivo:** interpretar a intencionalidade de uma representação cartográfica.\n\n**O que facilita:** o Polo Norte no centro é visível.\n\n**O que dificulta:** é preciso reconhecer a projeção azimutal e associá-la a uma escolha política; C e D usam ideias sobre deformação e omissão que parecem plausíveis. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H6 (interpretar diferentes representações gráficas e cartográficas dos espaços geográficos); dificílima (cerca de 763 pontos).",
        "Mostre o símbolo da ONU, a projeção de Mercator e o mapa \"invertido\" de Joaquín Torres García (\"Nuestro norte es el sur\"). Peça que os alunos discutam como cada mapa muda a percepção de importância dos países.",
        "Países do Sul global, como o Brasil, defendem há anos a reforma do Conselho de Segurança da ONU, cujos membros permanentes são, em sua maioria, potências do hemisfério norte.",
        recp("as75"), fx(75)),
}

salvar(PROVA, F)
