#!/usr/bin/env python3
"""ENEM 2021, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 101 a 110."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2021_regular_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
DESC = "https://descomplica.com.br/gabarito-enem/questoes/2021/segundo-dia/{s}/"

# Endereços das resoluções do Descomplica que apareceram nas buscas desta sessão
SLUG = {
    101: "o-volume-de-etanol-em-litro-obtido-nesse-processo-e-mais-proximo-de",
    102: "utilizando-representacao-de-projetos-eletricos-o-circuito-equivalente-esse-sistema-e",
    103: "o-teste-permitiu-reprovar-o-lote-de-analgesicos-foi-o-de-numero",
    104: "concentracoes-mais-elevadas-dos-compostos-citados-sao-encontradas-em",
    105: "visto-de-cima-o-diagrama-esquematico-das-forcas-magneticas-que-atuam-no-sistema-no-momento-inicial",
    106: "na-fototerapia-luz-provoca-conversao-de-bilirrubina-no-seu-isomero",
    107: "considerando-desprezivel-resistencia-ar-qual-versao-apresenta-maior-potencia",
    108: "considerando-os-versos-da-sextilha-e-informacoes-da-tabela-qual-planeta-o-cordel-faz-referenci",
    109: "resistencias-eletricas-dos-fios-em-ordem-crescente-sao",
    110: "o-processo-metabolico-associado-expressao-combustiveis-ambientais-e",
}
for n, s in SLUG.items():
    novo(f"desc{n}", f"Questão {n} da prova azul do 2º dia do ENEM 2021 (Descomplica)", DESC.format(s=s), "comentario")
for n in (107, 110):
    novo(f"ass{n}", f"Questão {n}, caderno azul do ENEM 2021, dia 2 (Plataforma Assaad)",
         f"https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2021-dia-2/", "comentario")
novo("agatha_fis21", "Física no ENEM 2021: questões resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2021.php", "comentario")
novo("agatha_qui21", "Química no ENEM 2021: questões (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2021.php", "comentario")
novo("agatha_eletroq", "Eletroquímica: questões do ENEM (Projeto Agatha)",
     "https://www.projetoagathaedu.com.br/questoes-enem/quimica-2/fisico-quimica/eletroquimica.php", "comentario")
novo("agatha104", "ENEM 2021: rompimento da barragem de Mariana e Abrolhos (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-1/01-enem-2021-o-rompimento-da-barragem-de-rejeitos-de-mineracao-no-municipio-mineiro-de-mariana-e-o.php", "comentario")
novo("profez104", "Rompimento da barragem de Mariana: questão do ENEM 2021 (Profez)",
     "https://profez.com.br/questoes-enem/2021/biologia/o-rompimento-da-barragem-de-rejeitos-de-mineracao-no-municipio-mineiro-de-mariana-e-o", "comentario")
novo("istoe_mariana", "Enem tem questões sobre desastre em Mariana, Copa do Brasil e carros elétricos (IstoÉ Dinheiro)",
     "https://istoedinheiro.com.br/enem-tem-questoes-sobre-desastre-em-mariana-copa-do-brasil-e-carros-eletricos", "artigo")
novo("agatha_eletromag", "Eletromagnetismo: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/eletricidade/eletromagnetismo.php", "comentario")
novo("ufrgs_bili", "Hiperbilirrubinemia (LEVI, UFRGS)", "https://www.ufrgs.br/levi/hiperbilirrubinemia/", "artigo")
novo("sbp_bili", "Hiperbilirrubinemia indireta no período neonatal (Sociedade Brasileira de Pediatria)",
     "https://www.sbp.com.br/fileadmin/user_upload/23176c-MO_Hiperbilirrubinemia_indireta_periodo_neo.pdf", "artigo")
novo("qc107", "Questão do ENEM 2021 sobre potência de motores a álcool e a gasolina (QConcursos)",
     "https://www.qconcursos.com/questoes-do-enem/questoes/316244b6-57", "comentario")
novo("dn_cordel", "Questão do Enem aborda cordel do cearense Gonçalo Ferreira da Silva (Diário do Nordeste)",
     "https://diariodonordeste.verdesmares.com.br/metro/questao-do-enem-aborda-cordel-do-cearense-goncalo-ferreira-da-silva-1.3164821", "artigo")
novo("agatha_eletrodin", "Eletrodinâmica I: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/eletricidade/eletrodinamica.php", "comentario")
novo("agatha110", "ENEM 2021: autótrofos, heterótrofos e combustíveis ambientais (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/respiracao-celular-e-fermentacao/01-enem-2021-organismos-autotrofos-e-heterotrofos-realizam-processos-complementares-que-associam-os-ciclos-do.php", "comentario")


def fontes(n, *extra):
    return (DESC.format(s=SLUG[n]),) + extra


F = {
    "101": mc(
        "Na produção de etanol a partir da cana, a glicose fermenta: C₆H₁₂O₆ → 2 CH₃CH₂OH + 2 CO₂. Pelo texto, **100 g de glicose dão cerca de 50 g de etanol**. Numa condição específica, a conversão é de **80%** e o etanol purificado tem densidade **0,80 g/mL**. O melaço tem **50 kg de glicose**.\n\nA pergunta: que volume de etanol, em litros, se obtém?",
        "**1. Massa teórica:** 50 g de etanol a cada 100 g de glicose → 50 kg de glicose dão **25 kg** de etanol.\n\n**2. Rendimento de 80%:** 0,80 × 25 = **20 kg** = 20 000 g.\n\n**3. Volume (d = m/V):** V = 20 000 ÷ 0,80 = 25 000 mL = **25 L**. Resposta **C**.\n\nRepare que 80% e 0,80 se \"cancelam\" neste caso: por isso o volume em litros coincide com a massa teórica em kg.",
        {"A": "16 L sai de **multiplicar** pela densidade em vez de dividir: 20 kg × 0,80 = 16.",
         "B": "20 L é a massa de etanol (20 kg) lida como se fosse volume, **esquecendo a densidade**.",
         "D": "64 L aparece ao combinar dois erros: dividir pelo fator 50% em vez de multiplicar (50 × 0,8 ÷ 0,5 = 80) e ainda multiplicar pela densidade (80 × 0,8 = 64).",
         "E": "100 L sai de **dividir** a massa de glicose por 0,5 (50 ÷ 0,5) em vez de multiplicar: o etanol é a metade da glicose, não o dobro."},
        "Siga a ordem: massa teórica → aplica o rendimento → converte massa em volume com **V = m/d**.",
        [rec("desc101", "correta", "Descomplica"), rec("agatha_qui21", "dica", "Projeto Agatha"), rec("etanol_br", "analise")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Rendimento da fermentação e volume de etanol pela densidade"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Etanol de cana-de-açúcar")],
        "**Objetivo:** estequiometria com rendimento e densidade.\n\n**O que facilita:** a proporção em massa (100 g → 50 g) já vem pronta; não é preciso usar mols.\n\n**O que dificulta:** muitas etapas e unidades (kg, g, mL, L). Esquecer a densidade leva a 20 (B) e multiplicar por ela leva a 16 (A), contas conferidas.\n\n**Dados do INEP:** H25 (caracterizar materiais ou substâncias e métodos de obtenção); difícil.",
        "Monte a conta como uma \"linha de produção\" no quadro, com uma caixa para cada etapa (teórico, rendimento, volume) e a unidade escrita em cada uma. Peça que os alunos estimem quantos litros de etanol saem de uma tonelada de cana (a cana tem cerca de 14% de açúcar).",
        "O Brasil é o segundo maior produtor mundial de etanol; a mistura obrigatória de etanol anidro na gasolina e os carros flex mantêm a cana no centro da matriz de combustíveis.",
        recp("desc101", "agatha_qui21", "etanol_br"),
        fontes(101)),
    "102": mc(
        "A figura mostra duas pilhas montadas com materiais de laboratório: em cada uma, uma placa de **cobre** em CuSO₄ e uma de **zinco** em ZnSO₄, ligadas por papel umedecido com Na₂SO₄. O **zinco da primeira** está ligado ao **cobre da segunda**. O conjunto faz funcionar um **cronômetro digital**, e um **voltímetro** ligado nas pontas marca **2,20 V**.\n\nA pergunta: qual é o circuito equivalente, com os símbolos de projetos elétricos?",
        "Cada conjunto Cu/Zn é uma **pilha de Daniell** (cerca de 1,1 V). Como o Zn de uma está ligado ao Cu da outra, elas estão **em série a favor**: 1,1 + 1,1 = **2,2 V**, que é o valor do voltímetro.\n\nO cronômetro é o aparelho que consome energia: no esquema, vira um **resistor**. O voltímetro mede a tensão nas pontas do conjunto, então está **em paralelo** com o cronômetro.\n\nO circuito com duas pilhas em série no mesmo sentido, um resistor e o voltímetro em paralelo é o da alternativa **B**.",
        {"A": "Tem **uma** pilha só (daria cerca de 1,1 V) e o voltímetro **em série** com o resistor. Voltímetro se liga sempre em paralelo.",
         "C": "As duas pilhas aparecem com polos iguais voltados um para o outro (**em oposição**): as tensões se anulariam e o voltímetro marcaria perto de zero, não 2,2 V.",
         "D": "Representa uma pilha só com vários resistores no ramo do gerador. A montagem tem **duas** pilhas, e o papel com Na₂SO₄ faz parte de cada pilha (ponte salina), não é um resistor separado.",
         "E": "Tem **quatro** pilhas (cada béquer contado como uma pilha) e o voltímetro em série. Cada pilha precisa de dois eletrodos: são dois béqueres por pilha."},
        "Pilha = dois eletrodos diferentes. Aparelho ligado = resistor. **Voltímetro em paralelo**, amperímetro em série.",
        [rec("desc102", "correta", "Descomplica"), rec("agatha_eletroq", "analise", "Projeto Agatha"), rec("agatha_fis21", "dica", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Representação gráfica de circuitos", "Circuito equivalente de pilhas em série com carga e voltímetro"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Medidores elétricos", "Voltímetro ligado em paralelo"),
         cl(QUI, "Transformações Químicas e Energia", "Pilha", "Pilhas de Daniell (Cu/Zn) associadas em série")],
        "**Objetivo:** traduzir uma montagem real em esquema elétrico.\n\n**O que facilita:** o voltímetro marca 2,20 V, que confirma as duas pilhas de 1,1 V em série.\n\n**O que dificulta:** reconhecer quantas pilhas há (são dois béqueres por pilha) e ler a orientação dos símbolos das pilhas nas alternativas B e C.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); mediana.",
        "Monte uma \"pilha de limão\" ou de batata com placas de cobre e zinco (ou moedas e parafusos galvanizados). Ligue duas em série e depois em oposição, medindo com o multímetro. Em seguida, peça que os alunos desenhem o esquema de cada montagem.",
        "As baterias de celulares e carros elétricos são feitas de muitas células associadas em série (para somar tensão) e em paralelo (para somar capacidade).",
        recp("desc102", "agatha_eletroq"),
        fontes(102)),
    "103": mc(
        "Um lote de comprimidos deveria ter **100 mg de ácido acetilsalicílico** (AAS, o princípio ativo) além de amido e celulose (inertes). O técnico fez cinco testes: (1) massa do comprimido; (2) densidade; (3) pH com papel indicador; (4) temperatura de fusão; (5) **titulação com NaOH**. O lote foi reprovado porque tinha só **40%** do AAS esperado.\n\nA pergunta: qual teste permitiu reprovar o lote?",
        "Para reprovar, o técnico precisou **medir a quantidade** de AAS. O AAS é um **ácido** (tem o grupo –COOH na estrutura), e amido e celulose não reagem com NaOH.\n\nNa **titulação**, adiciona-se NaOH de concentração conhecida até neutralizar todo o ácido. Pelo volume gasto, calcula-se a quantidade de AAS: foi assim que se descobriu que havia 40 mg em vez de 100 mg. Resposta **E** (teste 5).",
        {"A": "A massa do comprimido inclui amido e celulose. Um comprimido pode ter a massa certa com menos AAS e mais excipiente.",
         "B": "A densidade é do comprimido inteiro e não separa o princípio ativo dos inertes.",
         "C": "O papel indicador mostra que o meio é ácido, mas não diz **quanto** ácido há: é um teste qualitativo.",
         "D": "A temperatura de fusão serve para indicar pureza ou identidade de uma substância, mas não mede com precisão a quantidade de AAS numa mistura."},
        "Para **quantificar** um ácido numa amostra, o método clássico é a **titulação** com base de concentração conhecida.",
        [rec("desc103", "correta", "Descomplica"), rec("agatha_qui21", "analise", "Projeto Agatha")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Titulação ácido-base para dosar ácido acetilsalicílico"),
         cl(QUI, "Água", "Concentração das soluções", "Análise quantitativa de medicamentos")],
        "**Objetivo:** escolher o procedimento analítico que quantifica o princípio ativo.\n\n**O que facilita:** só a titulação envolve reação química com o AAS.\n\n**O que dificulta:** o teste de pH (C) parece adequado porque o AAS é ácido; é preciso perceber a diferença entre detectar e medir.\n\n**Dados do INEP:** H7 (selecionar testes de controle, parâmetros ou critérios para comparação de materiais e produtos); difícil.",
        "Faça uma titulação simples de vinagre com solução de NaOH diluída (ou soda de limpeza muito diluída, com cuidado) usando fenolftaleína ou extrato de repolho roxo, e calcule a acidez do vinagre a partir do volume gasto.",
        "Laboratórios de controle de qualidade da indústria farmacêutica e da Anvisa usam titulação e cromatografia para conferir o teor de princípio ativo; lotes fora da especificação são recolhidos.",
        recp("desc103", "agatha_qui21"),
        fontes(103)),
    "104": mc(
        "O rompimento da barragem de rejeitos de mineração em **Mariana (MG)**, em 2015, levou produtos tóxicos pelo Rio Doce até o Parque Nacional Marinho de **Abrolhos**, a mais de 1 000 km. Foram afetados o fitoplâncton, as esponjas, as algas macroscópicas, os peixes herbívoros e os golfinhos.\n\nA pergunta: em quais organismos se encontram as maiores concentrações desses compostos?",
        "Substâncias tóxicas persistentes (como metais pesados) não são eliminadas facilmente e se acumulam nos tecidos. Quem come muitos organismos contaminados acumula a soma deles: a concentração **aumenta a cada nível trófico**. Esse fenômeno é a **magnificação trófica** (biomagnificação).\n\nEntre os organismos citados, o **golfinho** é o predador do topo da cadeia (fitoplâncton/algas → peixes → golfinho). Resposta **B**.",
        {"A": "Esponjas filtram a água e podem acumular contaminantes, mas estão em nível trófico baixo (consumidores primários de partículas).",
         "C": "O fitoplâncton é **produtor**, a base da cadeia: tem as **menores** concentrações por biomagnificação.",
         "D": "Peixes herbívoros são consumidores primários, logo acima dos produtores: acumulam menos que os predadores de topo.",
         "E": "Algas macroscópicas são **produtoras**, na base da cadeia alimentar."},
        "Contaminante persistente: a concentração **cresce** ao subir na cadeia alimentar. Procure o predador de topo.",
        [rec("desc104", "correta", "Descomplica"), rec("agatha104", "analise", "Projeto Agatha"), rec("magnificacao", "dica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Biomagnificação de rejeitos tóxicos de mineração (Mariana–Abrolhos)"),
         cl(BIO, "Ecologia e ciências ambientais", "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Níveis tróficos em ambiente marinho")],
        "**Objetivo:** aplicar o conceito de magnificação trófica.\n\n**O que facilita:** o golfinho é claramente o predador de topo.\n\n**O que dificulta:** as esponjas (filtradoras) podem atrair quem pensa em contato direto com a água contaminada.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais e seus efeitos); mediana.",
        "Monte com a turma a cadeia alimentar de Abrolhos e use uma tabela hipotética de concentração (ex.: 1 no fitoplâncton, multiplicando por 10 a cada nível). Compare com o caso do mercúrio em Minamata e com o DDT nas aves de rapina.",
        "O desastre de Mariana foi um dos maiores do país; os efeitos sobre o litoral do Espírito Santo e da Bahia seguem monitorados, e o acordo de reparação foi renegociado em 2024.",
        recp("desc104", "agatha104", "profez104", "magnificacao", "istoe_mariana"),
        fontes(104, "https://istoedinheiro.com.br/enem-tem-questoes-sobre-desastre-em-mariana-copa-do-brasil-e-carros-eletricos")),
    "105": mc(
        "Duas esferas com cargas de mesmo módulo e sinais opostos (+ e −) estão presas por uma haste isolante (um haltere). O sistema **cai** (sob a gravidade) numa região com campo magnético **horizontal uniforme**, da esquerda para a direita. A figura mostra a cena **vista de cima**: a gravidade (e a velocidade de queda) aponta **para dentro do papel** (⊗).\n\nA pergunta: qual diagrama mostra as forças magnéticas nas esferas no instante em que entram no campo?",
        "A força magnética numa carga em movimento é F = q·v×B, e o sentido sai da **regra da mão direita** (para carga positiva).\n\n- v: para dentro do papel; B: para a direita.\n- Para a carga **positiva**, v×B aponta para **baixo** no desenho (no plano da folha).\n- Para a carga **negativa**, a força tem sentido oposto: para **cima** no desenho.\n\nAs forças têm mesmo módulo e sentidos opostos, cada uma perpendicular à haste: + para baixo e − para cima. É o diagrama **A** (o haltere tende a girar).",
        {"B": "Mostra as duas forças para baixo, como se as cargas tivessem o mesmo sinal. Cargas opostas com a mesma velocidade sofrem forças **opostas**.",
         "C": "Mostra forças ao longo da haste, uma apontando para a outra: parece a **atração elétrica** entre as cargas, que não é a força magnética pedida.",
         "D": "Mostra as duas forças para cima: mesmo erro de B, ignorando que o sinal da carga inverte a força.",
         "E": "Inverte os sentidos: + para cima e − para baixo. É o que sai ao usar a mão esquerda ou ao trocar o sentido da velocidade."},
        "F = q·v×B: a força é **perpendicular** a v e a B, e **inverte** quando a carga é negativa.",
        [rec("desc105", "correta", "Descomplica"), rec("agatha_eletromag", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo magnético", "Força magnética sobre cargas em movimento (regra da mão direita)"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Vetores perpendiculares ao plano do papel (⊗ e ⊙)")],
        "**Objetivo:** determinar direção e sentido da força magnética em cargas de sinais opostos.\n\n**O que facilita:** o enunciado diz claramente para onde apontam B e g.\n\n**O que dificulta:** a vista de cima exige trabalhar com um vetor perpendicular ao papel (⊗); C atrai quem pensa na força elétrica entre as esferas.\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos); difícil.",
        "Treine a regra da mão direita com três lápis de cores diferentes para v, B e F. Depois mostre o efeito num tubo de raios catódicos antigo (ou em vídeo): um ímã desvia o feixe de elétrons.",
        "O mesmo princípio desvia partículas carregadas do vento solar no campo magnético da Terra, gerando as auroras, e é usado em espectrômetros de massa e aceleradores de partículas.",
        recp("desc105", "agatha_eletromag"),
        fontes(105)),
    "106": mc(
        "Bebês com **icterícia** não eliminam bem a **bilirrubina**, que se acumula e deixa a pele amarelada. Na **fototerapia**, a luz (400 a 500 nm) converte a bilirrubina num isômero, a **lumirrubina**, mais solúvel em água, que sai pela bile ou pela urina. A figura mostra as duas estruturas.\n\nA pergunta: a lumirrubina é que tipo de isômero da bilirrubina?",
        "Compare as estruturas: as duas têm a mesma fórmula molecular e as mesmas funções (ácido carboxílico, amida, ligações duplas). A diferença está no **esqueleto**: na lumirrubina, carbonos que estavam numa cadeia aberta se ligam e formam um **anel novo** (o anel de sete átomos à esquerda).\n\nMudar o arranjo da cadeia (aberta → fechada, ramificações) define a **isomeria de cadeia**. Resposta **C**.",
        {"A": "Isomeria óptica exige moléculas que sejam imagens especulares não sobreponíveis; a diferença aqui é a formação de um novo anel, visível no desenho plano.",
         "B": "Isômeros funcionais têm **funções orgânicas diferentes**. As duas moléculas mantêm os mesmos grupos funcionais.",
         "D": "Isomeria de posição muda o lugar de um grupo ou insaturação numa cadeia igual. Aqui a própria cadeia muda (forma-se um ciclo).",
         "E": "A luz também provoca isomerização geométrica (Z/E) na bilirrubina, mas esse isômero é instável e pode reverter; a **lumirrubina** mostrada na figura difere pela formação de um anel, o que é isomeria de cadeia."},
        "Cadeia abriu ou fechou, ou mudou a ramificação? É **isomeria de cadeia**.",
        [rec("desc106", "correta", "Descomplica"), rec("ufrgs_bili", "analise", "LEVI / UFRGS"), rec("sbp_bili", "dica", "Sociedade Brasileira de Pediatria")],
        [cl(QUI, "Compostos de Carbono", "Características gerais dos compostos orgânicos", "Isomeria plana de cadeia: bilirrubina e lumirrubina"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Fototerapia da icterícia neonatal")],
        "**Objetivo:** classificar isômeros comparando estruturas grandes.\n\n**O que facilita:** o enunciado já diz que são isômeros; basta procurar a diferença.\n\n**O que dificulta:** as moléculas são enormes; a diferença (um anel novo) está escondida num canto. E (geométrico) atrai quem sabe que a luz costuma provocar isomerização cis-trans.\n\n**Dados do INEP:** H22 (compreender fenômenos decorrentes da interação entre a radiação e a matéria); difícil.",
        "Use modelos moleculares (ou massinha e palitos) para montar isômeros de C₄H₁₀ e C₅H₁₀ (cadeia aberta e ciclopentano). Depois localize, na figura da prova, os átomos que se ligaram para formar o anel.",
        "A fototerapia com luz azul é rotina nas maternidades brasileiras; a icterícia aparece em boa parte dos recém-nascidos nos primeiros dias e o teste da bilirrubina orienta o tratamento.",
        recp("desc106", "ufrgs_bili", "sbp_bili"),
        fontes(106)),
    "107": mc(
        "O mesmo carro existe em versão **a gasolina** (0 a 100 km/h em **13,4 s**; máxima 165 km/h) e **a álcool** (0 a 100 km/h em **12,9 s**; máxima 163 km/h). Despreze a resistência do ar.\n\nA pergunta: qual versão tem a maior potência, e por quê?",
        "Potência é **energia por tempo**: P = ΔE/Δt.\n\nNas duas versões, o carro (mesma massa) vai de 0 a 100 km/h: o **ganho de energia cinética é o mesmo**. A versão a álcool faz isso em **menos tempo** (12,9 s), então tem **maior taxa de variação da energia cinética**, ou seja, maior potência. Resposta **C**.",
        {"A": "A versão a gasolina leva **mais** tempo para chegar a 100 km/h, então sua aceleração média é **menor**, não maior.",
         "B": "A velocidade máxima (165 km/h) não indica potência no arranque; além disso, a potência depende de quão **rápido** a energia é fornecida, não do valor final da energia.",
         "D": "A variação de velocidade é a mesma, mas os **tempos** são diferentes; logo as acelerações e as potências diferem.",
         "E": "Trabalhar por mais tempo para obter a mesma energia significa **menos** potência, não mais."},
        "Mesma energia em **menos tempo** = **mais potência**.",
        [rec("desc107", "correta", "Descomplica"), rec("ass107", "analise", "Plataforma Assaad"), rec("qc107", "B", "QConcursos")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Potência como taxa de variação da energia cinética"),
         cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "Energia cinética de 0 a 100 km/h")],
        "**Objetivo:** relacionar potência com energia e tempo.\n\n**O que facilita:** a tabela mostra tempos diferentes para a mesma variação de velocidade.\n\n**O que dificulta:** a velocidade máxima (maior na gasolina) é um dado que distrai e leva a B; o texto das alternativas é longo.\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais, fichas técnicas e especificações); difícil.",
        "Proponha que os alunos subam uma escada correndo e andando, cronometrem e calculem a potência (m·g·h/t) em cada caso. A energia é igual; a potência muda com o tempo.",
        "Fichas técnicas de carros flex costumam mostrar potência um pouco maior com etanol, porque o motor pode trabalhar com taxa de compressão mais alta; em compensação, o consumo em km/L é maior.",
        recp("desc107", "ass107", "qc107"),
        fontes(107, "https://plataformaassaad.com.br/questao-107-caderno-azul-do-enem-2021-dia-2/")),
    "108": mc(
        "Um cordel de Gonçalo Ferreira da Silva, intitulado **Senhor dos Anéis**, diz de um planeta: está distante de nós \"pouco menos que a do Sol\" (em relação ao nosso planeta) e é \"**menos denso que a água**\". Uma tabela dá a distância média ao Sol e a densidade relativa de cada planeta: Mercúrio 5,6; Vênus 5,2; Terra 5,5; Marte 4,0; Júpiter 1,3; **Saturno 0,7**; Urano 1,2; Netuno 1,7.\n\nA pergunta: de que planeta fala o cordel?",
        "Densidade relativa menor que 1 significa **menos denso que a água**. Na tabela, o único com valor abaixo de 1 é **Saturno (0,7)**.\n\nO título também ajuda: \"Senhor dos Anéis\" remete aos famosos anéis de Saturno. Resposta **D**.",
        {"A": "Mercúrio é o planeta mais próximo do Sol e tem densidade 5,6, mais de cinco vezes a da água.",
         "B": "Júpiter tem densidade 1,3: pouco, mas **maior** que a da água. Também tem anéis, porém muito tênues.",
         "C": "Urano tem densidade 1,2, maior que a da água.",
         "E": "Netuno tem densidade 1,7, maior que a da água."},
        "Densidade relativa < 1 → \"boiaria\" na água. Na tabela, só um planeta cumpre isso.",
        [rec("desc108", "correta", "Descomplica"), rec("dn_cordel", "analise", "Diário do Nordeste")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Movimentos de corpos celestes", "Características dos planetas: distância ao Sol e densidade"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "A hidrostática: aspectos históricos e variáveis relevantes", "Densidade relativa comparada à da água")],
        "**Objetivo:** cruzar informação de um texto literário com uma tabela.\n\n**O que facilita:** só Saturno tem densidade menor que 1, e o título lembra os anéis.\n\n**O que dificulta:** o verso sobre distância é confuso e pode fazer o aluno gastar tempo com ele, mas a densidade resolve sozinha.\n\n**Dados do INEP:** H3 (confrontar interpretações científicas com as baseadas no senso comum / em diferentes linguagens); fácil.",
        "Leia o cordel em voz alta com a turma e proponha que os alunos escrevam uma sextilha sobre outro planeta, usando dados reais (distância, densidade, duração do ano). A atividade integra Física e Literatura.",
        "Segundo o Diário do Nordeste, o próprio cordelista cearense comentou a questão e confirmou que o folheto trata de Saturno, citado pelos anéis.",
        recp("desc108", "dn_cordel"),
        fontes(108)),
    "109": mc(
        "Pesquisadores mostraram que a Lei de Ohm vale até para fios com seção de poucos átomos. Uma tabela dá áreas e comprimentos de quatro fios (resistividade igual):\n- Fio 1: área 9, comprimento 312\n- Fio 2: área 4, comprimento 47\n- Fio 3: área 2, comprimento 54\n- Fio 4: área 1, comprimento 106\n\nA pergunta: qual é a ordem crescente das resistências?",
        "Pela **2ª lei de Ohm**, R = ρ·L/A. Com ρ igual, basta comparar L/A:\n- R1 ∝ 312/9 ≈ 34,7\n- R2 ∝ 47/4 ≈ 11,8\n- R3 ∝ 54/2 = 27\n- R4 ∝ 106/1 = 106\n\nOrdem crescente: **R2 < R3 < R1 < R4**. Resposta **C**.",
        {"A": "R1 < R2 < R3 < R4 é a ordem que se obtém olhando **só a área** (maior área, menor resistência) e ignorando o comprimento.",
         "B": "R2 < R1 < R3 < R4 aparece ao dividir o comprimento pelo **quadrado** da área (L/A²), como se o número dado fosse o raio do fio e não a área.",
         "D": "R4 < R1 < R3 < R2 é a ordem de **A/L**, ou seja, a fórmula invertida (resistência proporcional à área e inversamente ao comprimento).",
         "E": "R4 < R3 < R2 < R1 é a ordem crescente das **áreas** (como se a resistência aumentasse com a área)."},
        "R = ρ·L/A: fio **longo** e **fino** = resistência grande. Calcule L/A para cada fio antes de ordenar.",
        [rec("desc109", "correta", "Descomplica"), rec("agatha_eletrodin", "analise", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Segunda lei de Ohm: R = ρL/A"),
         cl("Matemática", "Conhecimentos numéricos", "razões e proporções", "Comparação de razões L/A")],
        "**Objetivo:** aplicar a 2ª lei de Ohm a dados numéricos.\n\n**O que facilita:** as contas são divisões simples.\n\n**O que dificulta:** a armadilha é considerar só uma variável (área ou comprimento) ou inverter a razão; A, D e E correspondem a esses erros (ordens conferidas).\n\n**Dados do INEP:** H17 (relacionar informações apresentadas em diferentes formas de linguagem); difícil.",
        "Com um multímetro e fios de grafite (lápis 6B riscado no papel), meça a resistência de traços de comprimentos e larguras diferentes. A turma vê que dobrar o comprimento dobra R e engrossar o traço diminui R.",
        "A miniaturização dos transistores nos chips chega a dimensões de poucos nanômetros; o estudo citado ajudou a mostrar até onde as leis clássicas da eletricidade continuam válidas.",
        recp("desc109", "agatha_eletrodin"),
        fontes(109)),
    "110": mc(
        "O texto diz que autótrofos e heterótrofos ligam os ciclos do carbono e do oxigênio. O carbono fixado é degradado pelos seres vivos e gera metano ou gás carbônico. Outros compostos orgânicos são degradados **com menor rendimento energético**, produzindo **subprodutos que podem funcionar como combustíveis ambientais**.\n\nA pergunta: que processo metabólico está associado a esses \"combustíveis ambientais\"?",
        "A pista é \"**menor rendimento energético**\" com subprodutos que ainda guardam muita energia. Isso descreve a **fermentação**: a degradação da glicose sem oxigênio rende pouco ATP (2 por glicose) e libera compostos ainda energéticos, como **etanol** (fermentação alcoólica) e, em ambientes sem oxigênio, **metano** (por arqueias metanogênicas).\n\nEsses produtos queimam e servem como combustível. Resposta **B**.",
        {"A": "A fotossíntese **fixa** carbono e produz matéria orgânica e O₂; não é um processo de degradação com baixo rendimento.",
         "C": "Quimiossíntese também é **fixação** de carbono (por bactérias, usando energia de reações inorgânicas), não degradação.",
         "D": "A respiração aeróbica tem o **maior** rendimento energético e degrada a matéria orgânica até CO₂ e água, que não são combustíveis.",
         "E": "A fosforilação oxidativa é a etapa final da respiração aeróbica, de alto rendimento; não gera subprodutos combustíveis."},
        "Baixo rendimento + produto ainda energético (etanol, metano, ácido lático) = **fermentação**.",
        [rec("desc110", "correta", "Descomplica"), rec("ass110", "A", "Plataforma Assaad"), rec("agatha110", "analise", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fermentação: baixo rendimento e produtos combustíveis"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do carbono e produção de metano")],
        "**Objetivo:** identificar a fermentação pela descrição do rendimento e dos produtos.\n\n**O que facilita:** a expressão \"menor rendimento energético\".\n\n**O que dificulta:** o texto é abstrato e não cita etanol; fotossíntese (A) atrai quem associa combustível a plantas como a cana.\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos ou do fluxo de energia para a vida); mediana.",
        "Monte uma fermentação com fermento biológico, açúcar e água numa garrafa com balão na boca: o balão enche de CO₂. Compare o rendimento (ATP) da fermentação e da respiração num quadro.",
        "Biodigestores em fazendas e aterros sanitários aproveitam o metano da decomposição anaeróbica para gerar energia elétrica; o etanol de cana vem da fermentação alcoólica.",
        recp("desc110", "agatha110", "fermentacao"),
        fontes(110, "https://plataformaassaad.com.br/questao-110-caderno-azul-do-enem-2021-dia-2/")),
}

salvar(PROVA, F)
