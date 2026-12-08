#!/usr/bin/env python3
"""ENEM 2020, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão
ASS = {
    111: "https://plataformaassaad.com.br/questao-111-caderno-azul-do-enem-2020-ppl-dia-2/",
    112: "https://plataformaassaad.com.br/?p=21829",
    113: "https://plataformaassaad.com.br/?p=21828",
    114: "https://plataformaassaad.com.br/?p=21827",
    115: "https://plataformaassaad.com.br/?p=21826",
    116: "https://plataformaassaad.com.br/?p=21825",
    117: "https://plataformaassaad.com.br/?p=21824",
    118: "https://plataformaassaad.com.br/?p=21823",
    119: "https://plataformaassaad.com.br/questao-119-caderno-azul-do-enem-2020-ppl-dia-2/",
    120: "https://plataformaassaad.com.br/?p=21821",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

AG = {
    112: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/fotossintese/02-enem-2020-ppl-as-plantas-em-sua-fase-de-crescimento-necessitam-de-grande-quantidade-de-carbono-sequestrado.php",
    113: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/evolucao/08-enem-2020-ppl-a-irradiacao-e-o-sucesso-evolutivo-das-angiospermas-estao-associados-a-acao-de-animais-que-atuam.php",
    114: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-1/11-enem-ppl-2020-algumas-especies-de-tubaroes-como-o-tubarao-branco-e-o-tubarao-martelo-sao.php",
    117: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/ondulatoria-1/05-enem-ppl-2020-alguns-cinemas-apresentam-uma-tecnologia-em-que-as-imagens-dos-filmes-parecem-tridimensionais.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM PPL 2020, questão {n} (caderno azul): resolução (Projeto Agatha)", u, "comentario")
novo("desc_polin", "Polinização na prova: identifique o agente (Blog Descomplica)", "https://descomplica.com.br/blog/polinizacao-na-prova-identifique-o-agente-e-gabarite-2/", "artigo")
novo("natgeo_tubarao", "Tubarões se orientam pelo campo magnético da Terra, confirma estudo (National Geographic Brasil)", "https://www.nationalgeographicbrasil.com/animais/2021/05/tubaroes-se-orientam-pelo-campo-magnetico-da-terra-confirma-estudo-inedito", "artigo")
novo("ag_corrosao", "Corrosão e proteção de metais: questões do ENEM (Projeto Agatha)", "https://www.projetoagathaedu.com.br/questoes-enem/quimica-3/eletroquimica/corrosao-e-protecao-de-metais.php", "apostila")
novo("ag_polariz", "Difração e polarização: questões do ENEM (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/fisica/ondulatoria/difracao-polarizacao.php", "apostila")
novo("pe_alfabeta", "Cálculo de partículas alfa e beta (Prepara Enem)", "https://www.preparaenem.com/quimica/calculo-particulas-alfa-beta.htm", "artigo")
novo("tm_radio", "Radioatividade: o que é, tipos, leis e exercícios (Toda Matéria)", "https://www.todamateria.com.br/radioatividade/", "artigo")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "111": mc(
        "O peróxido de hidrogênio (H₂O₂) em excesso é tóxico; a enzima **catalase** o decompõe em H₂O e O₂. O gráfico de energia mostra duas curvas com os **mesmos reagentes e produtos**, mas a curva **com catalase** tem um \"morro\" (pico) **mais baixo**.\n\nA pergunta: por que o organismo usa a catalase?",
        "No gráfico, o ponto de partida (H₂O₂) e o de chegada (H₂O + ½O₂) são iguais nas duas curvas; muda só a **altura do pico**, que é a **energia de ativação**. A catalase é um **catalisador biológico**: oferece um caminho de reação com energia de ativação menor, e a decomposição fica muito mais rápida. Resposta **A**.",
        {"B": "Catalisador não muda o rendimento (quanto produto se forma no fim); só a rapidez com que se chega a ele.",
         "C": "A entalpia da reação é a diferença entre os níveis de reagentes e produtos, que é **igual** nas duas curvas.",
         "D": "O O₂ é **produto** da decomposição, não algo que a enzima consome.",
         "E": "Catalisador não é consumido: a catalase participa e sai intacta, pronta para agir de novo."},
        "Compare as duas curvas: o que muda? O **começo**, o **fim** ou o **pico**?",
        [rec("ass111", "correta", "Plataforma Assaad")],
        [cl(QUI, "Dinâmica das Transformações Químicas", "Energia de ativação", "Catalase reduz a energia de ativação da decomposição do H₂O₂"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos gerais do metabolismo celular", "Enzimas como catalisadores biológicos")],
        "**Objetivo:** interpretar um gráfico de energia e reconhecer a ação de um catalisador.\n\n**O que facilita:** o gráfico é clássico.\n\n**O que dificulta:** confundir energia de ativação com entalpia (C) ou achar que o catalisador aumenta o rendimento (B).\n\n**Dados do INEP:** H17 (relacionar informações apresentadas em diferentes formas de linguagem); mediana (nota 596).",
        "Ponha água oxigenada sobre um pedaço de batata crua ou fígado: a espuma (O₂) mostra a catalase agindo. Repita com batata cozida (enzima desnaturada).",
        "A espuma que aparece quando se usa água oxigenada num ferimento é o O₂ liberado pela catalase das células.",
        recp("ass111"),
        fontes(111)),
    "112": mc(
        "As plantas **em crescimento** precisam de muito carbono, retirado do ar (CO₂) pela fotossíntese, para formar biomassa.\n\nA pergunta: como se **aumenta** o sequestro de carbono pelas plantas?",
        "Sequestro de carbono = CO₂ retirado do ar e fixado como matéria orgânica. Quem fixa muito carbono são plantas **crescendo** (ganhando biomassa). Uma floresta madura está em equilíbrio: fixa e devolve quantidades parecidas. **Replantar áreas degradadas** cria muitas plantas jovens em crescimento, que acumulam carbono durante anos: isso **aumenta** o sequestro. Resposta **C**.",
        {"A": "Reciclar papel diminui o corte de árvores e economiza recursos, mas não aumenta a fotossíntese de nenhuma planta.",
         "B": "Manter florestas nativas **preserva** o carbono estocado, mas florestas maduras não aumentam muito o sequestro: crescem pouco.",
         "D": "Evitar queimadas impede a **emissão** de CO₂; não aumenta a retirada de CO₂ pelas plantas.",
         "E": "Trocar madeira por outros materiais não faz planta nenhuma crescer mais; e a madeira de bens duráveis até mantém carbono estocado."},
        "Sequestro aumenta onde há plantas **ganhando biomassa**, ou seja, crescendo.",
        [rec("ass112", "correta", "Plataforma Assaad"), rec("ag112", "D", "Projeto Agatha"), rec("sequestro_c", "analise")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Sequestro de carbono por reflorestamento"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação e recuperação de ecossistemas", "Replantio de áreas degradadas")],
        "**Objetivo:** distinguir ações que aumentam o sequestro de carbono das que apenas evitam emissões ou preservam estoques.\n\n**O que facilita:** o texto dá a pista \"fase de crescimento\".\n\n**O que dificulta:** B e D são ações ambientais corretas, mas não **aumentam** o sequestro.\n\n**Dados do INEP:** H4 (avaliar propostas de intervenção no ambiente); mediana (nota 601).",
        "Peça que a turma classifique ações ambientais em três colunas: \"aumenta o sequestro\", \"evita emissão\" e \"preserva o estoque\".",
        "A ONU declarou 2021–2030 a Década da Restauração de Ecossistemas; o Brasil tem metas de restaurar milhões de hectares de vegetação nativa.",
        recp("ass112", "ag112", "sequestro_c", "decada_restauracao"),
        fontes(112)),
    "113": mc(
        "O sucesso evolutivo das **angiospermas** (plantas com flor) está ligado aos **animais polinizadores**, principalmente insetos, que ganham alimento (néctar, pólen).\n\nA pergunta: para as angiospermas, qual a vantagem dessa coevolução?",
        "O inseto visita várias flores e leva o pólen de uma planta para **outra planta** da mesma espécie: é a **polinização cruzada**. Isso mistura genes de indivíduos diferentes, gerando descendentes com novas combinações: **aumento da variabilidade genética**, matéria-prima da seleção natural e da adaptação. Resposta **C**.",
        {"A": "Polinizadores não afastam herbívoros; muitos insetos são até herbívoros eles mesmos.",
         "B": "A polinização não diminui a competição entre espécies; o ganho é reprodutivo.",
         "D": "Com polinizadores eficientes, a planta precisa produzir **menos** pólen do que se dependesse do vento.",
         "E": "A independência da água para a fecundação veio com o **tubo polínico** e a semente, presentes já nas gimnospermas; não depende de insetos."},
        "O inseto leva pólen de uma planta para **outra**. O que isso faz com os genes dos descendentes?",
        [rec("ass113", "correta", "Plataforma Assaad"), rec("ag113", "E", "Projeto Agatha"), rec("polinizador", "analise"), rec("desc_polin", "dica", "Descomplica")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Coevolução planta-polinizador e variabilidade genética"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Polinização por insetos (mutualismo)")],
        "**Objetivo:** relacionar polinização cruzada a variabilidade genética.\n\n**O que facilita:** a ligação clássica entre reprodução sexuada e variabilidade.\n\n**O que dificulta:** E é uma vantagem real das plantas com semente, mas não decorre da polinização por insetos.\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões, processos biológicos ou na organização taxonômica dos seres vivos); mediana (nota 628).",
        "Mostre fotos de flores com formas \"feitas\" para um polinizador (orquídeas, flores tubulares para beija-flor) e discuta coevolução.",
        "O declínio de abelhas e outros polinizadores ameaça a produção de alimentos; boa parte das culturas agrícolas depende deles.",
        recp("ass113", "ag113", "polinizador", "desc_polin"),
        fontes(113)),
    "114": mc(
        "Tubarões são superpredadores com sentidos muito apurados. Pesquisadores viram que tubarões do gênero *Squalus* detectam e capturam **menos presas** quando expostos a **campos magnéticos artificiais** na água.\n\nA pergunta: que tipo de receptor foi afetado?",
        "Tubarões têm as **ampolas de Lorenzini**: poros no focinho com células sensíveis a **campos elétricos** muito fracos, como os gerados pelos músculos e pelo coração das presas. São **eletrorreceptores**. Um campo magnético variando na água induz correntes e campos elétricos que \"confundem\" esses sensores, atrapalhando a caça. Resposta **C**.",
        {"A": "Fotorreceptores captam luz (olhos); campo magnético não interfere neles.",
         "B": "Mecanorreceptores (como a linha lateral) captam vibrações e movimento da água, não campos eletromagnéticos.",
         "D": "Termorreceptores captam variações de temperatura.",
         "E": "Quimiorreceptores captam substâncias químicas (olfato, como o do sangue na água)."},
        "Que sentido especial dos tubarões detecta os sinais **elétricos** do corpo das presas?",
        [rec("ass114", "correta", "Plataforma Assaad"), rec("ag114", "analise", "Projeto Agatha"), rec("natgeo_tubarao", "dica", "National Geographic Brasil")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Eletrorrecepção em tubarões (ampolas de Lorenzini)"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo magnético", "Campos magnéticos artificiais interferindo na eletrorrecepção")],
        "**Objetivo:** identificar o tipo de receptor sensorial pelo estímulo envolvido.\n\n**O que facilita:** a palavra \"magnético\" liga-se a eletromagnetismo.\n\n**O que dificulta:** é preciso conhecer a eletrorrecepção dos tubarões, assunto pouco visto no ensino médio.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais dos organismos); fácil (nota 543).",
        "Monte um quadro de receptores (foto, mecano, termo, quimio, eletro) com exemplos de animais e o estímulo de cada um.",
        "Ímãs e dispositivos elétricos vêm sendo testados em anzóis e redes para afastar tubarões e reduzir a captura acidental desses animais na pesca.",
        recp("ass114", "ag114", "natgeo_tubarao"),
        fontes(114)),
    "115": mc(
        "Um carro levado de Brasília para Recife enferrujou rápido por causa da **maresia**: gotículas de água do mar (com **cloreto de sódio**) atingem o aço (ferro + carbono) e intensificam a corrosão.\n\nA pergunta: por que a maresia acelera a corrosão do aço?",
        "A ferrugem é um processo **eletroquímico**: o ferro se oxida (perde elétrons) numa região e o oxigênio se reduz em outra, como numa pilha. Para essa \"pilha\" funcionar, a água sobre o metal precisa **conduzir íons** entre as duas regiões. O NaCl dissolvido libera Na⁺ e Cl⁻, que **tornam a água muito mais condutora** (ela vira um eletrólito), e a corrosão acelera. Resposta **D**.",
        {"A": "Na corrosão o ferro é **oxidado** (Fe → Fe²⁺), não reduzido.",
         "B": "O carbono do aço não é o que se oxida na ferrugem; quem enferruja é o ferro.",
         "C": "A pintura protege, mas o texto pede o efeito do **cloreto de sódio** na corrosão do aço; o sal não \"dissolve\" a tinta.",
         "E": "Sal dissolvido diminui um pouco a solubilidade do O₂, mas isso **desaceleraria** a corrosão; não explica o aumento."},
        "A ferrugem funciona como uma **pilha**. O que o sal faz com a água que liga as partes dessa pilha?",
        [rec("ass115", "correta", "Plataforma Assaad"), rec("ag_corrosao", "dica", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Corrosão eletroquímica do ferro acelerada pela maresia"),
         cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Condutividade de soluções com eletrólitos (NaCl)")],
        "**Objetivo:** explicar a aceleração da corrosão por eletrólitos.\n\n**O que facilita:** saber que a ferrugem é mais rápida no litoral.\n\n**O que dificulta:** relacionar corrosão com condutividade iônica exige ver a ferrugem como pilha; quem pensa só em \"oxidação\" fica entre A e B.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com interpretações baseadas no senso comum); difícil (nota 740).",
        "Deixe palhas de aço em três copos: água da torneira, água com sal e seca. Compare depois de dois dias e teste a condutividade das águas com um circuito de LED.",
        "Pontes e estruturas metálicas em cidades litorâneas exigem manutenção e pintura anticorrosiva mais frequentes por causa da maresia.",
        recp("ass115", "ag_corrosao"),
        fontes(115)),
    "116": mc(
        "A fritura ocorre a cerca de **170 °C**: a superfície do alimento perde água rápido e fica crocante. Uma pessoa pôs **todas** as unidades de frango empanado **congelado** de uma vez no óleo a 170 °C. Resultado: ficaram **encharcadas de óleo e sem crocância**.\n\nA pergunta: por quê?",
        "Muito alimento **congelado** recebe calor do óleo ao mesmo tempo. O óleo perde muita energia e sua **temperatura cai** bem abaixo de 170 °C. Em temperatura baixa, a água da superfície não evapora depressa, a crosta não se forma e o alimento **absorve óleo** em vez de fritar. Resposta **B**.",
        {"A": "O óleo não evapora de forma significativa a 170 °C (seu ponto de ebulição é muito maior).",
         "C": "O problema foi o contrário: faltou desidratação da superfície, por isso não ficou crocante.",
         "D": "O empanado não impede a fritura; frango empanado fica crocante quando o óleo está quente.",
         "E": "Frango empanado tem proteínas (carne) e carboidratos (farinha); não faltam."},
        "Pense na **troca de calor**: muito alimento gelado de uma vez. O que acontece com a temperatura do óleo?",
        [rec("ass116", "correta", "Plataforma Assaad")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Queda de temperatura do óleo ao receber muito alimento congelado"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Fritura: desidratação superficial e absorção de óleo")],
        "**Objetivo:** aplicar trocas de calor a uma situação de cozinha.\n\n**O que facilita:** a experiência cotidiana.\n\n**O que dificulta:** pouco; o empanamento (D) pode confundir quem não pensa no equilíbrio térmico.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com interpretações baseadas no senso comum); facílima (nota 501).",
        "Meça com termômetro culinário a temperatura do óleo antes e logo depois de colocar uma porção grande de batata congelada.",
        "Fritadeiras elétricas (e air fryers) têm termostato e capacidade máxima justamente para que a temperatura não caia demais.",
        recp("ass116"),
        fontes(116)),
    "117": mc(
        "Em cinemas 3D, depois de passar por cada lente dos óculos, as ondas de luz saem **vibrando só na vertical** ou **só na horizontal**.\n\nA pergunta: que fenômeno ondulatório explica o funcionamento dos óculos?",
        "A luz comum vibra em **todas** as direções perpendiculares à propagação. Um filtro que deixa passar só a vibração numa direção faz a **polarização** da luz. No cinema 3D, o projetor manda duas imagens com polarizações diferentes, e cada lente deixa passar só uma delas: cada olho vê uma imagem um pouco diferente, e o cérebro monta a profundidade. Resposta **E**.",
        {"A": "Difração é a onda contornar obstáculos ou passar por fendas; não seleciona direção de vibração.",
         "B": "Dispersão é a separação das cores (como no prisma).",
         "C": "Reflexão é a onda voltar ao bater numa superfície.",
         "D": "Refração é a mudança de velocidade e direção ao trocar de meio; não restringe a direção de vibração."},
        "\"Vibrando apenas em uma direção\" é a definição de luz **polarizada**.",
        [rec("ass117", "correta", "Plataforma Assaad"), rec("ag117", "analise", "Projeto Agatha"), rec("ag_polariz", "dica", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Polarização da luz nos óculos 3D")],
        "**Objetivo:** identificar a polarização pela descrição da direção de vibração.\n\n**O que facilita:** o texto praticamente define polarização.\n\n**O que dificulta:** só exige conhecer o nome do fenômeno.\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios); mediana (nota 640).",
        "Use dois óculos de sol polarizados (ou óculos de cinema 3D) e gire um na frente do outro: a imagem escurece quando os filtros ficam cruzados.",
        "Telas de celular LCD emitem luz polarizada; por isso, com óculos de sol polarizados, a tela pode escurecer quando o aparelho é girado.",
        recp("ass117", "ag117", "ag_polariz"),
        fontes(117)),
    "118": mc(
        "Frutas cítricas precisam de solo com **pH entre 5,8 e 6,0**. O solo da fazenda está com **pH 4,6** (ácido demais). Três produtos foram testados: (1) sulfato + amônio; (2) **carbonato** + cálcio; (3) sulfato + sódio.\n\nA pergunta: que íon vai corrigir o pH?",
        "Para subir o pH de 4,6 para 5,8–6,0 é preciso **diminuir a acidez**, ou seja, produzir OH⁻.\n\nO **carbonato** (CO₃²⁻) vem de um ácido fraco (H₂CO₃) e sofre **hidrólise**: CO₃²⁻ + H₂O ⇌ HCO₃⁻ + **OH⁻**. O OH⁻ neutraliza o H⁺ do solo e o pH sobe. É a **calagem**, feita com calcário (CaCO₃). Resposta **E**.",
        {"A": "O cálcio (Ca²⁺) praticamente não sofre hidrólise; e aumentar a acidez seria o oposto do necessário.",
         "B": "O amônio realmente hidrolisa produzindo H⁺, mas isso **aumenta a acidez**, piorando o solo.",
         "C": "O Na⁺ vem de base forte (NaOH) e não sofre hidrólise; não produz OH⁻.",
         "D": "O sulfato vem de ácido forte (H₂SO₄) e praticamente não hidrolisa; não produz OH⁻."},
        "O solo está ácido. Procure o íon que vem de **ácido fraco** e, ao hidrolisar, libera **OH⁻**.",
        [rec("ass118", "correta", "Plataforma Assaad")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Hidrólise do carbonato e correção de solo ácido (calagem)"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Correção do pH do solo para citricultura")],
        "**Objetivo:** aplicar hidrólise salina para escolher um corretivo de solo.\n\n**O que facilita:** a calagem com calcário é conhecida.\n\n**O que dificulta:** B descreve corretamente a hidrólise do amônio, mas o efeito é o oposto do desejado; o aluno precisa ler a direção da correção.\n\n**Dados do INEP:** H18 (relacionar propriedades de produtos às finalidades a que se destinam); difícil (nota 709).",
        "Teste com indicador (repolho roxo) soluções de bicarbonato/carbonato de sódio, sulfato de amônio (adubo) e sal de cozinha, e relacione cada cor à hidrólise.",
        "A calagem é prática comum no Cerrado, cujos solos naturalmente ácidos se tornaram produtivos com correção de pH.",
        recp("ass118"),
        fontes(118)),
    "119": mc(
        "Um anatomista achou numa angiosperma: I. epiderme com **cutícula fina**; II. **aerênquima** bem desenvolvido; III. feixes vasculares **pouco desenvolvidos**; IV. **estômatos na face superior** das folhas.\n\nA pergunta: onde vive essa planta?",
        "Cada característica aponta para uma planta **aquática** (como a vitória-régia):\n- **Cutícula fina**: não precisa evitar perda de água.\n- **Aerênquima**: tecido com grandes espaços de ar, que faz a planta flutuar e leva O₂ às partes submersas.\n- **Feixes vasculares pouco desenvolvidos**: a água está em toda volta e o corpo é sustentado pela água.\n- **Estômatos na face superior**: a face de baixo fica encostada na água; as trocas gasosas são feitas pela face voltada para o ar.\n\nResposta **B**.",
        {"A": "Na restinga (areia, sol forte) as plantas têm cutícula **grossa** e adaptações contra a perda de água.",
         "C": "No cerrado as plantas têm cutícula espessa, casca grossa contra o fogo e raízes profundas.",
         "D": "Numa floresta, a planta terrestre não teria aerênquima tão desenvolvido nem estômatos só na face superior.",
         "E": "Em afloramentos rochosos, com muita luz e pouca água, a cutícula seria grossa."},
        "**Aerênquima** = tecido cheio de ar, que ajuda a planta a **flutuar**.",
        [rec("ass119", "correta", "Plataforma Assaad"), rec("histologia_vegetal", "analise")],
        [cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Aerênquima, cutícula fina e estômatos na face superior de plantas aquáticas"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Adaptações de hidrófitas")],
        "**Objetivo:** relacionar características anatômicas ao ambiente.\n\n**O que facilita:** o aerênquima é marca típica de plantas aquáticas.\n\n**O que dificulta:** reconhecer cada estrutura pelo nome técnico.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos com seu modo de vida ou com seus limites de distribuição em diferentes ambientes); mediana (nota 667).",
        "Corte o pecíolo de um aguapé ou de uma vitória-régia (ou mostre fotos) e observe os espaços de ar; compare com o pecíolo de uma planta terrestre.",
        "Plantas aquáticas como o aguapé são usadas em estações de tratamento para retirar nutrientes e metais da água (fitorremediação).",
        recp("ass119", "histologia_vegetal"),
        fontes(119)),
    "120": mc(
        "A partícula **alfa (α)** é um núcleo de hélio: **2 prótons e 2 nêutrons**. Um núcleo de **rádio-226** emite **duas** partículas α.\n\nA pergunta: qual o número de massa do núcleo filho?",
        "Cada partícula α leva **4 unidades de massa** (2 prótons + 2 nêutrons). Duas partículas levam 8.\n\n226 − 2 × 4 = **218**. Resposta **E**.\n\n(O número atômico cai 2 por partícula: o rádio, Z = 88, vira Z = 84, o polônio-218.)",
        {"A": "226 é o núcleo inicial: ignora que a partícula α leva massa.",
         "B": "224 = 226 − 2: tira 2 unidades, como se a massa caísse igual ao número atômico numa só emissão (conta conferida).",
         "C": "222 = 226 − 4: considera só **uma** emissão α (é o radônio-222).",
         "D": "220 = 226 − 6: soma a perda de massa de uma α (4) com a perda de número atômico (2); não corresponde a nenhuma regra correta."},
        "Cada α tira **4** do número de massa e **2** do número atômico.",
        [rec("ass120", "correta", "Plataforma Assaad"), rec("pe_alfabeta", "dica", "Prepara Enem"), rec("tm_radio", "analise", "Toda Matéria")],
        [cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Emissão alfa: número de massa diminui 4"),
         cl(QUI, "Transformações Químicas", "Número atômico, número de massa, isótopos, massa atômica", "Rádio-226 → polônio-218")],
        "**Objetivo:** aplicar a lei de Soddy da emissão alfa.\n\n**O que facilita:** o próprio texto define a partícula α.\n\n**O que dificulta:** lembrar que são **duas** emissões (C) e não confundir massa com número atômico (B).\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria); mediana (nota 676).",
        "Mostre a série de decaimento do urânio-238 até o chumbo-206 e peça que a turma calcule quantas α e β aparecem.",
        "O radônio-222, gás produzido no decaimento do rádio-226, acumula-se em porões e é uma das principais causas de câncer de pulmão em não fumantes.",
        recp("ass120", "pe_alfabeta", "tm_radio"),
        fontes(120)),
}

salvar(PROVA, F)
