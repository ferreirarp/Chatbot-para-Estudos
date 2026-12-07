#!/usr/bin/env python3
"""ENEM 2024, reaplicação (PPL), 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
import base
from base import cl, mc, novo, rec, recp, salvar

base.DATA = "2026-12-07"
PROVA = "2024_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
ASS = "https://plataformaassaad.com.br/questao-{n}-caderno-azul-do-enem-2024-ppl-dia-2/"
MEM = "https://www.memorizevestibular.com/blog/questoes/enem-2024-ppl/dia-2-questao-{n}"
BRENO = "https://salinhadobreno.com.br/questoes-enem-fisica/2024-ppl/"
AGB = "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/por-ano/2024-2.php"
WP = "https://pt.wikipedia.org/wiki/"

for n in (124, 127, 128, 129, 130):
    novo(f"ass{n}", f"Resolução comentada da questão {n} (Plataforma Assaad)", ASS.format(n=n), "comentario")
novo("ass122", "Resolução comentada da questão 122 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=17467", "comentario")
novo("ass123", "Resolução comentada da questão 123 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=17468", "comentario")
novo("ass125", "Resolução comentada da questão 125 (Plataforma Assaad)", "https://plataformaassaad.com.br/?p=17470", "comentario")
for n in (127, 129):
    novo(f"mem{n}", f"Questão {n} resolvida passo a passo (Memorize Vestibular)", MEM.format(n=n), "comentario")
novo("breno121", "Questão 121: curvas de igual audibilidade (Salinha do Breno)", BRENO + "questao-121-curvas-igual-audibilidade/", "comentario")
novo("breno124", "Questão 124: copo preto e copo espelhado (Salinha do Breno)", BRENO + "questao-124-copo-preto-espelhado/", "comentario")
novo("breno126", "Questão 126: moderador de nêutrons (Salinha do Breno)", BRENO + "questao-126-moderador-de-neutrons/", "comentario")
novo("breno127", "Questão 127: eólica, nuclear e biomassa (Salinha do Breno)", BRENO + "questao-127-fonte-primaria-processo-quimico/", "comentario")
novo("breno128", "Questão 128: pisca-pisca de Natal (Salinha do Breno)", BRENO + "questao-128-pisca-pisca-natal/", "comentario")
novo("agatha_bio", "Biologia do ENEM PPL 2024 resolvida (Projeto Agatha)", AGB, "comentario")
novo("agatha_inv", "Questões de invertebrados resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/zoologia/invertebrados.php", "comentario")
novo("agatha_cel", "Questões de processos celulares resolvidas (Projeto Agatha)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/citologia/processos-celulares.php", "comentario")
novo("volume_som", "Volume (som): curvas isofônicas e fone", WP + "Volume_(som)", "wikipedia")
novo("psicoacustica", "Psicoacústica", WP + "Psicoac%C3%BAstica", "wikipedia")
novo("especie_chave", "Espécie-chave", WP + "Esp%C3%A9cie-chave", "wikipedia")
novo("comunidade", "Comunidade ecológica", WP + "Comunidade_ecol%C3%B3gica", "wikipedia")
novo("emissividade", "Emissividade", WP + "Emissividade", "wikipedia")
novo("corpo_negro", "Corpo negro", WP + "Corpo_negro", "wikipedia")
novo("osmorregulacao", "Osmorregulação", WP + "Osmorregula%C3%A7%C3%A3o", "wikipedia")
novo("moderador", "Moderador nuclear", WP + "Moderador_nuclear", "wikipedia")
novo("deuterio", "Deutério", WP + "Deut%C3%A9rio", "wikipedia")
novo("energia_primaria", "Energia primária", WP + "Energia_prim%C3%A1ria", "wikipedia")
novo("biomassa", "Biomassa (energia)", WP + "Mat%C3%A9ria_vegetal", "wikipedia")
novo("circ_paralelo", "Circuito paralelo", WP + "Circuito_paralelo", "wikipedia")
novo("itr", "Inibidor da transcriptase reversa", WP + "Inibidor_da_transcriptase_reversa", "wikipedia")
novo("prep", "Profilaxia pré-exposição", WP + "Profilaxia_pr%C3%A9-exposi%C3%A7%C3%A3o", "wikipedia")
novo("hiv", "Vírus da imunodeficiência humana", WP + "V%C3%ADrus_da_Imunodefici%C3%AAncia_Humana", "wikipedia")
novo("deriva_antigenica", "Deriva antigênica", WP + "Deriva_antig%C3%A9nica", "wikipedia")
novo("variacao_antigenica", "Variação antigênica", WP + "Varia%C3%A7%C3%A3o_antig%C3%AAnica", "wikipedia")

F = {
    "121": mc(
        "O gráfico mostra **curvas de igual audibilidade**: cada curva junta sons de frequências diferentes que parecem igualmente fortes para o ouvido. O eixo horizontal é a frequência (escala logarítmica) e o vertical, o nível de intensidade em dB. A curva mais baixa, de **0 fon**, é o **limiar de audibilidade**: abaixo dela não se ouve nada.\n\nA pergunta: em **90 Hz**, qual o menor nível de intensidade que conseguimos perceber?",
        "Procure **90 Hz** no eixo horizontal (logo à esquerda da marca de 100 Hz) e suba até a curva de **0 fon** (o limiar). Ali, a leitura no eixo vertical é cerca de **40 dB**. Resposta **D**.\n\nRepare que em frequências baixas o ouvido é pouco sensível: perto de 4.000 Hz o limiar fica até abaixo de 0 dB, mas em 90 Hz é preciso um som de uns 40 dB para ouvir alguma coisa.",
        {"A": "−20 dB fica abaixo de toda a escala do gráfico; nem na frequência mais sensível (perto de 4.000 Hz) o limiar chega tão baixo (fica em torno de −8 dB).",
         "B": "0 é o valor do **fon** da curva-limite, não o nível em dB. Só a 1.000 Hz os dois números coincidem; em 90 Hz a curva de 0 fon está bem acima de 0 dB.",
         "C": "30 dB fica **abaixo** da curva de 0 fon em 90 Hz: um som desse nível nessa frequência não seria ouvido. Não identificamos uma leitura natural do gráfico que leve a esse valor.",
         "E": "4.000 é uma **frequência** (em Hz), aproximadamente onde o ouvido é mais sensível. Não é um nível de intensidade em dB."},
        "Em gráfico com várias curvas, ache primeiro **qual curva** a pergunta quer (aqui, o limiar = 0 fon) e só depois faça a leitura.",
        [rec("volume_som", "correta"), rec("psicoacustica", "E"), rec("breno121", "analise", "Salinha do Breno")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Fenômenos ondulatórios", "Limiar de audibilidade e curvas isofônicas"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico em escala logarítmica")],
        "**Objetivo:** ler um gráfico com escala logarítmica e identificar o limiar de audição numa frequência.\n\n**O que facilita:** a curva de 0 fon está destacada como limiar.\n\n**O que dificulta:** localizar 90 Hz na escala logarítmica e não confundir fon com dB (B).\n\n**Dados do INEP:** habilidade H17; dificuldade mediana.",
        "Use um gerador de tons on-line (com volume baixo e cuidado) para que os alunos comparem a percepção de 100 Hz, 1.000 Hz e 4.000 Hz no mesmo volume. Depois relacione com o gráfico.",
        "A exposição prolongada a sons altos (fones de ouvido, shows) é uma causa crescente de perda auditiva em jovens. A OMS recomenda limitar volume e tempo de uso.",
        recp("volume_som", "psicoacustica", "breno121"),
        (BRENO + "questao-121-curvas-igual-audibilidade/",)),
    "122": mc(
        "A estrela-do-mar *Pisaster* come principalmente o mexilhão *Mytilus*, que é **dominante** e compete por espaço com muitos invertebrados e algas. O gráfico compara áreas **com** *Pisaster* (cerca de 17 a 20 espécies ao longo de dez anos) e **sem** *Pisaster* (a diversidade cai para cerca de 2 espécies).\n\nA pergunta: por que a estrela-do-mar influencia a diversidade?",
        "Ao comer os mexilhões, a estrela-do-mar **mantém baixa a população do competidor dominante**. Assim sobra espaço para outras espécies se fixarem nas rochas. Sem a estrela, o mexilhão ocupa tudo e elimina os competidores, e a diversidade despenca. Resposta **D**.\n\nPor ter um efeito tão grande sobre a comunidade, *Pisaster* é o exemplo clássico de **espécie-chave**.",
        {"A": "A estrela não fragmenta habitats; ela libera espaço ao comer o mexilhão que o ocupava.",
         "B": "*Pisaster* é **predadora**, não presa. E a predação dela **reduz** a competição, não aumenta.",
         "C": "Não há isolamento geográfico no experimento, e o efeito medido é o número de espécies num local, não a formação de espécies novas.",
         "E": "Se a estrela favorecesse o aumento dos mexilhões, a diversidade cairia. O gráfico mostra o contrário, e o texto não fala em substâncias inibidoras."},
        "Predador que come o **competidor dominante** aumenta a diversidade: libera recursos para as outras espécies.",
        [rec("especie_chave", "correta"), rec("comunidade", "dica"), rec("ass122", "analise", "Plataforma Assaad"), rec("agatha_inv", "B", "Projeto Agatha")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Predação do competidor dominante e espécie-chave"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Remoção experimental de predador e queda da diversidade")],
        "**Objetivo:** interpretar um experimento clássico de ecologia (Paine) e o conceito de espécie-chave.\n\n**O que facilita:** o gráfico mostra uma diferença enorme entre os grupos.\n\n**O que dificulta:** é preciso ligar dois fatos do texto (a estrela come o mexilhão; o mexilhão é o competidor dominante).\n\n**Dados do INEP:** habilidade H15; dificuldade fácil.",
        "Conte a história do experimento de Robert Paine, que retirou as estrelas-do-mar à mão de um trecho de costa. Peça que os alunos proponham outros exemplos de espécie-chave (lobos em Yellowstone, lontras-marinhas e ouriços).",
        "Desde 2013, uma doença dizimou populações de estrelas-do-mar na costa oeste da América do Norte, incluindo *Pisaster*. Cientistas acompanham o efeito disso sobre os mexilhões e a diversidade dos costões.",
        recp("especie_chave", "comunidade"),
        (AGB, "https://plataformaassaad.com.br/?p=17467")),
    "123": mc(
        "O texto discute se o álcool de cana é mesmo um combustível \"limpo\". A cana é adubada com fertilizantes, e boa parte do nitrogênio deles está na forma de íons **amônio (NH₄⁺)** e **nitrato (NO₃⁻)**. Com a chuva, esses íons são **lixiviados** (lavados) e chegam a rios e lagos.\n\nA pergunta: qual é uma consequência desse método de adubação?",
        "Nitrogênio é **nutriente** para algas e plantas aquáticas. Quando muito amônio e nitrato chegam à água, as algas crescem demais: é a **eutrofização**. A camada de algas tapa a luz; quando elas morrem, a decomposição por bactérias consome o oxigênio da água e peixes podem morrer. Resposta **C**.",
        {"A": "Os íons de nitrogênio não deixam a água alcalina; a transformação do amônio em nitrato por bactérias, na verdade, tende a **acidificar** o meio.",
         "B": "O efeito é o contrário: há **excesso** de nutrientes na água, não falta.",
         "D": "O texto diz que esses íons **lixiviam**, ou seja, são lavados do solo por serem solúveis. Eles não ficam retidos.",
         "E": "A eutrofização favorece poucas espécies (algas) e **desequilibra** o ecossistema; não mantém o equilíbrio das espécies nativas."},
        "Fertilizante (N, P) chegando à água = **excesso de nutrientes** = **explosão de algas** (eutrofização).",
        [rec("eutrofizacao", "correta"), rec("poluicao_nutriente", "dica"), rec("ass123", "analise", "Plataforma Assaad")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Eutrofização por lixiviação de fertilizantes nitrogenados"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Fertilizantes com NH₄⁺ e NO₃⁻ na cultura da cana")],
        "**Objetivo:** relacionar adubação nitrogenada à eutrofização de corpos d'água.\n\n**O que facilita:** o texto já diz que os íons contaminam rios e lagos.\n\n**O que dificulta:** o texto é longo e começa falando do ciclo do carbono; o aluno precisa chegar ao fim para encontrar a pergunta real. A alternativa D contradiz diretamente a palavra \"lixiviam\".\n\n**Dados do INEP:** habilidade H27; dificuldade classificada como difícil.",
        "Experimento simples: dois potes com água de lago ou aquário, um com uma pitada de adubo NPK. Deixe ao sol por uma ou duas semanas e compare a cor da água.",
        "A eutrofização afeta reservatórios brasileiros que abastecem cidades, com florações de cianobactérias que podem produzir toxinas. Zonas mortas costeiras, como a do Golfo do México, são causadas pelo mesmo processo em larga escala.",
        recp("eutrofizacao", "poluicao_nutriente"),
        ("https://plataformaassaad.com.br/?p=17468",)),
    "124": mc(
        "Dois copos metálicos iguais recebem a mesma quantidade de água quente. O copo 1 é pintado de **preto** por fora; o copo 2 é **espelhado**. O texto lembra que **bons emissores de radiação também são bons absorvedores**.\n\nA pergunta: o que acontece com a temperatura da água em cada copo depois de alguns minutos?",
        "A superfície **preta** é boa absorvedora e, portanto, também **boa emissora** de radiação térmica. A superfície **espelhada** reflete a radiação e é má absorvedora, logo **má emissora**. Como a água está mais quente que o ambiente, os dois copos perdem calor, mas o copo preto perde **mais depressa** por radiação. Resposta **D**.",
        {"A": "As superfícies têm capacidades de emissão muito diferentes; as perdas por radiação não são iguais.",
         "B": "O copo espelhado também perde calor (por condução, convecção e um pouco de radiação). A temperatura dele não fica parada.",
         "C": "Inverte o efeito e ainda diz que um dos copos não esfria. O copo preto esfria, e mais rápido.",
         "E": "É a inversão do resultado: o espelhado é o **pior** emissor, então esfria mais devagar."},
        "**Bom absorvedor = bom emissor** (preto). **Bom refletor = mau emissor** (espelho). Por isso garrafas térmicas são espelhadas por dentro.",
        [rec("emissividade", "correta"), rec("corpo_negro", "dica"), rec("breno124", "analise", "Salinha do Breno"), rec("ass124", "E", "Plataforma Assaad")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Emissão e absorção de radiação térmica: superfície preta × espelhada")],
        "**Objetivo:** aplicar a relação entre absorção e emissão de radiação térmica.\n\n**O que facilita:** o texto dá a regra (bom emissor = bom absorvedor).\n\n**O que dificulta:** a intuição de que \"preto esquenta\" faz alguns alunos acharem que o copo preto **mantém** o calor. Aqui a água está mais quente que o ambiente, então o preto **perde** mais.\n\n**Dados do INEP:** habilidade H22; dificuldade muito difícil (dificílima).",
        "Faça o experimento com duas latas iguais (uma pintada de preto fosco, outra envolvida em papel-alumínio) e termômetros. Meça a temperatura a cada 2 minutos e faça o gráfico com a turma.",
        "Mantas térmicas aluminizadas usadas em resgates e garrafas térmicas espelhadas usam o mesmo princípio: superfícies refletoras emitem pouca radiação e ajudam a conservar o calor.",
        recp("emissividade", "corpo_negro", "breno124"),
        (ASS.format(n=124), BRENO + "questao-124-copo-preto-espelhado/")),
    "125": mc(
        "Em estuários, a salinidade da água muda muito. Há duas estratégias: **osmorreguladores** mantêm a concentração interna **quase constante**; **osmoconformadores** deixam a concentração interna **acompanhar a do ambiente**. O Animal A é osmorregulador e o B, osmoconformador. Os dois foram colocados em águas com diferentes pressões osmóticas.\n\nA pergunta: qual gráfico representa os resultados?",
        "Pense no formato de cada curva (pressão interna × pressão externa):\n- **A (osmorregulador)**: pressão interna quase **constante**, uma linha quase **horizontal**.\n- **B (osmoconformador)**: pressão interna **igual à externa**, uma reta **crescente** que passa pelos pontos (200, 200), (1.000, 1.000), (1.600, 1.600).\n\nO único gráfico com B crescendo junto com o meio e A quase plano é o da alternativa **B**.",
        {"A": "Troca os animais: mostra o A acompanhando o meio e o B quase constante.",
         "C": "O B aparece **diminuindo** quando a concentração externa aumenta. Um osmoconformador acompanha o meio, no mesmo sentido.",
         "D": "A aparece caindo bastante e B subindo pouco, longe de igualar o meio (em 1.600 mOsm, B fica perto de 550). Nenhum dos dois comportamentos bate com as definições.",
         "E": "B diminui quando o meio fica mais concentrado, o contrário de um osmoconformador; e A varia bastante, o que não é o de um bom osmorregulador."},
        "**Regulador = linha reta deitada** (não muda). **Conformador = diagonal** (interno = externo).",
        [rec("osmorregulacao", "correta"), rec("ass125", "analise", "Plataforma Assaad"), rec("agatha_cel", "C", "Projeto Agatha")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Osmorreguladores × osmoconformadores em estuários"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Interpretação de gráficos de pressão osmótica")],
        "**Objetivo:** traduzir definições fisiológicas em formas de gráfico.\n\n**O que facilita:** as definições estão no texto.\n\n**O que dificulta:** todos os gráficos têm duas curvas com rótulos; é preciso conferir qual curva é de qual animal (o gráfico A troca os rótulos).\n\n**Dados do INEP:** habilidade H17; dificuldade mediana.",
        "Antes de mostrar as alternativas, peça que os alunos **desenhem** o gráfico esperado para cada animal. Depois comparem com as opções. Exemplos reais: muitos caranguejos e estrelas-do-mar são osmoconformadores; peixes ósseos são osmorreguladores.",
        "Mudanças na salinidade de estuários (por secas, barragens ou subida do mar) afetam espécies com pouca capacidade de regulação, com impacto na pesca e na mariscagem.",
        recp("osmorregulacao"),
        ("https://plataformaassaad.com.br/?p=17470", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/citologia/processos-celulares.php")),
    "126": mc(
        "Nos reatores, os nêutrons liberados na fissão precisam ser **freados** para manter a reação em cadeia. Eles colidem com os núcleos de uma substância **moderadora**. Para uma colisão frontal e elástica com o alvo em repouso, a velocidade final do nêutron é:\n\n**v_nf = [(mₙ − mₛ)/(mₙ + mₛ)] · v₀**\n\nA pergunta: qual moderador reduz mais a velocidade dos nêutrons? (Opções: ²H (deutério), ⁴He, ¹²C, ¹⁴N, ⁹⁴Sr.)",
        "A velocidade final é **menor** quanto mais a massa do alvo (mₛ) se **aproxima** da massa do nêutron (mₙ = 1). Calculando a fração |mₙ − mₛ|/(mₙ + mₛ):\n- ²H: |1 − 2|/3 ≈ **0,33**\n- ⁴He: 3/5 = 0,60\n- ¹²C: 11/13 ≈ 0,85\n- ¹⁴N: 13/15 ≈ 0,87\n- ⁹⁴Sr: 93/95 ≈ 0,98\n\nO **deutério** deixa o nêutron com só um terço da velocidade inicial. Resposta **A**.\n\nIntuição: numa colisão entre bolas de massas parecidas, a que bate transfere quase toda a energia; contra uma bola muito pesada, ela só quica.",
        {"B": "O hélio-4 (massa 4) deixa o nêutron com 60% da velocidade: freia menos que o deutério.",
         "C": "O carbono-12 (grafite é um moderador real) deixa o nêutron com cerca de 85% da velocidade em cada colisão frontal. Freia, mas bem menos que o deutério.",
         "D": "O nitrogênio-14 deixa o nêutron com cerca de 87% da velocidade.",
         "E": "O estrôncio-94, muito mais pesado, faz o nêutron praticamente **quicar** com 98% da velocidade. É o pior moderador da lista; quem escolhe \"o mais pesado\" pensando em \"barreira mais forte\" cai aqui."},
        "Para frear uma partícula por colisão, use um alvo de **massa parecida** com a dela.",
        [rec("moderador", "correta"), rec("deuterio", "dica"), rec("breno126", "analise", "Salinha do Breno")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Colisão elástica nêutron-moderador"),
         cl(QUI, "Transformações Químicas e Energia", "Reações de fissão e fusão nuclear", "Moderação de nêutrons em reatores de fissão")],
        "**Objetivo:** usar uma expressão dada para comparar resultados de colisões.\n\n**O que facilita:** a fórmula vem pronta; basta substituir as massas.\n\n**O que dificulta:** interpretar \"maior redução de velocidade\" (menor |v_nf|) e lidar com símbolos de núcleos (a massa é o número de cima). Uma das questões mais difíceis da prova.\n\n**Dados do INEP:** habilidade H23; dificuldade classificada como \"impossível\" (a faixa mais alta).",
        "Com bolinhas de gude e uma bola de boliche (ou bolas de tamanhos diferentes), mostre colisões frontais: gude contra gude (a que bate para) e gude contra a bola pesada (a gude volta). Relacione com a escolha de água, água pesada e grafite nos reatores.",
        "Reatores que usam água pesada (rica em deutério) como moderador conseguem funcionar com urânio natural, sem enriquecimento. As usinas de Angra usam água comum como moderador e urânio enriquecido.",
        recp("moderador", "deuterio", "breno126"),
        (BRENO + "questao-126-moderador-de-neutrons/",)),
    "127": mc(
        "O texto cita cinco fontes primárias de energia: geotérmica, maremotriz, biomassa, nuclear e eólica. Todas podem ser usadas para gerar uma energia secundária, como a eletricidade.\n\nA pergunta: qual delas gera eletricidade por meio de **processos químicos**?",
        "Na **biomassa** (lenha, bagaço de cana, biogás, etanol), a energia está guardada nas **ligações químicas** de substâncias orgânicas. Para usá-la, faz-se uma **reação química**, geralmente a **combustão**: o calor gera vapor, que gira uma turbina. Resposta **C**.",
        {"A": "A eólica usa a energia **cinética** do vento para girar as pás: processo mecânico.",
         "B": "A nuclear vem da **fissão de núcleos** atômicos, um processo nuclear, não químico: os elementos se transformam em outros, coisa que reação química não faz.",
         "D": "A maremotriz aproveita o movimento das marés (energia mecânica/gravitacional).",
         "E": "A geotérmica usa o **calor interno** da Terra (vapor ou água quente), sem reação química."},
        "Reação química = rearranjo de **átomos** em moléculas (combustão, por exemplo). Se os **núcleos** mudam, é processo **nuclear**.",
        [rec("biomassa", "correta"), rec("energia_primaria", "dica"), rec("breno127", "B", "Salinha do Breno"), rec("mem127", "analise", "Memorize Vestibular")],
        [cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Fontes primárias e conversão em eletricidade"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biomassa", "Combustão da biomassa como processo químico de geração")],
        "**Objetivo:** distinguir processos químicos, nucleares e mecânicos de conversão de energia.\n\n**O que facilita:** só uma fonte envolve combustível orgânico.\n\n**O que dificulta:** a palavra \"nuclear\" atrai quem associa átomos a química. A diferença entre reação química e reação nuclear é o ponto-chave.\n\n**Dados do INEP:** habilidade H8; dificuldade muito difícil (dificílima).",
        "Monte uma tabela: fonte → forma de energia armazenada → processo de conversão → tipo (mecânico, térmico, químico, nuclear). Inclua hidrelétrica e solar fotovoltaica para ampliar.",
        "O Brasil gera parte importante da sua eletricidade com bagaço de cana em usinas sucroalcooleiras, que queimam o resíduo para produzir vapor e energia elétrica.",
        recp("biomassa", "energia_primaria", "breno127"),
        (ASS.format(n=127), MEM.format(n=127), BRENO + "questao-127-fonte-primaria-processo-quimico/")),
    "128": mc(
        "Um pisca-pisca tinha **20 lâmpadas em paralelo**, cada uma com resistência R, ligadas a uma fonte com **resistência interna r**. A pessoa acrescentou mais 20 lâmpadas iguais, também em paralelo (40 no total). O texto define o fator α pela relação entre as correntes totais: **i₄₀ = α · i₂₀**.\n\nA pergunta: qual é o valor de α?",
        "**1. Resistência equivalente das lâmpadas:** n resistores iguais em paralelo valem R/n. Então R/20 (antes) e R/40 (depois).\n\n**2. Corrente total** (fonte de força eletromotriz ε com resistência interna r): i = ε/(R_eq + r).\n- i₂₀ = ε/(R/20 + r)\n- i₄₀ = ε/(R/40 + r)\n\n**3. Razão:** α = i₄₀/i₂₀ = **(R/20 + r)/(R/40 + r)**. Resposta **C**.\n\nComo R/40 < R/20, α é maior que 1: a corrente total aumenta. Mas ela se divide entre 40 lâmpadas, e a resistência interna \"rouba\" mais tensão, por isso cada lâmpada brilha menos.",
        {"A": "1/2 seria a razão da corrente **em cada lâmpada** se a fonte fosse ideal e a corrente total não mudasse. Mas a pergunta define α pelas correntes **totais**, e existe a resistência interna r.",
         "B": "1/20 não corresponde a nenhuma das resistências equivalentes nem à razão das correntes; ignora r e a forma das associações.",
         "D": "É a fração **invertida**: daria i₂₀/i₄₀, menor que 1. Com mais lâmpadas em paralelo a resistência total cai e a corrente total **aumenta**.",
         "E": "R/40 + r tem unidade de **resistência** (ohm). O fator α é uma razão entre correntes e não tem unidade."},
        "Com fonte real (resistência interna r), use i = ε/(R_eq + r). Lâmpadas iguais em paralelo: R_eq = R/n.",
        [rec("circ_paralelo", "correta"), rec("breno128", "analise", "Salinha do Breno"), rec("ass128", "D", "Plataforma Assaad")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Lâmpadas em paralelo com fonte de resistência interna"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Lei de Pouillet: i = ε/(R_eq + r)")],
        "**Objetivo:** calcular correntes num circuito em paralelo alimentado por gerador real.\n\n**O que facilita:** as alternativas já trazem as expressões; dá para chegar por eliminação (unidade, sentido da razão).\n\n**O que dificulta:** a resistência interna da fonte raramente aparece em problemas com associações; a análise literal é algébrica. Foi a questão com maior nota de dificuldade deste lote.\n\n**Observação para o professor:** o enunciado diz que o brilho de cada lâmpada diminuiu \"com fator α²\". Numa análise mais detalhada, a corrente em cada lâmpada é i/n, e a potência de cada uma varia com (α/2)², não com α². Isso não muda o valor de α pedido, que decorre só da definição i₄₀ = α·i₂₀.\n\n**Dados do INEP:** habilidade H5; dificuldade classificada como \"impossível\" (a faixa mais alta).",
        "Com pilhas usadas (que têm resistência interna maior) e LEDs ou lâmpadas pequenas, mostre que, ao ligar mais lâmpadas em paralelo, todas ficam mais fracas. Compare com uma fonte de bancada (resistência interna desprezível).",
        "Piscas-piscas de Natal e extensões sobrecarregadas são causas comuns de acidentes elétricos no fim do ano. O Inmetro certifica esses produtos.",
        recp("circ_paralelo", "breno128"),
        (ASS.format(n=128), BRENO + "questao-128-pisca-pisca-natal/")),
    "129": mc(
        "A FDA aprovou um remédio de uso contínuo que **reduz o risco de infecção pelo HIV** (profilaxia pré-exposição). Ele age na célula **inibindo a transcriptase reversa**. O texto lembra que a camisinha continua sendo o método mais seguro e barato.\n\nA pergunta: por que bloquear essa enzima ajuda a controlar a doença?",
        "O HIV é um **retrovírus**: seu material genético é **RNA**. Para se multiplicar, ele usa a **transcriptase reversa** para fabricar **DNA a partir do seu RNA** (o caminho \"ao contrário\"). Esse DNA de fita dupla entra no núcleo e se **integra ao DNA da célula**, que passa a produzir novos vírus. Bloqueando a enzima, o RNA viral não vira DNA e o vírus não se instala. Resposta **B**.",
        {"A": "A transcriptase reversa não transcreve DNA viral em RNA; ela faz o contrário (RNA → DNA). E a produção de RNA da célula não é o alvo.",
         "C": "O HIV não duplica seu RNA diretamente; ele passa por uma etapa de DNA. A enzima bloqueada é justamente a que faz essa etapa.",
         "D": "A enzima não participa da duplicação do DNA da célula. Ela produz DNA a partir do RNA viral.",
         "E": "RNA transportador (tRNA) é da síntese de proteínas e é produzido pela célula; não é o que a transcriptase reversa faz."},
        "**Retrovírus:** RNA → (transcriptase reversa) → DNA → integra no DNA da célula. Remédio que bloqueia a enzima corta o caminho logo no início.",
        [rec("itr", "correta"), rec("prep", "dica"), rec("hiv", "C"), rec("mem129", "analise", "Memorize Vestibular"), rec("ass129", "A", "Plataforma Assaad")],
        [cl(BIO, "Identidade dos seres vivos", "Vírus, procariontes e eucariontes", "Retrovírus: transcriptase reversa e integração do DNA viral"),
         cl(BIO, "Qualidade de vida das populações humanas", "Doenças sexualmente transmissíveis", "Profilaxia pré-exposição (PrEP) ao HIV")],
        "**Objetivo:** explicar o ciclo de um retrovírus e o alvo de um antirretroviral.\n\n**O que facilita:** o nome da enzima (\"reversa\") sugere o caminho contrário ao normal.\n\n**O que dificulta:** as alternativas misturam termos (transcrição, duplicação, RNA transportador) que exigem saber o dogma central com precisão.\n\n**Dados do INEP:** habilidade H11; dificuldade classificada como difícil.",
        "Desenhe o dogma central (DNA → RNA → proteína) e acrescente a seta \"reversa\" (RNA → DNA) dos retrovírus. Peça que os alunos marquem onde cada classe de antirretroviral age (transcriptase reversa, integrase, protease).",
        "A PrEP é oferecida gratuitamente pelo SUS para pessoas com maior risco de infecção pelo HIV. Ela não protege contra outras infecções sexualmente transmissíveis, por isso a camisinha continua recomendada.",
        recp("itr", "prep", "hiv"),
        (ASS.format(n=129), MEM.format(n=129))),
    "130": mc(
        "Uma vacina contra um vírus que infecta roedores e humanos imunizou **100%** dos ratos num primeiro teste. Quatro semanas depois, com **novas** cobaias e a mesma vacina, **40% morreram**. Três meses depois, também com novas cobaias, só **15% sobreviveram**.\n\nA pergunta: qual o principal mecanismo da perda de eficácia?",
        "Cada experimento usou **cobaias novas** e a **mesma vacina**. O que mudou foi o **vírus** usado nos testes: vírus (sobretudo os de RNA) têm **alta taxa de mutação**. Com o tempo, surgem variantes com antígenos diferentes, que os anticorpos induzidos pela vacina antiga não reconhecem bem. Resposta **C**.",
        {"A": "Se a carga viral diminuísse, as cobaias teriam **mais** chance de sobreviver, não menos.",
         "B": "Nada indica que o sistema imune dos animais tenha sido suprimido; e cada teste usou cobaias diferentes.",
         "D": "A perda de memória imunológica afetaria os **mesmos** animais com o passar do tempo. Aqui as cobaias eram **novas** a cada experimento.",
         "E": "Janela imunológica é o tempo entre a infecção e a detecção de anticorpos em exames. Não explica a perda de eficácia da vacina."},
        "Vacina que \"para de funcionar\" com o tempo, em indivíduos novos: suspeite de **mutação do agente** (como na gripe, que pede vacina nova todo ano).",
        [rec("deriva_antigenica", "correta"), rec("variacao_antigenica", "dica"), rec("ass130", "analise", "Plataforma Assaad")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Mutações gênicas e cromossômicas", "Alta taxa de mutação viral e escape vacinal"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Antígenos e anticorpos", "Mudança de antígenos e perda de eficácia da vacina")],
        "**Objetivo:** interpretar dados experimentais e identificar a mutação viral como causa da perda de eficácia.\n\n**O que facilita:** a pista de que as cobaias eram **novas** em cada experimento.\n\n**O que dificulta:** quem não percebe essa pista escolhe perda de memória imunológica (D).\n\n**Dados do INEP:** habilidade H29; dificuldade mediana.",
        "Use a vacina da gripe como exemplo: por que é preciso tomá-la todo ano, ao contrário da vacina contra o sarampo? Discuta também as variantes do SARS-CoV-2 e a atualização das vacinas de covid-19.",
        "A composição da vacina da gripe é revista duas vezes por ano pela OMS, com base nas variantes que estão circulando, justamente por causa da deriva antigênica do vírus influenza.",
        recp("deriva_antigenica", "variacao_antigenica", "vacina"),
        (ASS.format(n=130),)),
}

salvar(PROVA, F)
