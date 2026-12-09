#!/usr/bin/env python3
"""ENEM 2016, aplicação regular, 1º dia (caderno 1, azul): fichas das questões 41 a 50
(41-45 Ciências Humanas; 46-50 Ciências da Natureza).

Resoluções publicadas registradas em r2016reg_D1_comum.py. Q43, Q44, Q45 e Q46 ficaram sem resolução
específica nas buscas: resolvidas por dois caminhos (regra 8). Contas da Q47 e da Q50 conferidas em Python.
"""
from base import cl, mc, salvar
from r2016reg_D1_comum import BIO, FIS, GEO, HIS, QUI, SOC, PROVA, fontes, inep, nota, recs, recsp

HC = "História: períodos e historiografia (complemento)"
SC = "Sociologia: conceitos e temas (complemento)"
GC = "Geografia: conceitos e população (complemento)"
PROD = "Características e transformações das estruturas produtivas"
DIV = "Diversidade cultural, conflitos e vida em sociedade"

F = {
    "41": mc(
        "Marshall Berman, *Tudo que é sólido desmancha no ar*: ser moderno é estar num ambiente que promete aventura, poder, alegria, crescimento e transformação, mas que ao mesmo tempo **ameaça destruir** tudo o que temos, sabemos e somos. A modernidade anula fronteiras e **une** a espécie humana, mas é uma unidade paradoxal, uma \"**unidade de desunidade**\".\n\nA pergunta: como o texto caracteriza a modernidade?",
        "O texto é todo feito de pares opostos: promete e ameaça; une e desune. A modernidade é uma **dinâmica social contraditória**. Resposta **A**.",
        {"B": "\"Harmônica\" contradiz a \"unidade de desunidade\".",
         "C": "Nada é estável: \"tudo que é sólido desmancha no ar\".",
         "D": "O texto não fala de decadência do sistema internacional.",
         "E": "A modernidade une, mas também desune; não é só homogeneizadora."},
        "Conte quantas vezes o texto diz uma coisa e logo depois o contrário. Que palavra resume isso?",
        recs(41),
        [cl(SOC, SC, "Teoria sociológica clássica", "Modernidade como experiência contraditória (Berman, a partir de Marx)"),
         cl(SOC, DIV, "Movimentos culturais no mundo ocidental e seus impactos na vida política e social", "Modernidade e modernismo")],
        "**Objetivo:** reconhecer a contradição como traço da modernidade.\n\n**O que facilita:** o paradoxo explícito no final. Foi das mais fáceis da prova, segundo os dados do INEP.\n\n**O que dificulta:** E pega quem lê só \"une a espécie humana\"."
        + nota(41) + inep(41),
        "Peça que a turma liste uma promessa e uma ameaça de uma tecnologia moderna (redes sociais, carro, celular), mostrando a contradição de Berman.",
        "O título do livro vem de uma frase do *Manifesto Comunista* (1848), de Marx e Engels, sobre a velocidade das mudanças no capitalismo.",
        recsp(41),
        fontes(41)),
    "42": mc(
        "Nicholas Carr, \"O Google está nos deixando estúpidos?\": não penso mais como antes; ao ler, minha atenção divaga depois de duas ou três páginas. Passo muito tempo on-line. A internet foi uma dádiva: pesquisas que levavam dias agora levam minutos. Mas, como disse McLuhan, a mídia molda o pensamento, e a net parece **pulverizar minha capacidade de concentração e contemplação**.\n\nA pergunta: que paradoxo o autor ressalta em relação à internet?",
        "A internet dá acesso a **muita informação** (vantagem), mas faz o autor ler de modo **superficial**, sem concentração (desvantagem). O paradoxo é **associar uma experiência superficial à abundância de informações**. Resposta **A**.",
        {"B": "A capacidade de concentração é afetada pelo **uso** da rede, não por uma desorganização dela.",
         "C": "A aceleração aparece, mas o paradoxo central é entre quantidade de informação e profundidade de leitura.",
         "D": "O autor diz o contrário: a mídia **não** é um canal passivo; ela molda o pensamento.",
         "E": "Não há comparação com tecnologia analógica."},
        "O que a internet dá ao autor? E o que ela tira dele?",
        recs(42),
        [cl(SOC, SC, "Ciência, tecnologia e sociedade", "Internet, atenção e leitura superficial"),
         cl(SOC, SC, "Indústria cultural e meios de comunicação", "McLuhan: o meio molda o pensamento")],
        "**Objetivo:** identificar o paradoxo de um argumento.\n\n**O que facilita:** o texto apresenta claramente o lado bom e o lado ruim.\n\n**O que dificulta:** D usa a palavra \"passividade\", que aparece no texto em sentido negado."
        + nota(42) + inep(42),
        "Faça um teste: a turma lê o mesmo texto impresso e na tela com notificações ligadas; depois compare o que cada grupo lembrou.",
        "Escolas e países vêm restringindo o celular em sala; no Brasil, uma lei de 2025 proibiu o uso de celulares nas escolas, com exceções pedagógicas.",
        recsp(42),
        fontes(42)),
    "43": mc(
        "Página da revista *A Illustração Brazileira* (1909), \"O café do Brazil em Paris\": desenho de parisienses do povo tomando café numa banca de rua com a placa \"Café du Brésil\". Legenda: cena \"franco-brasileira\": francesa pelo local e pelas pessoas; brasileira pelo que se bebe, café do Brasil, \"o melhor de todos os cafés\".\n\nA pergunta: a página revela que papel do Brasil na economia mundial?",
        "No início do século XX o Brasil era o maior exportador de café do mundo: produzia um **produto agrícola** e o vendia para a Europa e os EUA, que o consumiam. O país era **fornecedor de produtos agrícolas** (divisão internacional do trabalho). Resposta **D**.",
        {"A": "O Brasil exportava mercadorias, não serviços.",
         "B": "A indústria brasileira ainda era incipiente; o café é produto agrícola.",
         "C": "O Brasil importava, sim, padrões franceses (a *Belle Époque*), mas a página mostra o café brasileiro em Paris, isto é, o papel do país como exportador.",
         "E": "Quem formava padrões de consumo era a Europa; o Brasil seguia a moda francesa."},
        "O que os franceses do desenho estão consumindo? De onde vem esse produto?",
        recs(43),
        [cl(HIS, PROD, "Economia agro-exportadora brasileira", "Café e a inserção do Brasil na economia mundial"),
         cl(HIS, HC, "Brasil República (1889-1930)", "República do café e divisão internacional do trabalho")],
        "**Objetivo:** reconhecer o papel agroexportador do Brasil na Primeira República.\n\n**O que facilita:** o título \"O café do Brazil em Paris\".\n\n**O que dificulta:** C pode atrair quem pensa na influência cultural francesa sobre o Brasil."
        + nota(43, "pela imagem: parisienses consomem café brasileiro, logo o Brasil aparece como exportador de produto agrícola",
               "pelo contexto: em 1909 o café era o principal produto de exportação do Brasil e a indústria nacional era pequena, o que exclui B; A, C e E não correspondem ao que a página mostra")
        + inep(43),
        "Mostre um gráfico da participação do café nas exportações brasileiras entre 1890 e 1930 e discuta a dependência de um só produto.",
        "O Brasil continua sendo o maior produtor e exportador de café do mundo, e ainda exporta mais grão cru do que café industrializado.",
        recsp(43),
        fontes(43)),
    "44": mc(
        "Barcinski (Folha de S.Paulo, 2012): numa entrevista, o músico Renato Teixeira disse que não há diferença entre a música sertaneja antiga e a atual: \"A música caipira sempre foi a mesma. É uma música que espelha a vida do homem no campo [...]. O que mudou não foi a música, mas a vida no campo.\" A caipira de raiz exalava solidão e distância do país moderno; hoje o interior é conectado, globalizado e rico.\n\nA pergunta: que aspecto socioeconômico do campo atual o texto ressalta?",
        "O campo de hoje não é só lavoura e isolamento: tem internet, comércio, serviços, turismo, agroindústria, eventos (como as festas de rodeio). Essas atividades não agrícolas no meio rural são as **novas ruralidades**. Resposta **B**: **expansão de atividades das novas ruralidades**.",
        {"A": "Produção extensiva (pouca técnica, muita terra) não combina com um interior \"conectado e rico\".",
         "C": "Trabalho compulsório (análogo à escravidão) existe, mas não é o que o texto descreve.",
         "D": "O texto não fala de política agrícola.",
         "E": "Cooperativas não são mencionadas."},
        "Como o texto descreve o interior de hoje? Que atividades cabem num interior \"conectado, globalizado e rico\"?",
        recs(44),
        [cl(GEO, PROD, "Produção e transformação dos espaços agrários", "Novas ruralidades e modernização do campo"),
         cl(SOC, SC, "Cultura, identidade e alteridade", "Música caipira e sertaneja como reflexo da vida no campo")],
        "**Objetivo:** relacionar uma mudança cultural a transformações socioeconômicas do campo.\n\n**O que facilita:** a descrição \"conectado, globalizado e rico\".\n\n**O que dificulta:** o termo \"novas ruralidades\" pode ser desconhecido."
        + nota(44, "pelo texto: o interior \"conectado, globalizado e rico\" indica atividades modernas e diversificadas no campo, que é o sentido de novas ruralidades",
               "eliminação: A e C descrevem um campo atrasado, oposto ao do texto; D e E não são mencionados; sobra B")
        + inep(44),
        "Compare com a turma uma moda de viola antiga e um sucesso sertanejo atual: de que lugar e de que vida cada letra fala?",
        "O sertanejo é hoje um dos gêneros mais ouvidos nas plataformas de streaming no Brasil, ligado à cultura do agronegócio.",
        recsp(44),
        fontes(44)),
    "45": mc(
        "Gráfico \"Taxa de fecundidade total\" (IBGE e OCDE), 1970 a 2010: o Brasil cai de 5,8 para 1,9 filho por mulher (4,4 em 1980; 2,9 em 1990; 2,4 em 2000); China, Coreia do Sul, Portugal, EUA e Japão também caem e ficam perto ou abaixo de 2. Título: \"O número de filhos por casal diminui rapidamente. Para a maioria dos economistas, isso é um alerta para o futuro.\"\n\nA pergunta: que consequência socioeconômica isso traz para esses países?",
        "Com menos nascimentos, nas décadas seguintes haverá **menos jovens entrando no mercado de trabalho**, enquanto a população envelhece. A consequência é a diminuição da **oferta de mão de obra nacional**. Resposta **A**.",
        {"B": "A expectativa de vida continua subindo; a queda da fecundidade não a reduz.",
         "C": "Com mais idosos, a **demanda** por saúde aumenta; não há relação direta com a oferta de serviços.",
         "D": "A despesa previdenciária **aumenta**, com mais aposentados e menos contribuintes.",
         "E": "Países com pouca mão de obra tendem a **atrair** imigrantes."},
        "Se nascem menos crianças hoje, quantos trabalhadores jovens haverá daqui a 20 anos?",
        recs(45),
        [cl(GEO, GC, "População e demografia", "Queda da fecundidade e transição demográfica"),
         cl(SOC, PROD, "A industrialização brasileira, a urbanização e as transformações sociais e trabalhistas", "Envelhecimento populacional e mercado de trabalho")],
        "**Objetivo:** relacionar dinâmica demográfica a efeitos econômicos.\n\n**O que facilita:** o gráfico mostra a queda com clareza.\n\n**O que dificulta:** D atrai quem não percebe que a despesa previdenciária **aumenta**."
        + nota(45, "pela lógica demográfica: menos nascimentos hoje significam menos pessoas em idade de trabalhar no futuro",
               "eliminação: B contraria o aumento da longevidade; D e E vão no sentido oposto (gasto previdenciário e imigração aumentam); C não decorre do gráfico; sobra A")
        + inep(45),
        "Monte com a turma pirâmides etárias do Brasil em 1970 e 2020 (IBGE) e discuta como o formato mudou.",
        "O Censo 2022 do IBGE mostrou a fecundidade brasileira abaixo de 2 filhos por mulher e o envelhecimento acelerado da população.",
        recsp(45),
        fontes(45)),
    "46": mc(
        "O spray de pimenta contém oleorresina de *Capsicum*, cujo princípio ativo é a **capsaicina**, e um solvente (um álcool como etanol ou isopropanol). Em contato com olhos, pele ou vias respiratórias, a capsaicina causa inflamação, dor, ardor e cegueira temporária.\n\nA pergunta: por que lavar a região atingida só com água é ineficaz?",
        "A capsaicina é uma molécula oleosa, de cadeia longa e pouco polar; a água é muito polar. \"Semelhante dissolve semelhante\": a **solubilidade da capsaicina em água é muito baixa**, então a água escorre sem levá-la embora. Resposta **B**.",
        {"A": "Misturar etanol e água libera um pouco de calor, mas isso não explica a ineficácia da lavagem; o problema é que a água não dissolve a capsaicina.",
         "C": "A água não penetra facilmente na pele; e, se penetrasse, isso não impediria a remoção.",
         "D": "O óleo **não** se solubiliza em água; se se solubilizasse, a lavagem funcionaria.",
         "E": "A ardência não faz a água evaporar rapidamente."},
        "A capsaicina vem de um óleo. Óleo e água se misturam?",
        recs(46),
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Capsaicina: baixa solubilidade em água"),
         cl(QUI, "Água", "Solubilidade", "Semelhante dissolve semelhante")],
        "**Objetivo:** aplicar a regra \"semelhante dissolve semelhante\".\n\n**O que facilita:** a palavra \"oleorresina\".\n\n**O que dificulta:** D usa a palavra \"solubilização\" e pode atrair quem lê rápido."
        + nota(46, "pela polaridade: a capsaicina é oleosa (apolar na maior parte da molécula) e a água é polar, logo a água dissolve muito pouca capsaicina",
               "pela experiência: ardor de pimenta na boca não passa com água, mas melhora com leite ou alimentos gordurosos, que dissolvem a capsaicina")
        + inep(46),
        "Faça o teste clássico: óleo com corante em água e em álcool; discuta por que um solvente remove melhor que outro.",
        "O spray de pimenta é usado por forças de segurança em manifestações; sua regulamentação e uso são alvo de debate público.",
        recsp(46),
        fontes(46)),
    "47": mc(
        "Itaipu: 20 unidades geradoras, **14 000 MW** de potência instalada no total, queda de **118,4 m** e vazão de **690 m³/s por unidade**. A potência teórica depende da altura da queda, da gravidade (10 m/s²) e da densidade da água (1 000 kg/m³). A diferença entre a potência teórica e a instalada é a potência não aproveitada.\n\nA pergunta: qual é a potência não aproveitada **em cada unidade**, em MW?",
        "**1) Potência teórica por unidade:** a cada segundo caem 690 m³ = 690 000 kg de água por 118,4 m. P = (m/t)·g·h = 690 000 × 10 × 118,4 = 816 960 000 W = **816,96 MW**.\n\n**2) Potência instalada por unidade:** 14 000 MW ÷ 20 = **700 MW**.\n\n**3) Não aproveitada:** 816,96 − 700 = **116,96 MW**. Resposta **C**.",
        {"A": "Zero significaria que a usina aproveita 100% da energia, o que não acontece; e a conta dá 116,96 MW.",
         "B": "Conferimos as trocas de unidade mais comuns e nenhuma dá 1,18 MW; o valor é cerca de 100 vezes menor que o resultado correto (116,96 ÷ 1,18 ≈ 99), mas não identificamos que erro o produziria.",
         "D": "816,96 MW é a potência **teórica** de cada unidade; falta subtrair os 700 MW instalados.",
         "E": "13 183,04 = 14 000 − 816,96: subtrai a potência teórica de **uma** unidade da potência instalada **total** da usina, misturando escalas."},
        "Calcule primeiro quanta energia a água de UMA unidade libera por segundo (m·g·h). Depois divida os 14 000 MW pelas 20 unidades.",
        recs(47),
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Potência hidráulica: P = (m/t)·g·h"),
         cl(FIS, "Energia, trabalho e potência", "Trabalho da força gravitacional e energia potencial gravitacional", "Rendimento de usina hidrelétrica")],
        "**Objetivo:** calcular potência a partir de vazão e altura de queda.\n\n**O que facilita:** todos os dados estão no texto.\n\n**O que dificulta:** misturar valores por unidade e totais. Quem calcula a potência teórica por unidade (816,96) e a subtrai da instalada total (14 000) cai em **E**; quem esquece de subtrair cai em **D**."
        + nota(47) + inep(47),
        "Peça que a turma calcule a eficiência de cada unidade (700/816,96 ≈ 86%) e discuta para onde vai a energia \"perdida\" (atrito, turbulência, aquecimento).",
        "Itaipu bateu o recorde mundial de geração anual em 2016, com mais de 103 milhões de MWh.",
        recsp(47),
        fontes(47)),
    "48": mc(
        "Figura 1: fezes de cachorro recolhidas em sacolas plásticas e jogadas no lixo comum, onde se degradam gerando produtos prejudiciais (o desenho mostra fumaça saindo de uma pilha de sacolas). Figura 2: Projeto Park Spark (Cambridge, EUA): as fezes vão em sacolas biodegradáveis para um **biodigestor** no parque, e os produtos alimentam um **poste de luz** do próprio parque.\n\nA pergunta: qual é a inovação do projeto?",
        "No biodigestor, bactérias decompõem as fezes **sem oxigênio** (decomposição anaeróbica) e produzem **biogás**, rico em **metano**. Esse gás é queimado para acender a lâmpada. Assim, em vez de escapar para o ar (o metano é um potente gás de efeito estufa), ele vira energia. Resposta **A**: **queima de gás metano**.",
        {"B": "O biodigestor não armazena CO₂; ele produz metano (e o CO₂ sai na queima).",
         "C": "Biodigestores funcionam **sem** oxigênio: a decomposição é anaeróbica.",
         "D": "O projeto usa biogás, que não é combustível fóssil.",
         "E": "Fixar carbono em moléculas orgânicas é o que fazem plantas na fotossíntese, não o biodigestor."},
        "O que sai de um biodigestor e pode acender um poste de luz?",
        recs(48),
        [cl(QUI, "Energias Químicas no Cotidiano", "Biomassa", "Biogás de biodigestor: metano a partir de fezes"),
         cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Decomposição anaeróbica e aproveitamento energético de resíduos")],
        "**Objetivo:** reconhecer o funcionamento de um biodigestor.\n\n**O que facilita:** o desenho do poste ligado ao biodigestor.\n\n**O que dificulta:** C atrai quem não sabe que a decomposição no biodigestor é anaeróbica."
        + nota(48) + inep(48),
        "Monte com a turma um biodigestor caseiro com garrafa PET e esterco e observe a formação de gás num balão.",
        "Usinas de biogás em aterros sanitários e em fazendas de suínos já geram eletricidade em várias cidades brasileiras.",
        recsp(48),
        fontes(48)),
    "49": mc(
        "Uma ambulância em movimento retilíneo uniforme se **aproxima** de um observador parado e depois passa por ele. A sirene emite frequência constante fA. O desenho mostra as frentes de onda mais juntas à frente da ambulância. O observador registra a frequência fo(t) que ouve antes e depois da passagem.\n\nAlternativas (gráficos): A) oscilação em torno de fA; B) pico acima de fA e volta a fA; C) começa abaixo de fA e sobe para acima; D) começa **acima** de fA e cai para **abaixo** de fA; E) reta constante acima de fA.",
        "É o **efeito Doppler**. Enquanto a ambulância se aproxima, as frentes de onda chegam mais juntas: o observador ouve frequência **maior** que fA (constante, porque a velocidade é constante). Quando ela passa e se afasta, ouve frequência **menor** que fA. Na passagem a frequência cai rapidamente. Gráfico: alto e constante, queda, baixo e constante. Resposta **D**.",
        {"A": "A frequência não oscila; a velocidade da ambulância é constante.",
         "B": "Depois da passagem a frequência fica **abaixo** de fA, não volta a fA.",
         "C": "É o inverso: aproximação dá frequência maior, não menor.",
         "E": "A frequência muda quando a ambulância passa e começa a se afastar."},
        "Lembre do som de um carro de corrida passando: ele fica mais agudo ou mais grave depois que passa por você?",
        recs(49),
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Efeito Doppler: fonte em aproximação e afastamento"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Frequência percebida x frequência emitida")],
        "**Objetivo:** traduzir o efeito Doppler num gráfico.\n\n**O que facilita:** a experiência cotidiana com sirenes.\n\n**O que dificulta:** B atrai quem pensa que a frequência só muda **perto** do observador e depois volta ao normal; C atrai quem inverte aproximação e afastamento."
        + nota(49) + inep(49),
        "Grave com o celular o som de um carro passando em frente à escola e veja o espectro em um aplicativo gratuito de análise de frequência.",
        "Radares de velocidade e exames de ultrassom com Doppler usam o mesmo princípio para medir velocidades de carros e do sangue.",
        recsp(49),
        fontes(49)),
    "50": mc(
        "Trimerização do acetileno: 3 C₂H₂(g) → C₆H₆(l). Dados de combustão: I) C₂H₂ + 5/2 O₂ → 2 CO₂ + H₂O, ΔH = −310 kcal/mol; II) C₆H₆ + 15/2 O₂ → 6 CO₂ + 3 H₂O, ΔH = −780 kcal/mol.\n\nA pergunta: qual é o ΔH da trimerização, em kcal, para formar 1 mol de benzeno?",
        "**Lei de Hess:** monte a reação pedida somando as reações dadas.\n\n1) Precisamos de **3 C₂H₂** nos reagentes: multiplique I por 3 → ΔH = 3 × (−310) = −930 kcal.\n\n2) Precisamos de **C₆H₆** nos produtos: **inverta** II → ΔH = +780 kcal.\n\n3) Somando, CO₂, H₂O e O₂ se cancelam: 3 C₂H₂ → C₆H₆, ΔH = −930 + 780 = **−150 kcal**. Resposta **B**.",
        {"A": "−1 090 = −310 + (−780): soma as duas combustões sem multiplicar I por 3 e sem inverter II.",
         "C": "Não achamos erro comum que dê −50; o valor tem o sinal certo, mas não sai de nenhuma combinação simples de −310 e −780 que conferimos.",
         "D": "Conferimos: trocar o sinal do resultado daria +150, não +157; não identificamos a origem exata de +157. O sinal positivo, de qualquer forma, indicaria reação endotérmica, o que não é o caso.",
         "E": "+470 = −310 + 780: inverte II corretamente, mas esquece de multiplicar I por 3."},
        "Quantas moléculas de acetileno formam um benzeno? Então quantas vezes a reação I deve ser usada?",
        recs(50),
        [cl(QUI, "Transformações Químicas e Energia", "Lei de Hess", "Trimerização do acetileno a benzeno"),
         cl(QUI, "Transformações Químicas e Energia", "Equações termoquímicas", "Entalpia de combustão")],
        "**Objetivo:** aplicar a lei de Hess.\n\n**O que facilita:** só duas equações.\n\n**O que dificulta:** lembrar de multiplicar por 3 e de inverter o sinal. Quem esquece só o ×3 cai em **E** (+470); quem esquece as duas coisas cai em **A** (−1 090)."
        + nota(50) + inep(50),
        "Peça que a turma escreva as equações em tiras de papel e as \"some\" fisicamente, riscando o que aparece dos dois lados.",
        "O benzeno é cancerígeno, e sua exposição ocupacional é controlada por normas trabalhistas específicas no Brasil.",
        recsp(50),
        fontes(50)),
}

salvar(PROVA, F)
