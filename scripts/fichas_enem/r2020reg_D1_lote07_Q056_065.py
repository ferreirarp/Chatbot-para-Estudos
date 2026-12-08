#!/usr/bin/env python3
"""ENEM 2020, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 56 a 65."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_regular_D1_CD1"
GEO, HIS, SOC, FIL = "Geografia", "História", "Sociologia", "Filosofia"
EST = "Características e transformações das estruturas produtivas"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DIV = "Diversidade cultural, conflitos e vida em sociedade"
NAT = "Os domínios naturais e a relação do ser humano com o ambiente"
SOCC = "Sociologia: conceitos e temas (complemento)"
HISC = "História: períodos e historiografia (complemento)"
FILC = "Filosofia: períodos e temas (complemento)"
GLOB = "A globalização e as novas tecnologias de telecomunicação e suas consequências econômicas, políticas e sociais"
AGR = "Produção e transformação dos espaços agrários"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2020/primeiro-dia/{s}/"

SLUG = {
    56: "para-que-haja-reducao-da-pressao-sobre-o-recurso-natural-mencionado-expansao",
    # a busca mostrou esta página com o título "Questão 57", apesar do endereço parecido com o da 58
    57: "o-modelo-de-planejamento-urbano-problematizado-no-texto-e-marcado-peloa-2",
    58: "o-modelo-de-planejamento-urbano-problematizado-no-texto-e-marcado-peloa",
    59: "estruturas-geologicas-indicadas-no-texto-sao-importantes-economicamente-para-o-brasil-por",
    60: "o-texto-descreve-experiencia-personagem-de-tolstoi-diante-de-um-aspecto-incontornavel-de-nossas",
    61: "escrito-na-decada-de-1970-o-texto-considera-participacao-da-america-latina-na-divisao",
    62: "nesse-contexto-de-organizacao-da-vida-social-leis-contidas-no-codigo-citado-tinham-o-sentido-de",
    63: "o-processo-de-ressignificacao-trabalho-nas-sociedades-modernas-teve-inicio-partir-surgimento",
    64: "nesse-contexto-criticada-postura-dos-governos-frente-situacao-social-pais-coincidiu-com",
    65: "o-conjunto-representado-pelo-agronegocio-demanda-condicoes-especificas-que-passam-ser-exigidas",
}
for k, s in SLUG.items():
    novo(f"desc{k}", f"Resolução da questão {k} (Descomplica)", DESC.format(s=s), "comentario")
# páginas da Plataforma Assaad que a busca associou a cada questão
ASS = {56: "https://plataformaassaad.com.br/?p=12275", 57: "https://plataformaassaad.com.br/?p=12277",
       58: "https://plataformaassaad.com.br/?p=12279",
       59: "https://plataformaassaad.com.br/questao-59-caderno-azul-enem-2020/",
       60: "https://plataformaassaad.com.br/?p=12283", 61: "https://plataformaassaad.com.br/?p=11341",
       62: "https://plataformaassaad.com.br/?p=11350"}
for k, u in ASS.items():
    novo(f"ass{k}", f"Questão {k}: resolução comentada (Plataforma Assaad)", u, "comentario")
AG60 = "https://projetoagathaedu.com.br/questoes-enem/resolucao-filosofia/contemporanea/existencialismo.php"
AG62 = "https://projetoagathaedu.com.br/resolucao-questoes-enem/historia/antiga/01-enem-2020-sexto-rei-sumerio-governante-entre-os-seculos-xv-ill-e-xv-il-a-c-e-nascido-em-babel.php"
BV61 = "https://www.blogdovestibular.com/questoes/questao-resolvida-divisao-internacional-trabalho-enem-2020.html"
novo("agatha60", "Questões do ENEM sobre existencialismo, com resolução (Projeto Agatha Edu)", AG60, "comentario")
novo("agatha62", "Questão 62: resolução comentada (Projeto Agatha Edu)", AG62, "comentario")
novo("bv61", "Questão resolvida sobre Divisão Internacional do Trabalho, Enem 2020 (Blog do Vestibular)", BV61, "comentario")
RUS = "https://revistas.usp.br/rus/fr/article/view/226821"
novo("rus60", "Artigo sobre A morte de Ivan Ilitch e a inautenticidade em Sartre (Revista RUS, USP)", RUS, "artigo")


def fontes(k, *extra):
    return (DESC.format(s=SLUG[k]),) + ((ASS[k],) if k in ASS else ()) + tuple(extra)


F = {
    "56": mc(
        "O texto diz que a demanda mundial por alimentos cresce muito rápido e que, na maioria dos países, a **agricultura consome cerca de 70%** da água disponível.\n\nA pergunta: para reduzir a pressão sobre esse recurso, a expansão da agricultura exige melhorias em quê?",
        "Se a agricultura é a maior consumidora de água, o caminho é usar menos água para produzir o mesmo: evitar desperdício na irrigação (gotejamento, irrigação de precisão, controle por sensores). É a melhoria na **eficiência das técnicas de irrigação**. Resposta **D**.",
        {"A": "Fertilizantes químicos não reduzem o consumo de água e ainda podem contaminar rios e aquíferos.",
         "B": "Melhorar o escoamento faz a água sair mais rápido do terreno; não economiza água.",
         "C": "Manter poços artesianos garante mais retirada de água subterrânea, o que aumenta a pressão sobre o recurso.",
         "E": "A velocidade das colheitadeiras não tem relação com o uso de água."},
        "Pergunte: qual alternativa faz **gastar menos** do recurso citado? As outras ou não têm relação com a água ou aumentam o uso.",
        [rec("desc56", "correta", "Descomplica"), rec("ass56", "C", "Plataforma Assaad")],
        [cl(GEO, NAT, "As questões ambientais contemporâneas", "Uso da água na agricultura e eficiência da irrigação"),
         cl(GEO, EST, AGR, "Expansão agrícola e pressão sobre recursos hídricos")],
        "**Objetivo:** propor uma solução técnica para reduzir o consumo de água na agricultura.\n\n**O que facilita:** o texto dá o dado (70%) e o problema.\n\n**O que dificulta:** C fala de água e pode atrair quem não percebe que poços aumentam a retirada.\n\n**Dados do INEP:** habilidade H30 de Ciências Humanas; dificuldade mediana (nota equivalente 614).",
        "Compare com a turma irrigação por inundação, aspersão e gotejamento: quanto de água cada uma perde por evaporação e escoamento?",
        "Crises hídricas recentes (como a seca histórica da Amazônia em 2023-2024) e a disputa pela água entre agricultura, energia e abastecimento tornam o tema atual.",
        recp("desc56", "ass56"),
        fontes(56)),
    "57": mc(
        "O texto de Ana Esther Ceceña diz que o Departamento de Defesa dos Estados Unidos traça uma estratégia de desarticulação de inimigos reais e **potenciais**, numa lógica preventiva em que a mínima dissidência é sinal de perigo. É preciso enfrentar tanto uma guerra convencional quanto um **inimigo difuso**, atento a todas as áreas do planeta. É a estratégia mais abrangente já desenvolvida.\n\nA pergunta: que tendência contemporânea impulsiona estratégias tão abrangentes?",
        "Um \"inimigo difuso\", que pode estar em qualquer lugar do planeta, é típico de **organizações em rede** (grupos terroristas transnacionais, redes criminosas, células espalhadas e conectadas). Elas não têm território fixo, o que obriga o Estado a vigiar tudo. A tendência é a **propagação de organizações em redes**. Resposta **B**.",
        {"A": "A estratégia existe justamente porque os conflitos **não** foram erradicados.",
         "C": "O texto não trata de diferenças regionais.",
         "D": "A expansão da democracia não explica a necessidade de enfrentar inimigos difusos.",
         "E": "O texto fala de estratégia militar, não de diplomacia."},
        "Procure a expressão-chave: \"inimigo **difuso**\". Algo difuso, espalhado e sem centro é uma **rede**.",
        [rec("desc57", "correta", "Descomplica"), rec("ass57", "analise", "Plataforma Assaad")],
        [cl(GEO, ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Guerra preventiva dos EUA e inimigos difusos em rede"),
         cl(GEO, EST, GLOB, "Organizações transnacionais em rede e geopolítica")],
        "**Objetivo:** relacionar uma estratégia militar a uma tendência geopolítica contemporânea.\n\n**O que facilita:** a expressão \"inimigo difuso\".\n\n**O que dificulta:** o texto não cita redes; o aluno precisa fazer a inferência.\n\n**Dados do INEP:** habilidade H7 de Ciências Humanas; dificuldade difícil (nota equivalente 735).",
        "Relembre com a turma os atentados de 11 de setembro de 2001 e a \"guerra ao terror\": por que é difícil combater um inimigo sem território?",
        "Ataques cibernéticos e grupos armados transnacionais mantêm a lógica do \"inimigo difuso\" nas estratégias de defesa atuais.",
        recp("desc57", "ass57"),
        fontes(57)),
    "58": mc(
        "Peter Hall, em *Cidades do amanhã*, diz que o planejamento urbano deixou de controlar o crescimento das cidades e passou a **encorajá-lo** por todos os meios. A nova mensagem: as cidades são \"**máquinas de produzir riquezas**\", e o principal objetivo do planejamento é \"azeitar a máquina\".\n\nA pergunta: o modelo de planejamento criticado no texto é marcado pelo quê?",
        "Se a cidade é vista como máquina de riqueza, o planejamento passa a servir aos negócios: atrair investimentos, empresas e grandes empreendimentos. É a **ampliação da participação empresarial**. Resposta **E**.",
        {"A": "O texto não fala de gestão popular; o foco é a riqueza.",
         "B": "Sustentabilidade não aparece; o crescimento é estimulado \"por todos os meios\".",
         "C": "O bem-estar social não é o objetivo descrito; o objetivo é gerar riqueza.",
         "D": "O planejamento deixou de controlar o crescimento, ou seja, o poder governamental perdeu protagonismo para o mercado."},
        "A metáfora da cidade como **máquina de produzir riqueza** indica a lógica do mercado e das empresas.",
        [rec("desc58", "correta", "Descomplica"), rec("ass58", "C", "Plataforma Assaad")],
        [cl(GEO, ORG, "Vida urbana", "Planejamento urbano empresarial: a cidade como máquina de riqueza"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Mercado e Estado no planejamento das cidades")],
        "**Objetivo:** identificar o modelo de planejamento urbano criticado por um autor.\n\n**O que facilita:** a metáfora da máquina de riquezas.\n\n**O que dificulta:** D pode atrair quem associa planejamento ao governo.\n\n**Dados do INEP:** habilidade H19 de Ciências Humanas; dificuldade mediana (nota equivalente 618).",
        "Discuta com a turma grandes projetos urbanos (estádios, revitalização de portos, parcerias público-privadas): quem decide, quem ganha e quem perde?",
        "Operações urbanas consorciadas e parcerias público-privadas seguem em debate em grandes cidades brasileiras, como nas revisões dos planos diretores.",
        recp("desc58", "ass58"),
        fontes(58)),
    "59": mc(
        "O texto explica que os **escudos cristalinos** (maciços antigos) são blocos de rochas cristalinas magmáticas do Pré-Cambriano ou metamórficas do Paleozoico. São resistentes, estáveis e desgastados, ocupam 36% do território e se dividem no Escudo das Guianas e no Escudo Brasileiro.\n\nA pergunta: por que essas estruturas são importantes economicamente para o Brasil?",
        "Rochas magmáticas e metamórficas muito antigas concentram **minerais metálicos** (ferro, manganês, ouro, bauxita). Exemplos brasileiros: o Quadrilátero Ferrífero (MG) e Carajás (PA), ambos em escudos. A importância está nas **jazidas de minerais metálicos**. Resposta **C**.",
        {"A": "Águas termais dependem de calor geológico e fraturas, não são o recurso típico dos escudos antigos.",
         "B": "Sal-gema se forma por evaporação de mares antigos, em bacias sedimentares.",
         "D": "Calcário é rocha sedimentar, associado às bacias sedimentares.",
         "E": "Petróleo, gás e carvão (combustíveis fósseis) se formam em bacias sedimentares."},
        "Regra prática: **escudos cristalinos → minerais metálicos**; **bacias sedimentares → combustíveis fósseis, sal, calcário**.",
        [rec("desc59", "correta", "Descomplica"), rec("ass59", "analise", "Plataforma Assaad")],
        [cl(GEO, NAT, "Estrutura interna da terra", "Escudos cristalinos e recursos minerais"),
         cl(GEO, NAT, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Mineração de ferro e manganês no Brasil")],
        "**Objetivo:** relacionar estrutura geológica e recursos minerais.\n\n**O que facilita:** é conteúdo clássico de geografia física.\n\n**O que dificulta:** é preciso diferenciar o que se forma em escudos e em bacias sedimentares.\n\n**Dados do INEP:** habilidade H29 de Ciências Humanas; dificuldade mediana (nota equivalente 620).",
        "Monte com a turma um quadro de duas colunas (escudos × bacias sedimentares) e distribua os recursos das alternativas.",
        "A disputa por minerais críticos (lítio, terras-raras, níquel) para a transição energética aumentou o interesse pelas jazidas brasileiras; os desastres de Mariana (2015) e Brumadinho (2019) mostram os riscos da mineração.",
        recp("desc59", "ass59"),
        fontes(59)),
    "60": mc(
        "O texto lembra que em *A morte de Ivan Ilitch*, Tolstói descreve o terror de encarar a **morte iminente**: Ilitch adoece e logo entende que caminha para o fim. \"Nas profundezas de seu coração, ele sabia estar morrendo, mas em vez de se acostumar com a ideia, simplesmente não o fazia e não conseguia compreendê-la.\"\n\nA pergunta: esse aspecto incontornável da vida (a morte) foi tema central de qual tradição filosófica?",
        "A finitude, a angústia diante da morte e a pergunta sobre o sentido da própria existência são temas centrais do **existencialismo** (Kierkegaard, Heidegger, Sartre). Encarar a morte obriga a pessoa a se reconhecer e a rever a vida que levou. Resposta **E**.",
        {"A": "O marxismo trata da história como luta de classes e das condições materiais, não da morte individual.",
         "B": "O logicismo trata dos fundamentos lógicos da matemática.",
         "C": "O utilitarismo avalia ações pelas consequências (maior felicidade para o maior número).",
         "D": "A \"fluidez das relações\" é tema de análises da pós-modernidade (como a de Bauman), não da morte."},
        "Morte, angústia, sentido da vida, liberdade e escolha: palavras que remetem ao **existencialismo**.",
        [rec("desc60", "correta", "Descomplica"), rec("ass60", "A", "Plataforma Assaad"), rec("rus60", "analise")],
        [cl(FIL, FILC, "Filosofia contemporânea", "Existencialismo: finitude e angústia diante da morte")],
        "**Objetivo:** associar um tema (a morte) a uma corrente filosófica.\n\n**O que facilita:** a palavra \"existencialista\" combina com \"aspecto incontornável de nossas vidas\".\n\n**O que dificulta:** é preciso conhecer, ao menos de nome, as outras correntes.\n\n**Dados do INEP:** habilidade H2 de Ciências Humanas; dificuldade mediana (nota equivalente 622).",
        "Leia com a turma o capítulo final da novela de Tolstói e discuta: o que Ivan Ilitch descobre sobre a vida que levou?",
        "Os cuidados paliativos e o debate sobre como falar da morte com pacientes terminais trazem o tema para a saúde pública.",
        recp("desc60", "agatha60", "rus60"),
        fontes(60, AG60)),
    "61": mc(
        "Em *As veias abertas da América Latina*, Eduardo Galeano diz que na Divisão Internacional do Trabalho \"alguns países se especializam em ganhar e outros, em perder\". A América Latina \"especializou-se em perder\" desde que os europeus do Renascimento chegaram pelos mares \"e lhe cravaram os dentes na garganta\". Com os séculos, ela \"aprimorou suas funções\".\n\nA pergunta: escrito nos anos 1970, como o texto vê a participação da América Latina na DIT?",
        "Para Galeano, desde a colonização a região entrega suas riquezas (ouro, prata, açúcar, minérios) às potências estrangeiras. A imagem dos dentes cravados na garganta indica exploração. A participação é marcada pela **apropriação imperialista dos recursos territoriais**. Resposta **C**.",
        {"A": "O texto diz que a região \"perde\"; produzir tecnologia inovadora seria ganhar.",
         "B": "Galeano diz que a região \"aprimorou\" a função de perder, ou seja, continua exportadora de matérias-primas.",
         "D": "Não há menção a saberes tradicionais.",
         "E": "A América Latina é grande exportadora de alimentos; ela não depende de suprimento externo."},
        "Leia as metáforas: \"cravaram os dentes na garganta\" = **exploração** por quem vem de fora.",
        [rec("desc61", "correta", "Descomplica"), rec("bv61", "correta", "Blog do Vestibular"), rec("ass61", "E", "Plataforma Assaad")],
        [cl(GEO, EST, "Diferentes formas de organização da produção", "Divisão Internacional do Trabalho e dependência latino-americana"),
         cl(HIS, DIV, "A Conquista da América", "Exploração colonial e imperialista dos recursos da América Latina")],
        "**Objetivo:** interpretar uma crítica à posição da América Latina na economia mundial.\n\n**O que facilita:** as metáforas fortes de Galeano.\n\n**O que dificulta:** o termo \"imperialista\" exige relacionar o texto a um conceito histórico.\n\n**Dados do INEP:** habilidade H9 de Ciências Humanas; dificuldade mediana (nota equivalente 682).",
        "Mostre a pauta de exportações de países latino-americanos hoje e pergunte à turma se a análise de Galeano (anos 1970) ainda vale.",
        "A disputa por lítio no \"triângulo do lítio\" (Argentina, Bolívia e Chile) retoma o debate sobre quem fica com o valor dos recursos da região.",
        recp("desc61", "bv61", "ass61"),
        fontes(61, BV61)),
    "62": mc(
        "O texto apresenta **Hamurabi**, rei babilônico (séculos XVIII-XVII a.C.) que unificou a Mesopotâmia. Seu nome está ligado ao **Código de Hamurabi**, um dos mais antigos códigos jurídicos conhecidos. Ele consolidou a tradição jurídica, harmonizou os costumes e estendeu a lei a todos os súditos.\n\nA pergunta: nesse contexto, qual era o sentido das leis do Código?",
        "O Código de Hamurabi é uma lista de casos: \"se alguém fizer tal coisa, sofrerá tal punição\" (a famosa lógica do \"olho por olho\"). Ele **tipifica** (define por escrito) os crimes e suas penas. As leis serviam para **tipificar regras referentes aos atos dignos de punição**. Resposta **B**.",
        {"A": "Garantias individuais são uma ideia moderna; o código, além disso, tratava as pessoas de modo diferente conforme a posição social.",
         "C": "O código não trata de indulto a prisioneiros de guerra.",
         "D": "Não há distribuição de terras a desempregados urbanos.",
         "E": "O código não concede privilégios políticos a descendentes de estrangeiros."},
        "Lembre o formato das leis de Hamurabi: **\"se... então\" com punição**. Isso é tipificar crimes.",
        [rec("desc62", "correta", "Descomplica"), rec("agatha62", "A", "Projeto Agatha Edu"), rec("ass62", "analise", "Plataforma Assaad")],
        [cl(HIS, HISC, "Pré-história e Antiguidade oriental", "Código de Hamurabi: leis escritas e punições"),
         cl(SOC, SOCC, "Poder, Estado e cidadania", "Origem do direito escrito e organização do Estado")],
        "**Objetivo:** reconhecer a função do Código de Hamurabi na organização social mesopotâmica.\n\n**O que facilita:** o código é muito conhecido pela Lei de Talião.\n\n**O que dificulta:** A usa vocabulário moderno (\"garantias individuais\") que parece positivo.\n\n**Dados do INEP:** habilidade H12 de Ciências Humanas; dificuldade difícil (nota equivalente 690).",
        "Leve alguns artigos do Código e peça que os alunos identifiquem o crime, a punição e como a pena muda conforme a posição social da vítima.",
        "A estela do Código de Hamurabi está no Museu do Louvre, em Paris.",
        recp("desc62", "agatha62", "ass62"),
        fontes(62, AG62)),
    "63": mc(
        "Ricardo Antunes diz que, desde a Antiguidade, o trabalho foi visto ao mesmo tempo como expressão de vida e degradação, criação e infelicidade. Na Modernidade, sob o domínio da mercadoria e do dinheiro, o **negócio** (negar o ócio) \"veio sepultar o império do repouso\", criando uma **ética positiva do trabalho**.\n\nA pergunta: essa nova mentalidade sobre o trabalho foi influenciada pelo quê?",
        "A ética positiva do trabalho tem origem na **Reforma Protestante**: para Lutero e Calvino, o trabalho é uma vocação, e o sucesso nele seria sinal da graça divina. Max Weber chamou isso de \"ética protestante\" e ligou-a ao espírito do capitalismo. Resposta **B**.",
        {"A": "A reforma higienista é posterior e tratava de saúde e salubridade, não da valorização moral do trabalho.",
         "C": "O sindicalismo lutou por direitos trabalhistas, não criou a ideia do trabalho como virtude.",
         "D": "A luta das mulheres pelo direito ao trabalho é posterior e não explica a origem dessa ética.",
         "E": "O catolicismo medieval condenava a usura e o lucro excessivo e valorizava a vida contemplativa."},
        "\"Ética do trabalho\" + Modernidade + capitalismo = **Weber e a ética protestante**.",
        [rec("desc63", "correta", "Descomplica")],
        [cl(SOC, SOCC, "Trabalho e sociedade", "Ética positiva do trabalho na Modernidade"),
         cl(SOC, SOCC, "Teoria sociológica clássica", "Weber: ética protestante e espírito do capitalismo")],
        "**Objetivo:** relacionar a mudança no sentido do trabalho a um processo histórico-religioso.\n\n**O que facilita:** a tese de Weber é muito cobrada no ENEM.\n\n**O que dificulta:** E pode enganar quem acha que a valorização do trabalho veio da Igreja Católica.\n\n**Dados do INEP:** habilidade H23 de Ciências Humanas; dificuldade difícil (nota equivalente 690).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra B.",
        "Discuta a origem da palavra \"negócio\" (nec + otium, negação do ócio) e peça que os alunos pensem em expressões atuais que valorizam o trabalho sem descanso.",
        "Debates sobre a escala 6×1, burnout e a cultura da produtividade nas redes mostram que a \"ética do trabalho\" segue em discussão.",
        recp("desc63"),
        fontes(63)),
    "64": mc(
        "Bernardo Sorj critica governos dos anos 1990 que, num país com pobreza absoluta e sem rede de proteção social, **abandonaram** o papel de promover emprego, assistência social, infraestrutura e desenvolvimento regional, esperando que **o mercado** um dia resolvesse tudo isso.\n\nA pergunta: essa postura coincidiu com a priorização de quais medidas?",
        "Nos anos 1990, os governos brasileiros adotaram políticas de inspiração neoliberal e tiveram como prioridade a **estabilização da economia**: o Plano Real (1994), o controle da inflação, as privatizações e o ajuste fiscal. A prioridade foi a **reforma das políticas macroeconômicas e dos mecanismos de controle inflacionário**. Resposta **E**.",
        {"A": "Os anos 1990 foram marcados por privatizações, ou seja, o contrário de expandir empresas e bancos estatais.",
         "B": "Não houve democratização do crédito habitacional como prioridade nesse período.",
         "C": "A carga tributária subiu nos anos 1990; não houve enxugamento.",
         "D": "A reformulação do acesso ao ensino superior (ProUni, cotas, Reuni) é dos anos 2000."},
        "Anos 1990 no Brasil = **Plano Real, inflação controlada, privatizações**. Escolha a alternativa que combina com isso.",
        [rec("desc64", "correta", "Descomplica")],
        [cl(HIS, HISC, "Redemocratização e Nova República", "Anos 1990: Plano Real e prioridade à estabilização"),
         cl(HIS, ORG, "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Neoliberalismo e redução do papel social do Estado")],
        "**Objetivo:** relacionar a crítica do texto às políticas econômicas dos anos 1990.\n\n**O que facilita:** a menção ao mercado e aos anos 1990.\n\n**O que dificulta:** é preciso saber a cronologia das políticas (privatizações nos anos 1990, expansão do ensino superior depois).\n\n**Dados do INEP:** habilidade H8 de Ciências Humanas; dificuldade difícil (nota equivalente 697).\n\n**Fontes:** a Descomplica indica E, como o gabarito oficial. A resolução da Plataforma Assaad que apareceu na busca tinha rótulos contraditórios e não foi usada.",
        "Monte uma linha do tempo dos anos 1990 (Plano Collor, Plano Real, privatizações) e peça que os alunos situem a crítica de Sorj.",
        "O debate entre equilíbrio fiscal e gastos sociais segue central na política econômica brasileira, como nas discussões sobre o arcabouço fiscal.",
        recp("desc64"),
        fontes(64)),
    "65": mc(
        "O mapa mostra a Região Centro-Oeste cortada por rodovias federais longitudinais (BR-163, BR-158, BR-153), diagonais (BR-364) e radiais (BR-070). O texto diz que o **agronegócio** exige condições específicas dos territórios; como aumentam os **fluxos** (de mercadorias e informações) do local ao global, o Estado é pressionado a instalar **fixos** (infraestrutura) e uma regulação específica.\n\nA pergunta: mapa e texto indicam que a expansão das rodovias respondeu a quê?",
        "O agronegócio do Centro-Oeste produz soja, milho e carne para o mercado mundial e precisa levar essa produção até portos. As rodovias ligam as áreas produtoras ao Sudeste, ao Sul e aos portos do Norte (a BR-163 vai até Santarém, no Pará). Foi a **projeção do escoamento produtivo**. Resposta **D**.",
        {"A": "A matriz econômica regional não mudou; ela se reforçou na agropecuária de exportação.",
         "B": "As rodovias não substituíram hidrovias; os modais se complementam (rodovias levam até portos fluviais).",
         "C": "A população do Centro-Oeste cresceu com o agronegócio; não houve retração.",
         "E": "O agronegócio é monocultor; a expansão das rodovias não tem relação com policultura estagnada."},
        "Texto sobre **fluxos** e **fixos** + mapa de rodovias = infraestrutura para **escoar a produção**.",
        [rec("desc65", "correta", "Descomplica")],
        [cl(GEO, EST, AGR, "Agronegócio no Centro-Oeste e logística de escoamento"),
         cl(GEO, EST, GLOB, "Fixos e fluxos: rodovias que ligam a produção ao mercado global")],
        "**Objetivo:** relacionar mapa e texto para explicar a expansão da infraestrutura de transportes.\n\n**O que facilita:** o texto fala de fluxos e da pressão sobre o Estado.\n\n**O que dificulta:** os conceitos de fixos e fluxos (Milton Santos) podem ser pouco conhecidos.\n\n**Dados do INEP:** habilidade H6 de Ciências Humanas; dificuldade mediana (nota equivalente 634).\n\n**Fontes:** só encontramos a resolução da Descomplica; o gabarito oficial confirma a letra D.",
        "Peça que os alunos tracem no mapa o caminho da soja do norte de Mato Grosso até um porto (Santos, Paranaguá ou Santarém) e comparem distâncias.",
        "A pavimentação da BR-163 e o projeto da Ferrogrão (ferrovia entre Sinop e Miritituba) seguem em debate por causa dos custos de frete e dos impactos ambientais na Amazônia.",
        recp("desc65"),
        fontes(65)),
}

salvar(PROVA, F)
