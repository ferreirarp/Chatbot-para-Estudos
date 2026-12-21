#!/usr/bin/env python3
"""ENEM 2013, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 135 (fim de Linguagens)."""
from base import cl, mc, salvar
from r2013reg_D2_comum import POR, PROVA, fontes, prof, recs, recsp, registrar

# Créditos do Firecrawl esgotados neste lote: as páginas do Descomplica não foram abertas. As letras de Q131,
# Q132, Q134 e Q135 foram lidas no resultado do WebSearch (21/12/2026) para a página de cada questão e coincidem
# com o gabarito oficial. A da Q133 não apareceu na busca: sem_letra. Endereços copiados de
# docs/status/listas/descomplica_2013_D2.txt (os mesmos apareceram nos resultados da busca).
registrar("131", "tirinha-denota-postura-assumida-por-seu-produtor-frente/")
registrar("132", "na-piada-quebra-de-expectativa-contribui-para-produzir/")
registrar("133", "analisando-se-informacoes-verbais-e-imagem-associada/", sem_letra=True)
registrar("134", "segundo-o-texto-com-tecnologias-de-informacao-e-comunicacao/")
registrar("135", "os-graficos-expoem-dados-estatisticos-por-meio-de-linguagem/")

TXT = "Estudo do texto"
LEIT = "atividades de produção escrita e de leitura de textos gerados nas diferentes esferas sociais - públicas e privadas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
ALP = "Estudo dos aspectos linguísticos da língua portuguesa"
CONTEXTO = ("uso dos recursos linguísticos em relação ao contexto em que o texto é constituído: elementos de referência "
            "pessoal, temporal, espacial, registro linguístico, grau de formalidade, seleção lexical, tempos e modos verbais")
GRA = "Gramática da língua portuguesa (complemento)"
FUN = "Funções da linguagem e comunicação (complemento)"
DIG = "Estudo dos gêneros digitais"
FSOC = "a função social das novas tecnologias"

F = {
    "131": mc(
        "Tirinha de C. Cury em três quadros. Quadro 1, título \"No mundo conectado não há preconceitos\": um rapaz de aparência comum digita no computador \"Sou alto, loiro e sincero\". Quadro 2, \"Não há ignorância\": um menino diz \"Ler pra quê? Tem tudo na Wikipédia!\". Quadro 3, \"E não há covardia\": uma moça lê no celular a \"nova mensagem\": \"Eu não te amo mais\".\n\nA pergunta: a tirinha mostra a postura do autor diante do uso social da tecnologia para interação e informação. Por meio de que atitude esse posicionamento é expresso?",
        "Os títulos dos quadros afirmam que no mundo conectado não há preconceito, ignorância nem covardia, mas as cenas mostram o contrário: alguém mente sobre a aparência (\"alto, loiro\"), um menino se recusa a ler e alguém termina um namoro por mensagem. Esse contraste entre o que se diz e o que se mostra é **ironia**, e expressa uma **atitude crítica**. Resposta **A**.",
        {"B": "Há enumeração (três quadros), mas o autor não se mostra conformado; ele critica.",
         "C": "As falas dos personagens não expressam indignação do autor; a crítica vem do contraste irônico.",
         "D": "Não há contra-argumentação agressiva; o tom é de humor.",
         "E": "O autor não nega a realidade: ele a revela por meio da ironia."},
        "Compare o título de cada quadro com o que a cena mostra. Eles dizem a mesma coisa ou o contrário?",
        recs("131"),
        [cl(POR, DIG, FSOC, "Crítica aos usos das redes sociais"),
         cl(POR, ARG, "formas de apresentação de diferentes pontos de vista", "Ironia como estratégia argumentativa")],
        prof("131",
             "reconhecer a ironia como estratégia de crítica numa tirinha sobre o uso da tecnologia.",
             "o contraste entre os títulos e as cenas é visível em todos os quadros.",
             "o aluno precisa perceber a ironia nos títulos; quem os lê ao pé da letra pode achar que o autor elogia a internet.",
             "A H24 pede reconhecer no texto estratégias argumentativas empregadas para o convencimento do público: a ironia é a estratégia que expõe a crítica do autor."),
        "Peça que os alunos criem um quarto quadro para a tirinha, com o mesmo tipo de título irônico.",
        "Perfis falsos e golpes em aplicativos de relacionamento são temas frequentes de alertas sobre segurança na internet.",
        recsp("131"),
        fontes("131")),
    "132": mc(
        "Piada \"Dúvida\" (Piadas coloridas, 2006). Dois compadres viajam de carro por uma estrada de fazenda quando um bicho cruza a frente do carro. Um diz: \"— Passou um largato ali!\" O outro pergunta: \"— Lagarto ou largato?\" O primeiro responde: \"— Num sei não, o bicho passou muito rápido.\"\n\nA pergunta: na piada, o humor vem da quebra de expectativa. Esse efeito ocorre porque um dos personagens faz o quê?",
        "A pergunta \"Lagarto ou largato?\" é sobre a **palavra** (qual é a forma correta). O primeiro compadre responde como se fosse sobre o **animal** (\"o bicho passou muito rápido\"), como se fossem dois bichos diferentes. Ele **desconsidera o conteúdo linguístico da pergunta**. Resposta **C**.",
        {"A": "Ele não reconhece a espécie; diz justamente que não sabe.",
         "B": "Quem tem dúvida sobre a forma da palavra é o segundo compadre; mas o humor vem da resposta do primeiro, não da dúvida.",
         "D": "Ver o bicho cruzar o carro é a situação inicial, não a quebra de expectativa.",
         "E": "\"Lagarto\" e \"largato\" não são dois sentidos de uma palavra, mas a forma padrão e uma forma popular do mesmo nome."},
        "A pergunta \"Lagarto ou largato?\" é sobre o bicho ou sobre a palavra? E a resposta?",
        recs("132"),
        [cl(POR, ALP, CONTEXTO, "Variação linguística e humor"),
         cl(POR, GRA, "Semântica e sentido das palavras", "Pergunta sobre a palavra respondida como pergunta sobre o objeto")],
        prof("132",
             "explicar o humor de uma piada que confunde a palavra com a coisa nomeada.",
             "a piada é curta, e a resposta absurda é clara.",
             "a alternativa B parece correta porque descreve a dúvida do segundo compadre; é preciso perceber que o humor está na resposta do primeiro.",
             "A H22 pede relacionar, em diferentes textos, opiniões, temas, assuntos e recursos linguísticos: o humor depende do recurso de tratar uma pergunta sobre a língua como pergunta sobre o mundo."),
        "Peça que os alunos listem outras palavras com forma popular e forma padrão (\"largato/lagarto\", \"probrema/problema\") e discutam quando cada uma aparece.",
        "O preconceito linguístico, que discrimina formas populares de falar, é tema de debate em escolas e em provas de Linguagens.",
        recsp("132"),
        fontes("132")),
    "133": mc(
        "Página da revista Superinteressante (2011), com o título \"O que a internet esconde de você\": \"Sites de busca manipulam resultados. Redes sociais decidem quem vai ser seu amigo — e descartam as pessoas sem avisar. E, para cada site que você pode acessar, há 400 outros invisíveis. Prepare-se para conhecer o lado oculto da internet.\" A imagem mostra uma cabeça humana feita de peças de máquina e fios, com os olhos cobertos por uma venda escura.\n\nA pergunta: analisando o texto e a imagem da cabeça humana, o que se compreende que a venda faz?",
        "O texto diz que a internet esconde coisas do usuário: resultados manipulados, pessoas descartadas sem aviso, sites invisíveis. A venda nos olhos é uma imagem **em sentido conotativo** (figurado): o usuário \"não vê\" o que é escondido. Ela **faz uma denúncia quanto às informações omitidas dos usuários da rede**. Resposta **B**.",
        {"A": "A venda não representa a quantidade de informação acessível, mas o que fica oculto.",
         "C": "O texto não fala de \"buraco negro\"; fala de informações que os sites escondem, não das que o usuário busca.",
         "D": "O texto trata do que os sistemas escondem, não de restrições sociais na vida das pessoas conectadas.",
         "E": "O texto não fala de bases protegidas por senha ou assinatura; fala de manipulação e omissão."},
        "O que a venda impede uma pessoa de fazer? O que o texto diz que a internet impede o usuário de ver?",
        recs("133"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Imagem e texto em capa de reportagem"),
         cl(POR, DIG, FSOC, "Algoritmos e informação oculta na internet")],
        prof("133",
             "relacionar uma imagem em sentido figurado (a venda) ao texto de uma reportagem sobre a internet.",
             "a venda é um símbolo comum de \"não ver\", e o título fala do que a internet \"esconde\".",
             "a alternativa E é tecnicamente plausível (há conteúdos protegidos na web), mas não é o que o texto diz; exige ler o texto com atenção.",
             "A H21 pede reconhecer, em textos de diferentes gêneros, recursos verbais e não verbais usados para criar e mudar comportamentos e hábitos: a imagem da venda reforça o alerta do texto e convida o leitor a desconfiar do que vê na rede."),
        "Peça que os alunos façam a mesma pesquisa num buscador em dois aparelhos diferentes e comparem os resultados.",
        "Sites de busca e redes sociais usam algoritmos que escolhem o que cada usuário vê, tema de debates sobre transparência na internet.",
        recsp("133"),
        fontes("133")),
    "134": mc(
        "Texto \"O que é bullying virtual ou cyberbullying?\" (Revista Escola, 2012). É o bullying que ocorre em meios eletrônicos, com mensagens difamatórias ou ameaçadoras por e-mails, sites, blogs, redes sociais e celulares; é quase uma extensão do que se diz e faz na escola, \"mas com o agravante de que as pessoas envolvidas não estão cara a cara. Dessa forma, o anonimato pode aumentar a crueldade dos comentários e das ameaças\". Segundo a pesquisadora Luciene Tognetta (Unicamp), tanto o autor quanto o alvo custam a sair de seu papel e a retomar ou formar valores.\n\nA pergunta: segundo o texto, a prática do bullying, com as tecnologias, é potencializada por qual fato?",
        "O texto diz que o agravante é que as pessoas **não estão cara a cara** e que o **anonimato** aumenta a crueldade. Se o agressor pode ficar anônimo, fica mais complicado identificá-lo. Resposta **B**: **dificultar a identificação do agressor incógnito**.",
        {"A": "O texto não fala do número de espectadores.",
         "C": "A pesquisadora fala da vítima \"retomar valores esquecidos\", mas isso não é o que potencializa o bullying virtual.",
         "D": "O texto não fala em aumento do número de agressores.",
         "E": "As ferramentas são listadas como meios, mas o agravante destacado é o anonimato."},
        "Qual é o \"agravante\" que o texto aponta no bullying virtual? O que significa \"anonimato\"?",
        recs("134"),
        [cl(POR, DIG, FSOC, "Cyberbullying e anonimato"),
         cl(POR, TXT, LEIT, "Texto de divulgação sobre comportamento na escola")],
        prof("134",
             "localizar no texto o fator que agrava o bullying praticado por meios eletrônicos.",
             "a palavra \"agravante\" e o termo \"anonimato\" estão no texto e levam à alternativa B.",
             "as outras alternativas trazem ideias plausíveis sobre a internet (alcance, ferramentas) que o texto não usa como explicação.",
             "A H28 pede reconhecer a função e o impacto social das diferentes tecnologias da comunicação e informação: o texto mostra como o anonimato proporcionado pela tecnologia agrava o bullying."),
        "Proponha que a turma escreva um pequeno guia de conduta para grupos de mensagens da escola, com o que fazer ao presenciar cyberbullying.",
        "A Lei 14.811/2024 incluiu no Código Penal o crime de intimidação sistemática (bullying), com uma forma virtual, o cyberbullying.",
        recsp("134"),
        fontes("134")),
    "135": mc(
        "Infográfico \"Casados e independentes\" (Veja, 2010, com dados do IBGE e da OIT). Diz que o número de casamentos entre pessoas na faixa dos 60 anos cresce, desde 2003, num ritmo maior que o da população como um todo. Primeiro par de gráficos (aumento no número de casamentos entre 2003 e 2008): 44% entre pessoas acima dos 60 e 28% na população brasileira. Texto: um fator determinante é que mais pessoas nessa idade estão no mercado de trabalho, o que lhes garante a independência financeira necessária para o matrimônio. Segundo par (população com mais de 60 anos no mercado de trabalho): 31% em 2003 e 38% \"hoje\" (dado de 2008).\n\nA pergunta: os gráficos expõem dados por meio de linguagem verbal e não verbal. No texto, o que o uso desse recurso faz?",
        "O primeiro par de gráficos mostra o aumento dos casamentos (44% entre os idosos, contra 28% na população); o segundo mostra o aumento da participação dos idosos no mercado de trabalho (de 31% para 38%). Juntos, eles **sintetizam o crescente número de casamentos e de ocupação no mercado de trabalho**. Resposta **E**.",
        {"A": "Os gráficos não tratam de expectativa de vida.",
         "B": "O texto explica o aumento pela independência financeira, não pela confiança no casamento.",
         "C": "Os gráficos não mostram o crescimento da população, mas de casamentos e de ocupação.",
         "D": "Não cresceram na mesma proporção: os casamentos de idosos aumentaram 44%, e a ocupação passou de 31% para 38%."},
        "O que mede cada par de gráficos? Os dois mostram aumento de quê?",
        recs("135"),
        [cl(POR, FUN, "Linguagem verbal e não verbal", "Infográfico e gráficos de setores"),
         cl(POR, TXT, LEIT, "Leitura de infográfico jornalístico")],
        prof("135",
             "ler um infográfico e identificar a função dos gráficos na síntese das informações.",
             "os títulos dos gráficos já dizem o que cada um mede.",
             "a alternativa D exige comparar os números e perceber que as variações são diferentes; a B usa a palavra \"casamento\" com uma explicação que não está no texto.",
             "A H21 pede reconhecer, em textos de diferentes gêneros, recursos verbais e não verbais usados com finalidade de criar e mudar comportamentos: os gráficos resumem visualmente os dados que sustentam a tese da reportagem."),
        "Peça que os alunos transformem os quatro números do infográfico em um parágrafo só de texto e comparem qual forma é mais rápida de ler.",
        "O envelhecimento da população brasileira é acompanhado pelo IBGE, que divulga dados sobre a participação de idosos no mercado de trabalho.",
        recsp("135"),
        fontes("135")),
}

salvar(PROVA, F)
