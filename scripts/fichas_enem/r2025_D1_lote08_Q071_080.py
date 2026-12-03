#!/usr/bin/env python3
"""ENEM 2025, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 71 a 80."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2025_regular_D1_CD1"
GEO, HIS, FIL, SOC = "Geografia", "História", "Filosofia", "Sociologia"
FILC = "Filosofia: períodos e temas (complemento)"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
PROD = "Características e transformações das estruturas produtivas"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2025/primeiro-dia/{s}/"
TM = "https://www.todamateria.com.br/prova-de-linguagens-e-ciencias-humanas-enem-2025-com-gabarito-explicado/"
AT = "https://aprovatotal.com.br/?p={p}"
S = {71: "demolicao-simbolo-historico-mencionado-representa-uma",
     73: "no-texto-europeus-e-amerindios-atribuiram-pratica-relatada-respectivamente-o-significado-de",
     74: "no-processo-de-invisibilizacao-dos-cultos-afro-brasileiros-o-texto-associa-os-seguintes-elementos-e",
     75: "nos-espacos-agricolas-mudanca-tecnica-descrita-provocou-diminuicao-da",
     78: "instituicao-apresentada-no-texto-justificava-se-peloa",
     79: "qual-perspectiva-de-justica-emerge-da-relacao-estabelecida-no-texto-entre-punicao-e-felicidade"}
ASS = {72: "https://plataformaassaad.com.br/questao-72-caderno-azul-enem-2025-1o-dia/",
       73: "https://plataformaassaad.com.br/questao-73-caderno-azul-enem-2025-1o-dia/",
       74: "https://plataformaassaad.com.br/questao-74-caderno-azul-enem-2025-1o-dia/",
       76: "https://plataformaassaad.com.br/questao-76-caderno-azul-enem-2025-dia-1/",
       77: "https://plataformaassaad.com.br/questao-77-caderno-azul-enem-2025-dia-1/",
       79: "https://plataformaassaad.com.br/questao-79-caderno-azul-enem-2025-dia-1/",
       80: "https://plataformaassaad.com.br/questao-80-caderno-azul-enem-2025-dia-1/"}

for n, s in S.items():
    novo(f"desc{n}", f"Comentário da questão {n} (prova azul)", DESC.format(s=s), "comentario")
for n, u in ASS.items():
    novo(f"ass{n}", f"Resolução comentada da questão {n} (caderno azul)", u, "comentario")
novo("desc80", "Comentário da questão 80 (prova azul)", "https://descomplica.com.br/gabarito-enem/questoes/?p=15028", "comentario")
novo("tm_d1", "Prova de Linguagens e Ciências Humanas do ENEM 2025 com gabarito explicado (Toda Matéria)", TM, "comentario")
novo("muro_berlim", "Muro de Berlim (inclui a East Side Gallery)", "https://pt.wikipedia.org/wiki/Muro_de_Berlin", "wikipedia")
novo("heraclito", "Heráclito", "https://pt.wikipedia.org/wiki/Her%C3%A1clito", "wikipedia")
novo("contradicao", "Contradição", "https://pt.wikipedia.org/wiki/Contradi%C3%A7%C3%A3o", "wikipedia")
novo("intolerancia_br", "Intolerância religiosa no Brasil", "https://pt.wikipedia.org/wiki/Intoler%C3%A2ncia_religiosa_no_Brasil", "wikipedia")
novo("preconceito_afro", "Preconceito contra religiões afro-brasileiras", "https://pt.wikipedia.org/wiki/Preconceito_contra_religi%C3%B5es_afro-brasileiras", "wikipedia")
novo("filo_dh", "Filosofia dos direitos humanos", "https://pt.wikipedia.org/wiki/Filosofia_dos_direitos_humanos", "wikipedia")
novo("ordenamento", "Ordenamento jurídico (inclui a visão de Bobbio)", "https://pt.wikipedia.org/wiki/Fun%C3%A7%C3%A3o_legislativa", "wikipedia")
novo("terras_raras", "Terras-raras", "https://pt.wikipedia.org/wiki/Terra-rara", "wikipedia")
novo("bateria_ve", "Bateria de veículo elétrico", "https://pt.wikipedia.org/wiki/Bateria_de_ve%C3%ADculo_el%C3%A9trico", "wikipedia")
novo("roda_expostos", "Roda dos expostos", "https://pt.wikipedia.org/wiki/Roda_dos_expostos", "wikipedia")
novo("utilitarismo", "Utilitarismo", "https://pt.wikipedia.org/wiki/Utilitarismo", "wikipedia")
novo("bentham", "Jeremy Bentham", "https://pt.wikipedia.org/wiki/Benthamismo", "wikipedia")
novo("inundacao", "Inundação urbana", "https://pt.wikipedia.org/wiki/Inunda%C3%A7%C3%A3o_urbana", "wikipedia")
novo("drenagem_alt", "Sistemas alternativos de drenagem", "https://pt.wikipedia.org/wiki/Sistemas_alternativos_de_drenagem", "wikipedia")


def inepch(h, nivel, nota):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota})."


F = {
    "71": mc(
        "A notícia conta que moradores de **Berlim** protestaram contra a demolição de um trecho do **muro** que dividiu a cidade por quase três décadas (1961-1989). Esse trecho, a **East Side Gallery**, cheio de grafites famosos, é tratado como **patrimônio cultural e histórico**, mas uma construtora queria levantar ali um condomínio de luxo.\n\nA pergunta: o que a demolição representaria?",
        "O muro hoje não separa ninguém: virou um **monumento** que lembra a divisão da Alemanha na Guerra Fria. Demolir esse trecho seria apagar um lugar que guarda a **lembrança compartilhada** pela cidade e pelo mundo. É uma **violação da memória coletiva**. Resposta **A**.",
        {"B": "O muro já não é fronteira desde 1989; demolir o trecho não muda fronteira nenhuma.",
         "C": "O que se planejava era um condomínio moderno, não arquitetura neoclássica.",
         "D": "Não há relação com influências orientais (Berlim Oriental era a parte socialista da cidade, não \"oriente\" cultural).",
         "E": "O texto não fala de trânsito ou deslocamentos."},
        "Patrimônio histórico = lugar que guarda **memória**. Ameaça ao patrimônio = ameaça à memória coletiva.",
        [rec("muro_berlim", "enunciado"), rec("desc71", "correta", "Descomplica"), rec("tm_d1", "B", "Toda Matéria")],
        [cl(HIS, DIV, "Cultura Material e imaterial", "Muro de Berlim como patrimônio e memória coletiva"),
         cl(HIS, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Memória da Guerra Fria")],
        "**Objetivo:** relacionar patrimônio histórico e memória coletiva.\n\n**O que facilita:** o texto chama o muro de patrimônio.\n\n**O que dificulta:** B atrai quem lembra do muro como fronteira.\n\n" + inepch("H5", "fácil", 537),
        "Peça que os alunos escolham um prédio ou monumento antigo da cidade e defendam (ou não) sua preservação diante de um projeto imobiliário fictício. Simule uma audiência pública.",
        "Disputas entre preservação do patrimônio e interesses imobiliários são frequentes nas cidades brasileiras, como em centros históricos e áreas portuárias.",
        recp("muro_berlim", "desc71"),
        (DESC.format(s=S[71]), AT.format(p=60779), TM)),
    "72": mc(
        "Os dois textos são fragmentos do filósofo pré-socrático **Heráclito**. Texto I: \"todo e não todo, unido e separado, em consonância e em dissonância. De todos um e de um todos.\" Texto II: \"Deus é dia-noite, inverno-verão, guerra-paz, saciedade-fome.\"\n\nA pergunta: que característica do pensamento de Heráclito os fragmentos mostram?",
        "Os fragmentos são feitos de **pares opostos** (unido/separado, dia/noite, guerra/paz). Para Heráclito, o cosmos é formado por **contrários** que se alternam e, juntos, formam uma unidade. A alternativa que descreve isso é a da **distribuição dicotômica do cosmos** (dicotomia = divisão em dois). Resposta **D**.",
        {"A": "Heráclito é o filósofo da **mudança** (\"ninguém se banha duas vezes no mesmo rio\"); os fragmentos não falam de algo imperecível.",
         "B": "Não há ideia de degradação ou decadência da natureza.",
         "C": "É o contrário: Heráclito vê tudo em movimento. A imobilidade é ideia de Parmênides.",
         "E": "Os contrários formam uma **harmonia** (\"em consonância\"); não há desordem."},
        "Heráclito = **mudança** + **unidade dos contrários**. Parmênides = **imobilidade** do ser. Não confunda os dois.",
        [rec("heraclito", "correta"), rec("contradicao", "dica"), rec("ass72", "analise", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia antiga", "Heráclito: unidade dos contrários"),
         cl(FIL, FILC, "Teoria do conhecimento", "Pré-socráticos e a explicação do cosmos")],
        "**Objetivo:** identificar o princípio dos contrários em fragmentos de Heráclito.\n\n**O que facilita:** os pares opostos estão visíveis.\n\n**O que dificulta:** a palavra \"dicotômica\" e a confusão com Parmênides (C).\n\n" + inepch("H1", "mediana", 640),
        "Faça uma lista de pares opostos do dia a dia (calor/frio, sono/vigília) e discuta se um existe sem o outro. Depois compare Heráclito e Parmênides num quadro.",
        "A ideia de que opostos convivem e se transformam um no outro foi retomada por pensadores modernos, como Hegel e Marx, na noção de dialética.",
        recp("heraclito", "contradicao"),
        (ASS[72], TM)),
    "73": mc(
        "O texto, do historiador Ronald Raminelli, fala do **canibalismo** entre os tupis. Ele diz que a prática existia, mas era um **ritual com regras**: os guerreiros se sentiam **honrados** ao morrer num banquete canibal. Para os **europeus**, porém, comer carne humana era **abominável** e sinal de **barbárie** e incapacidade de se governar.\n\nA pergunta: que significados europeus e ameríndios deram à prática, nessa ordem?",
        "Para os europeus: **selvageria** (barbarismo). Para os tupis: honra, prestígio do guerreiro, ou seja, **empoderamento**. Resposta **A**.",
        {"B": "Impetuosidade e resistência não aparecem no texto.",
         "C": "Para os tupis, morrer no ritual era **honra**, não humilhação.",
         "D": "Os europeus viam a prática como barbárie, não como \"intolerância\".",
         "E": "O texto não fala de repressão nem de justiça."},
        "\"Respectivamente\": primeiro europeus (\"barbarismo\"), depois ameríndios (\"honrados\"). Ache uma palavra para cada um no texto.",
        [rec("desc73", "correta", "Descomplica"), rec("ass73", "analise", "Plataforma Assaad"), rec("tm_d1", "C", "Toda Matéria")],
        [cl(HIS, DIV, "A Conquista da América", "Canibalismo tupi: ritual para os indígenas, barbárie para os europeus"),
         cl(HIS, DIV, "História dos povos indígenas e a formação sócio-cultural brasileira", "Olhar europeu sobre os povos indígenas")],
        "**Objetivo:** reconhecer visões diferentes sobre uma mesma prática cultural.\n\n**O que facilita:** o texto dá as duas visões claramente.\n\n**O que dificulta:** a palavra \"empoderamento\" é moderna e pode estranhar.\n\n" + inepch("H15", "fácil", 545),
        "Discuta o conceito de **etnocentrismo**: julgar outra cultura pelos valores da própria. Peça exemplos atuais (comidas, costumes) em que isso acontece.",
        "Relatos europeus do século XVI, como os de Hans Staden, alimentaram por séculos a imagem dos indígenas como \"selvagens\". Pesquisadores e autores indígenas hoje revisam essas narrativas.",
        recp("desc73"),
        (DESC.format(s=S[73]), ASS[73])),
    "74": mc(
        "O texto, do sociólogo Reginaldo Prandi, diz que a religião dos orixás está **fragmentada em pequenos grupos**, sem uma **organização ampla**, e carrega o **preconceito racial** que passa do negro para a cultura negra. Por isso tem poucas chances na \"competição desigual\" com outras religiões, e assistimos a \"um verdadeiro massacre das religiões afro-brasileiras\".\n\nA pergunta: que elementos o texto associa à invisibilização dos cultos afro-brasileiros?",
        "Dois elementos: (1) a falta de uma organização que represente todos os terreiros (**precariedade de coesão representativa**); (2) o **preconceito racial**, que é uma **recusa da alteridade**, ou seja, de aceitar o outro e sua cultura. Resposta **B**.",
        {"A": "Não se fala de partidos nem de rejeição da laicidade.",
         "C": "\"Estruturas decisórias\" e \"dialogicidade\" não correspondem ao que o texto diz.",
         "D": "O texto não diz que faltam direitos na Constituição (a liberdade religiosa é garantida).",
         "E": "Não se fala de relações políticas efêmeras nem de fraqueza da identidade étnica dos fiéis."},
        "Traduza o texto em duas ideias simples: \"grupos separados, sem organização\" + \"preconceito\". Depois procure a alternativa que diz isso com palavras mais difíceis.",
        [rec("preconceito_afro", "correta"), rec("intolerancia_br", "dica"), rec("desc74", "analise", "Descomplica"), rec("ass74", "C", "Plataforma Assaad")],
        [cl(SOC, SOCC, "Relações étnico-raciais", "Racismo e invisibilização das religiões afro-brasileiras"),
         cl(SOC, SOCC, "Cultura, identidade e alteridade", "Intolerância religiosa e recusa da alteridade")],
        "**Objetivo:** interpretar os fatores sociais da invisibilização das religiões afro-brasileiras.\n\n**O que facilita:** o texto é curto e direto.\n\n**O que dificulta:** as alternativas usam vocabulário abstrato (\"coesão representativa\", \"alteridade\", \"dialogicidade\"), e é preciso traduzi-las.\n\n" + inepch("H11", "difícil", 687),
        "Apresente o Dia Nacional de Combate à Intolerância Religiosa (21 de janeiro) e a história de Mãe Gilda, que deu origem à data. Peça que os alunos pesquisem casos e leis sobre o tema.",
        "Casos de ataques a terreiros continuam sendo registrados no Brasil, e a intolerância religiosa é crime. A questão 20 desta prova trata da \"língua de santo\" e conversa com esta.",
        recp("preconceito_afro", "intolerancia_br"),
        (DESC.format(s=S[74]), ASS[74])),
    "75": mc(
        "O texto, de um livro de biogeografia, diz que a partir do século XIX e sobretudo no século XX começou o uso de **produtos sintéticos** na agricultura e que, no Brasil, nas décadas de 1960 e 1970, os **inseticidas** ganharam espaço no mercado de defensivos agrícolas.\n\nA pergunta: o que essa mudança técnica fez **diminuir** nos espaços agrícolas?",
        "Inseticidas matam insetos, mas não só as pragas: atingem também **abelhas, borboletas e outros insetos polinizadores**, essenciais para muitas plantas darem frutos. Por isso, o uso intenso reduziu a **diversidade de polinizadores naturais**. Resposta **B**.",
        {"A": "Inseticidas não agem sobre as camadas do solo.",
         "C": "A contaminação dos lençóis freáticos **aumentou**, não diminuiu.",
         "D": "No curto prazo, os defensivos foram usados justamente para **aumentar** a produtividade.",
         "E": "Erosão laminar depende de chuva, relevo e cobertura do solo, não de inseticidas."},
        "Atenção ao verbo da pergunta: **diminuição**. Contaminação aumentou; o que diminuiu foram os insetos úteis.",
        [rec("polinizador", "correta"), rec("pesticida", "C"), rec("desc75", "analise", "Descomplica")],
        [cl(GEO, DOM, "As questões ambientais contemporâneas", "Inseticidas e perda de polinizadores"),
         cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Modernização agrícola e uso de agrotóxicos")],
        "**Objetivo:** relacionar uma mudança técnica na agricultura a um impacto ambiental.\n\n**O que facilita:** a ligação inseticida → insetos.\n\n**O que dificulta:** C é verdadeira como impacto, mas é um **aumento**; quem não lê \"diminuição\" erra.\n\n" + inepch("H19", "mediana", 591),
        "Peça que os alunos pesquisem quais alimentos dependem de polinização por insetos (café, maçã, maracujá, cacau) e discutam o que aconteceria sem eles.",
        "A morte de abelhas ligada a agrotóxicos é tema de pesquisas e reportagens no Brasil, e o uso de alguns inseticidas é discutido por órgãos reguladores.",
        recp("polinizador", "pesticida"),
        (DESC.format(s=S[75]), AT.format(p=60783))),
    "76": mc(
        "O texto é do filósofo italiano **Norberto Bobbio**, do livro *A era dos direitos*. Ele diz que os direitos humanos são uma **classe variável**: a lista muda com as **condições históricas** (necessidades, interesses, quem está no poder, técnicas disponíveis). Direitos ditos absolutos no século XVIII foram limitados depois, e direitos que nem eram mencionados, como os **direitos sociais**, hoje são proclamados.\n\nA pergunta: por que, para o autor, os direitos humanos são variáveis?",
        "Para Bobbio, os direitos não caem do céu nem são eternos: são **construídos pela sociedade** ao longo da história, por acordos e lutas, e por isso mudam. Ou seja, são **convenções coletivas**. Resposta **C**.",
        {"A": "Eles não surgem espontaneamente; dependem de interesses, lutas e condições históricas.",
         "B": "\"Atemporais\" é o oposto do que o texto diz.",
         "D": "O texto não fala de origem religiosa.",
         "E": "Os direitos mudam com as relações de poder, mas o texto não os trata como simples **imposição** de um grupo."},
        "Se algo **muda com a história**, não pode ser natural ou eterno. Pense em algo **construído pelas pessoas**.",
        [rec("filo_dh", "correta"), rec("ordenamento", "dica"), rec("ass76", "analise", "Plataforma Assaad")],
        [cl(FIL, FILC, "Filosofia política", "Bobbio: historicidade dos direitos humanos"),
         cl(FIL, ORG, "A luta pela conquista de direitos pelos cidadãos", "Gerações de direitos: civis, políticos e sociais")],
        "**Objetivo:** compreender a tese da historicidade dos direitos humanos.\n\n**O que facilita:** o texto repete que os direitos mudam.\n\n**O que dificulta:** E parece razoável, porque o texto cita \"classes no poder\"; mas \"imposição\" vai além do que Bobbio diz.\n\n" + inepch("H22", "difícil", 678),
        "Compare a Declaração dos Direitos do Homem e do Cidadão (1789) com a Declaração Universal dos Direitos Humanos (1948). Que direitos aparecem só na segunda?",
        "Debates atuais sobre direitos digitais, como proteção de dados e acesso à internet, mostram que a lista de direitos continua mudando, como Bobbio previa.",
        recp("filo_dh"),
        (ASS[76], TM)),
    "77": mc(
        "A charge mostra, à esquerda, um carro elétrico verde, num cenário limpo e ensolarado. À direita, do outro lado de um muro, **trabalhadores carregam o cabo da tomada** num cenário escuro, com fumaça e destruição. O texto, \"Carro elétrico, uma miragem ecológica\", diz que trocar o petróleo pela eletricidade faz os transportes dependerem de cerca de **trinta metais raros** (gálio, cobalto, tungstênio, terras-raras), encontrados em quantidades ínfimas nas minas.\n\nA pergunta: que contradição os textos apontam no uso dessa tecnologia alternativa?",
        "O carro elétrico parece limpo, mas depende de **metais extraídos da natureza em minas**, que **não se renovam** e cuja mineração causa poluição e destruição em outros lugares. A tecnologia \"verde\" depende de **fontes não renováveis**. Resposta **A**.",
        {"B": "O texto não fala de padronização da produção.",
         "C": "A mão de obra qualificada não é o problema apontado; a charge até mostra trabalho pesado e precário.",
         "D": "Legislação não é mencionada.",
         "E": "Materiais recicláveis seriam uma solução, não a contradição."},
        "Charge dividida em dois lados = **contraste**. O lado escondido (mineração) revela o custo da tecnologia que parece limpa.",
        [rec("terras_raras", "correta"), rec("bateria_ve", "dica"), rec("ass77", "analise", "Plataforma Assaad")],
        [cl(GEO, DOM, "Origem e evolução do conceito de sustentabilidade", "Carro elétrico e dependência de minerais não renováveis"),
         cl(GEO, DOM, "As questões ambientais contemporâneas", "Mineração de metais raros e impactos socioambientais")],
        "**Objetivo:** reconhecer contradições da transição energética.\n\n**O que facilita:** a charge mostra claramente os dois lados.\n\n**O que dificulta:** E pode atrair quem pensa em sustentabilidade de forma genérica.\n\n" + inepch("H28", "fácil", 541),
        "Proponha um debate: carro elétrico é sustentável? Divida a turma entre os que defendem e os que criticam, usando dados de emissões, mineração e reciclagem de baterias.",
        "A disputa por minerais críticos (lítio, cobalto, terras-raras) virou tema de geopolítica. O Brasil tem reservas de alguns deles e discute como explorá-las com menos impacto.",
        recp("terras_raras", "bateria_ve"),
        (ASS[77], TM)),
    "78": mc(
        "O texto fala da **Roda dos Expostos** de Salvador, criada em 1726: um mecanismo para receber **recém-nascidos abandonados**. A assistência se baseava em práticas **caritativas**, paternalistas e imediatistas, voltadas ao cuidado básico da criança e, sobretudo, à **salvação da sua alma pelo batismo**, por causa da alta mortalidade.\n\nA pergunta: como a instituição se justificava?",
        "A Roda existia pela **caridade cristã** e pela preocupação de **batizar** as crianças antes que morressem, garantindo a \"salvação da alma\". É uma justificativa ao mesmo tempo social (acolher) e religiosa (batizar): um **preceito sociorreligioso**. Resposta **B**.",
        {"A": "A ideia moderna de direitos humanos não existia no Brasil do século XVIII.",
         "C": "A Roda era **anônima**: servia justamente para esconder quem deixava a criança, não para reconhecer laços familiares.",
         "D": "Não havia base técnico-científica; a assistência era caritativa.",
         "E": "Abolicionismo é um movimento do século XIX e não tem relação com a Roda."},
        "Cuidado com o **anacronismo**: não aplique ideias de hoje (direitos humanos, ciência) ao século XVIII. O texto diz \"caritativas\" e \"batismo\".",
        [rec("roda_expostos", "correta"), rec("desc78", "analise", "Descomplica"), rec("tm_d1", "C", "Toda Matéria")],
        [cl(HIS, HISC, "Brasil Colônia", "Roda dos Expostos: caridade e religião no Brasil colonial"),
         cl(HIS, DIV, "Cultura Material e imaterial", "Instituições de assistência e mentalidade religiosa")],
        "**Objetivo:** reconhecer a mentalidade que justificava uma instituição colonial.\n\n**O que facilita:** \"caritativas\" e \"batismo\" estão no texto.\n\n**O que dificulta:** A atrai quem projeta valores atuais no passado.\n\n" + inepch("H11", "mediana", 602),
        "Compare a Roda dos Expostos com o ECA (1990) e com a entrega legal de bebês para adoção. O que mudou na forma de proteger crianças abandonadas?",
        "A lei brasileira hoje permite que a gestante entregue o bebê para adoção de forma legal e sigilosa, pela Vara da Infância, uma alternativa ao abandono.",
        recp("roda_expostos"),
        (DESC.format(s=S[78]), AT.format(p=60771), TM)),
    "79": mc(
        "O texto é do filósofo inglês **Jeremy Bentham**, fundador do **utilitarismo**. Ele diz que a missão dos governantes é **promover a felicidade da sociedade**, punindo e recompensando. A necessidade de punir uma ação é **proporcional** ao quanto ela perturba a felicidade. E felicidade é desfrutar prazeres e estar livre de dores.\n\nA pergunta: que perspectiva de justiça surge da relação entre punição e felicidade?",
        "Para Bentham, a punição **não vale por si mesma**: ela é um **instrumento** para alcançar um objetivo, a maior felicidade da sociedade. Justiça, aqui, é usar os **meios** adequados (punir na medida certa) para atingir um **fim** (felicidade). Resposta **A**.",
        {"B": "A ideia de dever imposto por regras é mais próxima de Kant, que é o oposto do utilitarismo.",
         "C": "Bentham não fundamenta direitos em princípios superiores; ele criticava os \"direitos naturais\".",
         "D": "\"Prescrição\" e \"parâmetros\" não descrevem a relação punição-felicidade.",
         "E": "Bentham não se apoia em costumes; seu critério é a utilidade (prazer e dor)."},
        "Utilitarismo = vale o que produz **mais felicidade**. Logo, as ações (inclusive punir) são **meios** para esse **fim**.",
        [rec("utilitarismo", "correta"), rec("bentham", "enunciado"), rec("desc79", "analise", "Descomplica"), rec("ass79", "B", "Plataforma Assaad")],
        [cl(FIL, FILC, "Ética e moral", "Bentham: utilitarismo e justiça como meio para a felicidade"),
         cl(FIL, FILC, "Filosofia moderna", "Utilitarismo e direito penal")],
        "**Objetivo:** reconhecer a lógica consequencialista do utilitarismo aplicada à justiça.\n\n**O que facilita:** a frase \"a missão dos governantes consiste em promover a felicidade\".\n\n**O que dificulta:** as alternativas são abstratas e parecidas; B confunde utilitarismo com ética do dever. É uma das mais difíceis da prova pela escala do INEP.\n\n" + inepch("H12", "dificílima", 748),
        "Apresente um dilema (ex.: punir com rigor um pequeno furto para dar exemplo) e peça que os alunos o analisem como Bentham (consequências) e como Kant (dever). Compare as respostas.",
        "Discussões sobre penas alternativas e reincidência criminal usam argumentos utilitaristas: qual punição produz mais segurança e menos sofrimento para a sociedade?",
        recp("utilitarismo", "bentham"),
        (DESC.format(s=S[79]), ASS[79])),
    "80": mc(
        "O texto define **cidade sustentável**: uma cidade cuja sociedade tem consciência de que transforma o espaço e não trata a natureza como simples objeto, combinando **prudência ecológica**, eficiência energética e equidade socioespacial.\n\nA pergunta: que medida pública **contradiz** esse modelo?",
        "**Canalizar rios e córregos** (colocá-los em canais de concreto, muitas vezes sob avenidas) trata o rio como obstáculo, impermeabiliza o leito e acelera a água, o que pode **agravar enchentes** rio abaixo. É uma intervenção que não respeita os processos naturais, contrária à \"prudência ecológica\". Resposta **C**.",
        {"A": "Coleta seletiva é uma medida **a favor** da sustentabilidade.",
         "B": "Reaproveitar a água da chuva economiza recursos; é coerente com o modelo.",
         "D": "Árvores melhoram o clima urbano e a drenagem.",
         "E": "Educação ambiental forma a \"consciência\" que o texto pede."},
        "Atenção ao verbo **contradiz**: quatro alternativas são boas práticas; procure a que vai **contra** a natureza.",
        [rec("inundacao", "correta"), rec("drenagem_alt", "B"), rec("desc80", "analise", "Descomplica"), rec("ass80", "dica", "Plataforma Assaad")],
        [cl(GEO, ORG, "Vida urbana", "Cidade sustentável e canalização de rios"),
         cl(GEO, DOM, "Origem e evolução do conceito de sustentabilidade", "Drenagem urbana e prudência ecológica")],
        "**Objetivo:** aplicar o conceito de cidade sustentável para avaliar políticas urbanas.\n\n**O que facilita:** quatro alternativas são práticas conhecidas como sustentáveis.\n\n**O que dificulta:** muitos alunos veem a canalização como obra de melhoria, sem conhecer seus efeitos.\n\n" + inepch("H30", "mediana", 588),
        "Mostre fotos de rios canalizados de uma grande cidade brasileira e de projetos de renaturalização de rios em outros países. Discuta os prós e contras de cada solução.",
        "Enchentes em cidades brasileiras reacenderam o debate sobre drenagem: piscinões, parques alagáveis e renaturalização de rios aparecem como alternativas à canalização.",
        recp("inundacao", "drenagem_alt"),
        ("https://descomplica.com.br/gabarito-enem/questoes/?p=15028", ASS[80])),
}

salvar(PROVA, F)
