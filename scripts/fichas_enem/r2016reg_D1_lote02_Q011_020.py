#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 11 a 20 (Ciências Humanas).

As resoluções publicadas estão registradas em r2016reg_D1_comum.py (endereços copiados das buscas).
Q15 e Q16, que antes ficaram sem resolução específica, ganharam link na 2ª rodada de buscas (registrado no comum).
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import FIL, GEO, HIS, SOC, PROVA, fontes, inep, nota, recs, recsp

FC = "Filosofia: períodos e temas (complemento)"
HC = "História: períodos e historiografia (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"
GC = "Geografia: conceitos e população (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
PROD = "Características e transformações das estruturas produtivas"
AMB = "Os domínios naturais e a relação do ser humano com o ambiente"

F = {
    "11": mc(
        "Texto I: foto do site do Iphan com as mãos de um artesão esculpindo em madeira o corpo de um instrumento de cordas, cercado de lascas. Texto II: a escolha de novos bens e de novas formas de conceber o patrimônio cultural permite que diferentes grupos sociais, com as leis do Estado e o apoio de especialistas, revejam seu passado e definam o que querem guardar como próprio e identitário.\n\nA pergunta: bens como o da imagem se identificam como o quê?",
        "A foto não destaca um objeto pronto, mas o **saber fazer**: as mãos, a ferramenta, o modo de trabalhar a madeira. Esse saber, passado de geração em geração, é um **conhecimento tradicional**, protegido como patrimônio **imaterial** (os \"novos bens\" de que fala o Texto II). Resposta **E**.",
        {"A": "Não há indicação de uso religioso do instrumento.",
         "B": "Herança material seria o objeto em si (um prédio, uma peça de museu); a imagem mostra o processo de fazer.",
         "C": "Objeto arqueológico é vestígio antigo escavado; aqui o ofício está vivo.",
         "D": "O patrimônio é protegido justamente por seu valor cultural, não por ser vendável."},
        "A foto mostra um objeto pronto ou alguém fazendo algo? O que se protege quando se registra um ofício?",
        recs(11),
        [cl(HIS, DIV, "Cultura Material e imaterial", "Patrimônio imaterial: saberes e modos de fazer"),
         cl(HIS, HC, "Historiografia e fontes históricas", "Novas concepções de patrimônio e identidade de grupos")],
        "**Objetivo:** distinguir patrimônio material e imaterial.\n\n**O que facilita:** a imagem centrada nas mãos e no trabalho.\n\n**O que dificulta:** B atrai quem vê a madeira e o instrumento como \"coisa\" e esquece que o foco é o saber."
        + nota(11) + inep(11),
        "Peça que a turma pesquise um bem imaterial registrado pelo Iphan na sua região (festa, ofício, forma de expressão) e apresente quem o mantém vivo.",
        "O Iphan mantém os Livros de Registro dos Saberes, das Celebrações, das Formas de Expressão e dos Lugares, criados pelo Decreto 3.551, de 2000.",
        recsp(11),
        fontes(11)),
    "12": mc(
        "Le Monde Diplomatique: em maio de 2014, a China instalou a plataforma de perfuração de petróleo HYSY-981 em **águas contestadas** do Mar da China Meridional. Para observadores ocidentais, Pequim quis mostrar que pode impor seu controle e dissuadir outros países, como Vietnã e Filipinas, de reivindicar o direito de explorar essas águas.\n\nA pergunta: o conflito tem foco em quê?",
        "Vários países disputam **a quem pertencem** aquelas águas e seus recursos (petróleo, pesca). Instalar a plataforma é um ato de afirmação de soberania. O foco é a **jurisdição da soberania territorial** (quem tem autoridade sobre o espaço marítimo). Resposta **D**.",
        {"A": "\"Zonas econômicas especiais\" são áreas com regras fiscais próprias dentro de um país (como Shenzhen); não é disso que o texto trata.",
         "B": "A tecnologia da plataforma não é o ponto; o conflito é sobre o direito de usá-la ali.",
         "C": "O texto não fala de comércio, e sim de controle de território e de exploração de recursos.",
         "E": "Nenhum país está bloqueando a produção industrial de outro."},
        "Releia: \"águas contestadas\", \"impor seu controle\", \"reivindicações\". O que está sendo disputado?",
        recs(12),
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Disputas no Mar da China Meridional"),
         cl(GEO, GC, "Conceitos geográficos (espaço, lugar, território, paisagem, região)", "Território marítimo, mar territorial e zona econômica exclusiva")],
        "**Objetivo:** identificar uma disputa territorial ligada a recursos naturais.\n\n**O que facilita:** o vocabulário de disputa no texto.\n\n**O que dificulta:** A usa um termo técnico parecido com \"zona econômica exclusiva\" e pode confundir."
        + nota(12) + inep(12),
        "Mostre num mapa a \"linha de nove traços\" reivindicada pela China e as zonas econômicas exclusivas dos vizinhos; explique o que diz a Convenção da ONU sobre o Direito do Mar.",
        "Em 2016 um tribunal arbitral em Haia decidiu a favor das Filipinas contra as reivindicações chinesas, mas a China não reconheceu a decisão.",
        recsp(12),
        fontes(12)),
    "13": mc(
        "Padrós: a **Operação Condor** está ligada às ditaduras civil-militares do Cone Sul entre as décadas de 1960 e 1980 (Brasil, Paraguai, Argentina, Bolívia, Uruguai, Chile). Todas se basearam na Doutrina de Segurança Nacional: anticomunismo, identificação do \"inimigo interno\", papel político das Forças Armadas e fronteiras ideológicas.\n\nA pergunta: considerando esse contexto, a operação coordenava o quê?",
        "Se o inimigo era \"interno\" (opositores tachados de comunistas) e as fronteiras eram ideológicas, as ditaduras passaram a **trocar informações e prisioneiros**, sequestrando e matando opositores exilados nos países vizinhos. A Operação Condor coordenava a **repressão de ativistas oposicionistas**. Resposta **D**.",
        {"A": "A operação não visava mudar fronteiras; as \"fronteiras ideológicas\" do texto são uma ideia, não limites territoriais.",
         "B": "É o contrário: os exilados eram perseguidos, não protegidos.",
         "C": "A operação contou com o apoio dos EUA, não pretendia impedir sua interferência.",
         "E": "Os governos já estavam implantados; a operação servia para mantê-los, reprimindo a oposição."},
        "Quem era o \"inimigo interno\" para as ditaduras? O que acontece quando vários países se unem contra ele?",
        recs(13),
        [cl(HIS, ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Operação Condor e as ditaduras do Cone Sul"),
         cl(HIS, HC, "Ditadura militar (1964-1985)", "Doutrina de Segurança Nacional e repressão")],
        "**Objetivo:** relacionar a Doutrina de Segurança Nacional à cooperação repressiva entre as ditaduras.\n\n**O que facilita:** a expressão \"inimigo interno\".\n\n**O que dificulta:** A pode atrair quem lê \"fronteiras\" no sentido literal."
        + nota(13) + inep(13),
        "Apresente casos documentados da Operação Condor (por exemplo, o sequestro de uruguaios em Porto Alegre em 1978) e discuta o papel dos arquivos abertos depois das ditaduras.",
        "Em 2016 um tribunal argentino condenou ex-militares pela Operação Condor, reconhecendo-a como associação criminosa entre ditaduras.",
        recsp(13),
        fontes(13)),
    "14": mc(
        "Romita: a regulação das relações de trabalho é uma engrenagem em que tudo se ajusta. A **Justiça do Trabalho** é uma peça; a presença de representantes classistas e o poder normativo também fazem parte dela. Instituída pela Constituição de 1934, ela só se firmou no **Estado Novo** (1937).\n\nA pergunta: qual era o objetivo da criação dessa instituição?",
        "No Estado Novo, Vargas buscava **controlar** a relação entre patrões e empregados: sindicatos únicos ligados ao Estado, CLT e uma Justiça que resolvesse os conflitos dentro das regras oficiais, evitando greves e confronto aberto. O objetivo era **ordenar os conflitos laborais**. Resposta **B**.",
        {"A": "O Estado Novo reprimia greves e protestos; não queria legitimá-los.",
         "C": "Vargas impôs o sindicato **único** por categoria, vinculado ao Ministério do Trabalho; não houve pluralidade.",
         "D": "O Estado Novo era autoritário e intervencionista, contrário aos princípios liberais.",
         "E": "A Justiça do Trabalho julga conflitos; não unifica salários (o salário mínimo foi outra medida)."},
        "O Estado Novo queria greves ou queria controle? Que papel uma \"Justiça\" do trabalho cumpre nesse projeto?",
        recs(14),
        [cl(HIS, HC, "Era Vargas", "Justiça do Trabalho, CLT e controle dos conflitos trabalhistas"),
         cl(HIS, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Trabalhismo e corporativismo no Estado Novo")],
        "**Objetivo:** reconhecer o caráter de controle da legislação trabalhista varguista.\n\n**O que facilita:** a imagem de \"engrenagem\" em que tudo se ajusta.\n\n**O que dificulta:** A e C soam como direitos trabalhistas e atraem quem associa Vargas apenas a conquistas."
        + nota(14) + inep(14),
        "Compare com a turma a visão de Vargas como \"pai dos pobres\" e a de controle dos trabalhadores; use trechos da CLT e notícias da época.",
        "A reforma trabalhista de 2017 mudou regras da CLT, e a Justiça do Trabalho segue no centro dos debates sobre conflitos entre empresas e trabalhadores.",
        recsp(14),
        fontes(14)),
    "15": mc(
        "Adorno e Horkheimer: hoje a indústria cultural herdou a \"democracia\" dos pioneiros e empresários. Todos são livres para dançar e se divertir, como são livres para entrar em qualquer seita. Mas a liberdade de escolha da ideologia, que sempre reflete a coerção econômica, revela-se **a liberdade de escolher o que é sempre a mesma coisa**.\n\nA pergunta: segundo o texto, a liberdade de escolha na civilização ocidental é o quê?",
        "Se toda escolha é entre produtos padronizados pela mesma indústria e determinados pela economia, a liberdade é só aparente. Para a Escola de Frankfurt, a liberdade de escolha contemporânea é uma **ilusão**. Resposta **E**.",
        {"A": "O texto não trata a liberdade como herança social valiosa; mostra que ela é esvaziada.",
         "B": "Não é apresentada como conquista política, e sim como efeito da coerção econômica.",
         "C": "Não há relação com moralidade; o determinante é a economia.",
         "D": "Os autores criticam justamente a ideia de que essa liberdade seja uma conquista."},
        "Se você pode escolher entre dez opções que são todas iguais, você é realmente livre?",
        recs(15),
        [cl(SOC, SC, "Indústria cultural e meios de comunicação", "Escola de Frankfurt: padronização e falsa liberdade"),
         cl(FIL, FC, "Filosofia contemporânea", "Adorno e Horkheimer, Dialética do esclarecimento")],
        "**Objetivo:** reconhecer a crítica da Escola de Frankfurt à indústria cultural.\n\n**O que facilita:** a frase final do texto (\"escolher o que é sempre a mesma coisa\").\n\n**O que dificulta:** D pode atrair quem não percebe o tom crítico."
        + nota(15, "a frase final diz que a liberdade é escolher \"sempre a mesma coisa\", logo é só aparente (ilusão)",
               "eliminação: A, B, C e D apresentam a liberdade como algo positivo ou real, o que contraria o tom crítico do texto; sobra E")
        + inep(15),
        "Peça que a turma compare as músicas mais tocadas do momento e discuta se elas são variadas ou padronizadas, ligando ao conceito de indústria cultural.",
        "Os algoritmos de recomendação das plataformas de streaming reacenderam o debate sobre padronização do gosto e liberdade de escolha.",
        recsp(15),
        fontes(15)),
    "16": mc(
        "Mapa \"Parceria Transpacífica\" (TPP, sigla em inglês): países destacados em volta do Oceano Pacífico — Canadá, Estados Unidos, México, Peru, Chile, Japão, Vietnã, Malásia, Cingapura, Brunei, Austrália e Nova Zelândia.\n\nA pergunta: nas redes produtivas atuais, o bloco tem composição estratégica por reunir países com quê?",
        "O bloco junta economias muito diferentes: países ricos com capital e tecnologia (EUA, Japão, Canadá, Austrália), países com mão de obra mais barata (Vietnã, México, Malásia) e grandes exportadores de recursos naturais (Chile, Peru). Cada um oferece uma vantagem que **completa** a do outro na cadeia produtiva. Resposta **E**: **vantagens locacionais complementares**.",
        {"A": "Os padrões sociais são muito desiguais (Japão x Vietnã, Canadá x Peru).",
         "B": "Não há moeda única nem sistema monetário integrado no TPP.",
         "C": "Só parte dos países tem alto desenvolvimento tecnológico.",
         "D": "As culturas são muito diferentes (América, Ásia, Oceania)."},
        "Os países do mapa são parecidos ou diferentes entre si? Por que a diferença pode ser útil num acordo comercial?",
        recs(16),
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Blocos econômicos e cadeias produtivas globais: Parceria Transpacífica"),
         cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Acordos comerciais regionais no Pacífico")],
        "**Objetivo:** relacionar blocos econômicos à divisão internacional da produção.\n\n**O que facilita:** reconhecer no mapa países muito diferentes.\n\n**O que dificulta:** C atrai quem pensa só nos EUA e no Japão."
        + nota(16, "pelo mapa: o bloco reúne países ricos, emergentes asiáticos e exportadores de matéria-prima, ou seja, perfis diferentes que se complementam",
               "eliminação: A, B, C e D exigem semelhança entre os países (renda, moeda, tecnologia, cultura), que o mapa desmente; sobra E")
        + inep(16),
        "Peça que cada grupo escolha um país do mapa e descubra o que ele exporta e importa; depois montem juntos uma cadeia produtiva possível.",
        "Os EUA saíram do acordo em 2017; os outros onze países o mantiveram com o nome de CPTPP, e o Reino Unido aderiu depois.",
        recsp(16),
        fontes(16)),
    "17": mc(
        "Logotipo da ONU: o mapa-múndi visto de cima do Polo Norte, com círculos concêntricos e linhas retas saindo do centro, cercado por ramos de oliveira. A pergunta: que figura ilustra o modelo dessa projeção cartográfica?\n\nAlternativas (figuras): A) um plano tocando o globo no polo; B) um cone sobre o globo; C) um cilindro vertical envolvendo o globo; D) um plano inclinado tocando o globo num ponto qualquer; E) um cilindro deitado (transverso) envolvendo o globo.",
        "No logotipo, o Polo Norte está no centro, os paralelos viram círculos concêntricos e os meridianos viram retas que saem do centro. Isso é uma projeção **azimutal (plana) polar**: o globo é projetado num **plano tangente ao polo**. Resposta **A**.",
        {"B": "A projeção cônica gera paralelos em arcos e meridianos convergindo, mas não mostra o mundo inteiro em volta de um polo central como no logotipo.",
         "C": "A projeção cilíndrica (como a de Mercator) gera um retângulo com meridianos e paralelos retos e perpendiculares.",
         "D": "Um plano tangente a outro ponto (projeção azimutal oblíqua) não deixaria o polo no centro.",
         "E": "O cilindro transverso gera outra malha retangular, não círculos concêntricos."},
        "Onde está o Polo Norte no logotipo? Que superfície encostada no globo deixaria o polo exatamente no centro?",
        recs(17),
        [cl(GEO, "Representação espacial", "Projeções cartográficas", "Projeção azimutal polar no logotipo da ONU")],
        "**Objetivo:** associar uma representação do mundo ao tipo de projeção.\n\n**O que facilita:** os círculos concêntricos no logotipo.\n\n**O que dificulta:** D também é plana e exige atenção ao ponto de contato."
        + nota(17) + inep(17),
        "Use uma lanterna, uma bola com desenho de continentes e papel em três formas (plano, cone, cilindro) para mostrar como cada projeção nasce.",
        "A ONU usa a projeção azimutal equidistante centrada no Polo Norte, que deixa o polo, e não um país, no centro do mapa.",
        recsp(17),
        fontes(17)),
    "18": mc(
        "Bertha Becker: pelo Protocolo de Quioto, os países industrializados deveriam reduzir suas emissões em 5,2% em relação a 1990. Como isso custa caro, a solução foi o **comércio internacional de créditos de carbono**: quem reduz abaixo da meta vende créditos a quem não consegue.\n\nA pergunta: as críticas a essa compensação dizem que ela promove o quê?",
        "Com dinheiro, um país ou empresa rica pode **comprar** o direito de continuar poluindo, enquanto outros (em geral mais pobres) reduzem ou preservam. O impacto ambiental fica **desigualmente distribuído**. Resposta **D**.",
        {"A": "O mecanismo permite manter o consumo nos países ricos; não força sua retração.",
         "B": "O comércio de créditos é um acordo negociado; a crítica principal não é diplomática.",
         "C": "A crítica não é sobre lucros na produção de energia.",
         "E": "O mecanismo foi pensado justamente para **reduzir custos** e não frear o crescimento."},
        "Se um país rico paga para continuar emitindo, onde fica a poluição? E quem fica com o esforço de reduzir?",
        recs(18),
        [cl(GEO, AMB, "As questões ambientais contemporâneas", "Protocolo de Quioto e mercado de créditos de carbono"),
         cl(GEO, AMB, "Origem e evolução do conceito de sustentabilidade", "Críticas ao \"direito de poluir\"")],
        "**Objetivo:** avaliar criticamente uma política ambiental de mercado.\n\n**O que facilita:** entender que crédito de carbono é comprado.\n\n**O que dificulta:** E parece razoável para quem pensa só no custo econômico."
        + nota(18) + inep(18),
        "Faça uma simulação: dois \"países\" com metas e créditos; um pode pagar, outro não. Discuta quem polui mais ao final.",
        "O Brasil aprovou em 2024 a lei que cria o mercado regulado de carbono (Sistema Brasileiro de Comércio de Emissões).",
        recsp(18),
        fontes(18)),
    "19": mc(
        "Haesbaert e Porto-Gonçalves: muitos países periféricos dependem das **remessas** enviadas por seus emigrantes nos países centrais. Segundo a ONU, a Índia recebe 10 bilhões de dólares, o México 9,9 bilhões e as Filipinas 8,4 bilhões.\n\nA pergunta: que aspecto do mundo globalizado facilitou esse processo na virada do século XX para o XXI?",
        "Enviar dinheiro de um país a outro ficou rápido e barato com bancos e serviços de transferência **conectados por redes de comunicação** (internet, sistemas eletrônicos). Esse avanço técnico permite que o salário de um imigrante chegue à família em minutos. Resposta **B**.",
        {"A": "Integração cultural não explica a transferência de dinheiro.",
         "C": "Barreiras alfandegárias afetam mercadorias, não remessas de dinheiro de pessoas.",
         "D": "A flexibilização trabalhista pode afetar os imigrantes, mas não facilita o envio do dinheiro.",
         "E": "Desconcentração da produção tende a gerar emprego nos países periféricos, o que reduziria a emigração, não as remessas."},
        "Como um imigrante manda dinheiro para a família hoje? O que tornou isso possível?",
        recs(19),
        [cl(GEO, PROD, "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais", "Remessas de imigrantes e meio técnico-científico-informacional"),
         cl(GEO, GC, "População e demografia", "Migrações internacionais e remessas")],
        "**Objetivo:** relacionar fluxos financeiros a avanços técnicos da globalização.\n\n**O que facilita:** pensar em como o dinheiro viaja.\n\n**O que dificulta:** C e D falam de globalização e atraem quem não liga a alternativa ao processo específico (envio de dinheiro)."
        + nota(19) + inep(19),
        "Peça que a turma pesquise quanto as remessas representam no PIB de países como Honduras, Filipinas ou Haiti.",
        "Segundo o Banco Mundial, a Índia continua sendo o país que mais recebe remessas de emigrantes no mundo.",
        recsp(19),
        fontes(19)),
    "20": mc(
        "Descartes, *Regras para a orientação do espírito*: nunca seremos matemáticos, mesmo sabendo de cor todas as demonstrações dos outros, se não formos capazes de resolver problemas; nem filósofos, por ter lido todos os raciocínios de Platão e Aristóteles, sem conseguir formar um juízo sólido. Pareceríamos ter aprendido não ciências, mas **histórias**.\n\nA pergunta: para o autor, o conhecimento é resultado do quê?",
        "Para Descartes, decorar o que outros pensaram não é conhecer. O verdadeiro saber vem do **próprio sujeito** que pensa, julga e resolve problemas com a razão (\"penso, logo existo\"). É a **autonomia do sujeito pensante**. Resposta **D**.",
        {"A": "Descartes é racionalista; desconfia dos sentidos, então o conhecimento não vem principalmente da experiência empírica.",
         "B": "É o contrário: ler Platão e Aristóteles sem pensar por si só gera \"histórias\".",
         "C": "Descartes critica aceitar ideias por autoridade.",
         "E": "O texto é sobre conhecimento, não sobre moral."},
        "O texto valoriza decorar o que os outros pensaram ou pensar por conta própria?",
        recs(20),
        [cl(FIL, FC, "Filosofia moderna", "Descartes: racionalismo e autonomia da razão"),
         cl(FIL, FC, "Teoria do conhecimento", "Conhecer x memorizar a tradição")],
        "**Objetivo:** reconhecer o racionalismo cartesiano e a valorização do sujeito.\n\n**O que facilita:** o texto é claro na crítica à memorização.\n\n**O que dificulta:** A atrai quem confunde \"resolver problemas\" com experimento."
        + nota(20) + inep(20),
        "Proponha um problema novo (de lógica ou matemática) e compare: quem decorou fórmulas x quem entendeu o raciocínio. Ligue ao texto.",
        "Ferramentas de inteligência artificial reacenderam o debate escolar sobre a diferença entre ter acesso a respostas prontas e saber pensar.",
        recsp(20),
        fontes(20)),
}

salvar(PROVA, F)
