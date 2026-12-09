#!/usr/bin/env python3
"""ENEM 2017, aplicação regular, 2º dia (caderno 7, azul): fichas das questões 131 a 140.

Resoluções publicadas de cada questão vistas em buscas (WebSearch, dez. 2026); a resposta foi refeita antes de gravar.
"""
from base import cl, mc, recp, salvar
from r2017reg_D2_comum import BIO, FIS, MAT, QUI, PROVA, DESC_IDX, fontes, inep, FONTE, recs_pub, chaves, desc, ass, link

# Resoluções publicadas vistas nas buscas (WebSearch, dez. 2026; endereços copiados dos resultados)
desc(131, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-motorista-que-atende-uma-chamada-de-celular-e-levado-desatencao-aumentando-possibilidade/")
link(131, "ag131", "ENEM 2017: motorista ao celular e distância de frenagem (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica/15-enem-2017-um-motorista-que-atende-a-uma-chamada-de-celular-e-levado-a-desatencao-aumentando-a-possibilidade-de.php")
desc(132, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/uma-das-estrategias-para-conservacao-de-alimentos-e-o-salgamento-adicao-de-cloreto-de-sodio-nacl/")
ass(132, "https://plataformaassaad.com.br/questao-132-caderno-azul-do-enem-2017-dia-2/")
link(132, "ag132", "ENEM 2017: salgamento e osmose (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/agua-e-sais-minerais/03-enem-2017-uma-das-estrategias-para-conservacao-de-alimentos-e-o-salgamento-adicao-de-cloreto-de-sodio-na-cl.php")
desc(133, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/para-demonstrar-o-processo-de-transformacao-de-energia-mecanica-em-eletrica-um-estudante-constroi/")
ass(133, "https://plataformaassaad.com.br/questao-133-caderno-azul-do-enem-2017-dia-2/")
link(133, "ag133", "ENEM 2017: gerador caseiro e número de espiras (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletromagnetismo/05-enem-2017-para-demonstrar-o-processo-de-transformacao-de-energia-mecanica-em-eletrica-um-estudante-constroi-um.php")
desc(134, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/ozonolise-reacao-utilizada-na-industria-madeireira-para-producao-de-papel-e-tambem-utilizada-e/")
link(134, "ag134", "ENEM 2017: ozonólise de alceno (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/reacoes-organicas/04-enem-2017-a-ozonolise-reacao-utilizada-na-industria-madeireira-para-a-producao-de-papel-e.php")
desc(135, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/terapia-celular-tem-sido-amplamente-divulgada-como-revolucionaria-por-permitir-regeneracao-de-t/")
link(135, "pz135", "ENEM 2017: terapia celular e transfusão de sangue (Profez)",
     "https://profez.com.br/questoes-enem/2017/biologia/a-terapia-celular-tem-sido-amplamente-divulgada-como-revolucionaria-por-permitir-a-regeneracao-de-tecidos")
desc(136, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-emprestimo-foi-feito-taxa-mensal-de-usando-juros-compostos-em-oito-parcelas-fixas-e-iguais/")
desc(137, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/para-realizar-viagem-dos-sonhos-uma-pessoa-precisava-fazer-um-emprestimo-no-valor-de-r-500000/")
desc(138, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/raios-de-luz-solar-estao-atingindo-superficie-de-um-lago-formando-um-angulo-x-com-sua-superficie/")
desc(139, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/os-congestionamentos-de-transito-constituem-um-problema-que-aflige-todos-os-dias-milhares-de-motor/")
link(139, "ag139", "ENEM 2017: gráfico de velocidade num congestionamento (Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/cinematica-3/07-enem-2017-os-congestionamentos-de-transito-constituem-um-problema-que-aflige-todos-os-dias-milhares-de.php")
desc(140, "https://descomplica.com.br/gabarito-enem/questoes/2017/segundo-dia/um-garcom-precisa-escolher-uma-bandeja-de-base-retangular-para-servir-quatro-tacas-de-espumante-que/")
ass(140, "https://plataformaassaad.com.br/questao-140-caderno-azul-do-enem-2017-dia-2/")



F = {
    "131": mc(
        "Dois motoristas aceleram a **1,00 m/s²**. Numa emergência, freiam com desaceleração de **5,00 m/s²**. O **atento** começa a frear a **14,0 m/s**; o **desatento** (no celular) leva **1,00 s a mais** para começar a frear, e continua acelerando nesse segundo.\n\nA pergunta: quantos metros o desatento percorre **a mais** até parar?",
        "**Atento:** freia de 14 m/s até 0. Pela equação de Torricelli (v² = v₀² − 2·a·d): d = 14²/(2·5) = **19,6 m**.\n\n**Desatento:**\n1. No segundo a mais, continua acelerando: d = 14·1 + ½·1·1² = **14,5 m**, e chega a v = 14 + 1·1 = **15 m/s**.\n2. Freia de 15 m/s: d = 15²/(2·5) = **22,5 m**.\n3. Total desde o instante em que o atento freia: 14,5 + 22,5 = **37,0 m**.\n\nDiferença: 37,0 − 19,6 = **17,4 m**. Resposta **E**.\n\nConferência: o extra = 14,5 m (segundo de atraso) + 2,9 m (frenagem mais longa, de 22,5 − 19,6).",
        {"A": "2,90 m é só a diferença das **frenagens** (22,5 − 19,6); esquece os 14,5 m percorridos no segundo de atraso.",
         "B": "14,0 m = 14 m/s × 1 s: considera o segundo de atraso com velocidade constante e esquece que a frenagem também fica mais longa.",
         "C": "14,5 m é só a distância do segundo de atraso (com aceleração); falta a frenagem mais longa (2,9 m).",
         "D": "15,0 m é o valor numérico da velocidade do desatento ao começar a frear (15 m/s), ou 15 m/s × 1 s; não é a distância extra."},
        "Separe em duas partes: o **segundo de atraso** (ainda acelerando) e a **frenagem** a partir de uma velocidade maior.",
        recs_pub(131),
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "MUV: tempo de reação e distância de frenagem"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Equação de Torricelli")],
        "**Objetivo:** calcular distâncias no MUV com tempo de reação.\n\n**O que facilita:** números escolhidos para dar contas exatas.\n\n**O que dificulta:** lembrar que o desatento **continua acelerando** e que, por isso, também freia de uma velocidade maior. Todos os valores conferidos em Python.\n\n" + FONTE + "\n\n" + inep(131),
        "Meça o tempo de reação dos alunos com o teste da régua que cai (atento × respondendo uma mensagem) e recalcule a distância extra.",
        "O Código de Trânsito Brasileiro trata o uso do celular ao volante como infração gravíssima quando o motorista manuseia o aparelho.",
        recp(*chaves(131), "obj17"),
        fontes(131, DESC_IDX)),
    "132": mc(
        "O **salgamento** (adição de NaCl) foi usado por tropeiros e sertanejos para conservar carnes.\n\nA pergunta: o que acontece com as células dos alimentos salgados?",
        "O sal deixa o meio **fora** das células muito mais concentrado (**hipertônico**) que o interior. Pela **osmose**, a água atravessa a membrana do lado menos concentrado para o mais concentrado: **sai das células**.\n\nSem água disponível, as células do alimento e também os **microrganismos** que tentariam se instalar nele ficam desidratados e não se multiplicam: o alimento se conserva. Resposta **E**.",
        {"A": "O interior das células perde água, então a concentração de solutos lá dentro **aumenta**, não diminui.",
         "B": "O efeito principal não é destruir a membrana; é a saída de água por osmose.",
         "C": "As propriedades da membrana (semipermeável) continuam as mesmas; é a diferença de concentração que causa o efeito.",
         "D": "Íons não atravessam livremente a membrana (que é seletiva); é a **água** que se move."},
        "Meio muito salgado = **hipertônico**. Por osmose, a água vai para onde há **mais soluto**.",
        recs_pub(132),
        [cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Osmose em meio hipertônico"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Conservação por salgamento")],
        "**Objetivo:** explicar a conservação pelo sal através da osmose.\n\n**O que facilita:** tema cotidiano (charque, carne de sol, bacalhau).\n\n**O que dificulta:** B, C e D parecem plausíveis para quem não lembra que a membrana continua íntegra e seletiva.\n\n" + FONTE + "\n\n" + inep(132),
        "Coloque sal sobre fatias de pepino e observe a água que sai depois de 15 minutos.",
        "Charque, carne de sol e bacalhau são exemplos de alimentos conservados com sal; o excesso de sódio na dieta, por outro lado, é um fator de risco para hipertensão.",
        recp(*chaves(132), "obj17"),
        fontes(132, DESC_IDX)),
    "133": mc(
        "Um gerador caseiro tem **N espiras** de fio de cobre de diâmetro **D** e área **A**, girando com frequência **f** num campo magnético **B**. Ele produz tensão máxima **V** e corrente de curto-circuito **i**.\n\nA pergunta: o que dobrar para **dobrar V** mantendo **i** constante?",
        "Pela lei de Faraday, a tensão máxima de uma bobina girando é **V = N·B·A·ω** (com ω = 2πf): proporcional a N, B, A e f.\n\nA corrente de curto é i = V/R, onde R é a resistência do fio, proporcional ao **comprimento** do fio e inversamente à área da seção (que depende de D).\n\n- Dobrar **N**: V dobra e o fio fica com o **dobro do comprimento**, então R dobra: i = 2V/2R = **i**. ✔\n- Dobrar f ou B: V dobra, R não muda: i dobra.\n\nResposta **A**.",
        {"B": "Dobrar a frequência dobra V, mas a resistência do fio não muda: a corrente de curto também **dobra**.",
         "C": "Dobrar o campo dobra V com a mesma resistência: a corrente **dobra**.",
         "D": "Dobrar a área dobra V, mas o comprimento de cada espira cresce só √2 vezes (o perímetro), então R cresce √2 vezes e a corrente aumenta (cerca de 1,4 vez).",
         "E": "O diâmetro do fio não altera V; ele aumenta a seção, o que reduz R a 1/4: a corrente fica **4 vezes maior**."},
        "Escreva V = N·B·A·ω e i = V/R. Procure a mudança que dobra V **e também** dobra R.",
        recs_pub(133),
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Campo magnético", "Indução eletromagnética em gerador"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Resistência proporcional ao comprimento do fio")],
        "**Objetivo:** combinar a lei de Faraday com a segunda lei de Ohm.\n\n**O que facilita:** todas as grandezas estão listadas no enunciado.\n\n**O que dificulta:** perceber que mais espiras significam mais fio (e mais resistência), e analisar o efeito do diâmetro e da área.\n\n" + FONTE + "\n\n" + inep(133),
        "Monte um gerador com ímã de alto-falante, fio esmaltado e um LED; compare 50 e 100 voltas de fio.",
        "Geradores de hidrelétricas e de turbinas eólicas funcionam pelo mesmo princípio de indução, com bobinas e ímãs (ou eletroímãs) em rotação.",
        recp(*chaves(133), "obj17"),
        fontes(133, DESC_IDX)),
    "134": mc(
        "Na **ozonólise** (O₃, H₂O, Zn), a ligação dupla C=C de um alceno é quebrada e cada carbono da dupla vira um **C=O**: carbono da dupla com **dois** grupos carbônicos dá **cetona**; com um grupo e um H (ou dois H) dá **aldeído**. Exemplo: but-1-eno → propanal + metanal.\n\nA pergunta: quais os produtos da ozonólise do **1-fenil-2-metilprop-1-eno**?",
        "Estrutura: Ph–CH=C(CH₃)₂ (o fenil no C1, dois metilas no C2).\n\nQuebrando a dupla:\n- C1 (com o fenil e um H) → Ph–CHO: **benzaldeído** (aldeído);\n- C2 (com dois CH₃) → (CH₃)₂C=O: **propanona** (cetona, a acetona).\n\nConferência pela contagem de carbonos: o composto tem 10 C (6 do anel + 4 da cadeia); benzaldeído (7 C) + propanona (3 C) = 10 C. Resposta **A**.",
        {"B": "Propanal (CH₃CH₂CHO) exigiria uma cadeia linear de 3 C ligada ao carbono da dupla; o C2 tem **dois metilas**, que geram uma cetona.",
         "C": "2-fenil-etanal e metanal sairiam de uma dupla **terminal** (CH=CH₂) com um CH₂ entre o anel e a dupla; não é a estrutura dada.",
         "D": "O benzeno não se forma: o anel continua ligado ao carbono que vira o grupo –CHO.",
         "E": "Etanal tem só 2 C; o fragmento do C2 tem 3 C (o C2 e os dois metilas)."},
        "Corte a dupla e coloque um **=O** em cada carbono. Conte quantos grupos carbônicos cada um tem: dois → cetona; um → aldeído.",
        recs_pub(134),
        [cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de Hidrocarbonetos", "Ozonólise de alcenos"),
         cl(QUI, "Compostos de Carbono", "Principais funções orgânicas", "Aldeídos e cetonas")],
        "**Objetivo:** prever os produtos de uma ozonólise a partir do nome do alceno.\n\n**O que facilita:** o texto explica a regra e dá um exemplo.\n\n**O que dificulta:** montar a estrutura a partir do nome e reconhecer a propanona.\n\n" + FONTE + "\n\n" + inep(134),
        "Dê três alcenos e peça os produtos da ozonólise; depois faça o caminho inverso (dados os produtos, qual o alceno?).",
        "O benzaldeído é o principal responsável pelo aroma de amêndoa amarga e é usado como aromatizante; a propanona é o solvente de muitos removedores de esmalte.",
        recp(*chaves(134), "obj17"),
        fontes(134, DESC_IDX)),
    "135": mc(
        "A **terapia celular** é apresentada como revolucionária por regenerar tecidos com células novas. Mas o texto diz que introduzir novas células num tecido para tratar doenças **já era rotina** nos hospitais.\n\nA pergunta: que técnica é essa?",
        "Na **transfusão de sangue**, o paciente recebe **células** de outra pessoa (hemácias, plaquetas, leucócitos) que passam a funcionar no seu sangue, que é um **tecido**. É exatamente \"introduzir novas células em um tecido\", feito há décadas nos hospitais.\n\nConferência pela exclusão: nenhuma outra opção coloca células novas no corpo. Resposta **E**.",
        {"A": "A vacina introduz antígenos (vírus inativados, proteínas, RNA), não células novas para compor um tecido.",
         "B": "A biópsia **retira** um pedaço de tecido para exame; não introduz nada.",
         "C": "A hemodiálise filtra o sangue fora do corpo e o devolve; não acrescenta células novas.",
         "D": "A quimioterapia usa substâncias para **destruir** células doentes."},
        "Procure a opção em que o paciente **recebe células** de fora.",
        recs_pub(135),
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Terapia celular e transfusão"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Grupos sanguíneos, transplantes e doenças autoimunes", "Transfusão de sangue")],
        "**Objetivo:** reconhecer a transfusão como uma forma de terapia celular.\n\n**O que facilita:** só uma alternativa envolve receber células.\n\n**O que dificulta:** associar \"terapia celular\" a uma prática comum.\n\n" + FONTE + "\n\n" + inep(135),
        "Discuta o transplante de medula óssea como outro exemplo de terapia celular já rotineira e como funciona o cadastro de doadores (Redome).",
        "Hemocentros fazem campanhas frequentes de doação de sangue, porque os estoques caem em feriados e férias.",
        recp(*chaves(135), "obj17"),
        fontes(135, DESC_IDX)),
    "136": mc(
        "Um empréstimo a juros compostos de **i% ao mês** é pago em **8 parcelas iguais a P**. Pode-se quitar antecipadamente pagando o **valor atual** das parcelas restantes. Após pagar a 5ª parcela, o devedor quita tudo **no ato de pagar a 6ª**.\n\nA pergunta: qual expressão dá o valor pago na quitação?",
        "Na data da 6ª parcela faltam a 6ª, a 7ª e a 8ª.\n- A **6ª** vence **hoje**: vale P.\n- A **7ª** vence daqui a 1 mês: valor atual P/(1 + i/100).\n- A **8ª** vence daqui a 2 meses: valor atual P/(1 + i/100)².\n\nTotal: P[1 + 1/(1 + i/100) + 1/(1 + i/100)²]. Resposta **A**.\n\nConferência com números: com i = 10% e P = 100, paga-se 100 + 90,91 + 82,64 = 273,55, menos que as 300 das três parcelas, como deve ser.",
        {"B": "Usa (1 + 2i/100) para a 8ª parcela: isso é desconto **simples**; o enunciado fala em juros **compostos**, que exigem (1 + i/100)².",
         "C": "Desconta a 7ª parcela por dois meses (expoente 2), mas ela vence daqui a **um** mês.",
         "D": "Esquece que a 6ª parcela vence **hoje** (vale P, sem desconto) e ainda usa desconto simples.",
         "E": "Desconta também a 6ª parcela, como se o pagamento fosse um mês antes dela; ela vence no ato e vale P."},
        "Na data da quitação, cada parcela futura é dividida por (1 + i)ⁿ, sendo n o número de meses que **faltam** para ela vencer. A que vence hoje não tem desconto.",
        recs_pub(136),
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Valor atual de parcelas (juros compostos)"),
         cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Fator (1 + i)ⁿ")],
        "**Objetivo:** calcular o valor presente de parcelas em juros compostos.\n\n**O que facilita:** são só três parcelas.\n\n**O que dificulta:** decidir o expoente de cada parcela e lembrar que a 6ª vence no ato. Exemplo numérico conferido em Python.\n\n" + FONTE + "\n\n" + inep(136),
        "Simule com a turma a quitação de um financiamento real (de celular, por exemplo) e compare o valor pago com a soma das parcelas.",
        "O Código de Defesa do Consumidor garante a redução proporcional dos juros na quitação antecipada de financiamentos.",
        recp(*chaves(136), "obj17"),
        fontes(136, DESC_IDX)),
    "137": mc(
        "Um empréstimo de **R$ 5 000** tem prestação P = 5 000 × 1,013ⁿ × 0,013 / (1,013ⁿ − 1), sendo n o número de prestações. A pessoa pode pagar **no máximo R$ 400** por mês. Use log 1,013 ≈ **0,005**, log 400 ≈ 2,602 e log 335 ≈ 2,525.\n\nA pergunta: qual o **menor** número de parcelas que respeita o limite?",
        "1. Condição: 65 × 1,013ⁿ / (1,013ⁿ − 1) ≤ 400 (pois 5 000 × 0,013 = 65).\n2. Chamando x = 1,013ⁿ: 65x ≤ 400x − 400 → 335x ≥ 400 → **1,013ⁿ ≥ 400/335**.\n3. Logaritmo: n × log 1,013 ≥ log 400 − log 335 → n × 0,005 ≥ 2,602 − 2,525 = 0,077 → **n ≥ 15,4**.\n4. O menor inteiro é **16**. Resposta **D** (gabarito oficial).\n\n**Atenção:** a questão manda usar as aproximações dadas, e com elas a resposta é 16. Só como curiosidade: log 1,013 vale, na verdade, ≈ 0,0056; com logaritmos exatos sai n ≥ 13,7, e a própria fórmula dá P(14) ≈ R$ 392,94, que já caberia no limite. A diferença vem apenas da aproximação 0,005 que o enunciado impõe.",
        {"A": "Com 12 parcelas a prestação seria ≈ R$ 452,71, acima do limite.",
         "B": "14 seria a resposta com logaritmos **exatos** (P(14) ≈ R$ 392,94), mas a prova manda usar log 1,013 ≈ 0,005, que leva a n ≥ 15,4.",
         "C": "15 é o resultado de **arredondar para baixo** 15,4; como n precisa ser **pelo menos** 15,4, o menor inteiro é 16.",
         "E": "17 também respeita o limite, mas não é o **menor** número de parcelas."},
        "Isole 1,013ⁿ na desigualdade, aplique log dos dois lados e use os valores dados. Arredonde **para cima**.",
        recs_pub(137),
        [cl(MAT, "Conhecimentos algébricos", "funções algébricas do 1.º e do 2.º graus, polinomiais, racionais, exponenciais e logarítmicas", "Inequação exponencial resolvida com logaritmos"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Prestação de financiamento (Price)")],
        "**Objetivo:** resolver uma inequação exponencial com logaritmos e interpretar o resultado inteiro.\n\n**O que facilita:** os logaritmos necessários são fornecidos.\n\n**O que dificulta:** isolar 1,013ⁿ e arredondar para cima.\n\n**Sobre as aproximações:** com os valores que o enunciado manda usar (log 1,013 ≈ 0,005), n ≥ 15,4 e a resposta é 16, como no gabarito oficial (D). Com logaritmos exatos (log 1,013 ≈ 0,0056), n ≥ 13,7 e P(14) ≈ R$ 392,94 já ficaria abaixo de R$ 400; isso explica por que B pode atrair quem usa calculadora, mas não muda a resposta da questão, que é resolvida com os dados fornecidos. Valores conferidos em Python (P(12) ≈ 452,71; P(14) ≈ 392,94; P(16) ≈ 348,15).\n\n" + FONTE + "\n\n" + inep(137),
        "Peça que os alunos calculem P(14), P(15) e P(16) com calculadora e discutam por que a aproximação do logaritmo mudou a resposta.",
        "Simuladores de financiamento de bancos usam a mesma fórmula (tabela Price) para calcular prestações.",
        recp(*chaves(137), "obj17"),
        fontes(137, DESC_IDX)),
    "138": mc(
        "Raios de sol chegam à superfície de um lago formando um ângulo **x** com ela. A intensidade luminosa na superfície é aproximadamente **I(x) = k · sen x**, com x entre 0° e 90°.\n\nA pergunta: com x = 30°, a intensidade é que percentual do valor máximo?",
        "1. O seno vale no máximo **1**, em x = 90° (sol a pino): I máx = k.\n2. Em 30°: I = k · sen 30° = k · **0,5**.\n3. Razão: 0,5k / k = **50%**.\n\nConferência: a função seno é crescente de 0° a 90°, então o máximo está em 90°; e sen 30° = 1/2 é um valor notável. Resposta **B**.",
        {"A": "33% = 30°/90°: supõe que a intensidade cresce **proporcionalmente ao ângulo**, e não ao seno.",
         "C": "57% ≈ 0,577, que é **tg 30°**: usa a tangente no lugar do seno.",
         "D": "70% ≈ 0,707, que é sen 45° (ou cos 45°); não corresponde a 30°.",
         "E": "86% ≈ 0,866, que é **cos 30°** (= sen 60°): troca seno por cosseno."},
        "Ache o valor máximo de sen x no intervalo (é 1, em 90°) e compare com sen 30°.",
        recs_pub(138),
        [cl(MAT, "Conhecimentos algébricos", "relações no ciclo trigonométrico e funções trigonométricas", "Valor máximo da função seno"),
         cl(MAT, "Conhecimentos geométricos", "trigonometria do ângulo agudo", "Seno de 30°")],
        "**Objetivo:** usar o valor máximo do seno e um valor notável.\n\n**O que facilita:** sen 30° = 1/2 é muito conhecido.\n\n**O que dificulta:** perceber que o máximo da intensidade é k (sen 90° = 1). Valores dos distratores (tg 30°, cos 30°, sen 45°, 30/90) conferidos em Python.\n\n" + FONTE + "\n\n" + inep(138),
        "Ilumine uma folha com uma lanterna em ângulos diferentes e observe a área iluminada: o mesmo feixe se espalha mais quando inclinado.",
        "Painéis solares são instalados com inclinação próxima da latitude do local para receber os raios o mais perpendicularmente possível.",
        recp(*chaves(138), "obj17"),
        fontes(138, DESC_IDX)),
    "139": mc(
        "O gráfico mostra a **velocidade** de um veículo num congestionamento, de 0 a 10 minutos: trechos de velocidade constante (0–1 min e 3–4 min), subidas e descidas, e um trecho **sobre o eixo do tempo** (velocidade zero) de **6 a 8 min**.\n\nA pergunta: quantos minutos o veículo ficou **parado**?",
        "Parado = **velocidade zero** = gráfico **sobre o eixo horizontal**. Isso acontece só de **6 a 8 min**: **2 minutos**.\n\nConferência: nos outros trechos horizontais (0–1 e 3–4 min) a velocidade é **constante, mas diferente de zero** (o carro anda devagar, sem acelerar). Resposta **C**.",
        {"A": "4 min soma os trechos horizontais 0–1, 3–4 e 6–8: confunde **velocidade constante** com **velocidade zero**.",
         "B": "3 min soma o trecho parado com um dos trechos de velocidade constante; nesse trecho o carro se move.",
         "D": "1 min corresponde a um só trecho de velocidade constante (0–1 ou 3–4), em que o carro anda.",
         "E": "Zero minuto ignora o trecho de 6 a 8 min, em que a velocidade é nula."},
        "No gráfico de **velocidade**, parado é quando a linha está **em cima do eixo do tempo**, não quando ela está horizontal.",
        recs_pub(139),
        [cl(MAT, "Conhecimentos algébricos", "gráficos e funções", "Leitura de gráfico velocidade × tempo"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Descrições do movimento e sua interpretação: quantificação do movimento e sua descrição matemática e gráfica", "Repouso no gráfico v × t")],
        "**Objetivo:** interpretar um gráfico de velocidade.\n\n**O que facilita:** o trecho no eixo é bem visível.\n\n**O que dificulta:** quem confunde gráfico de velocidade com gráfico de posição acha que todo trecho horizontal é repouso (A).\n\n" + FONTE + "\n\n" + inep(139),
        "Mostre o mesmo movimento em dois gráficos (posição × tempo e velocidade × tempo) e peça aos alunos que localizem o repouso em cada um.",
        "Aplicativos de trânsito estimam a velocidade média em cada trecho a partir dos celulares dos motoristas e mostram os congestionamentos em tempo real.",
        recp(*chaves(139), "obj17"),
        fontes(139, DESC_IDX)),
    "140": mc(
        "Quatro taças de espumante devem ficar **numa fileira** paralela ao lado maior de uma bandeja retangular, com as **bases totalmente apoiadas**. A **base** de cada taça é um círculo de **raio 4 cm** e a **borda superior**, um círculo de **raio 5 cm** (a borda é mais larga que a base).\n\nA pergunta: qual a área mínima da bandeja?",
        "1. As **bordas** (raio 5) não podem se sobrepor: o mais próximo possível é com as bordas se tocando, ou seja, centros a **10 cm** um do outro.\n2. Comprimento: do 1º ao 4º centro há 3 × 10 = **30 cm**; somando o raio da **base** nas duas pontas (a base precisa ficar sobre a bandeja; a borda pode ficar para fora): 30 + 4 + 4 = **38 cm**.\n3. Largura: o diâmetro da **base**: **8 cm**.\n4. Área: 38 × 8 = **304 cm²**.\n\nConferência: com bases encostadas (centros a 8 cm) as bordas se sobreporiam 2 cm, o que é impossível; por isso o espaçamento é ditado pela borda. Resposta **C**.",
        {"A": "192 cm² = 24 × 8: põe as **bases** encostadas (centros a 8 cm, ignorando que as bordas se sobreporiam), usa só a distância entre os centros extremos como comprimento (3 × 8 = 24 cm) e o diâmetro da base como largura. É o mesmo raciocínio de B, trocando a borda pela base.",
         "B": "300 cm² = 30 × 10: usa só a distância entre os centros extremos como comprimento e o diâmetro da **borda** como largura.",
         "D": "320 cm² = 40 × 8: usa o comprimento de quatro **bordas** (4 × 10 cm), mas as pontas só precisam apoiar a **base** (raio 4).",
         "E": "400 cm² = 40 × 10: usa o diâmetro da **borda** no comprimento e na largura, como se a borda também tivesse de ficar sobre a bandeja."},
        "A **borda** (raio 5) define a distância entre as taças; a **base** (raio 4) define o que precisa caber na bandeja (largura e pontas).",
        recs_pub(140),
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área mínima de retângulo que contém círculos"),
         cl(MAT, "Conhecimentos geométricos", "circunferências", "Circunferências tangentes")],
        "**Objetivo:** modelar uma situação de empacotamento com duas medidas diferentes (base e borda).\n\n**O que facilita:** contas simples.\n\n**O que dificulta:** perceber qual raio usar em cada direção. Áreas dos quatro distratores reproduzidas em Python a partir dos erros descritos.\n\n" + FONTE + "\n\n" + inep(140),
        "Peça que os alunos façam o desenho em escala (1 cm = 1 cm) com compasso, recortem e testem as disposições.",
        "Problemas de empacotamento (como arrumar objetos ocupando o mínimo de espaço) são estudados em logística para reduzir custos de transporte.",
        recp(*chaves(140), "obj17"),
        fontes(140, DESC_IDX)),
}

salvar(PROVA, F)
