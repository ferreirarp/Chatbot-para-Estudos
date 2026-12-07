#!/usr/bin/env python3
"""ENEM 2022, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
PE = "https://www.preparaenem.com/enem/enem-2022-questao-{n}-prova-azul.htm"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2022-d2/"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2022/segundo-dia/{s}/"
OBJ = "https://curso-objetivo.br/vestibular/resolucao_comentada/enem/2022/2dia/enem2022_2dia.pdf"

SLUG = {
    103: "o-esquema-que-representa-corretamente-todas-forcas-que-atuam-sobre-muleta-quando-ela-atinge-o",
    104: "esse-tipo-de-doping-esta-diretamente-relacionado-ao-aumento-da",
    105: "comparando-duas-situacoes-como-ficam-forca-media-exercida-sobre-o-carro-e-energia-mecanica-d",
    106: "qual-estrutura-derivada-da-penicilamina-e-predominantemente-encontrada-na-urina",
    107: "nessa-conversao-de-polissacarideos-funcao-ion-h-e",
    108: "concentracao-de-acido-tartarico-no-vinho-analisado-e-mais-proxima-de",
    109: "apos-o-periodo-de-40-dias-massa-residual-desse-isotopo-e-mais-proxima-de",
}
PEN = (101, 102, 103, 105, 108, 110)
ASN = (104, 106, 108)
for n in PEN:
    novo(f"pe{n}", f"Questão {n} do ENEM 2022, prova azul: resolução (Prepara Enem / Sistema Poliedro)", PE.format(n=n), "comentario")
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} comentada (Descomplica)", DESC.format(s=s), "comentario")
for n in ASN:
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2022 (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("obj22", "Resolução comentada do 2º dia do ENEM 2022 (Curso Objetivo, PDF; confira a numeração do caderno)", OBJ, "comentario")
novo("agatha_fis22", "Física no ENEM 2022: questões resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2022.php", "comentario")
novo("agatha_din", "Dinâmica: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/mecanica/dinamica-1.php", "comentario")
novo("agatha_qui22", "Química no ENEM 2022: questões (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2022.php", "comentario")
novo("agatha_solucoes", "Aspectos quantitativos das soluções: questões do ENEM (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/quimica-3/dissolucao/aspectos-quantitativos-das-solucoes.php", "comentario")
novo("agatha_circ", "Sistema circulatório: questões do ENEM resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/fisiologia/sistema-circulatorio.php", "comentario")


def fontes(n, *extra):
    f = []
    if n in PEN:
        f.append(PE.format(n=n))
    if n in SLUG:
        f.append(DESC.format(s=SLUG[n]))
    if n in ASN:
        f.append(ASS.format(n=n))
    return tuple(f) + extra


F = {
    "101": mc(
        "Depois do corte, a sacarose da cana começa a ser consumida por microrganismos. Um quadro dá, para cinco tipos de cana, a **sacarose inicial** (g/L) e a **concentração de microrganismos** (mg/L):\n\n| | RB72 | RB84 | RB92 | SP79 | SP80 |\n|---|---|---|---|---|---|\n| sacarose | 13,0 | 18,0 | 16,0 | 14,0 | 17,0 |\n| microrganismos | 0,7 | 0,8 | 0,6 | 0,5 | 0,9 |\n\nRegra dada: em 10 horas, a sacarose cai cerca de **50% para cada 1,0 mg/L** de microrganismos.\n\nA pergunta: qual cana terá **mais sacarose 10 h após o corte**?",
        "A perda é proporcional: 0,5 mg/L → 25%; 0,6 → 30%; 0,7 → 35% e assim por diante. Calcule o que **sobra**:\n- RB72: 13 × 0,65 = 8,45 g/L\n- RB84: 18 × 0,60 = 10,8 g/L\n- **RB92: 16 × 0,70 = 11,2 g/L**\n- SP79: 14 × 0,75 = 10,5 g/L\n- SP80: 17 × 0,55 = 9,35 g/L\n\nA maior é a **RB92**. Resposta **C**.\n\n(Mesmo lendo a regra como \"meia-vida\", multiplicando por 0,5 elevado à concentração, a ordem não muda: RB92 continua na frente, com cerca de 10,6 g/L.)",
        {"A": "A RB72 começa com a menor sacarose e termina com a menor de todas (8,45 g/L). Não identificamos um raciocínio comum que a favoreça.",
         "B": "A RB84 tem a **maior sacarose inicial** (18 g/L), mas perde 40% e fica com 10,8 g/L, abaixo da RB92. É a escolha de quem olha só a primeira linha.",
         "D": "A SP79 tem a **menor carga de microrganismos** (perde só 25%), mas começa com pouco açúcar e fica com 10,5 g/L. É a escolha de quem olha só a segunda linha.",
         "E": "A SP80 tem muita sacarose no início (17 g/L), mas a maior carga de microrganismos: perde 45% e fica com 9,35 g/L."},
        "Quando há dois fatores (quanto tem e quanto perde), **calcule o resultado final** de cada opção. Escolher pelo melhor de um fator só é a armadilha.",
        [rec("pe101", "correta", "Prepara Enem / Sistema Poliedro"), rec("cana", "analise"), rec("etanol_br", "dica")],
        [cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Perda de sacarose da cana após o corte e rendimento de etanol"),
         cl(QUI, "Compostos de Carbono", "Fermentação", "Fermentação da sacarose a etanol"),
         cl("Matemática", "Conhecimentos numéricos", "porcentagem e juros", "Redução percentual proporcional à concentração")],
        "**Objetivo:** comparar opções combinando dois dados de uma tabela.\n\n**O que facilita:** as contas são de porcentagem simples.\n\n**O que dificulta:** é preciso combinar as duas linhas; B (maior sacarose inicial) e D (menos microrganismos) pegam quem olha um dado só.\n\n**Dados do INEP:** H26 (avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas / processos de produção); difícil.",
        "Proponha que os alunos montem a tabela no papel ou numa planilha, com uma coluna para \"porcentagem perdida\" e outra para \"sacarose final\". Discuta por que as usinas tentam moer a cana poucas horas depois do corte.",
        "O Brasil é o maior produtor de etanol de cana do mundo; perdas pós-colheita (tempo entre corte e moagem) afetam diretamente a produtividade das usinas.",
        recp("cana", "etanol_br", "pe101"),
        fontes(101)),
    "102": mc(
        "O teste de **PCR** para covid-19 usa uma enzima **DNA polimerase** para multiplicar (amplificar) o material genético do vírus e detectá-lo. Só que o SARS-CoV-2 é um **vírus de RNA**. Antes da PCR, é preciso fazer uma etapa extra.\n\nA pergunta: para que serve essa etapa?",
        "A DNA polimerase da PCR **só copia DNA**; ela não usa RNA como molde. Então, antes, a enzima **transcriptase reversa** converte o RNA do vírus em **DNA complementar (cDNA)**. Esse cDNA é o que a PCR amplifica. Por isso o exame se chama **RT-PCR** (RT = *reverse transcription*, transcrição reversa). Resposta **E**.",
        {"A": "Concentrar o RNA não resolve o problema: a polimerase da PCR continuaria sem conseguir copiá-lo. A etapa necessária é transformar RNA em DNA.",
         "B": "Detectar **anticorpos** é outro tipo de exame (sorológico), que mostra a resposta do corpo, não o material genético do vírus.",
         "C": "A PCR já multiplica o material genético em milhões de cópias; cultivar o vírus seria lento, arriscado e desnecessário.",
         "D": "Purificar os ácidos nucleicos é um passo de preparo comum, mas não é o que \"permite\" a amplificação: mesmo purificado, o RNA não serve de molde para a DNA polimerase."},
        "Vírus de **RNA** + técnica que copia **DNA** = precisa de **transcrição reversa** (RNA → cDNA) antes.",
        [rec("pe102", "correta", "Prepara Enem / Sistema Poliedro"), rec("rt_pcr", "analise"), rec("qpcr", "dica")],
        [cl(BIO, "Moléculas, células e tecidos", "Aplicações de tecnologias relacionadas ao DNA a investigações científicas, determinação da paternidade, investigação criminal e identificação de indivíduos", "RT-PCR: transcrição reversa antes da amplificação"),
         cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "SARS-CoV-2 como vírus de RNA")],
        "**Objetivo:** entender por que o diagnóstico de um vírus de RNA exige a transcrição reversa antes da PCR.\n\n**O que facilita:** o próprio nome do exame (RT-PCR) ficou conhecido na pandemia.\n\n**O que dificulta:** A e D descrevem etapas de laboratório que parecem razoáveis; só quem sabe que a polimerase copia DNA identifica o passo indispensável. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H29 (interpretar experimentos ou técnicas que envolvem seres vivos); classificada como \"impossível\" na escala de dificuldade.",
        "Desenhe no quadro o fluxo: RNA viral → (transcriptase reversa) → cDNA → (DNA polimerase, ciclos de temperatura) → milhões de cópias. Lembre que a transcriptase reversa foi descoberta em retrovírus, como o HIV.",
        "O RT-PCR continua sendo o exame de referência para covid-19, dengue, zika e outros vírus de RNA; a rede de laboratórios montada na pandemia passou a ser usada na vigilância de outras doenças.",
        recp("rt_pcr", "qpcr"),
        fontes(102)),
    "103": mc(
        "Num teste de atrito, uma muleta é pressionada contra o chão por uma força **F paralela à própria muleta**. O ângulo com a vertical aumenta devagar até o **ângulo crítico**, logo antes de a ponta escorregar. A muleta está inclinada com o topo para a direita.\n\nA pergunta: qual esquema mostra corretamente **peso (P)**, **normal (N)** e **atrito estático (fₑ)**, além de F?",
        "Veja cada força:\n- **F**: paralela à muleta, empurrando para baixo e para a **esquerda** (pelo eixo da muleta).\n- **Peso**: vertical, para baixo, aplicado no **centro de massa (CM)**.\n- **Normal**: vertical, para cima, aplicada pelo chão no **ponto de contato**.\n- **Atrito**: no ponto de contato, **horizontal**, contra a tendência de deslizar. Como F empurra a ponta para a esquerda, o atrito aponta para a **direita**.\n\nO esquema com tudo isso é o da alternativa **E**.",
        {"A": "Desenha F **vertical** (o enunciado diz que ela fica paralela à muleta) e põe o peso no ponto de contato com o chão, não no CM.",
         "B": "F vertical, normal aplicada no CM (a normal é feita pelo chão, no contato) e atrito para a esquerda, no mesmo sentido da tendência de deslizar.",
         "C": "F e atrito estão certos, mas o **peso** aparece no ponto de contato; ele age no centro de massa.",
         "D": "A normal aparece no CM, e o atrito aponta para a **esquerda**: somado à componente horizontal de F, ele faria a muleta escorregar, em vez de segurá-la."},
        "Cada força tem **ponto de aplicação**: peso no centro de massa; normal e atrito onde há **contato**. O atrito estático aponta **contra** o deslizamento que aconteceria sem ele.",
        [rec("desc103", "correta", "Descomplica"), rec("pe103", "analise", "Prepara Enem / Sistema Poliedro"), rec("agatha_din", "dica", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Diagramas de forças", "Forças numa muleta inclinada: pontos de aplicação"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Sentido do atrito estático no ângulo crítico")],
        "**Objetivo:** montar um diagrama de forças com direção, sentido e ponto de aplicação corretos.\n\n**O que facilita:** é possível eliminar alternativas uma a uma (F vertical, peso fora do CM).\n\n**O que dificulta:** o sentido do atrito: muitos alunos pensam que ele sempre aponta \"para trás\" sem analisar a tendência de movimento.\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos); difícil.",
        "Leve uma vassoura e peça a um aluno que a empurre contra o chão pelo cabo, inclinando cada vez mais, até escorregar. Pergunte para onde a ponta escorrega e, portanto, para onde o atrito estava apontando antes.",
        "Ensaios de atrito (tribologia) definem a segurança de pisos, calçados e ponteiras de muletas e bengalas; normas técnicas exigem ponteiras de borracha que não deslizem em pisos molhados.",
        recp("desc103", "agatha_din"),
        fontes(103)),
    "104": mc(
        "O **doping sanguíneo** com **eritropoietina (EPO)** é proibido no esporte. A EPO é um hormônio dos rins e do fígado que regula a **eritropoiese**, a produção de **hemácias** (glóbulos vermelhos). Injetada em excesso, aumenta a capacidade de exercício.\n\nA pergunta: esse doping aumenta o quê?",
        "Mais EPO → a medula óssea fabrica **mais hemácias** → há mais **hemoglobina** no sangue → o sangue leva **mais oxigênio** aos músculos por minuto. Com mais oxigênio, o músculo sustenta a respiração aeróbica por mais tempo, e a resistência do atleta aumenta. Resposta **E**.",
        {"A": "A EPO não acelera o coração. Com mais oxigênio por batimento, a tendência é até o coração trabalhar com frequência menor para o mesmo esforço.",
         "B": "A capacidade pulmonar (volume de ar nos pulmões) depende do tórax e dos pulmões, que a EPO não altera.",
         "C": "Ganho de massa muscular é efeito de esteroides anabolizantes, outro tipo de doping.",
         "D": "Mais oxigênio favorece a atividade **aeróbica**. A anaeróbica é a que o músculo usa quando falta oxigênio."},
        "Ligue o nome ao efeito: **eritro** = vermelho; **poiese** = produção. Mais hemácias = mais **oxigênio** transportado.",
        [rec("desc104", "correta", "Descomplica"), rec("ass104", "D", "Plataforma Assaad"), rec("agatha_circ", "analise", "Projeto Agatha")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Eritropoietina, hemácias e transporte de oxigênio"),
         cl(BIO, "Qualidade de vida das populações humanas", "Exercícios físicos e vida saudável", "Doping sanguíneo no esporte")],
        "**Objetivo:** relacionar um hormônio à produção de hemácias e ao transporte de oxigênio.\n\n**O que facilita:** o texto define eritropoiese; quem lembra que hemácias levam oxigênio acerta.\n\n**O que dificulta:** A e B parecem ligados a \"ter mais fôlego\".\n\n**Dados do INEP:** H18 (relacionar propriedades físicas, químicas ou biológicas de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam); mediana.",
        "Compare o doping com o treino em altitude, que aumenta naturalmente a produção de EPO e de hemácias. Discuta também o risco do doping: sangue mais viscoso, trombose e infarto.",
        "Casos de doping com EPO marcaram o ciclismo (o caso Lance Armstrong); a EPO sintética também é um remédio legítimo para pacientes com anemia por doença renal crônica.",
        recp("desc104", "agatha_circ"),
        fontes(104)),
    "105": mc(
        "Duas barreiras numa pista de corrida, com colisões de **mesma duração**:\n- **pneus**: o carro bate e **volta** com velocidade menor;\n- **blocos deformáveis**: o carro bate e **para** (não volta).\n\nA pergunta: em qual colisão a força média sobre o carro é maior, e em qual se dissipa mais energia mecânica?",
        "**Força média** = variação da quantidade de movimento ÷ tempo. Seja v a velocidade de chegada.\n- Blocos: o carro vai de v a 0 → variação = m·v.\n- Pneus: vai de v a **−v'** (volta) → variação = m·(v + v'), **maior**.\n\nCom o mesmo tempo, a força média é **maior nos pneus**.\n\n**Energia dissipada**: nos blocos, toda a energia cinética some (o carro para). Nos pneus, parte volta como energia cinética do carro (velocidade v'). Então se dissipa **mais nos blocos**.\n\nResposta **A**.",
        {"B": "Inverte as duas conclusões. Parece natural pensar que \"parar de vez\" exige força maior, mas inverter o sentido do movimento exige uma variação de quantidade de movimento maior.",
         "C": "A energia dissipada não é a mesma: nos pneus o carro ainda sai com energia cinética, então se dissipou menos.",
         "D": "Acerta a força, mas erra a energia: a barreira de pneus devolve parte da energia ao carro, por isso dissipa **menos**.",
         "E": "Acerta a energia, mas erra a força: com o mesmo tempo de colisão, quem tem maior variação de quantidade de movimento (o carro que volta) sofre força média maior."},
        "Teorema do impulso: **F·Δt = m·Δv**. Voltar depois da batida aumenta Δv. Energia que \"volta\" no movimento é energia que **não** foi dissipada.",
        [rec("desc105", "correta", "Descomplica"), rec("pe105", "analise", "Prepara Enem / Sistema Poliedro"), rec("agatha_fis22", "dica", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Força média em colisão com e sem retorno"),
         cl(FIS, "Energia, trabalho e potência", "Conservação de energia mecânica e dissipação de energia", "Energia dissipada em colisão inelástica e parcialmente elástica")],
        "**Objetivo:** usar o teorema do impulso e a dissipação de energia para comparar duas colisões.\n\n**O que facilita:** o enunciado fixa o mesmo tempo de colisão.\n\n**O que dificulta:** a intuição diz que parar de vez é \"mais violento\" (B e E). É preciso perceber que inverter o sentido exige variação maior de quantidade de movimento.\n\n**Dados do INEP:** H18; difícil.",
        "Jogue uma bolinha de borracha e uma de massinha contra a parede. Pergunte qual recebeu mais impulso (a que voltou) e qual perdeu mais energia (a que grudou). Depois ligue a airbags e zonas de deformação dos carros.",
        "Barreiras de proteção em autódromos e rodovias (como as barreiras TecPro e de pneus) são projetadas para aumentar o tempo de colisão e absorver energia, reduzindo a força sobre o piloto.",
        recp("desc105", "agatha_fis22"),
        fontes(105)),
    "106": mc(
        "A **penicilamina** é um remédio eliminado na **urina (pH entre 5 e 7)**. Ela tem três grupos que podem perder ou ganhar H⁺:\n- **carboxila** (—COOH): pKa 1,8;\n- **amino** (—NH₂), que pode virar amínio (—NH₃⁺): pKa 7,9;\n- **tiol** (—SH): pKa 10,5.\n\nA pergunta: que forma da molécula predomina na urina?",
        "Regra prática: se o **pH é maior que o pKa**, o grupo está na forma **sem o H⁺** (desprotonada); se o **pH é menor que o pKa**, está **com o H⁺** (protonada).\n- Carboxila: pH (5 a 7) > 1,8 → perde o H⁺ → **—COO⁻**.\n- Amino: pH < 7,9 → fica com o H⁺ → **—NH₃⁺**.\n- Tiol: pH < 10,5 → fica com o H⁺ → **—SH**.\n\nA forma com COO⁻, NH₃⁺ e SH é a da alternativa **C**.",
        {"A": "Mostra o tiol como S⁻ e o amino como NH₂: seria a forma em meio **muito básico** (pH acima de 10,5), não na urina.",
         "B": "Desprotona o tiol (pKa 10,5, bem acima do pH) e mantém a carboxila como COOH (pKa 1,8, bem abaixo). Inverte a lógica nos dois grupos.",
         "D": "Acerta o amínio, mas desprotona o tiol e mantém a carboxila protonada: troca os papéis dos dois grupos ácidos.",
         "E": "Mantém a carboxila como COOH; isso só aconteceria em pH abaixo de 1,8 (meio fortemente ácido, como o do estômago)."},
        "Compare **pH com pKa**: pH > pKa → forma sem H⁺; pH < pKa → forma com H⁺. Faça isso grupo por grupo.",
        [rec("desc106", "correta", "Descomplica"), rec("ass106", "analise", "Plataforma Assaad"), rec("obj22", "dica", "Curso Objetivo")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Forma predominante de grupos ionizáveis conforme pH e pKa"),
         cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos nitrogenados", "Grupos carboxila, amino e tiol numa mesma molécula")],
        "**Objetivo:** prever o estado de ionização de cada grupo comparando pH e pKa.\n\n**O que facilita:** o texto dá os três pKa e a definição.\n\n**O que dificulta:** a regra pH × pKa costuma não ser ensinada no ensino médio; o grupo amino, que **ganha** H⁺, confunde quem pensa só em ácidos. Foi uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H24 (utilizar códigos e nomenclatura da química para caracterizar materiais, substâncias ou transformações); classificada como \"impossível\" na escala de dificuldade.",
        "Desenhe uma régua de pH de 0 a 14 e marque os três pKa. Pinte a faixa da urina (5 a 7). Para cada grupo, os alunos decidem de que lado da marca a urina está. Depois repita para o estômago (pH 2) e para o sangue (pH 7,4).",
        "O pH dos fluidos do corpo determina a forma em que um remédio é absorvido e eliminado; por isso alguns medicamentos devem ser tomados em jejum e outros com alimentos.",
        recp("desc106", "ass106"),
        fontes(106, OBJ)),
    "107": mc(
        "Para fazer **etanol de segunda geração** a partir de biomassa (bagaço, palha), a celulose precisa ser quebrada em açúcares menores. O esquema mostra essa quebra (hidrólise) em **meio ácido**: um H⁺ entra no início e **sai de novo no final**.\n\nA pergunta: qual é a função do H⁺?",
        "O H⁺ participa de uma etapa intermediária (ativa a ligação entre as unidades de glicose), mas é **regenerado** ao fim do processo: não é consumido. Uma substância que acelera a reação e sai intacta é um **catalisador**. Ela cria um caminho com **energia de ativação menor** e, assim, **aumenta a velocidade da reação**. Resposta **C**.",
        {"A": "O H⁺ não atua como solvente; a água é o meio. Ele participa da reação e é recuperado no final.",
         "B": "Catalisador não desloca equilíbrio: acelera igualmente a reação direta e a inversa, e o sistema só chega mais rápido ao mesmo equilíbrio.",
         "D": "A constante de equilíbrio depende só da temperatura; catalisador não a altera.",
         "E": "O H⁺ se liga a um oxigênio da ligação glicosídica (protonação), mas isso é uma etapa da reação, não uma ligação de hidrogênio entre moléculas."},
        "Apareceu dos dois lados do mecanismo (entra e sai igual)? É **catalisador**: muda a **velocidade**, não o equilíbrio.",
        [rec("desc107", "correta", "Descomplica"), rec("agatha_qui22", "analise", "Projeto Agatha")],
        [cl(QUI, "Dinâmica das Transformações Químicas", "Fatores que alteram a velocidade de reação: concentração, pressão, temperatura e catalisador", "Catálise ácida na hidrólise da celulose"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Etanol de segunda geração a partir de biomassa celulósica"),
         cl(QUI, "Compostos de Carbono", "Amido, glicogênio e celulose", "Hidrólise de polissacarídeos")],
        "**Objetivo:** reconhecer o papel de catalisador num mecanismo.\n\n**O que facilita:** o H⁺ aparece no começo e no fim do esquema.\n\n**O que dificulta:** o esquema é detalhado e as alternativas B e D misturam equilíbrio com cinética, confusão comum entre alunos.\n\n**Dados do INEP:** H24; dificílima.",
        "Mostre a decomposição da água oxigenada com e sem uma pitada de fermento biológico ou batata crua (catalase). Peça que os alunos expliquem por que o catalisador \"sobra\" no final e o que ele muda.",
        "O etanol de segunda geração, feito do bagaço e da palha da cana, já é produzido em usinas no Brasil; ele aumenta a produção sem ampliar a área plantada.",
        recp("desc107", "agatha_qui22"),
        fontes(107)),
    "108": mc(
        "Uma analista quer saber quanto **ácido tartárico** há num vinho. Ela neutraliza **25,0 mL** de vinho com **NaOH 0,10 mol/L** e gasta **8,0 mL** da base. A equação mostra que **1 ácido tartárico reage com 2 NaOH** (o ácido tem duas carboxilas). Massa molar do ácido: 150 g/mol.\n\nA pergunta: qual é a concentração do ácido no vinho, em g/L?",
        "**1. Mols de NaOH gastos:** 0,10 mol/L × 0,008 L = **0,0008 mol**.\n\n**2. Mols de ácido (proporção 1 : 2):** 0,0008 ÷ 2 = **0,0004 mol**.\n\n**3. Concentração em mol/L** (só no volume do vinho, 25 mL): 0,0004 ÷ 0,025 = **0,016 mol/L**.\n\n**4. Em g/L:** 0,016 × 150 = **2,4 g/L**. Resposta **B**.",
        {"A": "1,8 g/L sai de dividir pelo **volume total** depois da titulação (25 + 8 = 33 mL): 0,0004 ÷ 0,033 × 150 ≈ 1,8. A concentração pedida é a do vinho, ou seja, nos 25 mL da amostra.",
         "C": "3,6 g/L sai de cometer dois erros juntos: esquecer a proporção 1 : 2 e dividir pelo volume total de 33 mL (0,0008 ÷ 0,033 × 150 ≈ 3,6).",
         "D": "4,8 g/L sai de **esquecer a proporção 1 : 2**, como se cada ácido reagisse com um só NaOH (0,0008 ÷ 0,025 × 150).",
         "E": "9,6 g/L sai de **inverter a proporção**: multiplicar os mols de NaOH por 2 em vez de dividir (0,0016 ÷ 0,025 × 150)."},
        "Em titulação, siga a ordem: mols do titulante → **proporção da equação** → mols do analito → divida pelo volume **da amostra**.",
        [rec("desc108", "correta", "Descomplica"), rec("ass108", "analise", "Plataforma Assaad"), rec("agatha_solucoes", "dica", "Projeto Agatha")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Titulação de ácido diprótico com NaOH (proporção 1 : 2)"),
         cl(QUI, "Água", "Concentração das soluções", "Conversão de mol/L para g/L")],
        "**Objetivo:** calcular a concentração de um ácido por titulação, respeitando a estequiometria.\n\n**O que facilita:** a equação balanceada está desenhada.\n\n**O que dificulta:** cada erro comum tem alternativa própria (esquecer o 2, inverter o 2, usar o volume total); todas conferidas.\n\n**Dados do INEP:** H25 (caracterizar materiais ou substâncias, identificando etapas, rendimentos ou implicações de métodos de produção/análise); difícil.",
        "Faça uma titulação com vinagre, solução de NaOH diluída e fenolftaleína (ou extrato de repolho roxo). Os alunos calculam a acidez e comparam com o rótulo. Depois, discuta o que muda quando o ácido tem dois hidrogênios ionizáveis.",
        "A acidez total é um dos parâmetros oficiais de qualidade de vinhos, sucos e vinagres; laboratórios de controle de qualidade fazem titulações como essa todos os dias.",
        recp("desc108", "ass108", "agatha_solucoes"),
        fontes(108)),
    "109": mc(
        "O **iodo-131**, liberado nos acidentes de Chernobyl e Fukushima, é radioativo. Uma amostra de **12 µg** foi acompanhada por 14 dias:\n\n| dia | 0 | 2 | 4 | 5 | 6 | 8 | 14 |\n|---|---|---|---|---|---|---|---|\n| massa (µg) | 12,0 | 10,1 | 8,5 | 7,8 | 7,2 | **6,0** | 3,6 |\n\nA pergunta: quanto restará depois de **40 dias**?",
        "**1. Meia-vida:** a massa cai de 12,0 para 6,0 µg (metade) em **8 dias**.\n\n**2. Quantas meias-vidas em 40 dias:** 40 ÷ 8 = **5**.\n\n**3. Massa final:** a cada meia-vida, divide por 2:\n12 → 6 → 3 → 1,5 → 0,75 → **0,375 µg**, isto é, 12 ÷ 2⁵.\n\nO valor mais próximo é **0,4 µg**. Resposta **D**.",
        {"A": "2,4 µg é 12 ÷ 5: dividir pelo **número de meias-vidas** em vez de dividir por 2 cinco vezes.",
         "B": "1,5 µg é o que resta depois de só **3 meias-vidas** (24 dias): parar a conta cedo demais.",
         "C": "0,8 µg está perto de 0,75 µg, que é o que resta depois de **4 meias-vidas** (32 dias): falta uma divisão por 2.",
         "E": "0,2 µg está perto de 0,19 µg, que é o que resta depois de **6 meias-vidas** (48 dias): uma divisão a mais."},
        "Meia-vida: ache na tabela o tempo em que a massa cai **pela metade**; depois divida por 2 uma vez para cada meia-vida.",
        [rec("desc109", "correta", "Descomplica"), rec("obj22", "analise", "Curso Objetivo")],
        [cl(QUI, "Transformações Químicas e Energia", "Desintegração radioativa e radioisótopos", "Meia-vida do iodo-131 lida em tabela"),
         cl(QUI, "Energias Químicas no Cotidiano", "Lixo atômico", "Iodo-131 em acidentes nucleares")],
        "**Objetivo:** determinar a meia-vida por uma tabela e aplicar o decaimento.\n\n**O que facilita:** o 6,0 no dia 8 é bem visível.\n\n**O que dificulta:** contar o número certo de divisões; as alternativas A, B, C e E correspondem a erros de contagem (conferidos).\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria); mediana.",
        "Simule o decaimento com 100 moedas ou feijões pintados de um lado: a cada \"meia-vida\", jogue e retire os que caírem com a face pintada para cima. Faça um gráfico com os resultados da turma.",
        "Após o acidente de Fukushima (2011), o Japão distribuiu comprimidos de iodeto de potássio: a tireoide saturada de iodo comum absorve menos iodo-131. O mesmo radioisótopo é usado em medicina para tratar a tireoide.",
        recp("desc109", "obj22"),
        fontes(109, OBJ)),
    "110": mc(
        "O texto descreve quatro espécies de sapos e rãs (anuros) com estratégias reprodutivas diferentes:\n1. ~5 000 ovos na água, **sem cuidado** dos pais;\n2. ~200 ovos em poças, **vigiados pelo macho**;\n3. ~20 ovos **em folhas** acima da água;\n4. **poucos ovos**, que se desenvolvem **dentro do saco vocal do macho**.\n\nA pergunta: o que esses padrões mostram?",
        "Todas as quatro espécies existem e se reproduzem com sucesso, mas de jeitos diferentes. Há um **equilíbrio**: quem produz **muitos ovos** não cuida deles (muitos morrem, mas alguns sobrevivem); quem produz **poucos** investe em **proteção** (cada filhote tem mais chance). Ou seja, o **sucesso reprodutivo pode ser garantido por estratégias diferentes**. Resposta **D**.",
        {"A": "O texto não fala de influência das fêmeas sobre o comportamento dos machos; ele só descreve onde ficam os ovos e quem cuida deles.",
         "B": "A espécie 1 não tem cuidado parental e se desenvolve normalmente. Então o cuidado não é necessário para todos.",
         "C": "Não existe \"grau de evolução\": todas as espécies atuais são igualmente evoluídas, cada uma adaptada ao seu ambiente.",
         "E": "O texto não mostra o ambiente induzindo mudança no número de gametas de um indivíduo; mostra espécies diferentes, cada uma com seu padrão herdado."},
        "Na seleção natural, não há um jeito \"melhor\" único: muitos filhotes sem cuidado e poucos filhotes protegidos são **dois caminhos** para deixar descendentes.",
        [rec("pe110", "correta", "Prepara Enem / Sistema Poliedro"), rec("selecao_natural", "analise"), rec("darwinismo", "C")],
        [cl(BIO, "Origem e evolução da vida", "A teoria evolutiva de Charles Darwin", "Estratégias reprodutivas e sucesso reprodutivo em anuros"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Quantidade de ovos × cuidado parental")],
        "**Objetivo:** interpretar diferentes estratégias reprodutivas à luz da seleção natural.\n\n**O que facilita:** os exemplos são bem contrastantes.\n\n**O que dificulta:** B e C usam ideias de senso comum (\"cuidado é necessário\", \"mais evoluído\").\n\n**Dados do INEP:** H16 (compreender o papel da evolução na produção de padrões e processos biológicos); mediana.",
        "Monte uma tabela com as quatro espécies: número de ovos, local, cuidado parental. Depois peça exemplos de outros animais nas duas pontas: peixes que soltam milhões de ovos × mamíferos com um filhote por vez.",
        "Muitas espécies de anuros brasileiros estão ameaçadas pela perda de hábitat e pelo fungo quitrídio; conhecer suas estratégias reprodutivas ajuda nos programas de conservação.",
        recp("selecao_natural", "darwinismo"),
        fontes(110)),
}

salvar(PROVA, F)
