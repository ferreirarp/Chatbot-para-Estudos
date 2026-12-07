#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 86 a 90 (Ciências Humanas).

URLs: Poliedro Resolve (lista de links lida no lote 1) e resultados do WebSearch desta sessão.
"""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D1_CD1"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-1-03-11-2024-dia-1-azul/questao-{n}-geral-dia-1-azul-enem-2024"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/primeiro-dia/{s}/"
PDF = "https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D1_CD1.pdf"
SLUG = {
    86: "comparacao-entre-imagens-de-satelite-indica-ocorrencia-de-um-processo-de",
    87: "o-que-sustenta-o-exercicio-poder-conforme-configuracao-apresentada",
    88: "qual-medida-atenua-os-problemas-abordados-no-texto",
    89: "composicao-e-o-funcionamento-organismo-internacional-apresentados-revelam-seguinte",
    90: "o-texto-apresenta-uma-contradicao-interna-capitalismo-caracterizada-pela",
}
FIL = "Filosofia: períodos e temas (complemento)"
SOC = "Sociologia: conceitos e temas (complemento)"
ORG = "Formas de organização social, movimentos sociais, pensamento político e ação do Estado"
DOM = "Os domínios naturais e a relação do ser humano com o ambiente"
ASS90 = "https://plataformaassaad.com.br/questao-90-caderno-azul-do-enem-2024/"

for n in range(86, 91):
    novo(f"pol{n}", f"Resolução comentada da questão {n} (caderno azul) - Poliedro Resolve", POL.format(n=n), "comentario")
    novo(f"desc{n}", f"Questão {n} da prova azul do 1º dia do ENEM 2024 - Descomplica", DESC.format(s=SLUG[n]), "comentario")
novo("prova24_d1", "Caderno azul do 1º dia do ENEM 2024 (PDF oficial do INEP)", PDF, "dados")
novo("ass90", "Questão 90 do caderno azul do ENEM 2024 - Plataforma Assaad", ASS90, "comentario")
novo("cnn_dif", "Enem 2024: veja as 10 questões mais difíceis do primeiro dia (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/enem-2024-veja-as-10-questoes-mais-dificeis-do-primeiro-dia/", "artigo")
novo("cnn_clima", "Enem 2024: desafios brasileiros na questão climática e COP são destaques (CNN Brasil)", "https://www.cnnbrasil.com.br/educacao/enem-2024-desafios-brasileiros-na-questao-climatica-e-cop-sao-destaques/", "artigo")


def inep(h, nivel, nota, extra=""):
    return f"**Dados do INEP:** habilidade {h} de Ciências Humanas; dificuldade {nivel} (nota equivalente {nota}).{extra}"


def pol(n):
    return POL.format(n=n)


def desc(n):
    return DESC.format(s=SLUG[n])


F = {
    "86": mc(
        "Duas imagens de satélite (Google Earth) do litoral de **Dubai**, mesma escala:\n- **2000**: costa quase reta, mar escuro, cidade concentrada perto de um canal e muito deserto em volta;\n- **2020**: surgem no mar **ilhas artificiais** em forma de palmeira e um arquipélago em forma de mapa-múndi, novos portos, e a mancha urbana se espalha pelo deserto.\n\nA pergunta: que processo a comparação indica?",
        "Em 20 anos, a ação humana criou ilhas onde havia mar, aterros, portos e bairros onde havia areia. A paisagem natural foi substituída por estruturas construídas. É a **artificialização do espaço geográfico**. Resposta **D**.",
        {"A": "As imagens mostram transformação intensa, não conservação; e satélite não mostra vínculos afetivos.",
         "B": "O deserto **diminuiu** com a expansão urbana; não há aumento de áreas desertificadas.",
         "C": "A cidade cresceu sobre o mar e o deserto, mas as fronteiras entre países não mudaram.",
         "E": "Duas imagens de satélite em 20 anos não mostram mudança no clima regional; o que muda é o uso do espaço."},
        "Em comparações de imagens de satélite, descreva **o que apareceu e o que sumiu**. Formas geométricas perfeitas no mar (palmeiras, mapa-múndi) não são naturais.",
        [rec("desc86", "correta", "Descomplica"), rec("pol86", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", DOM, "Relação homem-natureza, a apropriação dos recursos naturais pelas sociedades ao longo do tempo", "Ilhas artificiais de Dubai e artificialização do espaço"),
         cl("Geografia", "Representação espacial", "Projeções cartográficas", "Leitura comparativa de imagens de satélite")],
        "**Objetivo:** interpretar imagens de satélite para identificar transformações no espaço (H6).\n\n**O que facilita:** as ilhas em forma de palmeira são muito evidentes.\n\n**O que dificulta:** quase nada; questão facílima segundo o INEP.\n\n" + inep("H6", "facílima", 511),
        "Use a ferramenta de imagens históricas do Google Earth para comparar a cidade dos alunos em dois anos diferentes. Peça que listem o que foi construído, desmatado ou aterrado.",
        "Aterros sobre o mar e grandes obras costeiras também aparecem no Brasil e são discutidos pelos impactos ambientais e pela elevação do nível do mar.",
        recp("desc86", "pol86"),
        (desc(86), pol(86), PDF)),
    "87": mc(
        "Trecho de **José Ortega y Gasset** (anos 1920): a democracia responde à pergunta \"quem deve exercer o poder público?\". Resposta: \"o exercício do poder público corresponde à **coletividade dos cidadãos**\". Ela não diz qual deve ser a extensão desse poder, só **quem** manda: \"A democracia propõe que **mandemos todos**\", que todos intervenham nos fatos sociais.\n\nA pergunta: o que sustenta o exercício do poder nessa configuração?",
        "Se o poder pertence à **coletividade dos cidadãos** e \"todos mandam\", sua base é o povo. Esse é o princípio da **soberania popular**. Resposta **A**.",
        {"B": "Divisão de classes não é critério para exercer o poder na definição de democracia do texto.",
         "C": "Riqueza (acúmulo de capital) não aparece como fundamento do poder.",
         "D": "O texto não liga o poder à defesa da propriedade.",
         "E": "\"Mandemos todos\" é o oposto de concentrar o poder num centro administrativo."},
        "\"Quem manda?\" → na democracia, \"todos os cidadãos\" → **soberania popular**. Grave a pergunta que o próprio texto faz.",
        [rec("desc87", "correta", "Descomplica"), rec("pol87", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Filosofia", FIL, "Filosofia política", "Democracia e soberania popular em Ortega y Gasset"),
         cl("Sociologia", SOC, "Poder, Estado e cidadania", "Quem exerce o poder na democracia")],
        "**Objetivo:** reconhecer o fundamento da democracia (H24).\n\n**O que facilita:** o texto diz \"coletividade dos cidadãos\".\n\n**O que dificulta:** quase nada.\n\n" + inep("H24", "fácil", 530),
        "Leia o artigo 1º da Constituição de 1988 (\"todo o poder emana do povo\") e compare com o texto. Discuta formas diretas e representativas de exercer essa soberania.",
        "Plebiscitos, referendos e iniciativas populares de lei são formas de soberania popular previstas na Constituição brasileira.",
        recp("desc87", "pol87"),
        (desc(87), pol(87), PDF)),
    "88": mc(
        "Texto do WRI Brasil: a mudança do clima nas cidades é um desafio de **adaptação e equidade**. **Inundações, alagamentos e ondas de calor** estão mais frequentes e intensos. As cidades precisam se adaptar com urgência, começando pelas áreas e populações mais vulneráveis. **Soluções baseadas na natureza** podem reduzir desastres e trazer benefícios para a economia, o ambiente e as pessoas.\n\nA pergunta: que medida atenua os problemas do texto?",
        "Parques com vegetação e solo permeável **absorvem a água da chuva** (reduzindo alagamentos) e **resfriam o ar** com sombra e evapotranspiração (reduzindo ilhas de calor). São um exemplo clássico de solução baseada na natureza. A medida é a **implantação de parques públicos**. Resposta **C**.",
        {"A": "Faixas de sinalização organizam o trânsito, mas não reduzem enchentes nem calor.",
         "B": "Incinerar lixo não é solução baseada na natureza e pode piorar a poluição do ar.",
         "D": "Verticalizar áreas centrais tende a aumentar a impermeabilização e as ilhas de calor.",
         "E": "Estacionamentos são superfícies impermeáveis e quentes: agravam alagamentos e calor."},
        "\"Soluções baseadas na natureza\" = usar **vegetação, solo e água** para resolver problemas urbanos. Elimine as alternativas que só envolvem concreto ou trânsito.",
        [rec("desc88", "correta", "Descomplica"), rec("pol88", "analise", "Poliedro Resolve"), rec("cnn_clima", "enunciado", "CNN Brasil")],
        [cl("Geografia", DOM, "As questões ambientais contemporâneas", "Soluções baseadas na natureza e adaptação climática urbana"),
         cl("Geografia", ORG, "Vida urbana", "Parques, drenagem e ilhas de calor")],
        "**Objetivo:** propor medidas de adaptação às mudanças climáticas nas cidades (H28).\n\n**O que facilita:** só uma alternativa envolve natureza.\n\n**O que dificulta:** é preciso relacionar parque a drenagem e temperatura. Difícil segundo o INEP.\n\n" + inep("H28", "difícil", 669),
        "Peça que a turma meça a temperatura do pátio cimentado e de uma área sombreada da escola, ou observe onde a água empoça depois da chuva. Relacione com o texto e proponha um projeto de arborização.",
        "Ondas de calor e enchentes em cidades brasileiras nos últimos anos levaram prefeituras a discutir planos de adaptação climática, com parques alagáveis e corredores verdes.",
        recp("desc88", "pol88", "cnn_clima"),
        (desc(88), pol(88), PDF)),
    "89": mc(
        "Texto (*Nexo Jornal*) sobre o **Conselho de Segurança da ONU**: junto com a Assembleia-Geral, é um dos principais órgãos de decisão; cuida de segurança e paz internacionais, recomenda admissão de novos membros e aprova mudanças na Carta da ONU. **Cinco dos quinze membros são permanentes e podem vetar resoluções**, o que aconteceu **261 vezes** até 2020.\n\nA pergunta: que característica das relações internacionais esse órgão revela?",
        "Cinco países (Estados Unidos, Rússia, China, Reino Unido e França) têm assento fixo e **poder de veto**, ou seja, podem barrar sozinhos o que os outros decidem. Os outros dez membros e o restante dos países não têm esse poder. Isso mostra **assimetria política** entre os países. Resposta **B**.",
        {"A": "Os países não têm igualdade militar, e o texto trata de poder de decisão, não de forças armadas.",
         "C": "261 vetos mostram falta de consenso, não consenso.",
         "D": "O poder de veto concentrado em cinco países é desequilíbrio, não equilíbrio.",
         "E": "A soberania não é compartilhada igualmente: cinco membros têm um poder que os demais não têm."},
        "Desigualdade de poder entre membros de um órgão = **assimetria**. O veto é a prova: um país pode anular a vontade de todos os outros.",
        [rec("desc89", "correta", "Descomplica"), rec("pol89", "analise", "Poliedro Resolve"), rec("prova24_d1", "enunciado")],
        [cl("Geografia", ORG, "Conflitos político-culturais pós-Guerra Fria, reorganização política internacional e os organismos multilaterais nos séculos XX e XXI", "Conselho de Segurança da ONU e poder de veto"),
         cl("História", ORG, "Geopolítica e conflitos entre os séculos XIX e XX", "Ordem internacional criada após a Segunda Guerra")],
        "**Objetivo:** analisar a estrutura de poder de um organismo internacional (H7).\n\n**O que facilita:** o texto informa o veto.\n\n**O que dificulta:** E e C usam termos de relações internacionais que parecem positivos. Difícil segundo o INEP.\n\n" + inep("H7", "difícil", 692),
        "Simule uma votação no Conselho de Segurança com cinco alunos com poder de veto. Depois discuta a proposta de reforma do Conselho, que o Brasil defende há anos (com o pedido de um assento permanente).",
        "Vetos de membros permanentes em resoluções sobre guerras recentes reacenderam o debate sobre a reforma do Conselho de Segurança.",
        recp("desc89", "pol89"),
        (desc(89), pol(89), PDF)),
    "90": mc(
        "Trecho de **Cornelius Castoriadis**: uma fábrica em que os operários fossem, de fato, simples peças de máquina, executando cegamente as ordens, **pararia em quinze minutos**. O capitalismo só funciona com a **contribuição constante da atividade propriamente humana** dos trabalhadores, que, **ao mesmo tempo, tenta reduzir e desumanizar** o mais possível.\n\nA pergunta: que contradição interna do capitalismo o texto apresenta?",
        "A contradição é: o capitalismo **precisa** da inteligência e da iniciativa humana dos trabalhadores, mas organiza o trabalho para **reduzi-los a peças**, desumanizando-os. Essa redução do trabalhador a executor de ordens, separado do sentido do que faz, é a **alienação decorrente da organização do trabalho**. Resposta **C**.",
        {"A": "O texto não fala de tecnologia que fica ultrapassada.",
         "B": "Administrar conflitos não é o centro do argumento; o centro é a desumanização do trabalhador.",
         "D": "Não há nada sobre igualdade (isonomia) na distribuição da riqueza; o texto fala de subjugados.",
         "E": "É uma alternativa sedutora, porque o texto diz que o capitalismo depende da atividade humana. Mas ele **tenta reduzir** essa atividade, e não fortalecê-la; dizer que a produtividade está vinculada ao \"fortalecimento da autonomia\" contraria o trecho."},
        "Identifique os **dois lados** da contradição no texto: \"depende da atividade humana\" × \"tenta desumanizar\". A alternativa certa tem de conter o lado da desumanização (alienação).",
        [rec("desc90", "correta", "Descomplica"), rec("ass90", "E", "Plataforma Assaad"), rec("cnn_dif", "analise", "CNN Brasil")],
        [cl("Sociologia", SOC, "Trabalho e sociedade", "Alienação e organização do trabalho em Castoriadis"),
         cl("Filosofia", "Formas de organização social, movimentos sociais, pensamento político e ação do Estado", "O desenvolvimento do pensamento liberal na sociedade capitalista e seus críticos nos séculos XIX e XX", "Crítica ao capitalismo e à desumanização do trabalho")],
        "**Objetivo:** reconhecer uma contradição do capitalismo apontada por um crítico (H18).\n\n**O que facilita:** a palavra \"desumanizar\".\n\n**O que dificulta:** E descreve corretamente metade do argumento (a dependência da atividade humana).\n\n**Divergência de correções:** segundo o resultado de busca da matéria da CNN Brasil sobre as questões mais difíceis do 1º dia, a correção extraoficial de professores publicada logo após a prova indicou E; não foi possível abrir a página nesta sessão para conferir o trecho. O **gabarito oficial do INEP é C**, seguido aqui.\n\n**Armadilha principal:** marcar E por reconhecer que o capitalismo depende da atividade humana, sem notar que ele tenta reduzi-la.\n\n" + inep("H18", "mediana", 632),
        "Compare o trecho com o filme *Tempos modernos*, de Chaplin, e com o conceito de alienação em Marx. Discuta formas atuais de trabalho (aplicativos, metas) em que a pessoa é tratada como peça.",
        "O trabalho por aplicativos e a gestão por algoritmos renovaram o debate sobre controle e autonomia dos trabalhadores.",
        recp("desc90", "ass90", "cnn_dif"),
        (desc(90), ASS90, PDF)),
}

if __name__ == "__main__":
    salvar(PROVA, F)
