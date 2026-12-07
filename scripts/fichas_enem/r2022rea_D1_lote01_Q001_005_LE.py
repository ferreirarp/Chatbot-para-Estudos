#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 1º dia (caderno 1, azul): fichas das questões 1 a 5 (inglês e espanhol)."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D1_CD1"
ING, ESP = "Língua Inglesa", "Língua Espanhola"
LE = "Língua estrangeira: leitura e gramática (complemento)"
LIT = "Estudo do texto literário"
GEN = "associações entre concepções artísticas e procedimentos de construção do texto literário em seus gêneros (épico/narrativo, lírico e dramático) e formas diversas"
ARG = "Estudo do texto argumentativo, seus gêneros e recursos linguísticos"
AS = "https://plataformaassaad.com.br/"
GAB = "https://www.educamaisbrasil.com.br/educacao/enem/estao-disponiveis-os-gabaritos-do-enem-ppl-e-da-reaplicacao-2022"

# Resoluções da Plataforma Assaad (as URLs apareceram nas buscas desta sessão; o próprio site mistura "dia-1" e "dia-2" nos endereços)
novo("as1i", "Questão 1 (inglês) do ENEM 2022 PPL: infográfico sobre a moda, resolução comentada (Plataforma Assaad)", AS + "questao-01-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", "comentario")
novo("as2i", "Questão 2 (inglês) do ENEM 2022 PPL, resolução comentada (Plataforma Assaad)", AS + "questao-02-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", "comentario")
novo("as3i", "Questão 3 (inglês) do ENEM 2022 PPL, resolução comentada (Plataforma Assaad)", AS + "questao-03-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", "comentario")
novo("as4i", "Questão 4 (inglês) do ENEM 2022 PPL: diversidade cultural em cartum (Plataforma Assaad)", AS + "questao-04-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", "comentario")
novo("as5i", "Questão 5 (inglês) do ENEM 2022 PPL, resolução comentada (Plataforma Assaad)", AS + "questao-05-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", "comentario")
novo("as1e", "Questão 1 (espanhol) do ENEM 2022 PPL, resolução comentada (Plataforma Assaad)", AS + "questao-01-caderno-azul-do-enem-2022-ppl-dia-2-espanhol/", "comentario")
novo("as2e", "Questão 2 (espanhol) do ENEM 2022 PPL: canção sobre raízes locais (Plataforma Assaad)", AS + "questao-02-caderno-azul-do-enem-2022-ppl-dia-1-espanhol/", "comentario")
novo("as3e", "Questão 3 (espanhol) do ENEM 2022 PPL, resolução comentada (Plataforma Assaad)", AS + "questao-03-caderno-azul-do-enem-2022-ppl-dia-1-espanhol/", "comentario")
novo("as4e", "Questão 4 (espanhol) do ENEM 2022 PPL, resolução comentada (Plataforma Assaad)", AS + "questao-04-caderno-azul-do-enem-2022-ppl-dia-2-espanhol/", "comentario")
novo("as5e", "Questão 5 (espanhol) do ENEM 2022 PPL (Plataforma Assaad)", AS + "?p=18379", "comentario")
novo("dd1", "ENEM PPL 2022, Linguagens, questão 1 (Dudow)", "https://dudow.com.br/q/ENEM-PPL-Linguagens-e-Humana/2022/1", "comentario")
novo("dd2", "ENEM PPL 2022, Linguagens, questão 2 (Dudow)", "https://dudow.com.br/q/ENEM-PPL-Linguagens-e-Humana/2022/2", "comentario")
novo("qc_esp", "Questões de espanhol do ENEM 2022 PPL/reaplicação (Qconcursos)", "https://www.qconcursos.com/questoes-do-enem/provas/inep-2022-enem-exame-nacional-do-ensino-medio-espanhol-ppl-reaplicacao/questoes", "comentario")
novo("gab", "Gabaritos do ENEM PPL e da reaplicação 2022 são divulgados (Educa Mais Brasil)", GAB, "artigo")

F = {
    "1-ingles": mc(
        "Infográfico com o título **\"Fashion is the 2nd highest polluting industry in the world behind oil\"** (a moda é a 2ª indústria mais poluente do mundo, atrás apenas do petróleo). Abaixo vêm dados: 82 libras de resíduo têxtil por pessoa nos EUA; cerca de 80 bilhões de peças compradas por ano no mundo (400% a mais que duas décadas antes); sobras **jogadas fora ou despejadas** em países em desenvolvimento; gasto médio das famílias americanas com roupas.\n\nA pergunta: qual é a finalidade do infográfico?",
        "O título já diz a tese: a moda é uma das indústrias que **mais poluem**. Todos os números abaixo servem de prova disso: lixo têxtil, consumo exagerado, sobras descartadas. O infográfico existe para **mostrar como a indústria da moda agrava a poluição**. Resposta **A**.",
        {"B": "O crescimento da produção (400% em duas décadas) aparece, mas como **um dos dados** que sustentam a ideia central (a poluição), não como o tema do infográfico.",
         "C": "O petróleo (*oil*) aparece só como termo de comparação (\"behind oil\"). O texto não diz que a moda depende da indústria petrolífera.",
         "D": "A relação é ao contrário: é a moda que causa poluição, e não a poluição que afeta a confecção de roupas.",
         "E": "Os países em desenvolvimento aparecem como destino do **descarte** de sobras, não como novos mercados em que a moda investe."},
        "Em infográfico, o **título** costuma trazer a tese; os números e ícones abaixo são os argumentos. Desconfie de alternativas que pegam um dado isolado.",
        [rec("as1i", "correta", "Plataforma Assaad"), rec("dd1", "enunciado", "Dudow")],
        [cl(ING, ARG, "função sociocomunicativa do gênero", "Infográfico sobre a poluição causada pela indústria da moda"),
         cl(ING, LE, "Compreensão global do texto", "Relação entre o título e os dados do infográfico")],
        "**Objetivo:** reconhecer a finalidade de um infográfico que combina linguagem verbal e não verbal.\n\n**O que facilita:** o título em destaque resume a tese.\n\n**O que dificulta:** cada distrator usa um dado verdadeiro do infográfico (petróleo, aumento da produção, países em desenvolvimento), o que exige separar tese de argumento. A palavra *oil* é a armadilha mais óbvia (C).\n\n**Observação sobre os dados:** no banco, o texto das alternativas B, C e D aparece deslocado (o final de B foi parar em C, e assim por diante); a ficha segue a ordem da prova impressa.\n\n**Dados do INEP:** habilidade H7 (relacionar um texto em língua estrangeira, as estruturas linguísticas, sua função e seu uso social); dificuldade mediana (cerca de 579 pontos).",
        "Peça que os alunos separem, numa tabela, a **tese** (título) e os **argumentos** (cada dado). Depois, cada grupo monta um infográfico em inglês sobre o consumo de roupas da própria turma (quantas peças compram por ano, o que fazem com as que não usam).",
        "O deserto do Atacama, no Chile, virou depósito de roupas descartadas vindas de outros países, e o debate sobre *fast fashion*, brechós e reaproveitamento de tecidos ganhou espaço nos últimos anos.",
        recp("as1i"),
        (AS + "questao-01-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", "https://dudow.com.br/q/ENEM-PPL-Linguagens-e-Humana/2022/1", GAB)),
    "2-ingles": mc(
        "Trecho de *For Whom the Bell Tolls* (*Por quem os sinos dobram*), de Ernest Hemingway. O narrador diz: \"Como sabemos pouco do que há para saber. **Eu queria ir viver muito tempo, em vez de ir morrer hoje**, porque aprendi muito sobre a vida nesses quatro dias\". Ele queria ser velho para realmente saber, pensa se dá para continuar aprendendo e termina: **\"I wish there was more time\"** (queria que houvesse mais tempo).\n\nA pergunta: o que o narrador faz nessa passagem?",
        "O narrador sabe que **vai morrer hoje** e se entristece: justamente quando aprendeu muito sobre a vida, ela vai acabar. As frases com *I wish* (\"queria que...\") mostram desejo de algo impossível. Ele **lamenta sua condição**. Resposta **C**.",
        {"A": "Ele não reclama de envelhecer; ao contrário, **queria** ficar velho (\"I'd like to be an old man\").",
         "B": "Não há contentamento: o tom é de tristeza diante de uma morte próxima.",
         "D": "Ele diz o oposto de exibir sabedoria: \"pensei que sabia tantas coisas das quais não sei nada\".",
         "E": "Ele não anseia pela partida (a morte); deseja **viver mais** (\"I wish there was more time\")."},
        "A estrutura **I wish + passado** (\"I wish I were\", \"I wish there was\") expressa desejo de algo que **não** vai acontecer. Ela costuma indicar lamento.",
        [rec("as2i", "correta", "Plataforma Assaad"), rec("dd2", "enunciado", "Dudow")],
        [cl(ING, LIT, GEN, "Romance de Hemingway: reflexão de um personagem diante da morte"),
         cl(ING, LE, "Gramática em contexto", "Uso de I wish para expressar lamento")],
        "**Objetivo:** inferir a atitude do narrador a partir de marcas linguísticas.\n\n**O que facilita:** \"going to die today\" e \"I wish there was more time\" são explícitos.\n\n**O que dificulta:** \"I'd like to be an old man\" pode ser lido às pressas como queixa sobre a velhice (A), e \"I have learned much\" pode sugerir sabedoria (D). Quem não reconhece o valor de *I wish* perde o tom de lamento.\n\n**Dados do INEP:** habilidade H6 (usar a língua estrangeira para ampliar o acesso a informações, tecnologias e culturas); difícil (cerca de 620 pontos).",
        "Escreva no quadro frases com *I wish* (\"I wish I had more time\", \"I wish I were older\") e peça que os alunos digam o que a pessoa **realmente** vive. Depois, contextualize o romance (Guerra Civil Espanhola) com o professor de História.",
        "O romance se passa na Guerra Civil Espanhola (1936-1939), que Hemingway cobriu como jornalista; o tema de jovens que morrem em guerras continua atual em conflitos recentes.",
        recp("as2i"),
        (AS + "questao-02-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", "https://dudow.com.br/q/ENEM-PPL-Linguagens-e-Humana/2022/2", GAB)),
    "3-ingles": mc(
        "Trecho do romance *Parable of the Sower*, de Octavia Butler. A narradora conhece Taylor Franklin **Bankole**; os sobrenomes criam um laço imediato, porque o pai dele e o avô dela **trocaram de nome legalmente nos anos 1960**, escolhendo nomes **iorubás** (de um povo africano). Bankole conta que a maioria escolheu nomes suaílis. A narradora diz que o avô se chamava **Broome** antes de virar **Olamina**, \"e isso não foi perda\".\n\nA pergunta: o que os nomes \"Bankole\" e \"Olamina\" representam?",
        "Os dois sobrenomes foram escolhidos por homens negros americanos que **abandonaram sobrenomes de origem inglesa** (como Broome, herdados da escravidão) e adotaram nomes **africanos**. É um gesto de **resgate da identidade africana**, típico do movimento negro dos anos 1960. Resposta **B**.",
        {"A": "É o contrário: os personagens trocam sobrenomes ingleses por nomes de línguas africanas.",
         "C": "Não há conflito entre gerações; a troca de nome passou do avô para o pai e para os netos sem disputa.",
         "D": "Os nomes **unem** as pessoas (\"an instant bond between us\") e passam de pai para filho.",
         "E": "Ela não sabe **por que** o avô escolheu Olamina, mas conhece a origem do nome; não há desconhecimento das origens da família."},
        "Quando um texto fala em **troca de nomes**, pense em identidade: quem troca, troca o quê por quê? Aqui: nome inglês → nome africano.",
        [rec("as3i", "correta", "Plataforma Assaad")],
        [cl(ING, LIT, "produção literária e processo social", "Romance de Octavia Butler: sobrenomes africanos e identidade negra"),
         cl(ING, LE, "Aspectos culturais e interculturalidade", "Adoção de sobrenomes iorubás nos Estados Unidos dos anos 1960")],
        "**Objetivo:** reconhecer a produção literária em língua estrangeira como expressão de identidade cultural.\n\n**O que facilita:** as palavras *African surnames* e *Yoruba* aparecem no texto.\n\n**O que dificulta:** \"I don't know my grandfather's reasons\" e \"Even my father didn't know\" levam a E; exige conhecer o contexto dos anos 1960 nos EUA.\n\n**Dados do INEP:** habilidade H8 (reconhecer a produção cultural em língua estrangeira como representação da diversidade cultural e linguística); dificuldade mediana (cerca de 574 pontos).",
        "Conte o caso de Malcolm X, que trocou o sobrenome Little por \"X\" para marcar o nome africano perdido na escravidão. Peça que os alunos pesquisem a origem do próprio sobrenome e discutam o que um nome diz sobre a história de uma família.",
        "*Parable of the Sower* (1993) se passa numa Califórnia de 2024 destruída por crise climática e desigualdade, e voltou a ser muito lida quando o ano da ficção chegou.",
        recp("as3i"),
        (AS + "questao-03-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", GAB)),
    "4-ingles": mc(
        "Cartum com o título **INTERNATIONAL ARRIVALS** (desembarque internacional). Pessoas de várias origens se cumprimentam de jeitos diferentes, e os balões de pensamento mostram desconforto: um estende a mão e pensa \"O que eu faço agora?\"; outro oferece o cartão e pensa \"Quando ele vai pegar meu cartão?\"; uma mulher acha o outro \"meio antipático\"; um homem pensa **\"Opa! Invasão de espaço pessoal!\"**; outro, com as mãos juntas, pensa \"Sou o próximo, o que devo fazer?\".\n\nA pergunta: as situações retratadas acontecem porque...",
        "Cada personagem cumprimenta segundo o costume do seu país (aperto de mão, entrega de cartão com as duas mãos, mãos juntas, aproximação maior ou menor) e estranha o costume do outro. O mal-entendido nasce porque os **hábitos culturais são diversos**. Resposta **A**.",
        {"B": "A mulher aparece num dos pares, mas o problema não é ser ignorada: é a diferença de distância e de gestos entre culturas.",
         "C": "Os personagens estão **confusos** sobre o que fazer, não impacientes.",
         "D": "O saguão não aparece lotado; o tema são encontros entre pessoas, não a estrutura do aeroporto.",
         "E": "A atendente aparece ao fundo e não participa de nenhum mal-entendido."},
        "Em cartum, leia **título + balões**. \"International\" + \"What do I do now?\" + \"Personal space invasion\" = choque cultural.",
        [rec("as4i", "correta", "Plataforma Assaad")],
        [cl(ING, LE, "Aspectos culturais e interculturalidade", "Formas de cumprimento em diferentes culturas"),
         cl(ING, ARG, "relação entre usos e propósitos comunicativos", "Cartum sobre mal-entendidos culturais em aeroporto")],
        "**Objetivo:** reconhecer a diversidade cultural representada em um texto multimodal.\n\n**O que facilita:** o título e as falas curtas deixam claro o tema do choque cultural.\n\n**O que dificulta:** pouca coisa; os distratores B e E exploram figuras secundárias da cena.\n\n**Dados do INEP:** habilidade H8 (reconhecer a produção cultural em língua estrangeira como representação da diversidade cultural e linguística); fácil (cerca de 519 pontos).",
        "Peça que a turma encene os cumprimentos do cartum (reverência, aperto de mão, beijo no rosto, mãos juntas) e discuta como cada um é recebido no Brasil. Depois, cada grupo escreve um balão em inglês para uma nova situação de choque cultural.",
        "Com o crescimento do turismo internacional e de intercâmbios, guias de viagem e empresas investem em treinamentos de \"competência intercultural\" para evitar gafes como as do cartum.",
        recp("as4i"),
        (AS + "questao-04-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", GAB)),
    "5-ingles": mc(
        "Carta do leitor ao jornal *The Washington Post*. O autor comenta uma coluna de opinião de Michael Gerson sobre restrições ao ensino de História nas escolas e diz que ela **não destacou o prejuízo causado à comunidade negra** e a outras minorias. Ele teme que as restrições perpetuem estereótipos, façam as minorias \"esquecer a opressão\" que sofreram e prolonguem a desinformação.\n\nA pergunta: para que o autor se dirige ao editor?",
        "Já na primeira frase o leitor aponta uma falha na coluna: ela **\"did not highlight\"** (não destacou) o dano às minorias. Toda a carta desenvolve essa crítica. O objetivo é **criticar uma matéria** publicada. Resposta **A**.",
        {"B": "Quem fala em manipular a percepção dos estudantes é o autor, mas como **acusação** às restrições curriculares, não como objetivo dele.",
         "C": "O autor **defende** a comunidade negra; não a ataca.",
         "D": "Ele faz previsões (\"could begin to plague\"), mas são argumentos da crítica, não uma \"premonição\" que seja o objetivo da carta.",
         "E": "Ele **combate** a desinformação (\"longstanding issue of misinformation\"); não a propaga."},
        "Carta do leitor quase sempre **reage** a algo que o jornal publicou. Procure na abertura o que ele aprova ou critica (aqui, \"did not highlight\").",
        [rec("as5i", "correta", "Plataforma Assaad")],
        [cl(ING, ARG, "função sociocomunicativa do gênero", "Carta do leitor que critica uma coluna de opinião"),
         cl(ING, LE, "Compreensão global do texto", "Ensino de história das minorias nos Estados Unidos")],
        "**Objetivo:** identificar a função social de uma carta do leitor.\n\n**O que facilita:** o gênero (Letter to the Editor) e a crítica logo na primeira frase.\n\n**O que dificulta:** os distratores reaproveitam palavras do texto (*manipulate*, *misinformation*), mas com sentido invertido.\n\n**Dados do INEP:** habilidade H7 (relacionar um texto em língua estrangeira, as estruturas linguísticas, sua função e seu uso social); fácil (cerca de 524 pontos).",
        "Leve uma carta do leitor de um jornal brasileiro e peça que os alunos achem a frase que mostra **a que matéria ela responde** e **qual é a posição** do leitor. Depois, comparem com a carta da questão.",
        "Leis estaduais nos EUA que restringem o ensino sobre racismo na escola geraram debates sobre a chamada \"teoria crítica da raça\"; no Brasil, a Lei 10.639/2003 tornou obrigatório o ensino de história e cultura afro-brasileira.",
        recp("as5i"),
        (AS + "questao-05-caderno-azul-do-enem-2022-ppl-dia-1-ingles/", GAB)),
    "1-espanhol": mc(
        "Crônica \"Amistad\", de Carlos Fuentes. Ele diz que encontramos no amigo o que não temos; que o lar é \"a sala de aula da nossa sabedoria original\", mas **a amizade é a prova** disso: **\"Recebemos da família, confirmamos na amizade\"**. A amizade \"não disputa com a família os começos da vida: **os confirma, os assegura, os prolonga**\", e abre caminho para sentimentos que só crescem fora de casa.\n\nA pergunta: na concepção do autor, a amizade...",
        "O centro do texto é a frase \"Recibimos de la familia, confirmamos en la amistad\". A amizade **confirma e prolonga** o que se aprendeu em casa. Ou seja, ela **reafirma os valores adquiridos nas relações familiares**. Resposta **C**.",
        {"A": "A amizade abre caminho para sentimentos que crescem fora de casa, mas o texto não diz que ela supre uma afetividade que **faltou** na família; ela confirma o que veio de lá.",
         "B": "O texto fala em lar \"feliz ou infeliz\" e em \"recompensa\" do **abandono do lar**, não em recompensar quem cresceu num lar infeliz.",
         "D": "O autor afirma o contrário: \"La amistad no le disputa a la familia\".",
         "E": "Os novos sentimentos crescem **fora** do lar, não no âmbito familiar."},
        "Atenção às negações do texto: \"**no** le disputa\" elimina D. E procure o verbo que resume a ideia: *confirmar*.",
        [rec("as1e", "correta", "Plataforma Assaad"), rec("qc_esp", "enunciado", "Qconcursos")],
        [cl(ESP, ARG, "formas de apresentação de diferentes pontos de vista", "Crônica de Carlos Fuentes sobre amizade e família"),
         cl(ESP, LE, "Compreensão global do texto", "Amizade como confirmação do que se recebe em casa")],
        "**Objetivo:** identificar o ponto de vista do autor num texto reflexivo.\n\n**O que facilita:** a frase-síntese (\"Recibimos de la familia, confirmamos en la amistad\") e o verbo *confirmar*, repetido.\n\n**O que dificulta:** palavras como *recompensa*, *infeliz* e *fuera del hogar* aparecem no texto e nos distratores (A, B, E) com sentido alterado.\n\n**Dados do INEP:** habilidade H6 (usar a língua estrangeira para ampliar o acesso a informações, tecnologias e culturas); dificuldade mediana (cerca de 586 pontos).",
        "Peça que os alunos sublinhem os verbos que o autor usa para a família (*recibir*) e para a amizade (*confirmar, asegurar, prolongar*). Em seguida, cada um escreve, em espanhol simples, um valor que aprendeu em casa e que um amigo confirmou.",
        "Pesquisas sobre saúde mental de jovens apontam a rede de amigos como fator de proteção, tema retomado em campanhas como o Setembro Amarelo.",
        recp("as1e"),
        (AS + "questao-01-caderno-azul-do-enem-2022-ppl-dia-2-espanhol/", AS + "?p=18369", GAB)),
    "2-espanhol": mc(
        "Letra do rap \"Como en casa\", de Toteking. O eu lírico lista o que já viveu: praias do Caribe, Nova York (\"la Gran Manzana\"), museus, empregos ruins, noites em parques, shows na Holanda, Alemanha, México, Chile. Conclui: **\"pero como se está en Sevilla no se está en ningún lado\"** (mas como se está em Sevilha não se está em lugar nenhum). E fecha: \"Esta es mi casa... mi sitio, mi calle, mi plaza, mis bares, mi clima\".\n\nA pergunta: qual é o tema central sugerido pelo título?",
        "Depois de rodar o mundo, o eu lírico afirma que nenhum lugar se compara a Sevilha, sua cidade. A repetição dos possessivos (*mi sitio, mi calle, mi plaza*) reforça o vínculo. O tema é o **sentimento de pertencimento ao lugar de origem**. Resposta **C**.",
        {"A": "A letra é um rap, mas não defende uma postura rebelde; fala de afeto pela cidade.",
         "B": "Museus e arte aparecem na lista de experiências, mas o ponto de chegada é Sevilha, não a formação cultural.",
         "D": "Empregos ruins e salas pequenas são citados de passagem; o foco não são as dificuldades da carreira.",
         "E": "Não há crítica à ostentação; o \"no necesito mucho más que esto\" valoriza a casa, não ataca o luxo."},
        "Quando o título é uma expressão como \"Como en casa\" (como em casa), procure no texto o lugar chamado de \"casa\". Os possessivos (*mi, mis*) mostram o vínculo.",
        [rec("as2e", "correta", "Plataforma Assaad")],
        [cl(ESP, LE, "Compreensão global do texto", "Rap de Toteking: pertencimento à cidade de Sevilha"),
         cl(ESP, LE, "Vocabulário e expressões em contexto", "Expressão \"como en casa\" e possessivos")],
        "**Objetivo:** associar o título de uma canção ao seu tema central.\n\n**O que facilita:** o verso \"como se está en Sevilla no se está en ningún lado\" e a sequência de possessivos.\n\n**O que dificulta:** a longa lista de viagens e experiências pode distrair para B ou D.\n\n**Dados do INEP:** habilidade H5 (associar vocábulos e expressões de um texto em língua estrangeira ao seu tema); facílima (cerca de 484 pontos).",
        "Peça que cada aluno escreva, em espanhol, uma estrofe no modelo do rap: \"He estado en..., he visto..., pero como se está en (sua cidade) no se está en ningún lado\", com três possessivos sobre o próprio bairro.",
        "O rap espanhol e latino-americano cresceu muito nas plataformas de streaming, e artistas de cidades do interior falam com orgulho de seus bairros, como faz Toteking com Sevilha.",
        recp("as2e"),
        (AS + "questao-02-caderno-azul-do-enem-2022-ppl-dia-1-espanhol/", AS + "?p=18375", GAB)),
    "3-espanhol": mc(
        "Peça de campanha argentina: **\"¡Ningún motivo justifica la violencia! #NiUnaMenos\"**. Ao lado, hashtags: \"#Que no te controle el celu\" (que não controle seu celular), \"#Que no te diga cuándo salir\" (que não te diga quando sair), \"#No a la violencia económica\". A imagem mostra uma jovem triste com o celular diante de um rapaz, e a frase \"Ni golpes que lastimen, ni palabras que hieran\". No fim: **\"Acercate a CEPIMO\"** (procure o CEPIMO).\n\nA pergunta: a campanha evidencia o problema a fim de...",
        "A campanha nomeia formas de violência contra a mulher (física, verbal, controle do celular, controle financeiro) e termina com um convite direto: **\"Acercate a CEPIMO\"**, uma instituição de apoio. O objetivo é **motivar as vítimas a buscar ajuda especializada**. Resposta **C**.",
        {"A": "Não há anúncio de palestras; o convite é para procurar um serviço.",
         "B": "A campanha diz o oposto: \"ningún motivo justifica\".",
         "D": "A campanha não cria programa de investigação; indica onde buscar apoio.",
         "E": "Culparia a vítima, ideia contrária à campanha, que responsabiliza quem agride."},
        "Em campanha, o **verbo no imperativo** no fim (aqui, *acercate*) mostra o que se espera do leitor.",
        [rec("as3e", "correta", "Plataforma Assaad")],
        [cl(ESP, ARG, "função sociocomunicativa do gênero", "Campanha #NiUnaMenos contra a violência de gênero"),
         cl(ESP, LE, "Vocabulário e expressões em contexto", "Imperativo voseante (acercate) e hashtags de campanha")],
        "**Objetivo:** identificar a finalidade de uma campanha publicitária.\n\n**O que facilita:** o imperativo final e o nome da instituição.\n\n**O que dificulta:** quase nada; E atrai quem lê as hashtags como conselhos de comportamento para a mulher.\n\n**Dados do INEP:** habilidade H7 (relacionar um texto em língua estrangeira, as estruturas linguísticas, sua função e seu uso social); facílima (cerca de 499 pontos).",
        "Mostre que *acercate* é imperativo com *vos* (usado na Argentina). Peça que os alunos listem as formas de violência citadas e comparem com os tipos previstos na Lei Maria da Penha (física, psicológica, sexual, patrimonial e moral).",
        "O movimento Ni Una Menos começou na Argentina em 2015 e se espalhou pela América Latina; no Brasil, o Ligue 180 é o canal de atendimento à mulher em situação de violência.",
        recp("as3e"),
        (AS + "questao-03-caderno-azul-do-enem-2022-ppl-dia-1-espanhol/", GAB)),
    "4-espanhol": mc(
        "Reportagem do jornal argentino *La Nación* sobre mapuches na província de Neuquén. Diego Rosales conta que a família perdeu a cultura mapuche e agora a retoma, inclusive para \"brigar pelos nossos direitos\". Sua avó Inocencia, de 80 anos, lembra o campo fértil e diz que hoje o campo está acabando. Ela **reclama personalidade jurídica para pedir terras** (1.600 hectares); o neto quer uma área perto do rio. Isso permitiria processar os donos privados das terras que eles ocupam há décadas. A província não as concede porque os donos especulam com o **gás** e com a água.\n\nA pergunta: qual é o propósito da reivindicação?",
        "O texto é explícito: Inocencia quer personalidade jurídica \"para pedir tierras\", e isso permitiria entrar na Justiça contra os donos atuais das terras que a comunidade ocupa. O objetivo é **retomar a posse da terra**. Resposta **A**.",
        {"B": "Os animais aparecem na lembrança de Inocencia (\"los animales no tienen qué comer\"), mas não são o objetivo da reivindicação.",
         "C": "O neto participa, mas o texto não fala em empoderar gerações novas como propósito.",
         "D": "O gás é o motivo pelo qual a **província** não entrega as terras; os mapuches não pedem veto à exploração.",
         "E": "Os cursos de língua são para os próprios mapuches recuperarem sua identidade, não para ensinar gaúchos."},
        "Separe **o que o grupo pede** (terra) do **motivo de quem nega** (gás e água). Os distratores costumam trocar um pelo outro.",
        [rec("as4e", "correta", "Plataforma Assaad")],
        [cl(ESP, LE, "Compreensão global do texto", "Reivindicação de terras do povo mapuche na Argentina"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Identidade indígena, mestiçagem e direito à terra")],
        "**Objetivo:** localizar o propósito de uma reivindicação numa reportagem.\n\n**O que facilita:** a frase \"reclama personería jurídica para pedir tierras\".\n\n**O que dificulta:** o texto é longo e cita fauna, gás, água e língua; D é a armadilha principal, porque o gás está no texto, mas do lado de quem nega a terra.\n\n**Dados do INEP:** habilidade H6 (usar a língua estrangeira para ampliar o acesso a informações, tecnologias e culturas); fácil (cerca de 516 pontos).",
        "Divida o quadro em duas colunas: \"o que os mapuches pedem\" e \"por que a província nega\". Depois, compare com a luta pela demarcação de terras indígenas no Brasil (debate sobre o marco temporal).",
        "A disputa por terras indígenas e a exploração de gás em Vaca Muerta, em Neuquén, seguem em debate na Argentina; no Brasil, o marco temporal das terras indígenas foi julgado pelo STF e discutido no Congresso.",
        recp("as4e"),
        (AS + "questao-04-caderno-azul-do-enem-2022-ppl-dia-2-espanhol/", AS + "?p=18378", GAB)),
    "5-espanhol": mc(
        "Poema de Enrique Badosa. Ele lista palavras do futebol (*fútbol, pelota, gol, copa, partido, campeonato, equipo, árbitro...*) e diz, com ironia: **\"Bastam só esses termos precisos [...] para falar de política, de ciência, de civismo e de paz com os hispânicos\"**. As outras palavras \"só constam em algum canto do dicionário\".\n\nA pergunta: o texto aproxima elementos culturais distintos; nesse contexto...",
        "O poeta não elogia o futebol: ele exagera de propósito ao dizer que **só** o vocabulário do futebol basta para conversar sobre política, ciência e paz. A ironia **critica o hábito dos espanhóis de reduzir tudo ao futebol**, colocando-o no mesmo nível de temas sérios. As outras palavras ficam esquecidas \"num canto do dicionário\". Resposta **B**.",
        {"A": "O poema não pede mais admiração ao futebol; critica o excesso dela.",
         "C": "Ele diz que bastam **poucos** termos do futebol, não que faltem palavras para falar dele.",
         "D": "O interesse pelo futebol está no texto, mas o poema não se limita a registrá-lo: ele o critica com ironia. Além disso, o poema é dos anos 1970, não trata da \"atualidade\".",
         "E": "As palavras esquecidas no dicionário são as **outras** (as de política, ciência etc.), não as do futebol."},
        "Em poema que exagera (\"bastam só estes termos\"), desconfie de **ironia**: o autor quer dizer o contrário do que parece elogiar.",
        [rec("as5e", "enunciado", "Plataforma Assaad"), rec("qc_esp", "analise", "Qconcursos")],
        [cl(ESP, LIT, "produção literária e processo social", "Poema irônico de Badosa sobre o futebol na cultura espanhola"),
         cl(ESP, LE, "Aspectos culturais e interculturalidade", "Futebol como tema que ocupa o lugar do debate público")],
        "**Objetivo:** reconhecer a ironia como recurso crítico num poema.\n\n**O que facilita:** o contraste entre a lista de palavras do futebol e temas como política e ciência.\n\n**O que dificulta:** quem lê o poema ao pé da letra marca D (interesse pelo futebol) ou E (palavras fora do dicionário). É a questão mais difícil do bloco de espanhol.\n\n**Fonte:** a busca achou a página da questão na Plataforma Assaad, mas o trecho não trazia a resolução; a ficha foi conferida pelo gabarito oficial e resolvida duas vezes (pela ironia do exagero e pela exclusão das alternativas literais).\n\n**Dados do INEP:** habilidade H8 (reconhecer a produção cultural em língua estrangeira como representação da diversidade cultural e linguística); difícil (cerca de 656 pontos).",
        "Leia o poema em voz alta com tom solene e depois com tom irônico, e pergunte qual combina com o texto. Em seguida, os alunos escrevem uma versão brasileira: \"Bastam palavras como gol, pênalti, VAR... para falar de política no Brasil\".",
        "O uso político do futebol aparece em Copas do Mundo e em debates sobre o peso das notícias esportivas frente às de política e ciência; Badosa escreveu o poema durante a ditadura franquista, quando o futebol também servia de distração.",
        recp("as5e", "qc_esp"),
        (AS + "?p=18379", "https://www.qconcursos.com/questoes-do-enem/provas/inep-2022-enem-exame-nacional-do-ensino-medio-espanhol-ppl-reaplicacao/questoes", GAB)),
}

salvar(PROVA, F)
