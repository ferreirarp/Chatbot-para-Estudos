#!/usr/bin/env python3
"""ENEM 2023, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2023_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
OBJ = "https://www.curso-objetivo.br/vestibular/resolucao-comentada/enem/2023/2dia/enem2023_2dia.pdf"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2023/segundo-dia/{s}/"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2023-dia-2/"

novo("obj23", "Resolução comentada do 2º dia do ENEM 2023 (Curso Objetivo, PDF; numeração de outro caderno)", OBJ, "comentario")
for n in range(101, 111):
    novo(f"ass{n}", f"Questão {n} do ENEM 2023: resolução comentada (Plataforma Assaad)", ASS.format(n=n), "comentario")
SLUG = {
    101: "reducao-da-producao-desses-hormonios-nessa-fase-esta-relacionada-com-oa",
    102: "para-se-produzir-esse-composto-volatil-em-laboratorio-deve-se-oxidar-molecula-de",
    103: "qual-estrutura-possibilitou-independencia-da-agua-para-fecundacao-dos-seres-vivos-citados-acima",
    104: "o-vidro-contendo-aluminio-em-sua-composicao-e-um-excelente-material-para-acondicionar-medicamentos-e",
    105: "barbatimao-e-o-nome-popular-de-uma-arvore-cuja-casca-e-utilizada-para-fins-medicinais-essa-casca-e",
    106: "imunizacao-produzida-por-esse-tipo-de-vacina-e-alcancada-por-meio-da",
    107: "o-coquetel-de-inibidores-impediu-oa",
    108: "corrente-eletrica-mencionada-e-induzida-por",
    109: "para-essa-academia-qual-deve-ser-razao-m2-m1-informada-aos-usuarios",
    110: "qual-foi-o-grafico-obtido-pelo-assistente-de-laboratorio",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
novo("vweb106", "ENEM 2023 cobra questão sobre vacina de RNA (Vestibulando Web)", "https://www.vestibulandoweb.com.br/enem/enem-2023-cobra-questao-sobre-vacina-de-rna-confira/", "artigo")
novo("estrategia_d2", "Temas que caíram no 2º dia do ENEM 2023 (Estratégia Vestibulares)", "https://vestibulares.estrategia.com/portal/noticias/turma-da-monica-vacina-tpm-e-sindrome-de-down-confira-os-temas-que-cairam-no-2o-dia-de-prova-do-enem-2023/", "artigo")
# leitura de apoio
novo("fase_lutea", "Fase luteínica (corpo lúteo)", "https://pt.wikipedia.org/wiki/Fase_lute%C3%ADnica", "wikipedia")
novo("tpm", "Síndrome de tensão pré-menstrual", "https://pt.wikipedia.org/wiki/S%C3%ADndrome_pr%C3%A9-menstrual", "wikipedia")
novo("oxid_alcool", "Oxidação de álcool", "https://pt.wikipedia.org/wiki/Oxida%C3%A7%C3%A3o_de_%C3%A1lcool", "wikipedia")
novo("cetona", "Cetona", "https://pt.wikipedia.org/wiki/Cetona_(qu%C3%ADmica)", "wikipedia")
novo("tubo_polinico", "Tubo polínico", "https://pt.wikipedia.org/wiki/Tubo_pol%C3%ADnico", "wikipedia")
novo("zooidogamia", "Zooidogamia (gametas que nadam até a oosfera)", "https://pt.wikipedia.org/wiki/Zooidogamia", "wikipedia")
novo("le_chatelier", "Princípio de Le Châtelier", "https://pt.wikipedia.org/wiki/Princ%C3%ADpio_de_Le_Ch%C3%A2telier", "wikipedia")
novo("floema", "Floema", "https://pt.wikipedia.org/wiki/Floema", "wikipedia")
novo("xilema", "Xilema", "https://pt.wikipedia.org/wiki/Lenho", "wikipedia")
novo("reacao_acrossomica", "Reação acrossómica", "https://pt.wikipedia.org/wiki/Rea%C3%A7%C3%A3o_across%C3%B3mica", "wikipedia")
novo("fecundacao", "Fecundação", "https://pt.wikipedia.org/wiki/Fecunda%C3%A7%C3%A3o", "wikipedia")
novo("foucault", "Corrente de Foucault (aquecimento por indução)", "https://pt.wikipedia.org/wiki/Correntes_parasitas", "wikipedia")
novo("polia", "Polia", "https://pt.wikipedia.org/wiki/Polia", "wikipedia")
novo("reag_limitante", "Reagente limitante", "https://pt.wikipedia.org/wiki/Reagente_limitante", "wikipedia")


def fontes(n, *extra):
    return (ASS.format(n=n), DESC.format(s=SLUG[n])) + extra + (OBJ,)


F = {
    "101": mc(
        "Antes da menstruação, muitas mulheres têm **tensão pré-menstrual** (TPM), com mudanças de humor. O texto explica: os sintomas vêm da **queda da serotonina**, que acompanha a **queda dos hormônios ovarianos estrógeno e progesterona** nessa fase do ciclo.\n\nA pergunta: a queda desses hormônios nessa fase está relacionada a quê?",
        "Depois da ovulação, o folículo que liberou o ovócito vira o **corpo lúteo** (corpo amarelo), que produz **progesterona e estrógeno**. Se não há gravidez, o corpo lúteo **regride** (degenera) no fim do ciclo. Sem ele, a produção desses hormônios cai, o endométrio descama (menstruação), e é nesse período de queda que aparece a TPM. Resposta **A**.",
        {"B": "Ocitocina atua no parto (contração do útero) e na saída do leite; não é ela que controla os hormônios ovarianos.",
         "C": "A ovulação acontece no **meio** do ciclo, não nos dias antes da menstruação. Logo depois dela, o corpo lúteo começa a produzir mais progesterona, não menos.",
         "D": "O pico de LH e FSH ocorre perto da ovulação e **estimula** o ovário. Não explica a queda dos hormônios ovarianos no fim do ciclo.",
         "E": "Adrenalina é hormônio da medula da suprarrenal (resposta ao estresse); não regula estrógeno e progesterona."},
        "Monte a linha do tempo do ciclo: folículo (estrógeno) → ovulação (pico de LH) → **corpo lúteo** (progesterona) → **regressão** do corpo lúteo → queda hormonal → menstruação.",
        [rec("fase_lutea", "correta"), rec("tpm", "dica"), rec("ass101", "analise", "Plataforma Assaad"), rec("desc101", "analise", "Descomplica")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Ciclo menstrual: regressão do corpo lúteo e queda de estrógeno e progesterona"),
         cl(BIO, "Moléculas, células e tecidos", "Diferenciação celular", "Corpo lúteo: transformação do folículo após a ovulação")],
        "**Objetivo:** localizar no ciclo menstrual a causa da queda hormonal pré-menstrual.\n\n**O que facilita:** o texto já diz que o problema é a queda de estrógeno e progesterona.\n\n**O que dificulta:** é preciso saber **quem** produz esses hormônios na segunda metade do ciclo (o corpo lúteo). Quem só decorou \"LH e FSH\" cai em D.\n\n**Dados do INEP:** H14 (identificar padrões em processos vitais dos organismos, como manutenção do equilíbrio interno); classificada como \"dificílima\".",
        "Desenhe com a turma o gráfico dos quatro hormônios ao longo de 28 dias (FSH, LH, estrógeno, progesterona) e marque nele: ovulação, formação e regressão do corpo lúteo e menstruação. Depois peça que localizem no gráfico a fase da TPM.",
        "A TPM foi um dos temas citados por cursinhos ao comentar o 2º dia do ENEM 2023. O texto-base é uma revisão sobre o uso de inibidores da recaptação de serotonina no tratamento da síndrome pré-menstrual.",
        recp("fase_lutea", "tpm", "estrategia_d2"),
        fontes(101)),
    "102": mc(
        "A **hexan-3-ona** é uma cetona com aroma, encontrada em alimentos. Ela pode ser obtida por **oxidação enérgica** (meio ácido, permanganato de potássio).\n\nA pergunta: que molécula deve ser oxidada para produzir a hexan-3-ona?",
        "**1. Lendo o nome:** hex = 6 carbonos; an = só ligações simples; **3-ona** = carbonila (C=O) no **carbono 3**.\n\n**2. Regra:** oxidar um **álcool secundário** (OH num carbono ligado a outros dois carbonos) dá uma **cetona**, com o C=O no mesmo carbono onde estava o OH.\n\n**3. Então:** o álcool precisa ter 6 carbonos e o OH no carbono 3 → **hexan-3-ol**.\n\nCH₃–CH₂–CH(OH)–CH₂–CH₂–CH₃ → CH₃–CH₂–CO–CH₂–CH₂–CH₃. Resposta **C**.",
        {"A": "Hexanal é um **aldeído**; oxidado, vira ácido carboxílico (ácido hexanoico), nunca cetona.",
         "B": "Hexan-1-ol é álcool **primário** (OH na ponta): oxida a hexanal e depois a ácido hexanoico. O C=O fica no carbono 1, não no 3.",
         "D": "Hex-1-en-1-ol tem o OH no carbono 1 de uma dupla (um enol); a função oxigenada continua na ponta da cadeia, e não há como gerar C=O no carbono 3.",
         "E": "O ácido hexanoico já é o produto final da oxidação de compostos com o grupo na ponta; não se oxida a uma cetona."},
        "Primário → aldeído → ácido. **Secundário → cetona.** Terciário → não oxida (nas condições usuais). E o número do carbono se mantém.",
        [rec("oxid_alcool", "correta"), rec("cetona", "dica"), rec("ass102", "analise", "Plataforma Assaad"), rec("desc102", "analise", "Descomplica")],
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos oxigenados", "Oxidação de álcool secundário (hexan-3-ol) a cetona (hexan-3-ona)"),
         cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Nomenclatura: álcool, aldeído, cetona e ácido carboxílico")],
        "**Objetivo:** usar a nomenclatura oficial para identificar o reagente de uma oxidação.\n\n**O que facilita:** o nome da cetona já mostra a posição (3).\n\n**O que dificulta:** saber que só álcool **secundário** gera cetona, e ler corretamente os nomes das alternativas.\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química para caracterizar substâncias ou transformações); difícil.",
        "Monte um quadro de \"famílias de oxidação\": metanol → metanal → ácido metanoico; propan-2-ol → propanona (acetona). Depois peça que os alunos montem o mesmo caminho com seis carbonos e digam qual álcool dá cada produto.",
        "Cetonas e aldeídos voláteis fazem parte de aromas naturais e artificiais usados pela indústria de alimentos; a acetona, a cetona mais simples, é fabricada em grande escala para uso como solvente.",
        recp("oxid_alcool", "cetona"),
        fontes(102)),
    "103": mc(
        "Na evolução, as plantas passaram da água para a terra graças a estruturas que as tornaram **independentes da água**.\n\nA pergunta: qual estrutura tornou a **fecundação** independente da água?",
        "Em musgos e samambaias, o gameta masculino tem flagelos e precisa **nadar** numa película de água até a oosfera. Nas gimnospermas e angiospermas, o grão de pólen chega perto do óvulo e forma o **tubo polínico**, que cresce até a oosfera e leva os núcleos espermáticos até ela. O gameta não nada mais: a fecundação deixa de depender da água. Resposta **D**.",
        {"A": "O fruto só existe nas angiospermas e serve para proteger e dispersar sementes; aparece **depois** da fecundação.",
         "B": "Esporos existem em musgos e samambaias, que **ainda dependem** da água para a fecundação.",
         "C": "A semente foi decisiva para conquistar o ambiente terrestre, mas protege o **embrião**, que já é resultado da fecundação. Não é ela que leva o gameta até a oosfera.",
         "E": "Vasos condutores levam água e seiva; as samambaias já os têm e continuam precisando de água para a fecundação."},
        "Leia o comando: \"independência da água **para a fecundação**\". A fecundação é o encontro dos gametas; procure o que **transporta o gameta**.",
        [rec("tubo_polinico", "correta"), rec("zooidogamia", "B"), rec("ass103", "C", "Plataforma Assaad"), rec("desc103", "analise", "Descomplica")],
        [cl(BIO, "Identidade dos seres vivos", "Sistemática e as grandes linhas da evolução dos seres vivos", "Tubo polínico e a independência da água na fecundação de gimnospermas e angiospermas"),
         cl(BIO, "Identidade dos seres vivos", "Tipos de ciclo de vida", "Gametas flagelados em briófitas e pteridófitas × sifonogamia")],
        "**Objetivo:** identificar a novidade evolutiva que liberou a **fecundação** da água.\n\n**O que facilita:** o tema é clássico em botânica.\n\n**O que dificulta:** semente (C) e vasos (E) também são \"conquistas do ambiente terrestre\". O aluno precisa ler que a pergunta é sobre a fecundação.\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões e na organização dos seres vivos); classificada como \"dificílima\".",
        "Faça uma tabela com os quatro grandes grupos (briófitas, pteridófitas, gimnospermas, angiospermas) e as colunas: vasos, sementes, fruto, tubo polínico, depende de água para fecundar? Os alunos veem que só a coluna \"tubo polínico\" coincide com \"não depende de água\".",
        "Exceções curiosas: em *Ginkgo* e cicadáceas há tubo polínico, mas ele libera gametas flagelados que ainda nadam um pequeno trecho dentro do óvulo, uma pista da transição evolutiva.",
        recp("tubo_polinico", "zooidogamia"),
        fontes(103)),
    "104": mc(
        "Vidro com **alumínio** na composição é bom para guardar remédios (pode ser esterilizado no calor). Mas se o líquido contém substâncias que **se ligam fortemente ao íon alumínio**, o alumínio do vidro se dissolve, porque o **equilíbrio** entre o alumínio preso no vidro e o alumínio em solução **se desloca**. Por isso, suplementos com **gluconato de cálcio** para recém-nascidos devem ficar em frasco plástico.\n\nA pergunta: o risco de contaminação por alumínio será maior em que situação?",
        "Pense no equilíbrio: **Al (no vidro) ⇌ Al³⁺ (em solução)**. O gluconato \"agarra\" o Al³⁺ da solução, tirando-o do equilíbrio. Pelo **princípio de Le Châtelier**, o sistema repõe o que foi retirado: mais alumínio sai do vidro. Quanto **mais gluconato**, mais Al³⁺ é capturado e mais o equilíbrio anda para a direita. Resposta **B**.",
        {"A": "Ser translúcido ou não muda a passagem de luz, mas luz não aparece no equilíbrio descrito.",
         "C": "A troca acontece na **superfície** de contato com o líquido; a espessura do vidro não muda a força que puxa o alumínio para a solução.",
         "D": "O texto apresenta a esterilização a quente como **vantagem** do vidro; o fator de risco citado é a substância que se liga ao alumínio.",
         "E": "Ser endotérmica só faria diferença se houvesse mudança de temperatura; o texto atribui o risco à presença de substâncias que se ligam ao íon, não ao calor da reação."},
        "Quando algo **retira** um produto do equilíbrio, o sistema produz mais desse produto. Aqui: gluconato captura Al³⁺ → sai mais alumínio do vidro.",
        [rec("le_chatelier", "correta"), rec("ass104", "analise", "Plataforma Assaad"), rec("desc104", "analise", "Descomplica"), rec("obj23", "analise", "Curso Objetivo")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Fatores que alteram o sistema em equilíbrio", "Le Châtelier: gluconato captura Al³⁺ e desloca o equilíbrio de dissolução do alumínio do vidro"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Contaminação de suplementos neonatais por alumínio de embalagens")],
        "**Objetivo:** aplicar o deslocamento de equilíbrio a um problema real de embalagem de medicamentos.\n\n**O que facilita:** o texto descreve o mecanismo (ligação ao íon e deslocamento do equilíbrio).\n\n**O que dificulta:** o aluno precisa traduzir a frase em uma equação e perceber que a concentração do ligante é a variável. D e E atraem quem associa \"calor\" a equilíbrio automaticamente.\n\n**Dados do INEP:** H25 (caracterizar materiais ou substâncias, identificando implicações biológicas e sociais de sua obtenção ou uso); difícil.",
        "Escreva no quadro Al(vidro) ⇌ Al³⁺(aq) e peça que os alunos prevejam o efeito de: adicionar gluconato, retirar gluconato, trocar o frasco por plástico. Discuta por que recém-nascidos são um grupo de risco (rins imaturos eliminam pouco alumínio).",
        "O texto-base é uma recomendação da Sociedade Portuguesa de Neonatologia. O cuidado com alumínio em soluções de nutrição parenteral para bebês é tema de normas de agências sanitárias em vários países.",
        recp("le_chatelier", "ass104"),
        fontes(104)),
    "105": mc(
        "O **barbatimão** é uma árvore cuja casca é usada como remédio. A casca tem dois tecidos: **periderme** e **floema**. Quando a retirada da casca forma um **anel completo** em volta do tronco, a árvore morre; se o anel não fecha, ela pode sobreviver.\n\nA pergunta: a morte é causada pela interrupção de quê?",
        "O **floema** leva a **seiva elaborada** (açúcares feitos pela fotossíntese) das folhas para o resto da planta, incluindo as **raízes**. O xilema (que leva água para cima) fica mais para dentro, na madeira, e não sai com a casca. Com o anel completo, o caminho do açúcar até as raízes é cortado. As raízes ficam sem alimento, param de funcionar e, com o tempo, a árvore inteira morre. Resposta **E**.",
        {"A": "As folhas continuam inteiras e recebendo água pelo xilema; a fotossíntese continua, ao menos no começo.",
         "B": "A transpiração ocorre nas folhas e depende da água que sobe pelo xilema, que não foi retirado com a casca.",
         "C": "As trocas de gases acontecem principalmente pelos estômatos das folhas, que continuam lá.",
         "D": "A formação de brotos não é o que o anel interrompe diretamente; a morte vem da falta de açúcar nas raízes."},
        "Casca = floema = seiva **elaborada** (para baixo, alimenta a raiz). Madeira = xilema = seiva **bruta** (para cima). Anel na casca → raiz sem comida.",
        [rec("floema", "correta"), rec("xilema", "B"), rec("ass105", "analise", "Plataforma Assaad"), rec("desc105", "analise", "Descomplica")],
        [cl(BIO, "Moléculas, células e tecidos", "Principais tecidos animais e vegetais", "Anelamento do tronco: retirada do floema interrompe a nutrição das raízes"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Transporte de seiva elaborada e bruta nas plantas")],
        "**Objetivo:** relacionar o tecido retirado (floema) à função interrompida.\n\n**O que facilita:** o próprio texto diz que a casca contém floema.\n\n**O que dificulta:** confundir floema com xilema leva a marcar transpiração (B) ou fotossíntese (A).\n\n**Dados do INEP:** H8 (identificar etapas em processos de obtenção ou utilização de recursos naturais); dificuldade mediana.",
        "O experimento clássico é o **anel de Malpighi**: retirar um anel de casca de um galho e observar, depois de semanas, o inchaço acima do corte (acúmulo de açúcar). Fotos desse inchaço ajudam muito. Ligue à extração sustentável: tirar faixas parciais, nunca o anel inteiro.",
        "O barbatimão é planta do Cerrado usada na medicina popular como cicatrizante. A extração predatória da casca é um problema de conservação, e há recomendações de manejo que limitam a largura das faixas retiradas.",
        recp("floema", "xilema"),
        fontes(105)),
    "106": mc(
        "As vacinas de **RNA mensageiro** contra a covid-19 têm trechos de genes do vírus. O RNAm é instável, então vem dentro de uma **capa de lipídios** que o protege e o ajuda a entrar na célula. Lá, o RNAm atua \"no mesmo compartimento celular de sempre\".\n\nA pergunta: como essa vacina produz a imunização?",
        "O \"compartimento de sempre\" do RNAm é o **citoplasma**, onde estão os ribossomos. Lá, o RNAm vacinal é **traduzido**: a célula fabrica uma **proteína do vírus** (no caso da covid-19, a proteína da espícula). Essa proteína funciona como **antígeno**: o sistema imune a reconhece, produz anticorpos e células de memória. Resposta **C**.",
        {"A": "A capa lipídica só protege e entrega o RNAm. Quem estimula a defesa é a proteína produzida a partir dele.",
         "B": "O RNAm não captura vírus; ele é uma \"receita\" para fabricar proteína.",
         "D": "Não há competição com o RNA viral: a vacina é aplicada em quem **não** está infectado, para ensinar o sistema imune.",
         "E": "O RNAm não entra no núcleo nem se incorpora ao DNA. O texto ainda reforça que ele age no \"compartimento de sempre\", o citoplasma."},
        "RNAm = **receita de proteína**. Vacina de RNAm = a célula fabrica o antígeno e o sistema imune aprende a reconhecê-lo.",
        [rec("vacina_rna", "correta"), rec("sistema_imune", "dica"), rec("ass106", "analise", "Plataforma Assaad"), rec("vweb106", "analise", "Vestibulando Web")],
        [cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Vacina de RNAm: tradução no citoplasma de proteína viral que atua como antígeno"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Imunização ativa por antígeno produzido pela própria célula")],
        "**Objetivo:** explicar o mecanismo de uma vacina biotecnológica a partir da síntese de proteínas.\n\n**O que facilita:** o tema foi muito divulgado na pandemia.\n\n**O que dificulta:** E explora a desinformação comum de que a vacina \"altera o DNA\"; A atrai quem acha que a capa é o princípio ativo.\n\n**Dados do INEP:** H11 (reconhecer benefícios, limitações e aspectos éticos da biotecnologia); dificuldade mediana.",
        "Use o fluxo DNA → RNAm → proteína e mostre onde a vacina \"entra\" (direto no RNAm). Depois peça que os alunos expliquem, em duas frases, por que a vacina de RNAm não altera o DNA. É um bom exercício de combate à desinformação.",
        "O desenvolvimento das vacinas de RNAm rendeu o Prêmio Nobel de Fisiologia ou Medicina de 2023 a Katalin Karikó e Drew Weissman. A tecnologia está sendo testada para outras doenças.",
        recp("vacina_rna", "sistema_imune"),
        fontes(106, "https://www.vestibulandoweb.com.br/enem/enem-2023-cobra-questao-sobre-vacina-de-rna-confira/")),
    "107": mc(
        "Na **fertilização in vitro**, espermatozoides são colocados junto aos ovócitos e a fecundação é favorecida por **enzimas**. Num procedimento, nenhum ovócito foi fertilizado: por engano, foi adicionado um coquetel de **inibidores das enzimas do acrossomo**.\n\nA pergunta: o que o coquetel impediu?",
        "O **acrossomo** é uma bolsa de **enzimas digestivas** na cabeça do espermatozoide. Ao chegar ao ovócito, o espermatozoide libera essas enzimas (reação acrossômica), que **abrem caminho** pelas camadas que envolvem o ovócito: a **corona radiata** e a **zona pelúcida**. Com as enzimas inibidas, o espermatozoide não atravessa essas camadas e não chega à membrana do ovócito. Resposta **D**.",
        {"A": "O pronúcleo masculino se forma **depois** que o espermatozoide entra no ovócito. Foi impedido indiretamente, mas não é a etapa que depende das enzimas do acrossomo.",
         "B": "A mitose do zigoto vem depois da fecundação, que nem chegou a ocorrer.",
         "C": "O ovócito só termina a segunda divisão da meiose **quando é penetrado**; essa etapa é consequência da entrada, não o alvo das enzimas.",
         "E": "A fusão das membranas é a etapa **seguinte** à travessia da zona pelúcida e depende de proteínas de membrana, não das enzimas digestivas do acrossomo."},
        "Acrossomo = **\"broca\" enzimática**. Se a broca é desligada, o espermatozoide para na porta: corona radiata e zona pelúcida.",
        [rec("reacao_acrossomica", "correta"), rec("fecundacao", "C"), rec("ass107", "analise", "Plataforma Assaad"), rec("desc107", "analise", "Descomplica")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Reação acrossômica: enzimas atravessam corona radiata e zona pelúcida"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Etapas da fecundação e fertilização in vitro")],
        "**Objetivo:** localizar, na sequência da fecundação, a etapa que depende das enzimas do acrossomo.\n\n**O que facilita:** a função do acrossomo é um tópico clássico.\n\n**O que dificulta:** todas as alternativas são etapas reais da fecundação; é preciso saber a **ordem** e qual delas depende das enzimas. Segundo os resultados de busca desta pesquisa, um gabarito extraoficial do Aprova Total chegou a indicar C; o gabarito oficial é D.\n\n**Dados do INEP:** H29 (interpretar experimentos ou técnicas que utilizam seres vivos); classificada como \"dificílima\".",
        "Peça que os alunos ordenem cartões com as etapas: capacitação → reação acrossômica → travessia da corona e da zona pelúcida → fusão de membranas → término da meiose II → pronúcleos → zigoto → mitose. Depois, \"tire\" um cartão e pergunte o que deixa de acontecer.",
        "Técnicas de reprodução assistida evoluíram para contornar falhas como essa: na ICSI, o espermatozoide é injetado diretamente no ovócito, sem precisar das enzimas do acrossomo para atravessar as camadas externas.",
        recp("reacao_acrossomica", "fecundacao"),
        fontes(107)),
    "108": mc(
        "O **fogão por indução** funciona porque surge uma **corrente elétrica induzida** no fundo da panela, que esquenta por **efeito Joule**. A grande vantagem é a eficiência energética.\n\nA pergunta: essa corrente é induzida por quê?",
        "Sob o vidro do fogão há uma **bobina** percorrida por corrente **alternada**. Ela cria um **campo magnético que muda o tempo todo**. Pela **lei de Faraday**, um fluxo magnético variável através de um condutor (o fundo metálico da panela) **induz corrente** nele (as correntes de Foucault). Essa corrente aquece a panela. Resposta **D**.",
        {"A": "O aquecimento não vem de radiação emitida pelo fogão; o vidro nem esquenta muito por si mesmo.",
         "B": "Condução é como o calor passa do fundo da panela para a comida, depois que ela já esquentou. Não é o que gera a corrente.",
         "C": "Na indução eletromagnética, a causa da corrente induzida é a **variação do fluxo magnético**; é esse o fenômeno que o fogão explora com a bobina de corrente alternada.",
         "E": "\"Ressonância\" soa técnica, mas não é o princípio do fogão; o fenômeno é a indução eletromagnética (lei de Faraday)."},
        "Corrente **induzida** → pense em **Faraday**: campo magnético **variável** atravessando um condutor.",
        [rec("foucault", "correta"), rec("ass108", "analise", "Plataforma Assaad"), rec("desc108", "analise", "Descomplica"), rec("obj23", "analise", "Curso Objetivo")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo magnético", "Indução eletromagnética (lei de Faraday) no fogão por indução"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Efeito Joule", "Correntes de Foucault aquecem o fundo da panela")],
        "**Objetivo:** reconhecer a lei de Faraday num aparelho doméstico.\n\n**O que facilita:** a palavra \"induzida\" no enunciado.\n\n**O que dificulta:** \"campo elétrico variável\" (C) e \"ressonância eletromagnética\" (E) parecem sofisticados; o aluno que não domina a indução escolhe pela aparência do termo.\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos); classificada como \"dificílima\".",
        "Demonstração: ímã entrando e saindo de uma bobina ligada a um galvanômetro (ou LED). Parado, nada; em movimento, corrente. Depois explique que o fogão faz o mesmo sem mexer nada, usando corrente alternada. Pergunte por que panela de vidro ou de alumínio fino não funciona bem nesse fogão.",
        "Fogões e cooktops por indução se popularizaram no Brasil; eles exigem panelas com fundo ferromagnético, e a eficiência maior vem de o calor ser gerado na própria panela.",
        recp("foucault", "ass108"),
        fontes(108)),
    "109": mc(
        "Uma academia tem dois aparelhos. No **tipo 1**, a carga M₁ está presa à corda, que passa só por **polias fixas**. No **tipo 2**, a carga M₂ está presa a uma **polia móvel** (a corda passa por baixo dela). Em ambos, o usuário puxa com a **mesma força F**, e a carga sobe com velocidade constante.\n\nA pergunta: qual a razão M₂/M₁?",
        "Velocidade constante → força resultante nula.\n\n**Tipo 1:** polias fixas só mudam a direção. A corda segura a carga com um trecho: **F = M₁·g**.\n\n**Tipo 2:** a polia móvel é sustentada por **dois trechos** da mesma corda, cada um com tração F: **2F = M₂·g**.\n\n**Igualando F:** M₁·g = M₂·g/2 → M₂ = 2·M₁ → **M₂/M₁ = 2**. Resposta **D**.",
        {"A": "1/4 não sai de nenhuma conta com uma polia móvel. Para chegar a um fator 4, seriam necessárias **duas** polias móveis (2 × 2), e ainda com a razão invertida; a figura só tem uma.",
         "B": "É a razão **invertida** (M₁/M₂ = 1/2). Erro de quem faz a conta certa, mas responde a fração ao contrário.",
         "C": "Seria o caso se todas as polias fossem fixas. Ignora que a polia móvel divide a força entre dois trechos de corda.",
         "E": "Fator 4 corresponderia a duas polias móveis em série; no aparelho tipo 2 há só uma."},
        "Conte quantos **trechos de corda** sustentam a carga: cada um puxa com F. Dois trechos → a carga pode pesar 2F.",
        [rec("polia", "correta"), rec("ass109", "analise", "Plataforma Assaad"), rec("desc109", "analise", "Descomplica"), rec("obj23", "analise", "Curso Objetivo")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Condições de equilíbrio estático de ponto material e de corpos rígidos", "Polia móvel: dois trechos de corda sustentam a carga (2F = Mg)"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Tração em cordas ideais e polias fixas")],
        "**Objetivo:** comparar dois sistemas de polias e expressar a relação entre as cargas.\n\n**O que facilita:** o enunciado já avisa que \"a polia móvel divide as forças\".\n\n**O que dificulta:** a pergunta pede **M₂/M₁**, e quem inverte marca 1/2 (B). Também é preciso identificar na figura qual polia é móvel.\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para comparar materiais e produtos); difícil.",
        "Monte com barbante, dois carretéis e uma garrafinha de água um sistema com polia móvel e meça a força com um dinamômetro (ou elástico). Compare com o sistema só com polia fixa. Pergunte: o que se ganha na força se perde em quê? (O usuário puxa o dobro de corda.)",
        "Talhas com várias polias móveis são usadas em guinchos, guindastes e em equipamentos de academia; o princípio é o mesmo: trocar força por distância percorrida pela corda.",
        recp("polia", "ass109"),
        fontes(109)),
    "110": mc(
        "Sete frascos têm, cada um, **5,25 g de Hg₂(NO₃)₂** dissolvido. Para retirar o mercúrio, o assistente adiciona **NaCl**, que forma o precipitado Hg₂Cl₂:\n\nHg₂(NO₃)₂ + 2 NaCl → Hg₂Cl₂(s) + 2 NaNO₃\n\nEle coloca massas crescentes de NaCl (0,2; 0,4; ... ; 1,4 g) e pesa o Hg₂Cl₂ formado. Massas molares: Hg₂(NO₃)₂ = 525; NaCl = 58; Hg₂Cl₂ = 472 g/mol.\n\nA pergunta: qual gráfico (massa de NaCl × massa de Hg₂Cl₂) ele obteve?",
        "**1. Quanto mercúrio há:** 5,25 ÷ 525 = **0,01 mol** de Hg₂(NO₃)₂.\n\n**2. NaCl para consumir tudo:** 2 × 0,01 = 0,02 mol → 0,02 × 58 = **1,16 g**.\n\n**3. Máximo de precipitado:** 0,01 mol × 472 = **4,72 g** de Hg₂Cl₂.\n\n**4. Forma do gráfico:** até 1,16 g de NaCl, o NaCl é o **reagente limitante** e a massa de precipitado cresce em linha reta a partir de zero (0,2 g → 0,81 g; 1,0 g → 4,07 g). Depois de 1,16 g, quem acaba é o nitrato de mercúrio, e a massa **fica constante em 4,72 g** (frascos VI e VII). O gráfico sai da origem, sobe e forma um patamar em ≈ 4,7 g a partir de ≈ 1,16 g. Resposta **B**.",
        {"A": "O patamar começa em ≈ 0,58 g de NaCl: é o que dá quem **esquece o coeficiente 2** do NaCl (0,01 mol × 58 = 0,58 g).",
         "C": "Reta que sobe sem parar (≈ 5,7 g em 1,4 g): é a conta \"massa de NaCl × proporção\" sem perceber que o mercúrio acaba. Ignora o **reagente limitante**.",
         "D": "O patamar está no lugar certo, mas a reta não começa em zero. Não identificamos um erro de conta que produza esse ponto inicial; e ele é impossível, porque sem NaCl não se forma nenhum Hg₂Cl₂.",
         "E": "Começa em torno de 5 g mesmo sem NaCl e continua subindo: incompatível duas vezes, pois sem NaCl não há precipitado e a massa não pode passar do máximo de 4,72 g."},
        "Gráfico de reação com um reagente crescente: **reta saindo da origem** até o reagente fixo acabar, depois **patamar**. Calcule onde fica a quebra.",
        [rec("reag_limitante", "correta"), rec("ass110", "analise", "Plataforma Assaad"), rec("desc110", "analise", "Descomplica"), rec("obj23", "analise", "Curso Objetivo")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Reagente limitante: precipitação de Hg₂Cl₂ com quantidades crescentes de NaCl"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Remoção de mercúrio de resíduos de laboratório por precipitação")],
        "**Objetivo:** prever o gráfico de uma reação variando a quantidade de um reagente (reagente limitante e em excesso).\n\n**O que facilita:** os números são redondos (0,01 mol).\n\n**O que dificulta:** é preciso combinar cálculo e leitura de gráfico. A armadilha principal é esquecer o coeficiente 2 do NaCl: a quebra cai em 0,58 g, que é exatamente o gráfico A (conferido na conta).\n\n**Dados do INEP:** H17 (relacionar informações em diferentes formas de linguagem, como textos, gráficos e tabelas); classificada como \"dificílima\".",
        "Peça que os alunos calculem a massa de precipitado em cada um dos sete frascos e montem a tabela antes de olhar as alternativas. Depois discuta: o que sobra em solução nos frascos VI e VII? (NaCl em excesso.)",
        "Resíduos com mercúrio são perigosos e têm descarte regulamentado; precipitar o metal como sal pouco solúvel é uma etapa comum de tratamento antes do envio para destinação adequada.",
        recp("reag_limitante"),
        fontes(110)),
}

salvar(PROVA, F)
