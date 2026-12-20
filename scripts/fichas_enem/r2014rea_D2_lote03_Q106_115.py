#!/usr/bin/env python3
"""ENEM 2014, 2ª aplicação, 2º dia (caderno 6): fichas das questões 106 a 115 (Linguagens)."""
from base import cl, mc, salvar
from r2014rea_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

AS = "https://plataformaassaad.com.br/?p="
AG = "https://projetoagathaedu.com.br/resolucao-questoes-enem/"

# Links vistos nos resultados de busca desta sessão (WebSearch, 20/12/2026). Chaves em texto.
registrar("106", "futebol-de-rua-pelada-e-o-futebol-de-campinho-de-terreno-baldio-mas-existe-um-tipo-de-futebol/", AS + "27782",
          AG + "linguagens/narracao-e-descricao/12-enem-ppl-2014-nesse-trecho-de-cronica-o-autor-estabelece-a-seguinte-relacao-entre-o-futebol-de-rua-e-o-futebol.php")
registrar("107", "o-termo-foco-equivale-ao-ponto-de-concentracao-ator-o-nivel-de-concentracao-e-determinado-pelo/", AS + "27784",
          AG + "artes/teatro/12-enem-ppl-2014-o-termo-foco-equivale-ao-ponto-de-concentracao-do-ator-o-nivel-de-concentracao-e-determinado.php")
# 108: o título da página do Descomplica diz "Questão 107", mas o endereço e o texto são os desta questão (letra A).
registrar("108", "o-jornal-commercio-deu-um-brado-esta-semana-contra-casas-que-vendem-drogas-para-curar-gente/", AS + "27786",
          AG + "literatura/realismo-e-o-naturalismo/06-enem-ppl-2014-o-jornal-do-commercio-deu-um-brado-esta-semana-contra-as-casas-que-vendem-drogas-para-curar-a.php")
registrar("109", "maes-triste-mas-verdadeira-constatacao-de-jairo-marques-colunista-que-tem-um-talento-raro/", AS + "27788")
registrar("110", "deus-pode-julgar-soldado-da-guerra-favor-da-justica-igualdade-por-aqui-e-coisa-ficticia-voce/", AS + "27790")
registrar("111", "leitura-nos-tempos-e-book-nao-e-nas-bibliotecas-e-livrarias-que-se-encerra-o-conhecimento/", AS + "27815")
registrar("112", "evocacao-recife-vida-nao-chegava-pelos-jornais-nem-pelos-livros-vinha-da-boca-povo-na/", AS + "27816",
          AG + "literatura/modernismo-2/01-enem-ppl-2014-segundo-o-poema-de-manuel-bandeira-as-variacoes-linguisticas-originarias-das-classes.php")
registrar("113", "miss-universo-pessoas-racistas-devem-procurar-ajuda-sao-paulo-leila-lopes-de-25-anos-nao/", AS + "27818")
registrar("114", "cena-o-canivete-voou-e-o-negro-comprado-na-cadeia-estatelou-de-costas-e-bateu-coa-cabeca-na-pedra/", AS + "27822")
registrar("115", "se-observarmos-o-maxixe-brasileiro-beguine-da-martinica-o-danzon-de-santiago-de-cuba-e-o-ragtime/", AS + "27826")

LP, EF, ART = POR, "Educação Física", "Artes"
TXT = "Estudo do texto"
LIT = "Estudo do texto literário"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
DIG = "Estudo dos gêneros digitais"
COR = "Estudo das práticas corporais"
ARTE = "Produção e recepção de textos artísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
GRA = "Gramática da língua portuguesa (complemento)"
CTX = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
       "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
COES = ("uso dos recursos linguísticos em processo de coesão textual: elementos de articulação das sequências dos "
        "textos ou à construção da micro estrutura do texto")
ESFERAS = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"

F = {
    "106": mc(
        "Crônica de Luis Fernando Verissimo, \"Futebol de rua\": o futebol de rua é ainda mais simples que a pelada. O autor imagina suas \"regras\": o campo vai do fio da calçada ao quarteirão inteiro; o jogo dura \"até a mãe chamar ou escurecer\"; cada time tem \"de um a setenta\" jogadores; \"não tem juiz\"; intervalo para descanso, \"você deve estar brincando\".\n\nA pergunta: que relação o autor estabelece entre o futebol de rua e o futebol oficial?",
        "As \"regras\" inventadas mostram que, no futebol de rua, **quem joga decide** o campo, a duração e o número de jogadores conforme o lugar e o momento. O humor valoriza essa liberdade: as pessoas são **autoras** da própria prática de esporte e lazer. Resposta **C**.",
        {"A": "O texto compara as duas práticas e mostra semelhanças (há campo, times, duração); não diz que não há similaridade.",
         "B": "Apesar das condições simples, o texto mostra pessoas envolvidas e se divertindo.",
         "D": "O tom é de carinho; a comparação com o Maracanã é brincadeira, não desvalorização.",
         "E": "O texto não fala em desonestidade; as regras existem, só que são combinadas pelos jogadores."},
        "Quem define as regras do futebol de rua? O tom da crônica é de crítica ou de carinho?",
        recs("106"),
        [cl(EF, COR, "possibilidades de vivência crítica e emancipada do lazer", "Futebol de rua: regras criadas pelos jogadores"),
         cl(LP, LIT, "representação literária: natureza, função, organização e estrutura do texto literário", "Crônica humorística de Verissimo")],
        prof("106",
             "reconhecer na crônica a valorização do futebol de rua como prática criada pelos próprios jogadores.",
             "o humor das \"regras\" deixa claro que quem joga as inventa.",
             "D atrai quem lê a comparação com a pelada e o Maracanã ao pé da letra."),
        "Peça que a turma escreva as \"regras\" de uma brincadeira de rua do seu bairro, no mesmo estilo humorístico de Verissimo.",
        "Pesquisas sobre lazer infantil apontam a redução das brincadeiras de rua nas grandes cidades, por falta de espaço e por insegurança.",
        recsp("106"),
        fontes("106")),
    "107": mc(
        "Texto de Ingrid Koudela (*Jogos teatrais*): o **Foco** é o ponto de concentração do ator. No jogo teatral **Cabo de Guerra**, o Foco é dar realidade à **corda imaginária**. Quando a concentração é plena, a dupla sai do jogo \"sem fôlego, com dor nos músculos do braço\", com toda evidência de ter realmente jogado. \"A plateia observa em função do Foco.\"\n\nA pergunta: segundo a autora, o uso do foco permite o quê?",
        "A corda não existe, mas a concentração dos atores é tão grande que a **plateia passa a \"ver\" a corda** e a disputa. O envolvimento dos atores produz na plateia imagens e situações que **ativam o imaginário** e o conhecimento de mundo do espectador. Resposta **B**.",
        {"A": "A corda não se torna concreta; ela continua imaginária, e a cena não é um truque de mágica.",
         "C": "O cansaço dos atores é consequência da concentração, não o objetivo do foco.",
         "D": "O foco é concentrar a atenção num único ponto, não em múltiplas ações ao mesmo tempo.",
         "E": "O texto não diz que o foco impõe uma única leitura ao espectador."},
        "A corda existe de verdade? Então, o que faz a plateia acreditar que há uma corda no palco?",
        recs("107"),
        [cl(ART, ARTE, "Teatro", "Jogos teatrais e o conceito de Foco"),
         cl(ART, ARTE, "Conteúdos estruturantes das linguagens artísticas", "Ator, objeto imaginário e plateia")],
        prof("107",
             "compreender o conceito de Foco nos jogos teatrais e seu efeito sobre a plateia.",
             "a frase final, \"a plateia observa em função do Foco\", aponta para o efeito sobre o espectador.",
             "C atrai porque o texto descreve o cansaço dos atores, mas isso é consequência e não finalidade."),
        "Faça o jogo do Cabo de Guerra com uma corda imaginária: duas duplas jogam e a turma descreve o que \"viu\".",
        "Os jogos teatrais, sistematizados por Viola Spolin e difundidos no Brasil por Ingrid Koudela, são usados em aulas de teatro nas escolas.",
        recsp("107"),
        fontes("107")),
    "108": mc(
        "Crônica de Machado de Assis: o *Jornal do Commercio* protestou contra as casas que vendem remédios, por causa de envenenamentos. O cronista diz que os envenenamentos vêm de **engano de quem manipula os remédios**; \"um pouco mais de cuidado, um pouco menos de distração ou de ignorância, evitarão males futuros\". Em seguida, com ironia, compara as pessoas a cobaias (\"o homem é em si mesmo um laboratório\") e pergunta que fundamento jurídico impediria alguém de vender drogas perigosas: \"se não matarem, nem curarem, é um acidente e um bom acidente, porque a vida fica\".\n\nA pergunta: o fragmento mostra que o escritor avalia o quê?",
        "O cronista aponta a causa dos envenenamentos: **erro, distração e ignorância de quem manipula os remédios**. A defesa das boticas que vem depois é **irônica**: ao comparar pessoas a animais de laboratório e chamar de \"bom acidente\" o remédio que não cura, Machado mostra o absurdo dessa manipulação descuidada. Ele avalia a **manipulação inconsequente dos remédios**. Resposta **A**.",
        {"B": "O uso de animais aparece como comparação irônica, não como tema avaliado.",
         "C": "A falta de eficácia aparece no fim, mas como parte da ironia; o problema central é a manipulação descuidada.",
         "D": "O texto não fala de um hábito coletivo de experimentar drogas.",
         "E": "A pergunta sobre o \"fundamento jurídico\" é irônica; o cronista não defende de verdade a falta de normas."},
        "Qual é a causa dos envenenamentos, segundo o cronista? A defesa das boticas que vem depois é sincera ou irônica?",
        recs("108"),
        [cl(LP, LIT, "produção literária e processo social", "Crônica de Machado de Assis e o Rio do século XIX"),
         cl(LP, ARG, "formas de apresentação de diferentes pontos de vista", "Ironia machadiana")],
        prof("108",
             "identificar o alvo da crítica irônica de Machado de Assis na crônica sobre as boticas.",
             "a frase \"são produzidos por engano das pessoas que manipulam os remédios\" indica o problema.",
             "a ironia exige perceber que a defesa das boticas é fingida; quem a lê como sincera marca E ou C."),
        "Peça que a turma marque no texto as frases irônicas e reescreva uma delas dizendo diretamente o que o cronista pensa.",
        "No Brasil, a manipulação de medicamentos é regulada pela Anvisa, e as farmácias de manipulação precisam ter farmacêutico responsável.",
        recsp("108"),
        fontes("108")),
    "109": mc(
        "Texto \"Mães\", publicado no Painel do Leitor da *Folha de S.Paulo*: a leitora Leonor Souza comenta a coluna \"E a mãe ficou velhinha\", de Jairo Marques, publicada no dia anterior. Ela chama a constatação do colunista de \"triste, mas verdadeira\" e diz que ele tem \"um talento raro\". Depois, descreve as atitudes de quem percebe que a mãe envelheceu.\n\nA pergunta: considerando o gênero, qual é a função do texto?",
        "O texto é uma **carta do leitor**: um leitor comenta uma matéria publicada antes no mesmo jornal (\"Cotidiano, ontem\"). Ela **avalia** a coluna (\"triste, mas verdadeira\", \"talento raro\") e acrescenta sua opinião. A função é **avaliar matéria publicada em edição anterior**. Resposta **D**.",
        {"A": "O texto não ensina cuidados com as mães; descreve atitudes dos filhos.",
         "B": "A leitora não propõe um modelo de conduta a ser seguido.",
         "C": "O texto não informa sobre idosos; comenta uma coluna.",
         "E": "A coluna já foi publicada (\"ontem\"); o texto não a apresenta como novidade."},
        "Onde o texto foi publicado (\"Painel do Leitor\")? Quem escreveu e sobre o quê?",
        recs("109"),
        [cl(LP, ARG, "função sociocomunicativa do gênero", "Carta do leitor: avaliação de matéria publicada"),
         cl(LP, ARG, "papéis sociais e comunicativos dos interlocutores", "Leitor que comenta o colunista")],
        prof("109",
             "reconhecer a função da carta do leitor como avaliação de matéria publicada.",
             "o texto cita a coluna, a seção e a data (\"ontem\").",
             "C atrai porque o texto fala de mães idosas, mas o gênero é carta do leitor."),
        "Peça que a turma escolha uma notícia recente e escreva uma carta do leitor avaliando-a, em até cinco linhas.",
        "Hoje os comentários de leitores circulam também nas redes sociais e nas caixas de comentário dos sites, mas os jornais mantêm seções de cartas.",
        recsp("109"),
        fontes("109")),
    "110": mc(
        "Texto I: grafite de **Banksy** que mostra um homem mascarado, na pose de quem vai atirar uma pedra ou uma bomba, mas que segura um **buquê de flores**. Texto II: trecho do rap \"Só Deus pode me julgar\", de **MV Bill**: \"Soldado da guerra a favor da justiça / Igualdade por aqui é coisa fictícia / Você ri da minha roupa, ri do meu cabelo / [...] Preconceito sem conceito que apodrece a nação / Filhos do descaso mesmo pós-abolição\".\n\nA pergunta: o rap e o grafite evidenciam o papel social da arte e provocam o quê?",
        "Os dois textos usam a linguagem do conflito (\"soldado da guerra\", a pose de quem ataca), mas para defender a justiça e a paz: o rap denuncia a desigualdade e o preconceito, e o grafite troca a arma por flores. Os dois provocam uma **reflexão contra a indiferença nas relações sociais**, de forma **contundente** (forte, impactante). Resposta **C**.",
        {"A": "O rap cita a desigualdade, mas não explica suas razões, e o grafite nem trata desse tema.",
         "B": "As obras querem provocar reflexão, não apenas rejeição do público.",
         "D": "O grafite troca a pedra por flores: a mensagem é contra a violência.",
         "E": "O preconceito racial aparece no rap, mas não no grafite."},
        "O que o homem do grafite segura em vez de uma pedra? E o \"soldado\" do rap luta a favor do quê?",
        recs("110"),
        [cl(ART, ARTE, "Artes Visuais", "Grafite de Banksy: o atirador de flores"),
         cl(ART, ARTE, "Música", "Rap de MV Bill e crítica social")],
        prof("110",
             "relacionar um grafite e um rap pela crítica social contundente que ambos fazem.",
             "as duas obras usam imagens de conflito para defender causas sociais.",
             "A e E valem só para o rap, e o aluno precisa achar o que é comum às duas obras."),
        "Mostre outras obras de Banksy e peça que a turma descreva o contraste entre imagem e mensagem em cada uma.",
        "O grafite passou a ser reconhecido como arte urbana, e muitas cidades brasileiras têm murais em espaços públicos feitos com autorização.",
        recsp("110"),
        fontes("110")),
    "111": mc(
        "Texto \"A leitura nos tempos do e-book\": o conhecimento não está só em bibliotecas e livrarias. Sites como o Domínio Público disponibilizam obras digitalizadas \"dos clássicos aos contemporâneos\". O e-book é \"semimaterial\": põe o leitor em contato com o texto pelo computador. A alta velocidade das informações aumenta a velocidade de captação, e a leitura fica mais fragmentada.\n\nA pergunta: o texto ressalta a influência desse meio virtual porque o quê?",
        "O texto destaca que a internet e os e-books **ampliam o acesso** às obras (antes só disponíveis em papel) e que a leitura acompanha a **velocidade e a dinamicidade** da informação atual. Isso corresponde a: os e-books **possibilitam maior difusão da leitura**, considerando a velocidade e a dinamicidade da informação. Resposta **C**.",
        {"A": "O texto não diz que bibliotecas e livrarias perderam atrativo nem que o livro impresso caiu em desuso.",
         "B": "O texto não diz que a semimaterialidade garante maior interação com o texto.",
         "D": "O texto não afirma que todas as obras ficaram gratuitas.",
         "E": "O texto apresenta a leitura fragmentada como efeito observado, não como solução."},
        "O que o texto diz que a internet faz com o acesso às obras? E como apresenta a velocidade da informação?",
        recs("111"),
        [cl(LP, DIG, "a função social das novas tecnologias", "E-book e difusão da leitura"),
         cl(LP, TXT, ESFERAS, "Texto de divulgação sobre leitura digital")],
        prof("111",
             "identificar o efeito do e-book sobre a difusão da leitura no texto.",
             "o texto cita o acesso a obras digitalizadas e a velocidade da informação.",
             "B e E usam termos do texto (semimaterial, leitura fragmentada) com relações que ele não estabelece."),
        "Mostre o portal Domínio Público e peça que cada aluno encontre e leia o início de um livro clássico.",
        "Plataformas de leitura digital e audiolivros cresceram nos últimos anos, mas pesquisas sobre hábitos de leitura no Brasil seguem mostrando que muitos brasileiros não leem livros.",
        recsp("111"),
        fontes("111")),
    "112": mc(
        "Trecho de \"Evocação do Recife\", de **Manuel Bandeira**: \"A vida não me chegava pelos jornais nem pelos livros / Vinha da boca do povo na língua errada do povo / **Língua certa do povo** / Porque ele é que fala gostoso o português do Brasil / Ao passo que nós / O que fazemos / É macaquear / A sintaxe lusíada...\"\n\nA pergunta: segundo o poema, as variações linguísticas das classes populares devem ser o quê?",
        "Bandeira corrige a si mesmo: a \"língua errada do povo\" é, na verdade, a \"**língua certa do povo**\", porque o povo é quem \"fala gostoso o português do Brasil\". Quem imita (\"macaqueia\") a sintaxe de Portugal são os letrados. O poema **valoriza e reconhece** a fala popular como base da cultura brasileira. Resposta **D**.",
        {"A": "O poema valoriza a fala popular; não a satiriza.",
         "B": "O poema não questiona o povo; critica os letrados que imitam Portugal.",
         "C": "Quem \"fala gostoso\" é o povo do Brasil, não Portugal.",
         "E": "Quem \"macaqueia\" a língua de Portugal são os letrados (\"nós\"), não o povo."},
        "Quem \"fala gostoso o português do Brasil\"? E quem \"macaqueia a sintaxe lusíada\"?",
        recs("112"),
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Modernismo e valorização da fala brasileira"),
         cl(LP, ALP, CTX, "Variação linguística e preconceito linguístico")],
        prof("112",
             "reconhecer no poema de Bandeira a valorização da variedade linguística popular.",
             "o verso \"Língua certa do povo\" corrige o anterior e deixa claro o ponto de vista.",
             "E atrai quem atribui ao povo o verbo \"macaquear\", que no poema se refere a \"nós\"."),
        "Peça que a turma liste expressões do português falado no Brasil que diferem do português de Portugal e discuta se alguma é \"errada\".",
        "A Base Nacional Comum Curricular inclui o combate ao preconceito linguístico entre os objetivos do ensino de Língua Portuguesa.",
        recsp("112"),
        fontes("112")),
    "113": mc(
        "Notícia sobre a Miss Universo **Leila Lopes**, angolana: ela não é a primeira negra a vencer o concurso; antes dela houve outras (1977, 1995, 1998, 1999), e a gaúcha Deise Nunes foi a primeira negra eleita Miss Brasil, em 1986. \"**Ainda assim** a estupidez humana faz com que, vez ou outra, surjam manifestações preconceituosas\", como a de um site brasileiro que perguntou \"Como alguém consegue achar uma preta bonita?\".\n\nA pergunta: qual é a finalidade da expressão \"ainda assim\"?",
        "\"Ainda assim\" é uma expressão de **oposição** (concessão): introduz algo que contraria o que se esperaria. Depois de mostrar que várias mulheres negras já venceram o concurso, seria de esperar que o preconceito tivesse diminuído, mas **mesmo assim** ele aparece. A expressão **enfatiza o contrassenso** entre o que vem antes e o que vem depois. Resposta **E**.",
        {"A": "Os fatos citados (as vencedoras anteriores) não são criticados; servem de base para o contraste.",
         "B": "O texto não questiona as informações anteriores; elas são verdadeiras.",
         "C": "A expressão não comprova nada; ela marca uma oposição.",
         "D": "\"Ainda assim\" não reforça o que veio antes; marca contraste."},
        "Troque \"ainda assim\" por \"mesmo assim\" ou \"apesar disso\". Que relação a expressão estabelece entre as duas partes?",
        recs("113"),
        [cl(LP, ALP, COES, "Conectivo concessivo \"ainda assim\""),
         cl(LP, GRA, "Semântica e sentido das palavras", "Relação de oposição entre ideias")],
        prof("113",
             "identificar a relação de oposição marcada pela expressão \"ainda assim\".",
             "a expressão é comum e pode ser trocada por \"mesmo assim\".",
             "D atrai quem não percebe a quebra de expectativa entre os dois trechos."),
        "Peça que a turma reescreva o trecho com outros conectivos (\"apesar disso\", \"no entanto\", \"mesmo assim\") e verifique se o sentido se mantém.",
        "No Brasil, a injúria racial passou a ser equiparada ao crime de racismo pela Lei 14.532, de 2023.",
        recsp("113"),
        fontes("113")),
    "114": mc(
        "Poema \"Cena\", de **Oswald de Andrade** (*Pau-brasil*): \"O canivete voou / E o negro comprado na cadeia / Estatelou de costas / E bateu coa cabeça na pedra\".\n\nA pergunta: o que caracteriza esse poema como modernista?",
        "O poema não descreve nem comenta: apresenta **imagens rápidas, uma depois da outra** (o canivete voando, o homem caindo, a cabeça na pedra), como cortes de cinema. Sem explicar a ligação entre elas, deixa o leitor montar a cena. Essa é a **técnica de montagem de imagens justapostas**, típica do Modernismo de Oswald. Resposta **E**.",
        {"A": "Não há palavras inventadas (neologismos) no poema; \"coa\" é só uma forma oral de \"com a\".",
         "B": "As palavras pertencem ao campo comum de uma cena de violência, sem associação inusitada.",
         "C": "O poema é seco e objetivo, sem sentimentalismo.",
         "D": "O poema não pega um lugar-comum tradicional para subvertê-lo."},
        "O poema explica a cena ou só mostra imagens, uma após a outra? Com o que isso se parece?",
        recs("114"),
        [cl(LP, LIT, "elementos de continuidade e ruptura entre os diversos momentos da literatura brasileira", "Modernismo: o poema-pílula de Oswald de Andrade"),
         cl(LP, LIT, "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas", "Montagem de imagens e linguagem cinematográfica")],
        prof("114",
             "reconhecer a montagem de imagens justapostas como procedimento modernista em Oswald de Andrade.",
             "o poema é curto e cada verso é uma imagem.",
             "as alternativas usam termos técnicos de análise literária, e o aluno precisa conhecer o vocabulário para eliminá-las."),
        "Peça que a turma desenhe o poema como uma história em quadrinhos de quatro quadros, um por verso.",
        "O livro *Pau-brasil* foi publicado em 1925, três anos depois da Semana de Arte Moderna.",
        recsp("114"),
        fontes("114")),
    "115": mc(
        "Texto de Henrique Cazes: o **maxixe** brasileiro, a **beguine** da Martinica, o **danzón** de Cuba e o **ragtime** norte-americano são adaptações da **polca**. A diferença se deve ao sotaque da música de cada colonizador (português, espanhol, francês e inglês) e, em alguns casos, à influência da música religiosa.\n\nA pergunta: além do sotaque do colonizador e da influência religiosa, que outro elemento ajudou a formar esses gêneros?",
        "Os quatro lugares citados (Brasil, Martinica, Cuba e sul dos Estados Unidos) receberam muitos **africanos escravizados**, vindos de regiões diferentes da África, com tradições musicais e religiosas próprias. Essas tradições se misturaram à polca europeia e deram ritmos diferentes em cada lugar. Resposta **A**.",
        {"B": "O relevo não é o fator que explica a diferença entre esses gêneros musicais.",
         "C": "Os portos facilitaram contatos, mas a alternativa A aponta a origem cultural das diferenças.",
         "D": "Os gêneros citados são urbanos e de dança, não cantos de trabalho agrícola.",
         "E": "O clima não determina o ritmo da música."},
        "O que os quatro lugares citados têm em comum na sua história, além de terem sido colônias europeias?",
        recs("115"),
        [cl(ART, ARTE, "Música", "Polca, maxixe, danzón, beguine e ragtime"),
         cl(ART, ARTE, "Inclusão, diversidade e multiculturalidade nas produções artísticas", "Influência africana na música das Américas")],
        prof("115",
             "relacionar a formação de gêneros musicais das Américas à diversidade das tradições africanas.",
             "só a alternativa A traz um elemento cultural; as outras falam de geografia e clima.",
             "C atrai porque os portos de fato ligavam essas regiões."),
        "Toque trechos de maxixe, danzón e ragtime e peça que a turma identifique o que eles têm em comum e o que os diferencia.",
        "O choro, gênero ligado ao maxixe, foi reconhecido como Patrimônio Cultural Imaterial do Brasil pelo Iphan em 2024.",
        recsp("115"),
        fontes("115")),
}

salvar(PROVA, F)
