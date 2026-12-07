#!/usr/bin/env python3
"""ENEM 2024, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2024_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
POL = "https://poliedroresolve.sistemapoliedro.com.br/vestibulares/enem/2024/enem-dia-2-10-11-2024-dia-2-azul/questao-{n}-geral-dia-2-azul-enem-2024"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2024/segundo-dia/{s}/"
QC = "https://www.qconcursos.com/questoes-do-enem/questoes/{s}"
APT = "https://aprovatotal.com.br/?p=54486"
DS = {
    111: "para-superar-essa-limitacao-o-exoesqueleto-deve-ser",
    112: "qual-heredograma-foi-recebido-pelo-casal",
    113: "o-esquema-representa-acao-de-organismos-no-ciclo-nitrogenio-e-no-ciclo-carbono-os-numeros",
    114: "um-dos-agentes-que-mais-contribui-para-poluicao-ar-e-o-automovel-combustao-interna-em-areas",
    115: "qual-componente-celular-foi-afetado-pela-droga-utilizada-no-experimento",
    116: "o-magnesio-metalico-utilizado-em-ligas-leves-e-produzido-em-um-processo-que-envolve-varias",
    117: "ao-emitirem-o-som-estridente-esses-anfibios",
    118: "hidroxiapatita-ca5-po4-3-oh-e-um-mineral-constituinte-esmalte-dos-dentes-entre",
    119: "para-os-circuitos-de-maratonas-aquaticas-realizadas-em-mares-calmos-e-proximos-a-praia",
    120: "uma-possivel-consequencia-da-infeccao-por-htlv-1-e-o-desenvolvimento-de",
}
for n in range(111, 121):
    novo(f"desc{n}", f"Questão {n}: resolução (Descomplica)", DESC.format(s=DS[n]), "comentario")
for n in (111, 112, 113, 114, 115, 116, 119):
    novo(f"ass{n}", f"Questão {n}: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
for n in (111, 113, 115, 116, 120):
    novo(f"pol{n}", f"Questão {n}: resolução (Poliedro Resolve)", POL.format(n=n), "comentario")
for n, s in ((113, "5eaa505a-d8"), (115, "5eaffb80-d8"), (116, "5eb313ec-d8"), (119, "5ebc28e7-d8")):
    novo(f"qc{n}", f"Questão {n}: gabarito comentado (QConcursos)", QC.format(s=s), "comentario")
novo("aprova", "Gabarito comentado do ENEM 2024 (Aprova Total)", APT, "comentario")
novo("jovempan117", "Questão sobre pererecas-assobiadoras intriga candidatos (Jovem Pan)", "https://jovempan.com.br/brasil/enem-2024-questao-sobre-pererecas-assobiadoras-intriga-candidatos-pelo-brasil-na-prova-de-ciencias-da-natureza/", "artigo")

novo("exosqueleto", "Exosqueleto (inclui a muda ou ecdise)", "https://pt.wikipedia.org/wiki/Exosqueleto", "wikipedia")
novo("exuvia", "Exúvia (a \"casca\" deixada na muda)", "https://pt.wikipedia.org/wiki/Ex%C3%BAvia", "wikipedia")
novo("crustaceos", "Crustáceo", "https://pt.wikipedia.org/wiki/Crust%C3%A1ceos", "wikipedia")
novo("daltonismo", "Daltonismo", "https://pt.wikipedia.org/wiki/Daltonismo", "wikipedia")
novo("ligada_sexo", "Herança ligada ao sexo", "https://pt.wikipedia.org/wiki/Heran%C3%A7a_ligada_ao_sexo", "wikipedia")
novo("punnett", "Quadro de Punnett", "https://pt.wikipedia.org/wiki/Quadro_de_Punnett", "wikipedia")
novo("nitrificacao", "Nitrificação", "https://pt.wikipedia.org/wiki/Nitrifica%C3%A7%C3%A3o", "wikipedia")
novo("ciclo_n", "Ciclo do nitrogênio", "https://pt.wikipedia.org/wiki/Ciclo_do_nitrog%C3%AAnio", "wikipedia")
novo("quimiossintese", "Quimiossíntese", "https://pt.wikipedia.org/wiki/Quimioss%C3%ADntese", "wikipedia")
novo("conversor", "Conversor catalítico", "https://pt.wikipedia.org/wiki/Conversor_catal%C3%ADtico", "wikipedia")
novo("sonda_lambda", "Sonda lambda (controle da mistura ar/combustível)", "https://pt.wikipedia.org/wiki/Sonda_lambda", "wikipedia")
novo("smog", "Smog (inclui o smog fotoquímico)", "https://pt.wikipedia.org/wiki/Smog_industrial", "wikipedia")
novo("microfilamento", "Microfilamento", "https://pt.wikipedia.org/wiki/Microfilamento", "wikipedia")
novo("citoesqueleto", "Citoesqueleto", "https://pt.wikipedia.org/wiki/Citoesqueleto", "wikipedia")
novo("citocalasina", "Citocalasina B", "https://pt.wikipedia.org/wiki/Citocalasina_B", "wikipedia")
novo("sep_misturas", "Separação de misturas (inclui filtração)", "https://pt.wikipedia.org/wiki/Separa%C3%A7%C3%A3o_de_misturas", "wikipedia")
novo("anura", "Anura (sapos, rãs e pererecas; inclui a vocalização)", "https://pt.wikipedia.org/wiki/Anuros", "wikipedia")
novo("anfibios", "Anfíbios", "https://pt.wikipedia.org/wiki/Anf%C3%ADbio", "wikipedia")
novo("esmalte", "Esmalte dentário", "https://pt.wikipedia.org/wiki/Esmalte_dent%C3%A1rio", "wikipedia")
novo("carie", "Cárie dentária (desmineralização em pH baixo)", "https://pt.wikipedia.org/wiki/C%C3%A1rie_dent%C3%A1ria", "wikipedia")
novo("remineralizacao", "Remineralização", "https://pt.wikipedia.org/wiki/Remineraliza%C3%A7%C3%A3o", "wikipedia")
novo("velocidade", "Velocidade (inclui velocidade relativa e composição de movimentos)", "https://pt.wikipedia.org/wiki/Velocidade", "wikipedia")
novo("galileu", "Transformação de Galileu (soma vetorial de velocidades)", "https://pt.wikipedia.org/wiki/Transforma%C3%A7%C3%A3o_de_Galileu", "wikipedia")
novo("htlv", "Vírus linfotrópico da célula T humana (HTLV)", "https://pt.wikipedia.org/wiki/V%C3%ADrus_linfotr%C3%B3pico_da_c%C3%A9lula_T_humana", "wikipedia")
novo("atll", "Leucemia/linfoma de células T do adulto", "https://pt.wikipedia.org/wiki/Leucemia/linfoma_de_c%C3%A9lulas_T_do_adulto", "wikipedia")
novo("oncovirus", "Oncovírus (vírus associados a câncer)", "https://pt.wikipedia.org/wiki/Oncov%C3%ADrus", "wikipedia")

F = {
    "111": mc(
        "O exoesqueleto dos crustáceos (caranguejos, camarões, lagostas) é feito de **quitina** com **sais de cálcio**, o que o torna duro. Ele protege, mas, por ser rígido, **não cresce** junto com o animal.\n\nA pergunta: como o exoesqueleto precisa ser para o animal conseguir crescer?",
        "Como a carapaça não estica, a solução é **trocá-la**. Periodicamente, o animal forma um exoesqueleto novo, ainda mole, por baixo do antigo; depois se livra do velho (a \"casca\" abandonada se chama exúvia), cresce rapidamente enquanto o novo ainda está flexível, e então o novo endurece. Esse processo é a **muda** ou **ecdise**. Resposta **D**.",
        {"A": "O exoesqueleto existe desde as fases jovens; é ele que protege o animal o tempo todo. Se surgisse só no adulto, o jovem ficaria desprotegido.",
         "B": "As articulações já são regiões mais finas e flexíveis, que permitem o **movimento**, não o crescimento do corpo inteiro. A carapaça não se fragmenta para expandir.",
         "C": "Uma peça endurecida com sais de cálcio não pode ser remodelada aos poucos para acompanhar o corpo. Por isso é preciso trocá-la inteira.",
         "E": "Pouco sal deixaria a carapaça menos dura, mas o texto destaca justamente que a impregnação calcária é o que caracteriza os crustáceos. Mesmo assim, quitina não se distende o suficiente para o crescimento."},
        "Estrutura **dura e externa** não cresce: tem de ser **trocada**. Esse é o \"preço\" de ter exoesqueleto (ecdise).",
        [rec("exosqueleto", "correta"), rec("exuvia", "analise"), rec("crustaceos", "enunciado"), rec("ass111", "analise", "Plataforma Assaad"), rec("desc111", "correta", "Descomplica"), rec("pol111", "C", "Poliedro")],
        [cl(BIO, "Identidade dos seres vivos", "Evolução e padrões anatômicos e fisiológicos observados nos seres vivos", "Exoesqueleto de artrópodes e muda (ecdise) nos crustáceos")],
        "**Objetivo:** reconhecer a muda como solução para o crescimento de animais com exoesqueleto.\n\n**O que facilita:** o texto já anuncia o problema (\"limita o crescimento\").\n\n**O que dificulta:** quase nada para quem estudou artrópodes; as alternativas B e C imaginam um exoesqueleto que se ajusta, o que soa plausível para quem nunca viu a exúvia de um animal.\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais dos organismos, como manutenção do equilíbrio interno, defesa, relações com o ambiente, sexualidade, entre outros); dificuldade mediana (nota 614).",
        "Mostre fotos (ou uma exúvia real) de cigarra ou de caranguejo. Pergunte por que o animal fica escondido logo depois da muda (o novo exoesqueleto ainda está mole). Na culinária, o \"siri-mole\" é justamente o siri capturado nessa fase.",
        "O \"caranguejo-mole\" (soft-shell crab), servido inteiro em restaurantes, é capturado logo após a muda; a pesca do caranguejo-uçá tem períodos de defeso ligados ao ciclo reprodutivo da espécie.",
        recp("exosqueleto", "exuvia", "crustaceos"),
        (DESC.format(s=DS[111]), ASS.format(n=111), POL.format(n=111))),
    "112": mc(
        "O daltonismo é uma herança **recessiva ligada ao cromossomo X**. O casal: pai **não daltônico** e mãe **não daltônica, mas portadora** do alelo. O médico entregou um heredograma com **todas as possibilidades de genótipo** para o bebê.\n\nA pergunta: qual dos cinco heredogramas é esse?",
        "Use Xᴰ para o alelo normal e Xᵈ para o do daltonismo.\n- Mãe portadora: **XᴰXᵈ**. Pai normal: **XᴰY**.\n\n**Filhas** recebem o Xᴰ do pai e um dos X da mãe: XᴰXᴰ (**normal**) ou XᴰXᵈ (**portadora**). Nenhuma filha pode ser daltônica, porque o X do pai é normal.\n\n**Filhos** recebem o Y do pai e um dos X da mãe: XᴰY (**normal**) ou XᵈY (**daltônico**).\n\nAs quatro possibilidades são: mulher normal, mulher portadora, homem normal e homem daltônico. É o heredograma **B**.",
        {"A": "Mostra uma **filha daltônica**. Para isso ela precisaria de Xᵈ do pai também, mas o pai é normal (XᴰY).",
         "C": "Mostra só filhas portadoras e filhos normais. Falta a filha XᴰXᴰ e, principalmente, o filho daltônico XᵈY, que é possível porque a mãe é portadora.",
         "D": "Mostra duas filhas normais e dois filhos daltônicos. Falta a filha portadora e o filho normal; a mãe pode passar tanto Xᴰ quanto Xᵈ para cada filho.",
         "E": "Mostra duas **filhas daltônicas**, impossível com pai de visão normal. Também faltam o filho daltônico e a filha portadora."},
        "Em herança ligada ao X: **filho homem** recebe o X **da mãe**; **filha** recebe um X de cada um. Pai normal nunca tem filha afetada (recessiva).",
        [rec("daltonismo", "enunciado"), rec("ligada_sexo", "correta"), rec("punnett", "dica"), rec("ass112", "A", "Plataforma Assaad"), rec("desc112", "correta", "Descomplica")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Princípios básicos que regem a transmissão de características hereditárias", "Herança recessiva ligada ao X: cruzamento de mulher portadora com homem normal"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Aspectos genéticos do funcionamento do corpo humano", "Daltonismo e leitura de heredograma")],
        "**Objetivo:** montar os genótipos possíveis de uma herança ligada ao X e reconhecê-los num heredograma.\n\n**O que facilita:** a legenda distingue mulher portadora, normal e afetada.\n\n**O que dificulta:** a pergunta pede **todas** as possibilidades, não proporções. Quem esquece que o pai normal protege as filhas marca A ou E; quem não lembra que o filho herda o X da mãe marca C.\n\n**Dados do INEP:** H13 (reconhecer mecanismos de transmissão da vida, prevendo ou explicando a manifestação de características dos seres vivos); dificuldade mediana (nota 588).",
        "Monte o quadro de Punnett com cartões: dois cartões para a mãe (Xᴰ e Xᵈ) e dois para o pai (Xᴰ e Y). Os alunos sorteiam um de cada e desenham o símbolo do heredograma correspondente. Em poucas rodadas aparecem os quatro tipos.",
        "Testes de cores como o de Ishihara são usados em exames de saúde ocupacional; profissões como piloto de avião exigem avaliação de visão de cores.",
        recp("daltonismo", "ligada_sexo", "punnett"),
        (DESC.format(s=DS[112]), ASS.format(n=112))),
    "113": mc(
        "O esquema mostra procariontes em dois ciclos, com etapas numeradas:\n- **1:** fixadores de nitrogênio (N₂ → NH₃);\n- **2:** desnitrificantes (nitrato → N₂);\n- **3:** procariontes fotossintetizantes fixam CO₂;\n- **4:** plantas fixam CO₂;\n- **5:** decompositores convertem o carbono fixado em CO₂.\n\nOs **nitrificantes** (sem número) convertem NH₃ em nitrito e nitrato. A pergunta: qual etapa numerada tem uma transformação redox **do mesmo tipo** que a dos nitrificantes?",
        "Primeiro, veja o que acontece com o nitrogênio na nitrificação, pelo número de oxidação (Nox):\nNH₃ (N = **−3**) → NO₂⁻ (N = **+3**) → NO₃⁻ (N = **+5**). O Nox **aumenta**: é uma **oxidação**, que libera energia para a bactéria.\n\nAgora procure outra oxidação entre as etapas:\n- 1: N₂ (0) → NH₃ (−3): **redução**.\n- 2: NO₃⁻ (+5) → N₂ (0): **redução**.\n- 3 e 4: CO₂ (C = +4) → matéria orgânica (C com Nox menor): **redução** (fixação de carbono).\n- 5: matéria orgânica → CO₂ (C passa a +4): **oxidação**, que libera energia (respiração dos decompositores).\n\nSó a etapa **5** é oxidação. Resposta **E**.",
        {"A": "Na fixação, o N passa de 0 (N₂) para −3 (NH₃): o Nox **diminui**, é redução, o oposto da nitrificação.",
         "B": "Na desnitrificação o N vai de +5 (nitrato) a 0 (N₂): também é **redução**.",
         "C": "Fixar CO₂ é transformar carbono de Nox +4 em matéria orgânica, com Nox menor: **redução**, que consome energia (fotossíntese).",
         "D": "As plantas também fixam CO₂: **redução**, igual à etapa 3."},
        "Para comparar reações redox, calcule o **Nox do elemento principal antes e depois**. Subiu = oxidação; desceu = redução. Nitrificação e respiração/decomposição são oxidações; fixação de N₂ e de CO₂ são reduções.",
        [rec("nitrificacao", "enunciado"), rec("ciclo_n", "A"), rec("quimiossintese", "analise"), rec("ciclo_carbono", "correta"), rec("ass113", "analise", "Plataforma Assaad"), rec("desc113", "correta", "Descomplica"), rec("pol113", "C", "Poliedro")],
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Número de oxidação do N na nitrificação e do C na decomposição"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Etapas dos ciclos do nitrogênio e do carbono realizadas por procariontes")],
        "**Objetivo:** classificar etapas de ciclos biogeoquímicos como oxidação ou redução e comparar com a nitrificação.\n\n**O que facilita:** o esquema descreve cada etapa em palavras e fórmulas.\n\n**O que dificulta:** exige integrar Biologia (ciclos) e Química (Nox). Quem pensa \"nitrificantes = ciclo do nitrogênio\" procura a resposta nas etapas 1 ou 2, que são justamente as reduções.\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos ou do fluxo energia para a vida, ou da ação de agentes ou fenômenos que podem causar alterações nesses processos); dificuldade alta (nota 648).",
        "Dê aos alunos uma tabela com as cinco etapas e as fórmulas antes/depois. Eles calculam o Nox do N ou do C e escrevem \"oxida\" ou \"reduz\". Depois discutam: por que os processos que **oxidam** liberam energia para o organismo (nitrificação, respiração) e os que **reduzem** consomem (fixação)?",
        "Bactérias nitrificantes são essenciais em estações de tratamento de esgoto e em filtros de aquários, onde transformam a amônia tóxica em nitrato.",
        recp("nitrificacao", "ciclo_n", "quimiossintese", "ciclo_carbono"),
        (DESC.format(s=DS[113]), ASS.format(n=113), POL.format(n=113), QC.format(s="5eaa505a-d8"), APT)),
    "114": mc(
        "O gráfico mostra a composição dos gases do escapamento de um motor a gasolina conforme a **razão ar/combustível** (de 10 a 20). À esquerda de cerca de 14,7 falta ar (mistura rica); à direita sobra ar (mistura pobre). Atenção aos eixos: CO, CO₂ e O₂ em % (eixo esquerdo); NO (em 10³ vppm) e HC (em 10² vppm) no eixo direito.\n\nA pergunta: como é a emissão na razão **18**?",
        "Leia cada curva em 18:\n- **CO**: praticamente **zero** (cerca de 0,2%). Com ar de sobra, quase todo o carbono queima até CO₂.\n- **CO₂**: perto de **12%**, ainda um valor **alto** (o máximo, cerca de 14%, fica perto de 15).\n- **HC**: no ponto **mais baixo** da curva.\n- **NO**: já caindo, depois do pico em torno de 16.\n- **O₂**: subindo (cerca de 4%), porque sobra oxigênio.\n\nA combinação que bate com o gráfico é **baixa de CO e alta de CO₂**. Resposta **C**.",
        {"A": "Em 18 o O₂ está **subindo** (cerca de 4%, perto do maior valor do gráfico, porque há excesso de ar): não é baixo. O NO ainda é considerável ali (cerca de 2 × 10³ vppm), mas já passou do pico; o erro decisivo da alternativa é dizer que o O₂ é baixo.",
         "B": "Em 18 o HC está no **mínimo** da curva, ou seja, baixo, não alto.",
         "D": "Acerta o HC baixo, mas erra o CO: em 18 ele é praticamente zero. CO alto só aparece com falta de ar (razões baixas, à esquerda).",
         "E": "Inverte as duas: em 18 o CO₂ está alto e o HC está no mínimo."},
        "Em gráfico com **dois eixos verticais**, confira de que lado está a escala de cada curva (a setinha ao lado do nome indica). E lembre: sobra de ar → combustão completa → **pouco CO, muito CO₂**.",
        [rec("conversor", "analise"), rec("sonda_lambda", "enunciado"), rec("smog", "enunciado"), rec("ass114", "analise", "Plataforma Assaad"), rec("desc114", "correta", "Descomplica")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Gases do escapamento conforme a razão ar/combustível"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis", "Combustão completa e incompleta da gasolina: CO, CO₂, HC e NO")],
        "**Objetivo:** ler um gráfico com várias curvas e dois eixos e relacioná-lo com combustão completa/incompleta.\n\n**O que facilita:** basta ler as curvas em x = 18; não há contas.\n\n**O que dificulta:** o gráfico é carregado (cinco curvas, dois eixos); quem lê a escala errada para HC ou NO pode achar que eles estão \"altos\".\n\n**Dados do INEP:** H12 (avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas, considerando interesses contraditórios); dificuldade mediana (nota 570).",
        "Projete o gráfico e peça que cada grupo \"adote\" uma curva e conte sua história: onde é máxima, onde é mínima e por quê (falta ou sobra de oxigênio). Termine discutindo por que o carro moderno trabalha perto de 14,7 e usa catalisador em vez de simplesmente usar muito ar (o NO).",
        "Os limites de emissão de veículos no Brasil são definidos pelo Proconve, que tem fases cada vez mais restritivas; o catalisador de três vias e a injeção eletrônica com sonda lambda são as tecnologias que permitiram cumprir essas metas.",
        recp("conversor", "sonda_lambda", "smog"),
        (DESC.format(s=DS[114]), ASS.format(n=114), APT)),
    "115": mc(
        "Amebas da espécie *Amoeba proteus* foram divididas em dois grupos. O grupo controle continuou com sua forma irregular, cheia de projeções (pseudópodes). As amebas tratadas com a droga **citocalasina B** ficaram **arredondadas** e **pararam de se mover**.\n\nA pergunta: que componente celular a droga afetou?",
        "A forma da ameba e o movimento ameboide dependem do **citoesqueleto**, em especial dos **microfilamentos** de **actina**. Eles se montam e se desmontam sob a membrana, empurrando-a e formando os **pseudópodes**, que a ameba usa para andar e capturar alimento.\n\nA citocalasina B bloqueia a montagem dos filamentos de actina. Sem eles, a célula perde as projeções (fica redonda) e não consegue se locomover. Resposta **C**.",
        {"A": "Vacúolos armazenam substâncias ou fazem digestão e controle de água. Não dão forma à célula nem formam pseudópodes.",
         "B": "Mitocôndrias fornecem energia (ATP). Se fossem atingidas, a célula teria vários problemas, mas a alteração específica de forma e de movimento aponta para o citoesqueleto.",
         "D": "Danos ao material genético não alterariam a forma e o movimento de imediato, como mostra o experimento.",
         "E": "A membrana continua presente nas amebas tratadas (a célula está inteira, só arredondada). O que mudou foi a estrutura interna que a sustenta e movimenta."},
        "**Forma da célula + movimento** = **citoesqueleto**. Na ameba, os pseudópodes dependem dos **microfilamentos de actina**.",
        [rec("microfilamento", "correta"), rec("citoesqueleto", "dica"), rec("citocalasina", "enunciado"), rec("ass115", "B", "Plataforma Assaad"), rec("desc115", "analise", "Descomplica"), rec("qc115", "analise", "QConcursos")],
        [cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Citoesqueleto: microfilamentos de actina e movimento ameboide"),
         cl(BIO, "Origem e evolução da vida", "A biologia como ciência: história, métodos, técnicas e experimentação", "Experimento com grupo controle e droga inibidora (citocalasina B)")],
        "**Objetivo:** interpretar um experimento com grupo controle e identificar a estrutura celular afetada.\n\n**O que facilita:** a figura mostra claramente a perda dos pseudópodes.\n\n**O que dificulta:** o nome da droga é desconhecido; a membrana plasmática (E) parece a resposta porque é a estrutura que \"muda de forma\" no desenho. Mitocôndria (B) atrai quem pensa que falta de movimento é falta de energia.\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos para explicar fenômenos ou processos biológicos em qualquer nível de organização dos sistemas biológicos); dificuldade muito alta (nota 745).",
        "Use um balão de festa com varetas por dentro (ou canudos dobráveis): com as varetas, o balão ganha \"braços\"; sem elas, fica redondo. Relacione com a ameba tratada e com outras funções dos microfilamentos (contração muscular, divisão do citoplasma).",
        "Drogas que atuam no citoesqueleto são usadas em pesquisa e também em medicina: alguns quimioterápicos agem sobre microtúbulos e impedem a divisão de células cancerosas.",
        recp("microfilamento", "citoesqueleto", "citocalasina"),
        (DESC.format(s=DS[115]), ASS.format(n=115), POL.format(n=115), QC.format(s="5eaffb80-d8"))),
    "116": mc(
        "Para produzir magnésio a partir da água do mar, a primeira etapa é adicionar **hidróxido de cálcio** à água. O íon Mg²⁺ forma **hidróxido de magnésio, Mg(OH)₂**, que é **pouco solúvel** (vira um sólido), enquanto os íons Ca²⁺ ficam **dissolvidos** na água.\n\nA pergunta: qual método separa o Mg(OH)₂ dessa mistura?",
        "Depois da reação, temos um **sólido** (Mg(OH)₂, que precipita) espalhado num **líquido** (água com Ca²⁺ e outros íons dissolvidos). É uma mistura **heterogênea sólido-líquido**.\n\nO método para separar sólido não dissolvido de líquido é a **filtração**: o filtro retém o Mg(OH)₂ e deixa passar a solução. Resposta **A**.",
        {"B": "Catação é separar \"com a mão\" ou com pinça pedaços grandes e visíveis (como pedras no feijão). O Mg(OH)₂ forma partículas finas, impossíveis de catar.",
         "C": "Destilação separa líquidos, ou um líquido do que está dissolvido nele, por fervura e condensação. Aqui o Mg(OH)₂ já é sólido; destilar só retiraria a água e deixaria tudo misturado no fundo.",
         "D": "Dissolução faria o oposto: o objetivo é **manter** o Mg(OH)₂ sólido e separado. Além disso, ele é pouco solúvel.",
         "E": "Evaporar a água deixaria o Mg(OH)₂ junto com os sais de cálcio e os outros sais do mar. Não separa o que se quer."},
        "Primeiro classifique a mistura: **sólido não dissolvido + líquido** → filtração (ou decantação). Se o sólido está **dissolvido**, aí é evaporação ou destilação.",
        [rec("sep_misturas", "correta"), rec("ass116", "C", "Plataforma Assaad"), rec("desc116", "correta", "Descomplica"), rec("pol116", "E", "Poliedro"), rec("qc116", "analise", "QConcursos")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Misturas: tipos e métodos de separação", "Filtração de precipitado (Mg(OH)₂) em mistura sólido-líquido"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Mineração e Metalurgia", "Obtenção de magnésio a partir da água do mar")],
        "**Objetivo:** escolher o método de separação adequado a uma mistura heterogênea formada numa reação.\n\n**O que facilita:** o texto diz que o Mg(OH)₂ é pouco solúvel.\n\n**O que dificulta:** o contexto industrial e a equação química intimidam; quem não percebe que se formou um sólido pensa em evaporação ou destilação.\n\n**Dados do INEP:** H8 (identificar etapas em processos de obtenção, transformação, utilização ou reciclagem de recursos naturais, energéticos ou matérias-primas, considerando processos biológicos, químicos ou físicos neles envolvidos); dificuldade alta (nota 672).",
        "Faça um precipitado simples (por exemplo, leite de magnésia diluído em água, que é Mg(OH)₂ em suspensão) e filtre com filtro de café. Compare com sal dissolvido na água, que atravessa o filtro. A diferença sólido-suspenso × dissolvido fica clara.",
        "O magnésio é usado em ligas leves para automóveis, aviões e eletrônicos; a água do mar é uma fonte praticamente inesgotável desse elemento.",
        recp("sep_misturas"),
        (DESC.format(s=DS[116]), ASS.format(n=116), POL.format(n=116), QC.format(s="5eb313ec-d8"))),
    "117": mc(
        "Moradores do bairro do Brooklin, em São Paulo, perdem o sono com um som alto e constante. Ele vem de pequenas pererecas trazidas do Caribe, do tamanho de um grão de feijão, que se adaptaram bem aos jardins da cidade.\n\nA pergunta: para que serve esse som?",
        "Nos anuros (sapos, rãs e pererecas), o canto alto e repetido é emitido principalmente pelos **machos** na época reprodutiva. Esse **canto de anúncio** funciona para **atrair fêmeas** da mesma espécie e marcar território diante de outros machos. Resposta **E**.",
        {"A": "Os animais não \"sabem\" que estão fora do hábitat natural; o canto é um comportamento da espécie, feito também no Caribe. Além disso, o texto diz que eles encontraram um ambiente favorável.",
         "B": "O canto não é um aviso de poluição. É comunicação entre indivíduos da espécie.",
         "C": "Muitas pererecas cantando podem indicar muitos animais, mas o canto não serve para \"sinalizar superpopulação\"; sua função é reprodutiva.",
         "D": "Os anuros caçam insetos por emboscada, com a língua; o canto não atrai presas."},
        "Canto de sapo, rã ou perereca = **macho chamando fêmea** (e afastando outros machos). Pense sempre na **função para a espécie**, não na interpretação humana do barulho.",
        [rec("anura", "correta"), rec("anfibios", "dica"), rec("jovempan117", "enunciado"), rec("desc117", "analise", "Descomplica")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Vocalização reprodutiva (canto de anúncio) em anuros"),
         cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Espécie exótica de anfíbio estabelecida em ambiente urbano")],
        "**Objetivo:** reconhecer a função reprodutiva da vocalização dos anuros.\n\n**O que facilita:** é conhecimento comum (\"sapo canta para chamar a parceira\"). Foi uma das questões mais fáceis da prova.\n\n**O que dificulta:** o contexto de espécie invasora e de incômodo aos moradores pode levar a alternativas \"ecológicas\" (A, B, C).\n\n**Observação:** o enunciado grafa *Eleutherodactylus jahnstonei*; o nome científico usual da espécie é *Eleutherodactylus johnstonei*. Não interfere na resolução.\n\n**Dados do INEP:** H28 (associar características adaptativas dos organismos com seu modo de vida ou com seus limites de distribuição em diferentes ambientes, em especial em ambientes brasileiros); dificuldade fácil (nota 522).",
        "Toque gravações de cantos de anuros brasileiros (há acervos de bioacústica de universidades na internet) e mostre que cada espécie tem um canto próprio: é assim que as fêmeas reconhecem machos da sua espécie e que pesquisadores fazem inventários sem ver o animal.",
        "A perereca-assobiadora caribenha é uma espécie exótica em São Paulo; espécies introduzidas podem competir com as nativas e se espalhar, por isso órgãos ambientais acompanham esses casos.",
        recp("anura", "anfibios"),
        (DESC.format(s=DS[117]), "https://jovempan.com.br/brasil/enem-2024-questao-sobre-pererecas-assobiadoras-intriga-candidatos-pelo-brasil-na-prova-de-ciencias-da-natureza/", APT)),
    "118": mc(
        "O esmalte dos dentes é feito de **hidroxiapatita**, Ca₅(PO₄)₃OH. Na boca existe um **equilíbrio**:\n\nCa₅(PO₄)₃OH (s) + **H⁺** ⇌ 5 Ca²⁺ + 3 PO₄³⁻ + H₂O\n\nPara a direita é a **desmineralização** (o esmalte se desfaz, origem da cárie); para a esquerda, a mineralização. Um quadro dá cinco cremes dentais com seus agentes de polimento e **pH**: I (9,5), II (11,0), III (7,7), IV (6,9) e V (7,3).\n\nA pergunta: qual creme **mais favorece** a desmineralização?",
        "O H⁺ está do lado dos **reagentes** da desmineralização. Pelo princípio de Le Chatelier, **mais H⁺** desloca o equilíbrio para a **direita**, ou seja, mais desmineralização.\n\nMais H⁺ significa **pH menor**. O creme com o menor pH é o **IV** (dióxido de silício, pH 6,9). Resposta **D**.",
        {"A": "O creme I tem pH 9,5 (básico): pouco H⁺. Desloca o equilíbrio para a mineralização.",
         "B": "O creme II tem o **maior** pH da lista (11,0): é o que menos favorece a desmineralização.",
         "C": "O creme III tem pH 7,7, levemente básico. Desmineraliza menos que o IV.",
         "E": "O creme V tem pH 7,3 e ainda leva **fosfato de cálcio**: os íons Ca²⁺ e PO₄³⁻ estão do lado dos produtos e deslocam o equilíbrio para a **mineralização**."},
        "Em equilíbrio, procure **de que lado está a espécie** que muda (aqui, H⁺). Aumentar a concentração dela empurra o equilíbrio para o lado oposto. pH menor = mais H⁺.",
        [rec("carie", "correta"), rec("esmalte", "enunciado"), rec("remineralizacao", "E"), rec("desc118", "analise", "Descomplica"), rec("aprova", "correta", "Aprova Total")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Fatores que alteram o sistema em equilíbrio", "Le Chatelier: H⁺ desloca o equilíbrio da hidroxiapatita para a desmineralização"),
         cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "pH dos cremes dentais e acidez do meio bucal")],
        "**Objetivo:** aplicar o princípio de Le Chatelier a um equilíbrio de solubilidade com H⁺.\n\n**O que facilita:** basta comparar os valores de pH no quadro.\n\n**O que dificulta:** os nomes dos agentes de polimento distraem (fosfato de cálcio, carbonato de cálcio); quem não percebe o H⁺ entre os reagentes inverte o raciocínio e escolhe o pH mais alto (B).\n\n**Dados do INEP:** H2 (associar a solução de problemas de comunicação, transporte, saúde ou outro, com o correspondente desenvolvimento científico e tecnológico); dificuldade alta (nota 645).",
        "Deixe uma casca de ovo (carbonato de cálcio, análogo ao esmalte) em vinagre e outra em água por um dia. A do vinagre amolece. Relacione com refrigerantes e alimentos ácidos e com o papel da saliva e do flúor na remineralização.",
        "O Brasil adota a fluoretação da água de abastecimento público, uma das medidas associadas à queda das cáries em crianças nas últimas décadas.",
        recp("carie", "esmalte", "remineralizacao"),
        (DESC.format(s=DS[118]), APT)),
    "119": mc(
        "Um nadador dá uma volta no circuito retangular 1 → 2 → 3 → 4 → 1 (sentido anti-horário). Os lados longos (1–2 e 3–4) têm **800 m**; os curtos (2–3 e 4–1), **400 m**. Há uma **corrente** de **30 m/min** paralela aos lados curtos, no sentido de 3 para 2. O nadador nada a **50 m/min em relação à água**. Nos lados longos, ele nada **inclinado**, para compensar a corrente e seguir reto.\n\nA pergunta: em quantos minutos completa a prova?",
        "Some vetorialmente a velocidade do nadador (50) com a da corrente (30) em cada lado.\n\n**Lados longos (1→2 e 3→4):** a corrente é perpendicular ao trajeto. Para não ser arrastado, o nadador usa 30 m/min da sua velocidade só para anular a corrente. Sobra, na direção do trajeto: √(50² − 30²) = **40 m/min**. Tempo: 800 ÷ 40 = 20 min em cada → **40 min**.\n\n**Lado 2→3:** nada **contra** a corrente: 50 − 30 = **20 m/min** → 400 ÷ 20 = **20 min**.\n\n**Lado 4→1:** nada **a favor** da corrente: 50 + 30 = **80 m/min** → 400 ÷ 80 = **5 min**.\n\n**Total:** 40 + 20 + 5 = **65 min**. Resposta **B**.",
        {"A": "42 min é o que se obtém supondo que nos lados longos a corrente não atrapalha (800 ÷ 50 = 16 min cada) e que a corrente **ajuda** nos dois lados curtos (400 ÷ 80 = 5 min cada): 32 + 10 = 42. Mas a corrente ajuda num lado curto e atrapalha no outro.",
         "C": "72 min aparece usando 50 m/min nos lados longos (32 min) e considerando a corrente **contra** nos dois lados curtos (20 + 20). Os lados curtos são percorridos em sentidos opostos.",
         "D": "105 min sai de subtrair a corrente também nos lados longos (50 − 30 = 20 m/min → 40 min cada), mais 20 + 5 nos curtos. Nos lados longos a corrente é perpendicular: a conta certa é por Pitágoras, não por subtração.",
         "E": "120 min é a volta inteira (2.400 m) a 20 m/min, como se a corrente atrapalhasse em todo o percurso."},
        "Em travessia com correnteza, separe os casos: corrente **a favor** (soma), **contra** (subtrai) e **perpendicular** com o nadador compensando (Pitágoras: √(v² − c²)).",
        [rec("velocidade", "correta"), rec("galileu", "dica"), rec("desc119", "correta", "Descomplica"), rec("qc119", "analise", "QConcursos")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Composição de velocidades: nadador e corrente marinha"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Operações básicas com vetores", "Soma vetorial de velocidades perpendiculares (Pitágoras)")],
        "**Objetivo:** aplicar a composição de velocidades em três situações (a favor, contra e perpendicular) num mesmo problema.\n\n**O que facilita:** os números formam o triângulo 30-40-50, que dá conta exata.\n\n**O que dificulta:** é preciso identificar o sentido da corrente em cada lado e perceber que, nos lados longos, o nadador \"gasta\" parte da velocidade para compensar a corrente. Conferimos em Python as contas que levam a cada alternativa errada.\n\n**Observação:** no banco de questões, o texto do enunciado aparece cortado entre as figuras (trechos como \"sentido anti-horário\" e \"a área do circuito\" estão só nas imagens); a ficha foi feita pela imagem da prova. As fontes consultadas confirmam o gabarito B, mas não trazem o cálculo completo; a resolução foi refeita por dois caminhos (tempo por lado e componentes do vetor velocidade).\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes); dificuldade muito alta (nota 710).",
        "Use a esteira de aeroporto ou a escada rolante como exemplo: andar a favor, contra e \"atravessando\" (num barco cruzando um rio). Desenhe os três triângulos de vetores e calcule tempos com números simples.",
        "Nas provas de maratona aquática em águas abertas (mar, rios e lagos), os atletas escolhem a linha de nado considerando as correntes (e as marés, quando a prova é no mar), exatamente para não gastar energia sendo arrastados.",
        recp("velocidade", "galileu"),
        (DESC.format(s=DS[119]), QC.format(s="5ebc28e7-d8"))),
    "120": mc(
        "O **HTLV-1** é um retrovírus, \"parente\" do HIV: ambos são transmitidos da mesma forma e infectam os **linfócitos T**. A diferença: o HIV **destrói** essas células; o HTLV-1 **estimula o aumento da produção** delas.\n\nA pergunta: que consequência a infecção por HTLV-1 pode ter?",
        "Se o vírus faz os linfócitos **se multiplicarem** além do normal, a divisão celular fica fora de controle. **Proliferação descontrolada de células** é a característica central do **câncer**. De fato, o HTLV-1 está associado à **leucemia/linfoma de células T do adulto**, um câncer das células de defesa. Resposta **B**.",
        {"A": "A aids é causada pelo **HIV**, justamente porque ele **destrói** os linfócitos T. O texto diz que o HTLV-1 faz o contrário.",
         "C": "Diabetes envolve a produção ou a ação da insulina. O texto não relaciona o vírus ao pâncreas nem ao açúcar no sangue.",
         "D": "Hepatite B é causada por outro vírus (o HBV), que ataca o fígado. Não é consequência do HTLV-1.",
         "E": "Hemorragia não decorre do aumento de linfócitos descrito no texto. Ela estaria ligada a problemas de coagulação ou de plaquetas."},
        "Quando um texto diz que algo faz células **se multiplicarem demais**, pense em **câncer** (divisão celular descontrolada).",
        [rec("htlv", "enunciado"), rec("atll", "correta"), rec("oncovirus", "dica"), rec("desc120", "A", "Descomplica"), rec("pol120", "correta", "Poliedro")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Neoplasias e a influência de fatores ambientais", "Vírus oncogênico: HTLV-1 e leucemia/linfoma de células T"),
         cl(BIO, "Qualidade de vida das populações humanas", "Doenças sexualmente transmissíveis", "HTLV-1 e HIV: retrovírus que infectam linfócitos T com efeitos opostos")],
        "**Objetivo:** deduzir, a partir da descrição do mecanismo do vírus, uma consequência clínica.\n\n**O que facilita:** o texto diz claramente que o vírus aumenta a produção de linfócitos.\n\n**O que dificulta:** o parentesco com o HIV puxa para a aids (A), que é a armadilha principal.\n\n**Dados do INEP:** H30 (avaliar propostas de alcance individual ou coletivo, identificando aquelas que visam à preservação e a implementação da saúde individual, coletiva ou do ambiente); dificuldade alta (nota 640).",
        "Compare HIV e HTLV-1 numa tabela (transmissão, célula atacada, efeito, doença). Use a comparação para revisar o que é câncer: perda do controle da divisão celular. Mencione outros vírus associados a câncer, como o HPV.",
        "A transmissão do HTLV-1 da mãe para o bebê, principalmente pela amamentação, é uma das vias mais importantes; por isso a testagem de gestantes para HTLV é tema de políticas de saúde no Brasil.",
        recp("htlv", "atll", "oncovirus", "hpv"),
        (DESC.format(s=DS[120]), POL.format(n=120), APT)),
}

if __name__ == "__main__":
    salvar(PROVA, F)
