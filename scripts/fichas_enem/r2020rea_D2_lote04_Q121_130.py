#!/usr/bin/env python3
"""ENEM 2020, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2020_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"

# páginas da Plataforma Assaad que apareceram nas buscas (a da Q122 foi achada na revisão de links)
ASS = {
    121: "https://plataformaassaad.com.br/questao-121-caderno-azul-do-enem-2020-ppl-dia-2/",
    122: "https://plataformaassaad.com.br/?p=21842",
    123: "https://plataformaassaad.com.br/?p=21845",
    124: "https://plataformaassaad.com.br/?p=21848",
    125: "https://plataformaassaad.com.br/?p=21847",
    126: "https://plataformaassaad.com.br/?p=21841",
    127: "https://plataformaassaad.com.br/?p=21846",
    128: "https://plataformaassaad.com.br/?p=21844",
    129: "https://plataformaassaad.com.br/questao-129-caderno-azul-do-enem-2020-ppl-dia-2/",
    130: "https://plataformaassaad.com.br/questao-130-caderno-azul-do-enem-2020-ppl-dia-2/",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2020 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

AG = {
    122: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/termologia/04-enem-ppl-2020-em-um-manual-de-instrucoes-de-uma-geladeira-constam-as-seguintes-recomendacoes.php",
    123: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-1/12-enem-ppl-2020-os-impactos-ambientais-das-usinas-hidreletricas-sao-motivo-de-polemica-nas.php",
    124: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica/05-enem-ppl-2020-os-acidentes-de-transito-sao-causados-geralmente-por-excesso-de-velocidade-em-zonas-urbanas-no-brasil.php",
    125: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-1/13-enem-ppl-2020-o-termo-atenuacao-natural-e-usado-para-descrever-a-remediacao-passiva-do-solo-e.php",
    126: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/fisiologia/02-enem-2020-ppl-ha-algumas-decadas-surgiu-no-mercado-um-medicamento-que-provocava-perda-de-peso-por-inibir-a.php",
    128: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletricidade-1/06-enem-ppl-2020-nos-chuveiros-eletricos-a-agua-entra-em-contato-com-uma-resistencia-aquecida-por-efeito-joule.php",
    129: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica/06-enem-ppl-2020-nas-estradas-brasileiras-existem-varios-aparelhos-com-a-finalidade-de-medir-a-velocidade-dos-veiculos.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM PPL 2020, questão {n} (caderno azul): resolução (Projeto Agatha)", u, "comentario")
novo("tm_biorrem", "Biorremediação (Toda Matéria)", "https://www.todamateria.com.br/biorremediacao/", "artigo")
novo("cetesb_interv", "Medidas de intervenção em áreas contaminadas, cap. 15 (CETESB)", "https://cetesb.sp.gov.br/areas-contaminadas/wp-content/uploads/sites/17/2025/08/Cap-15-Medidas-de-Intervencao-em-Areas-Contaminadas.pdf", "apostila")
novo("info_interf", "Exercícios: interferência entre ondas (InfoEscola)", "https://www.infoescola.com/fisica/interferencia-entre-ondas/exercicios/", "artigo")
novo("dm_tolerancia", "Tolerância do radar de velocidade (Doutor Multas)", "https://doutormultas.com.br/tolerancia-do-radar/", "artigo")
novo("contran_delib29", "Deliberação Contran nº 29: velocidade considerada para penalidade", "https://www.gov.br/transportes/pt-br/assuntos/transito/conteudo-contran/deliberacoes/deliberacao29.pdf", "dados")
novo("gref_eletro07", "GREF, Eletromagnetismo, leitura 7: chuveiro e potência elétrica (USP)", "https://fep.if.usp.br/~profis/arquivo/gref/eletro07-2.pdf", "apostila")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "121": mc(
        "Um motor deve bombear água (1 kg/L) de um rio para um reservatório **30 m** mais alto, com vazão de **3 600 L por hora**. g = 10 m/s²; sem perdas.\n\nA pergunta: qual a **potência mínima** do motor?",
        "**1. Massa por segundo:** 3 600 L/h = 3 600 kg em 3 600 s = **1 kg/s**.\n\n**2. Energia para subir 1 kg a 30 m:** E = m·g·h = 1 × 10 × 30 = **300 J**.\n\n**3. Potência** = energia por segundo = **300 W = 3,0 × 10² W**. Resposta **C**.",
        {"A": "10 W = m·g por segundo (1 × 10): esquece a altura de 30 m (conta conferida).",
         "B": "Não reproduzi a origem de 50 W; essa potência só elevaria 1 kg/s a 5 m de altura (ou 600 L/h a 30 m), bem menos do que o pedido.",
         "D": "3,6 × 10⁴ = 3 600 × 10: é o **peso** de 3 600 kg de água em newtons, sem altura e sem tempo (conferido).",
         "E": "1,1 × 10⁶ ≈ 3 600 × 10 × 30 = 1 080 000 J: é a **energia** de uma hora inteira, sem dividir por 3 600 s (conferido)."},
        "Potência = energia ÷ tempo. Calcule a energia potencial da água bombeada em **1 segundo**.",
        [rec("ass121", "correta", "Plataforma Assaad")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Potência de bomba: mgh/t"),
         cl(FIS, "Energia, trabalho e potência", "Trabalho da força gravitacional e energia potencial gravitacional", "Energia para elevar água a 30 m")],
        "**Objetivo:** calcular potência a partir de vazão e desnível.\n\n**O que facilita:** os números se simplificam (3 600 L/h = 1 kg/s).\n\n**O que dificulta:** lembrar de dividir pelo tempo em **segundos**. Conferi em Python: A, D e E saem de esquecer a altura, a altura e o tempo, ou só o tempo; para B não achei erro comum.\n\n**Dados do INEP:** H23 (avaliar possibilidades de geração, uso ou transformação de energia em ambientes específicos); difícil (nota 727).",
        "Peça que a turma calcule a potência necessária para subir uma escada (massa × g × altura ÷ tempo) e compare com a de uma lâmpada.",
        "Bombas solares para irrigação são dimensionadas exatamente assim: vazão desejada e altura de recalque definem a potência dos painéis.",
        recp("ass121"),
        fontes(121)),
    "122": mc(
        "Um manual de geladeira recomenda: (1) manter a porta aberta só o tempo necessário; (2) não obstruir a **circulação do ar** com alimentos mal distribuídos; (3) deixar **5 cm** entre o **dissipador serpentinado** (atrás) e a parede.\n\nA pergunta: quais as justificativas termodinâmicas, na ordem?",
        "**1. Porta fechada:** não existe \"frio\" saindo; o que acontece é **calor do ambiente entrando**. Porta aberta = mais fluxo de calor para dentro.\n\n**2. Circulação do ar:** o ar frio desce, o ar quente sobe; essa **convecção** distribui o frio por toda a geladeira.\n\n**3. Espaço atrás:** a serpentina **libera para o ambiente** o calor retirado de dentro; precisa de ar circulando para essa **troca de calor** acontecer.\n\nResposta **C**.",
        {"A": "Fala em \"saída de frio\" e \"transmissão do frio\": frio não é energia que flui; o que flui é calor, do quente para o frio.",
         "B": "Começa com \"saída de frio\" e termina com \"isolamento térmico\": o dissipador precisa **trocar** calor com o ambiente, não ficar isolado.",
         "D": "Os itens 1 e 3 estão certos, mas \"transmissão do frio entre os alimentos\" está errado: o que importa é a convecção do ar.",
         "E": "Os itens 1 e 2 estão certos, mas o espaço atrás serve para **permitir** a troca de calor do dissipador, não para isolar."},
        "Em física não existe \"fluxo de frio\": só **calor**, que vai do quente para o frio. E o dissipador precisa **liberar** calor.",
        [rec("ass122", "correta", "Plataforma Assaad"), rec("ag122", "analise", "Projeto Agatha")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Máquinas térmicas", "Refrigerador: retirar calor de dentro e liberar no dissipador"),
         cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Convecção do ar dentro da geladeira")],
        "**Objetivo:** justificar recomendações de uso da geladeira com conceitos de calor e convecção.\n\n**O que facilita:** as recomendações são conhecidas no dia a dia.\n\n**O que dificulta:** abandonar a ideia de \"frio que sai\" (A e B) e perceber que o dissipador precisa trocar calor (B e E).\n\n**Dados do INEP:** H6 (relacionar informações para compreender manuais de instalação ou utilização de aparelhos); mediana (nota 621).\n\n**Resolução publicada:** as resoluções da Plataforma Assaad e do Projeto Agatha (nos recursos) indicam C, como o gabarito oficial.",
        "Ponha a mão (com cuidado) na serpentina traseira de uma geladeira ligada: ela está quente. Pergunte de onde vem esse calor.",
        "Etiquetas do Procel mostram o consumo das geladeiras; hábitos como abrir menos a porta e afastar o aparelho da parede reduzem a conta de luz.",
        recp("ass122", "ag122"),
        fontes(122)),
    "123": mc(
        "Usinas hidrelétricas são vistas como \"energia limpa\", mas causam problemas: algumas espécies aquáticas proliferam e outras somem, e a **diversidade de peixes (ictiofauna)** cai.\n\nA pergunta: num primeiro momento, essas mudanças se devem a quê?",
        "A barragem transforma um **rio** (água corrente, rasa, bem oxigenada, com corredeiras) num **lago** (água parada, funda, com camadas de temperatura). Além disso, ela **bloqueia a migração** de peixes que sobem o rio para desovar (piracema). Espécies adaptadas à água parada proliferam; as de água corrente e as migradoras diminuem. A causa imediata é a **alteração dos hábitats pela construção da barragem**. Resposta **A**.",
        {"B": "Usinas hidrelétricas não liberam substâncias poluentes no funcionamento normal; a água só passa pelas turbinas.",
         "C": "O represamento não é uma fonte relevante de CO₂ na água que explique a troca de espécies de peixes no primeiro momento.",
         "D": "A decomposição da vegetação alagada emite gases de efeito estufa, mas isso afeta o clima, não explica a mudança imediata na comunidade de peixes.",
         "E": "A pressão da água nas margens não explica a perda de diversidade de peixes."},
        "Pense no que muda primeiro: o rio vira **lago**. Que peixes ganham e quais perdem?",
        [rec("ass123", "correta", "Plataforma Assaad"), rec("ag123", "analise", "Projeto Agatha"), rec("usina_hidro", "dica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Impactos de barragens na ictiofauna"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Alteração de hábitat: rio transformado em reservatório")],
        "**Objetivo:** identificar a causa imediata da mudança na comunidade de peixes após uma barragem.\n\n**O que facilita:** a construção da barragem é o evento mais evidente.\n\n**O que dificulta:** D cita um impacto real das hidrelétricas (gases de efeito estufa), mas que não explica a ictiofauna.\n\n**Dados do INEP:** H12 (avaliar impactos em ambientes naturais decorrentes de atividades sociais ou econômicas); fácil (nota 517).",
        "Compare fotos de um trecho de rio antes e depois de uma represa e liste com a turma o que muda: correnteza, profundidade, temperatura, oxigênio, rotas de migração.",
        "Escadas de peixes e outros mecanismos de transposição são exigidos em algumas usinas para manter a piracema, com resultados variados.",
        recp("ass123", "ag123", "usina_hidro"),
        fontes(123)),
    "124": mc(
        "Um carro freia numa pista seca com desaceleração constante de **5 m/s²**. O limite de velocidade passa de **60 km/h** para **50 km/h**.\n\nA pergunta: em quanto, aproximadamente, diminui a distância de frenagem até parar?",
        "Use Torricelli com velocidade final zero: **d = v²/(2a)** (velocidade em m/s).\n\n- 60 km/h ÷ 3,6 ≈ 16,7 m/s → d ≈ 16,7² ÷ 10 ≈ **27,8 m**.\n- 50 km/h ÷ 3,6 ≈ 13,9 m/s → d ≈ 13,9² ÷ 10 ≈ **19,3 m**.\n\nRedução: 27,8 − 19,3 ≈ **8,5 m**, mais próximo de **9 m**. Resposta **B**.",
        {"A": "≈ 1 m sai de usar a **diferença** de velocidades (10 km/h ≈ 2,8 m/s) na fórmula: 2,8² ÷ 10 ≈ 0,77 m. Mas a distância depende de v², e v₁² − v₂² não é (v₁ − v₂)² (conta conferida).",
         "C": "Não reproduzi a origem de 15 m. Como as distâncias são 27,8 m e 19,3 m, uma redução de 15 m deixaria só 12,8 m para frear a 50 km/h, o que exigiria desaceleração de cerca de 7,5 m/s².",
         "D": "19 m é a distância de frenagem **a 50 km/h**, não a redução (conferido: 19,3 m).",
         "E": "≈ 38 m (38,6) é a distância a 50 km/h calculada sem o fator 2 da fórmula (13,9² ÷ 5); não é a redução."},
        "A distância de frenagem cresce com o **quadrado** da velocidade. Calcule as duas distâncias e subtraia.",
        [rec("ass124", "correta", "Plataforma Assaad"), rec("ag124", "analise", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "MUV: distância de frenagem v²/(2a)"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Conversão de km/h para m/s")],
        "**Objetivo:** calcular e comparar distâncias de frenagem com Torricelli.\n\n**O que facilita:** desaceleração dada e constante.\n\n**O que dificulta:** converter km/h para m/s, calcular duas distâncias e não confundir a redução com uma delas (D). Conferi em Python: 27,78 − 19,29 = 8,49 m. A foi reproduzida (erro de usar Δv) e D e E também; C não. Uma das questões mais difíceis da prova.\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais que contribuam para diagnosticar ou solucionar problemas de ordem social, econômica ou ambiental); dificílima (nota 783).",
        "Peça que a turma faça uma tabela de distância de frenagem para 30, 40, 50, 60 e 80 km/h e note que dobrar a velocidade quadruplica a distância.",
        "Várias cidades brasileiras reduziram limites em avenidas para 50 km/h; estudos de segurança viária associam a medida a menos mortes no trânsito.",
        recp("ass124", "ag124"),
        fontes(124)),
    "125": mc(
        "\"Atenuação natural\" é a descontaminação passiva do solo por processos naturais: alguns **destroem** o contaminante, outros o **transferem** de lugar ou o **retêm**. Cinco propostas: I diluição; II adsorção; III dispersão; IV volatilização; V **biodegradação**.\n\nA pergunta: qual delas **destrói** os contaminantes?",
        "Separe os processos:\n- **Diluição** e **dispersão**: espalham o contaminante, que continua existindo.\n- **Adsorção**: prende o contaminante em partículas do solo (retenção).\n- **Volatilização**: o contaminante passa para o ar (transferência).\n- **Biodegradação**: microrganismos **transformam** o contaminante em substâncias mais simples (como CO₂ e água). É o único que o **destrói**.\n\nResposta **E** (V).",
        {"A": "Diluição só diminui a concentração; a quantidade total de contaminante continua lá.",
         "B": "Adsorção retém o contaminante no solo, sem destruí-lo.",
         "C": "Dispersão espalha o contaminante por uma área maior.",
         "D": "Volatilização transfere o contaminante do solo para o ar."},
        "Qual processo **transforma** a substância, em vez de só mudá-la de lugar?",
        [rec("ass125", "correta", "Plataforma Assaad"), rec("ag125", "analise", "Projeto Agatha"), rec("tm_biorrem", "dica", "Toda Matéria")],
        [cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Biodegradação na atenuação natural do solo"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Processos de transferência, retenção e destruição de contaminantes")],
        "**Objetivo:** distinguir processos que destroem contaminantes dos que apenas os transferem ou retêm.\n\n**O que facilita:** o próprio texto define as três categorias.\n\n**O que dificulta:** pouco; é preciso saber o significado de adsorção e volatilização.\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais); facílima (nota 504).",
        "Monte um quadro com os cinco processos em três colunas: destrói, transfere, retém.",
        "A CETESB lista a atenuação natural monitorada entre as medidas de intervenção em áreas contaminadas, sempre acompanhada de monitoramento.",
        recp("ass125", "ag125", "tm_biorrem", "cetesb_interv"),
        fontes(125)),
    "126": mc(
        "Um medicamento para emagrecer **inibe a lipase**, enzima que digere gorduras no intestino. Um pesquisador mediu, antes e depois do remédio (mesma dieta), a **gordura nas fezes** e os **triglicerídeos no sangue**. Cinco resultados possíveis aparecem em gráfico de barras.\n\nA pergunta: qual resultado representa o efeito esperado?",
        "Sem lipase funcionando, a gordura **não é digerida**:\n- ela **não é absorvida** e sai nas fezes → **gordura nas fezes aumenta**;\n- menos produtos da digestão chegam ao sangue → **triglicerídeos no sangue diminuem**.\n\nNo gráfico, só o resultado **1** mostra as duas coisas: a barra de gordura nas fezes \"depois\" é maior que a \"antes\" e a de triglicerídeos \"depois\" é menor que a \"antes\". Resposta **A**.",
        {"B": "No resultado 2 a gordura nas fezes **diminui** e os triglicerídeos **aumentam**: o oposto do efeito do remédio.",
         "C": "No resultado 3 a gordura nas fezes aumenta (certo), mas os triglicerídeos também **aumentam** (errado).",
         "D": "No resultado 4 a gordura nas fezes diminui e os triglicerídeos ficam iguais.",
         "E": "No resultado 5 a gordura nas fezes aumenta, mas os triglicerídeos não mudam; se a gordura não foi absorvida, deveria cair no sangue."},
        "Gordura não digerida = **mais** nas fezes e **menos** no sangue.",
        [rec("ass126", "correta", "Plataforma Assaad"), rec("ag126", "analise", "Projeto Agatha")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Digestão de lipídios pela lipase e absorção intestinal"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos gerais do metabolismo celular", "Inibição enzimática por medicamento")],
        "**Objetivo:** prever o efeito da inibição de uma enzima digestiva e ler gráfico de barras.\n\n**O que facilita:** o raciocínio é direto.\n\n**O que dificulta:** identificar as quatro barras de cada resultado pela legenda (hachuras diferentes).\n\n**Dados do INEP:** H15 (interpretar modelos e experimentos para explicar fenômenos ou processos biológicos); fácil (nota 594).",
        "Peça que a turma desenhe as barras esperadas antes de ver as alternativas e depois compare.",
        "Medicamentos inibidores de lipase (como o orlistate) ainda são vendidos; um efeito colateral conhecido é justamente a gordura nas fezes.",
        recp("ass126", "ag126"),
        fontes(126)),
    "127": mc(
        "Fones com **cancelamento ativo de ruído** têm um circuito que gera um sinal sonoro **igual ao ruído externo**, mas com **fase oposta**.\n\nA pergunta: que fenômeno físico reduz o ruído?",
        "Duas ondas que chegam ao mesmo ponto se **superpõem**: é a **interferência**. Se uma tem crista onde a outra tem vale (fase oposta, defasagem de 180°) e as amplitudes são iguais, elas se **anulam**: interferência **destrutiva**. É assim que o fone \"apaga\" o ruído. Resposta **D**.",
        {"A": "Difração é a onda contornar obstáculos; não anula som.",
         "B": "Reflexão é a onda voltar ao bater numa superfície; um fone que só bloqueia o som é isolamento passivo, não cancelamento ativo.",
         "C": "Refração é a mudança de velocidade ao trocar de meio.",
         "E": "Efeito Doppler é a mudança de frequência percebida quando fonte e observador se movem."},
        "Duas ondas iguais em **fase oposta** se somam e dão zero. Como se chama a superposição de ondas?",
        [rec("ass127", "correta", "Plataforma Assaad"), rec("info_interf", "dica", "InfoEscola")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Interferência destrutiva no cancelamento ativo de ruído")],
        "**Objetivo:** reconhecer interferência destrutiva.\n\n**O que facilita:** \"fase oposta\" é a pista direta.\n\n**O que dificulta:** quem não associa fase a interferência pode escolher reflexão (isolamento).\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios); difícil (nota 687). O tema também caiu na prova regular de 2020 (questão 111 do caderno azul).",
        "Use um simulador de ondas (ou duas molas) para mostrar dois pulsos opostos se cruzando e sumindo no encontro.",
        "Cancelamento ativo de ruído está em fones, carros e cabines de avião, reduzindo a fadiga causada por ruído constante.",
        recp("ass127", "info_interf"),
        fontes(127)),
    "128": mc(
        "Num chuveiro elétrico, a potência depende da **tensão** e da **resistência** escolhida na chave. O quadro mostra cinco modelos (resistências medidas a partir da extremidade esquerda):\n- A: 127 V; 5,0 Ω\n- B: 127 V; 3,2 Ω ou 6,2 Ω\n- C: 220 V; 8,0 Ω ou 17,3 Ω\n- D: 220 V; 10,0 Ω, 12,1 Ω ou 23,0 Ω\n- E: 220 V; 10,5 Ω ou 24,2 Ω\n\nA pergunta: qual chuveiro tem a **maior potência**?",
        "Com tensão fixa, **P = U²/R**: a potência é maior com a **menor resistência** e a **maior tensão**. Use a menor resistência de cada modelo:\n- A: 127² ÷ 5,0 ≈ 3 226 W\n- B: 127² ÷ 3,2 ≈ 5 040 W\n- C: 220² ÷ 8,0 = **6 050 W**\n- D: 220² ÷ 10,0 = 4 840 W\n- E: 220² ÷ 10,5 ≈ 4 610 W\n\nResposta **C**.",
        {"A": "Tensão menor (127 V) e resistência de 5,0 Ω: cerca de 3 226 W, a menor potência máxima do quadro.",
         "B": "Tem a menor resistência (3,2 Ω), mas em 127 V: 127² ÷ 3,2 ≈ 5 040 W, menos que C. Atrai quem olha só para a resistência.",
         "D": "Com 10,0 Ω em 220 V: 4 840 W. Escolher D pensando em \"mais resistências = mais potência\" é o erro de achar que P cresce com R.",
         "E": "Com 10,5 Ω em 220 V: cerca de 4 610 W. A maior resistência (24,2 Ω) daria a **menor** potência do modelo."},
        "Para tensão constante, **P = U²/R**: menor resistência, maior potência. Compare as tensões também.",
        [rec("ass128", "correta", "Plataforma Assaad"), rec("ag128", "B", "Projeto Agatha"), rec("gref_eletro07", "dica", "GREF/USP")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Potência de chuveiro P = U²/R"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Efeito Joule", "Aquecimento da água por resistência elétrica")],
        "**Objetivo:** comparar potências usando P = U²/R com tensões diferentes.\n\n**O que facilita:** a ideia de \"menor resistência, mais quente\".\n\n**O que dificulta:** combinar tensão e resistência; B tem a menor resistência, mas em 127 V. Conferi em Python as cinco potências máximas.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); difícil (nota 719).",
        "Abra (desligado!) um chuveiro antigo ou mostre a resistência: a posição \"inverno\" usa um trecho **menor** do fio. Discuta por que menor resistência aquece mais.",
        "O chuveiro elétrico é um dos maiores consumidores de energia das casas brasileiras; reduzir o tempo de banho ou usar aquecimento solar diminui a conta.",
        recp("ass128", "ag128", "gref_eletro07"),
        fontes(128)),
    "129": mc(
        "Num radar de rodovia (limite 80 km/h), o carro percorre os **50 cm** entre dois sensores em **20 ms**. Pela resolução do Contran, a tolerância é de **7 km/h** e a velocidade registrada é a **medida menos a tolerância**.\n\nA pergunta: qual a velocidade final registrada?",
        "**1. Velocidade medida:** v = 0,50 m ÷ 0,020 s = **25 m/s**.\n\n**2. Em km/h:** 25 × 3,6 = **90 km/h**.\n\n**3. Descontar a tolerância:** 90 − 7 = **83 km/h**. Resposta **C**.",
        {"A": "Não reproduzi um erro comum que leve a 38 km/h; 38 + 7 = 45 km/h corresponderia a 12,5 m/s, o que exigiria 40 ms entre os sensores, o dobro do tempo dado.",
         "B": "Não reproduzi a origem de 65 km/h; 65 + 7 = 72 km/h = 20 m/s exigiria 25 ms entre os sensores, e não 20 ms.",
         "D": "90 km/h é a velocidade **medida**; falta descontar a tolerância (conferido).",
         "E": "97 km/h = 90 + 7: **soma** a tolerância em vez de descontar (conferido)."},
        "Calcule v = d/t em m/s, multiplique por 3,6 e **desconte** os 7 km/h.",
        [rec("ass129", "correta", "Plataforma Assaad"), rec("ag129", "analise", "Projeto Agatha"), rec("dm_tolerancia", "dica", "Doutor Multas")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Grandezas fundamentais da mecânica: tempo, espaço, velocidade e aceleração", "Velocidade média medida por radar (d/t)"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Sistema Internacional de Unidades", "Conversões cm → m, ms → s e m/s → km/h")],
        "**Objetivo:** calcular velocidade com conversões de unidades e aplicar uma regra de tolerância.\n\n**O que facilita:** a divisão é simples (0,5 ÷ 0,02).\n\n**O que dificulta:** converter ms e cm corretamente e descontar (não somar) a tolerância. Conferi em Python: 25 m/s → 90 km/h → 83 km/h; D e E reproduzidas; A e B não.\n\n**Dados do INEP:** H18 (relacionar propriedades de produtos, sistemas ou procedimentos tecnológicos às finalidades a que se destinam); mediana (nota 635).",
        "Mostre a deliberação do Contran sobre tolerância e calcule com a turma em que velocidade medida o carro passa a ser multado numa via de 80 km/h.",
        "Radares fixos usam laços indutivos no asfalto, separados por poucos metros ou centímetros; o tempo entre eles dá a velocidade.",
        recp("ass129", "ag129", "dm_tolerancia", "contran_delib29"),
        fontes(129)),
    "130": mc(
        "O **tributilestanho (TBT)**, usado em tintas de barcos, é muito tóxico e **se acumula na cadeia alimentar**, afetando moluscos. O quadro traz cinco cadeias (mesma concentração no início):\n1. alga → **mexilhão** → estrela-do-mar → lagosta → peixe menor → peixe maior\n2. alga → microcrustáceo → anêmona → **caracol marinho** → caranguejo → ave\n3. alga → hidromedusa → **ostra** → estrela-do-mar → peixe → tubarão\n4. cianobactéria → larva de equinodermo → camarão → lagosta → **lula** → homem\n5. cianobactéria → protozoário → esponja → estrela-do-mar → peixe → **polvo**\n\nA pergunta: em qual cadeia o **molusco** terá maior concentração de TBT?",
        "Na **magnificação trófica**, a concentração aumenta a cada nível da cadeia. O molusco com mais TBT é o que está **mais no alto** da cadeia.\n\nPosições dos moluscos: mexilhão 2º nível (1); caracol 4º (2); ostra 3º (3); lula 5º (4); **polvo 6º, o último** (5). Resposta **E**.",
        {"A": "O mexilhão está no 2º nível (consumidor primário): é o molusco com **menos** acúmulo.",
         "B": "O caracol está no 4º nível; há moluscos mais acima em outras cadeias.",
         "C": "A ostra está no 3º nível.",
         "D": "A lula está no 5º nível, alto, mas abaixo do polvo da cadeia 5. Quem procura o \"maior predador\" pode olhar para o homem, que não é molusco."},
        "Ache o **molusco** de cada cadeia e veja **em que nível** ele está. Quanto mais alto, mais acúmulo.",
        [rec("ass130", "correta", "Plataforma Assaad"), rec("magnificacao", "dica"), rec("bioacumulacao", "analise")],
        [cl(BIO, "Ecologia e ciências ambientais", "A comunidade biológica: teia alimentar, sucessão e comunidade clímax", "Magnificação trófica do TBT em cadeias marinhas"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Tintas anti-incrustantes e poluição marinha")],
        "**Objetivo:** aplicar a magnificação trófica identificando o nível de cada molusco.\n\n**O que facilita:** as cadeias têm o mesmo tamanho (6 elos).\n\n**O que dificulta:** reconhecer quais animais são moluscos (mexilhão, caracol, ostra, lula, polvo) e onde estão.\n\n**Dados do INEP:** H10 (analisar perturbações ambientais, identificando fontes, transporte e destino dos poluentes); mediana (nota 656).",
        "Peça que a turma numere os níveis tróficos de cada cadeia e circule os moluscos; depois discuta por que o TBT afeta mais os de topo.",
        "O TBT foi proibido por convenção da Organização Marítima Internacional (2008), mas a reportagem citada na questão mostra que ainda é usado ilegalmente na costa brasileira.",
        recp("ass130", "magnificacao", "bioacumulacao"),
        fontes(130)),
}

salvar(PROVA, F)
