#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que o resumo da busca atribuiu à questão (ENEM 2018 PPL, caderno azul)
ASS = {123: 23429, 125: 23427, 127: 23425, 128: 23438, 129: 23437, 130: 23436}
ASS = {n: f"https://plataformaassaad.com.br/?p={p}" for n, p in ASS.items()}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# resoluções do Projeto Agatha cujo título traz "enem 2018 ppl" (ou "enem ppl 2018") e o início do enunciado
AG = {
    121: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/eletricidade-1/13-enem-2018-ppl-ao-dimensionar-circuitos-eletricos-residenciais-e-recomendado-utilizar-adequadamente-bitolas.php",
    123: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/29-enem-2018-ppl-um-biologo-foi-convidado-para-realizar-um-estudo-do-possivel-crescimento-de.php",
    125: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/30-enem-2018-ppl-as-larvas-do-inseto-do-do-bicho-da-farinha-tenebrio-molitor-conseguem-se-alimentar-de.php",
    126: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/termologia/11-enem-2018-ppl-duas-jarras-identicas-foram-pintadas-uma-de-branco-e-a-outra-de-preto-e-colocadas-cheias-de.php",
    127: "https://projetoagathaedu.com.br/resolucao-biologia/vitamina-a/04-enem-ppl-2018-de-acordo-com-o-ministerio-da-saude-a-cegueira-noturna-ou-nictalopia-e-uma-doenca-caracterizada-pela.php",
    128: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/dinamica/08-enem-ppl-2018-um-carrinho-de-brinquedo-funciona-por-friccao-ao-ser-forcado-a-girar-suas-rodas-para-tras.php",
    129: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/fotossintese/03-enem-2018-ppl-a-fotossintese-e-um-processo-fisico-quimico-realizado-por-organismos-clorofllados-nos-vegetais.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM 2018 PPL, questão {n} (caderno azul): resolução do Projeto Agatha", u, "comentario")

novo("bv122", "Questão comentada: monóxido de carbono (ENEM 2018 PPL), Blog do Vestibular",
     "https://www.blogdovestibular.com/questoes/questao-comentada-monoxido-carbono-enem-2018.html", "comentario")
novo("msd_vitA", "Deficiência de vitamina A: cegueira noturna e outros sintomas (Manual MSD, versão para a família)",
     "https://www.msdmanuals.com/pt/casa/distúrbios-nutricionais/vitaminas/deficiência-de-vitamina-a", "artigo")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


# páginas cujo título (ou resumo) identifica a questão do ENEM PPL 2018, caderno azul,
# vistas em resultados de busca na rodada de links
novo("ass124", "Questão 124 do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)",
     "https://plataformaassaad.com.br/?p=23428", "comentario")

F = {
    "121": mc(
        "O quadro relaciona três circuitos de uma casa:\n- Circuito 1: **110 V**, fio de 2,5 mm², disjuntor de **20 A**, equipamento de **4 200 W**\n- Circuito 2: **220 V**, fio de 2,5 mm², disjuntor de **20 A**, equipamento de **4 200 W**\n- Circuito 3: **220 V**, fio de 6,0 mm², disjuntor de **35 A**, equipamento de **6 600 W**\n\nA pergunta: em qual(is) circuito(s) o equipamento está ligado adequadamente?",
        "Calcule a corrente de cada equipamento com i = P/U e compare com o disjuntor:\n\n- Circuito 1: 4 200 ÷ 110 ≈ **38,2 A** > 20 A → **inadequado** (o disjuntor desarmaria e o fio esquentaria).\n- Circuito 2: 4 200 ÷ 220 ≈ **19,1 A** ≤ 20 A → adequado.\n- Circuito 3: 6 600 ÷ 220 = **30 A** ≤ 35 A → adequado.\n\nResposta **E** (circuitos 2 e 3). (Contas conferidas em Python.)",
        {"A": "O circuito 1 é justamente o único inadequado: a 110 V, o aparelho de 4 200 W puxa cerca de 38 A, quase o dobro do disjuntor.",
         "B": "O circuito 2 está certo, mas o 3 também: 30 A cabem no disjuntor de 35 A.",
         "C": "O circuito 3 está certo, mas o 2 também: 19,1 A cabem no disjuntor de 20 A.",
         "D": "Inclui o circuito 1, que precisaria de cerca de 38 A; quem acha que a potência sozinha define o circuito (mesmos 4 200 W do circuito 2) cai aqui."},
        "Use i = P ÷ U para cada linha e compare com o disjuntor.",
        [rec("ag121", "correta", "Projeto Agatha")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Relações entre grandezas elétricas: tensão, corrente, potência e energia", "Corrente de aparelhos (i = P/U) e escolha do disjuntor"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos", "Dimensionamento de circuitos residenciais")],
        "**Objetivo:** usar P = U·i para verificar o dimensionamento de circuitos.\n\n**O que facilita:** as contas são três divisões simples.\n\n**O que dificulta:** perceber que o mesmo aparelho (4 200 W) exige o dobro da corrente em 110 V, o que torna o circuito 1 inadequado.\n\n" + inep(121),
        "Peça aos alunos que leiam a etiqueta do chuveiro de casa (potência e tensão), calculem a corrente e comparem com o disjuntor do quadro de luz.",
        "Por isso chuveiros elétricos potentes costumam ser ligados em 220 V: a corrente cai pela metade e os fios aquecem menos.",
        recp("ag121"),
        fontes(121)),
    "122": mc(
        "O **monóxido de carbono** (CO) é muito tóxico: no sangue, ele \"compete\" com o O₂. Grande parte da população convive diariamente com esse gás, produzido em grandes quantidades.\n\nA pergunta: onde o CO é produzido em grandes quantidades no dia a dia?",
        "O CO se forma na **combustão incompleta**, quando falta oxigênio para transformar todo o carbono em CO₂:\n\n2 C + O₂ → 2 CO\n\nNas cidades, a maior fonte é a queima de **combustíveis fósseis** (gasolina, diesel) em motores de veículos, que funcionam com combustão incompleta. Por isso a exposição é diária. Resposta **D**.",
        {"A": "Queimadas também liberam CO, mas são eventos sazonais e localizados; não explicam a convivência diária de grande parte da população.",
         "B": "A decomposição da matéria orgânica nos lixões gera principalmente **metano** (CH₄) e CO₂, não CO.",
         "C": "Ruminantes liberam **metano** pela fermentação no rúmen, não monóxido de carbono.",
         "E": "Chaminés que queimam madeira liberam CO, mas são fontes pontuais; a exposição diária da maioria vem do tráfego."},
        "Que tipo de combustão gera CO? E qual fonte de combustão está perto de quase todo mundo, todos os dias?",
        [rec("bv122", "correta", "Blog do Vestibular")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Monóxido de carbono da combustão incompleta de combustíveis fósseis"),
         cl(QUI, "Energias Químicas no Cotidiano", "Impactos ambientais de combustíveis fosseis", "Emissões veiculares")],
        "**Objetivo:** relacionar o CO à combustão incompleta e às fontes urbanas.\n\n**O que facilita:** a expressão \"combustão incompleta\" é a marca do CO.\n\n**O que dificulta:** A e E também são combustões; o aluno deve pesar \"grandes quantidades\" e \"diariamente\". B e C confundem CO com metano.\n\n" + inep(122),
        "Compare a chama azul (completa) e amarela (incompleta) de um bico de Bunsen ou fogão e discuta por que aquecedores a gás em banheiros fechados são perigosos.",
        "O Proconve, programa brasileiro de controle de emissões veiculares, exigiu catalisadores que convertem CO em CO₂ e reduziu muito a emissão por carro desde os anos 1990.",
        recp("bv122", "intox_co", "poluicao_atm"),
        fontes(122, "https://www.blogdovestibular.com/questoes/questao-comentada-monoxido-carbono-enem-2018.html")),
    "123": mc(
        "Um biólogo estudou populações de roedores em cinco regiões desmatadas. O quadro traz natalidade (n), mortalidade (m), emigração (e) e imigração (i), em indivíduos:\n- I: n 65, m 40, e 23, i 5\n- II: n 27, m 8, e 18, i 2\n- III: n 54, m 28, e 15, i 16\n- IV: n 52, m 25, e 12, i 40\n- V: n 12, m 9, e 6, i 4\n\nA pergunta: se as taxas ficarem constantes, qual região terá maiores prejuízos com grãos?",
        "O crescimento da população é: **(n + i) − (m + e)** (entradas menos saídas).\n\n- I: 70 − 63 = **7**\n- II: 29 − 26 = **3**\n- III: 70 − 43 = **27**\n- IV: 92 − 37 = **55**\n- V: 16 − 15 = **1**\n\nA população IV cresce mais; mais roedores significam mais prejuízo aos grãos. Resposta **D**. (Contas conferidas em Python.)",
        {"A": "A região I tem a maior **natalidade** (65), mas também muitas mortes e emigrações; cresce só 7 por período.",
         "B": "A região II cresce apenas 3; quem olha só natalidade − mortalidade (19) ainda não chega ao maior valor.",
         "C": "A III é a segunda maior (27). Se o aluno considerar só natalidade − mortalidade, a III (26) quase empata com a IV (27); só incluindo a imigração a IV se destaca.",
         "E": "A região V praticamente não cresce (1)."},
        "Some o que entra (nascimentos e imigrantes) e subtraia o que sai (mortes e emigrantes).",
        [rec("ass123", "analise", "Plataforma Assaad"), rec("ag123", "correta", "Projeto Agatha")],
        [cl(BIO, "Ecologia e ciências ambientais", "Dinâmica de populações", "Crescimento populacional: natalidade, mortalidade, imigração e emigração")],
        "**Objetivo:** calcular o crescimento de populações a partir das quatro taxas.\n\n**O que facilita:** a conta é simples e o resultado da IV se destaca (55).\n\n**O que dificulta:** esquecer a imigração ou a emigração; a armadilha mais comum é olhar só a natalidade (marcaria I).\n\n" + inep(123),
        "Peça aos alunos que inventem uma população e simulem 5 gerações em planilha, variando a imigração para ver seu peso no crescimento.",
        "Roedores causam perdas importantes em armazéns de grãos no Brasil; o manejo integrado de pragas combina vedação de silos, limpeza e controle populacional.",
        recp("ass123", "ag123", "din_pop"),
        fontes(123)),
    "124": mc(
        "Para tratar biomassa, prepara-se uma solução de **ácido sulfúrico** diluindo **2 000 vezes** uma solução de **98 g/L**; o ácido se dissocia totalmente. Massas molares: H = 1, O = 16, S = 32. O quadro dá logaritmos: log 2 = 0,3; log 3 = 0,5; log 4 = 0,6; log 5 = 0,7...\n\nA pergunta: qual é o pH da solução diluída?",
        "**1. Concentração inicial:** M(H₂SO₄) = 2 + 32 + 64 = **98 g/mol** → 98 g/L = **1 mol/L**.\n\n**2. Diluição:** 1 ÷ 2 000 = **5 × 10⁻⁴ mol/L**.\n\n**3. Dissociação total:** H₂SO₄ → 2 H⁺ + SO₄²⁻, então [H⁺] = 2 × 5 × 10⁻⁴ = **1 × 10⁻³ mol/L**.\n\n**4. pH** = −log 10⁻³ = **3,0**. Resposta **B**. (Conferido em Python.)",
        {"A": "2,6 corresponde a [H⁺] = 2,5 × 10⁻³ mol/L, cinco vezes acima do valor da concentração diluída. Não reproduzi esse valor por nenhum erro comum testado (esquecer o fator 2, inverter o fator 2, usar a concentração em g/L).",
         "C": "3,2 corresponderia a [H⁺] ≈ 6,3 × 10⁻⁴ mol/L; não reproduzi esse valor por nenhum erro comum testado. Ele não sai dos logaritmos da tabela combinados com 2 000 e o fator 2.",
         "D": "3,3 = −log(5 × 10⁻⁴) = 4 − log 5 = 4 − 0,7: esqueceu que cada H₂SO₄ libera **dois** H⁺ (conferido).",
         "E": "3,6 = −log(2,5 × 10⁻⁴) = 4 − 0,4: dividiu por 2 em vez de multiplicar (como se cada H⁺ viesse de dois ácidos) (conferido)."},
        "Transforme 98 g/L em mol/L, divida por 2 000 e lembre quantos H⁺ cada H₂SO₄ libera.",
        [rec("ass124", "correta", "Plataforma Assaad")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "pH de ácido forte diprótico após diluição"),
         cl(QUI, "Água", "Concentração das soluções", "Diluição e conversão de g/L em mol/L")],
        "**Objetivo:** calcular pH após diluição de ácido diprótico.\n\n**O que facilita:** 98 g/L dá exatamente 1 mol/L e o resultado final é uma potência de 10.\n\n**O que dificulta:** lembrar os dois H⁺ por molécula; quem esquece marca D (3,3), conferido. A e C não tiveram origem reproduzida. Há resolução publicada desta questão (ver recursos); além disso, resolvi por dois caminhos (por [H⁺] direto e por pH = 4 − log 5 − log 2) e ambos dão 3,0.\n\n" + inep(124),
        "Faça diluições sucessivas de vinagre (1:10, 1:100) e meça o pH com fita indicadora; compare com a previsão de que o pH sobe uma unidade a cada diluição de 10 vezes (para ácido forte).",
        "O etanol de segunda geração usa pré-tratamento ácido ou enzimático do bagaço para liberar açúcares da celulose; o processo já opera em usinas brasileiras.",
        recp("ass124", "etanol_br"),
        ("https://plataformaassaad.com.br/?p=23428",)),
    "125": mc(
        "Larvas do **bicho-da-farinha** (*Tenebrio molitor*) comem **isopor** (poliestireno expandido) descartado e o transformam em **dióxido de carbono** e outros componentes, reduzindo o acúmulo desse lixo.\n\nA pergunta: que processo realizado pelas larvas reduz esse impacto?",
        "Transformar um material em substâncias mais simples (como CO₂) pela ação de seres vivos é a **biodegradação**. No caso, bactérias do intestino das larvas ajudam a quebrar o poliestireno, que normalmente quase não se degrada no ambiente. Resposta **C**.",
        {"A": "Bioindicação é usar um ser vivo para **indicar** a qualidade do ambiente (por exemplo, líquens e poluição do ar); as larvas não estão indicando nada, estão degradando.",
         "B": "Biomarcação (biomarcadores) é usar moléculas ou respostas biológicas como sinais de exposição ou doença; não decompõe o isopor.",
         "D": "Bioacumulação é o acúmulo de uma substância no corpo do organismo; o texto diz que o isopor é **transformado** em CO₂, não acumulado.",
         "E": "Biomonitoramento é acompanhar o ambiente ao longo do tempo usando organismos; não elimina o resíduo."},
        "As larvas transformam o isopor em CO₂. Que nome tem a decomposição feita por seres vivos?",
        [rec("ass125", "correta", "Plataforma Assaad"), rec("ag125", "analise", "Projeto Agatha")],
        [cl(BIO, "Ecologia e ciências ambientais", "Tecnologias ambientais", "Biodegradação de poliestireno por larvas de Tenebrio molitor"),
         cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Resíduos plásticos")],
        "**Objetivo:** distinguir termos de ecologia aplicada com o prefixo \"bio\".\n\n**O que facilita:** o texto diz que o isopor é transformado em CO₂.\n\n**O que dificulta:** os termos são parecidos; o aluno precisa saber o significado de cada um. Bioacumulação (D) é a confusão mais provável.\n\n" + inep(125),
        "Monte um glossário com bioindicação, biomonitoramento, bioacumulação, biodegradação e biorremediação, com um exemplo real de cada.",
        "Pesquisas recentes isolaram enzimas e bactérias do intestino de larvas que degradam plásticos; a ideia é usá-las em reatores para tratar resíduos.",
        recp("ass125", "ag125", "microplastico"),
        fontes(125)),
    "126": mc(
        "Duas jarras iguais, uma **branca** e uma **preta**, cheias de água, saem da geladeira a **8 °C** e se mede o tempo até chegarem à temperatura ambiente. Depois, a água é aquecida a **90 °C** e se mede o tempo para esfriar até a temperatura ambiente.\n\nA pergunta: qual jarra demorou menos nas duas situações?",
        "A troca de calor por **radiação** depende da cor da superfície: um bom **absorvedor** de radiação é também um bom **emissor** (lei de Kirchhoff).\n\n- Na água fria, a jarra preta **absorve** melhor a radiação do ambiente e esquenta mais rápido.\n- Na água quente, a jarra preta **emite** melhor radiação e esfria mais rápido.\n\nA jarra preta chega antes à temperatura ambiente **nas duas situações**. Resposta **A**.",
        {"B": "A superfície branca reflete mais e, por isso, também emite menos; ela é a mais lenta nas duas trocas.",
         "C": "Mesmo material, mas superfícies de cores diferentes trocam radiação de forma diferente.",
         "D": "Supõe que a preta só seria boa para absorver; ela também é melhor emissora, por isso esfria mais rápido.",
         "E": "Inverte: a branca não é melhor absorvedora nem melhor emissora que a preta."},
        "Corpos escuros absorvem bem a radiação. E para emitir, são bons ou ruins?",
        [rec("ag126", "correta", "Projeto Agatha")],
        [cl(FIS, "O calor e os fenômenos térmicos", "Transferência de calor e equilíbrio térmico", "Radiação térmica: bom absorvedor é bom emissor"),
         cl(FIS, "O calor e os fenômenos térmicos", "Aplicações e fenômenos térmicos de uso cotidiano", "Cor da superfície e troca de calor")],
        "**Objetivo:** aplicar a relação entre absorção e emissão de radiação térmica.\n\n**O que facilita:** muitos alunos sabem que roupa preta esquenta no sol.\n\n**O que dificulta:** a ideia de que o preto também **esfria** mais rápido é contraintuitiva; a armadilha é D.\n\n" + inep(126),
        "Repita o experimento com duas latas (uma pintada de preto, outra de branco ou embrulhada em papel-alumínio) e termômetros; faça o gráfico temperatura × tempo.",
        "Radiadores de geladeiras e de computadores costumam ser pretos para emitir calor com mais eficiência.",
        recp("ag126"),
        fontes(126)),
    "127": mc(
        "A **cegueira noturna** (nictalopia) é a dificuldade de enxergar com pouca luz; pode ter causa nutricional. O médico recomendou vegetais ricos em **carotenoides**, como a cenoura.\n\nA pergunta: os carotenoides são precursores de quê?",
        "O organismo converte carotenoides (como o **betacaroteno**) em **vitamina A** (retinol). A partir dela forma-se o **retinal**, que se une a uma proteína e forma a **rodopsina**, o pigmento dos **bastonetes** (células fotorreceptoras sensíveis à pouca luz).\n\nSem vitamina A, falta rodopsina e a visão no escuro piora. Resposta **C**.",
        {"A": "Carotenoides não são precursores de hormônios que regeneram a retina; o papel deles é formar vitamina A.",
         "B": "Enzimas são proteínas, feitas de aminoácidos; carotenoides não as originam, e a respiração celular não explica a cegueira noturna.",
         "D": "Tocoferol é a **vitamina E**, um antioxidante; não vem dos carotenoides nem atua na propagação de impulsos.",
         "E": "Vitamina C (ácido ascórbico) não vem dos carotenoides; as plantas a produzem por outra via."},
        "Qual vitamina está ligada à visão e é formada a partir do betacaroteno da cenoura?",
        [rec("ass127", "correta", "Plataforma Assaad"), rec("ag127", "analise", "Projeto Agatha"),
         rec("msd_vitA", "dica", "Manual MSD")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Vitamina A, rodopsina e visão em baixa luminosidade"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Hipovitaminose A e cegueira noturna")],
        "**Objetivo:** relacionar carotenoides, vitamina A e fotorrecepção.\n\n**O que facilita:** a associação cenoura → vitamina A → visão é bem conhecida.\n\n**O que dificulta:** E (vitamina C, antioxidante) e D (tocoferol) são vitaminas reais, mas sem relação com os carotenoides.\n\n" + inep(127),
        "Mostre o esquema do ciclo visual (rodopsina se decompõe com a luz e se regenera no escuro) e relacione com a adaptação ao entrar num cinema.",
        "A suplementação de vitamina A é feita pelo SUS em crianças de regiões com risco de deficiência, segundo o Programa Nacional de Suplementação de Vitamina A.",
        recp("ass127", "ag127", "msd_vitA"),
        fontes(127, "https://www.msdmanuals.com/pt/casa/distúrbios-nutricionais/vitaminas/deficiência-de-vitamina-a")),
    "128": mc(
        "Um carrinho de fricção: girando as rodas para trás contra uma superfície rugosa, uma mola acumula energia. Solto, ele anda sozinho para a frente, **sem deslizar**.\n\nA pergunta: a energia da mola vira energia cinética pela ação de que força de atrito?",
        "A mola gira as rodas; a roda empurra o chão **para trás** no ponto de contato, e o chão reage empurrando a roda **para a frente** (3ª lei de Newton). Essa força do chão sobre a roda é o atrito que impulsiona o carrinho.\n\nComo a roda rola **sem deslizar**, o ponto de contato não escorrega em relação ao chão: o atrito é **estático**. Ele atua **na roda**, aplicado **pela superfície rugosa**. Resposta **B**.",
        {"A": "O eixo não aplica atrito que empurre o carrinho para a frente; e não há deslizamento, então o atrito não é dinâmico.",
         "C": "Inverte quem aplica e quem recebe: a força que move o carrinho é a do chão **na roda**; a força da roda no chão é a reação, que atua no chão.",
         "D": "Errado duas vezes: o atrito é estático (sem deslizar) e a força que move o carrinho atua na roda.",
         "E": "Acerta o corpo e o agente, mas o atrito é **estático**: dinâmico só se a roda patinasse."},
        "\"Sem deslizar\" indica atrito estático ou dinâmico? E qual força empurra o carrinho para a frente: a do chão na roda ou a da roda no chão?",
        [rec("ass128", "correta", "Plataforma Assaad"), rec("ag128", "analise", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Atrito estático no rolamento sem deslizamento"),
         cl(FIS, "Energia, trabalho e potência", "Conceito de energia potencial e de energia cinética", "Energia elástica convertida em cinética")],
        "**Objetivo:** identificar tipo, agente e corpo de aplicação da força de atrito que impulsiona um veículo.\n\n**O que facilita:** \"sem deslizar\" aponta para atrito estático (elimina A, D e E).\n\n**O que dificulta:** separar B de C exige pensar em ação e reação: quem empurra o carrinho é o chão.\n\n" + inep(128),
        "Coloque o carrinho sobre uma folha de papel apoiada em lápis (roletes): ao soltá-lo, o papel vai para trás, mostrando a força da roda no chão.",
        "Controles de tração em carros evitam que as rodas patinem, mantendo o atrito estático, que é maior que o dinâmico e dá mais aceleração.",
        recp("ass128", "ag128"),
        fontes(128)),
    "129": mc(
        "A fotossíntese tem duas fases: uma que produz **ATP** e reduz o **NADP⁺** (a NADPH) e outra que **fixa o carbono**.\n\nA pergunta: o que é essencial para a etapa que produz ATP e NADPH?",
        "A etapa que produz ATP e NADPH é a **fase fotoquímica** (\"fase clara\"), nos tilacoides:\n\n- a **luz** excita a clorofila e impulsiona os elétrons;\n- a **água** sofre fotólise e repõe esses elétrons, liberando O₂.\n\nSão essenciais, portanto, **radiação luminosa e água**. Resposta **C**.",
        {"A": "A água entra, mas o oxigênio é **produto** dessa fase, não reagente.",
         "B": "Glicose é produto da fixação de carbono (outra fase), e oxigênio é produto da fase clara; nenhum dos dois é necessário a ela.",
         "D": "A luz é essencial, mas a glicose não participa da fase clara; ela é formada depois.",
         "E": "O CO₂ é usado na fixação de carbono (ciclo de Calvin), e o O₂ é produto; nenhum é reagente da fase clara."},
        "Na fase clara, de onde vêm a energia e os elétrons?",
        [rec("ass129", "correta", "Plataforma Assaad"), rec("ag129", "analise", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fase fotoquímica: luz e fotólise da água produzindo ATP e NADPH")],
        "**Objetivo:** identificar os requisitos da fase clara da fotossíntese.\n\n**O que facilita:** o texto define a fase pelos seus produtos (ATP e NADPH).\n\n**O que dificulta:** confundir reagentes e produtos das duas fases (O₂ é produto; CO₂ e glicose pertencem à outra fase).\n\n" + inep(129),
        "Faça o experimento da elódea: conte bolhas de O₂ com a planta perto e longe de uma lâmpada; discuta que o O₂ vem da água.",
        "Pesquisadores desenvolvem a \"fotossíntese artificial\", que usa luz para quebrar a água e produzir combustíveis como o hidrogênio.",
        recp("ass129", "ag129"),
        fontes(129)),
    "130": mc(
        "No infravermelho, a frequência absorvida por uma ligação é **maior** quando a ligação é **mais forte** e os átomos são **mais leves**. A molécula é a **2-amino-6-cianopiridina**: um anel de piridina (com ligações C–C, C=C, C–N e C=N), um grupo NH₂ e um grupo ciano (–C≡N).\n\nA pergunta: que ligação entre átomos diferentes do hidrogênio absorve no infravermelho com maior frequência?",
        "Entre os átomos (C e N), a massa varia pouco; o que decide é a **força da ligação**. Ligação **tripla** é mais forte que dupla, e dupla mais forte que simples.\n\nA única tripla da molécula é a do grupo ciano, **C≡N**, que absorve a maior frequência (por volta de 2 200 cm⁻¹, contra cerca de 1 600 cm⁻¹ das duplas). Resposta **E**.",
        {"A": "C–C é ligação simples, das mais fracas; absorve em frequência baixa.",
         "B": "C–N simples também é fraca, embora o N seja só um pouco mais pesado que o C.",
         "C": "C=C é dupla: mais forte que as simples, mas mais fraca que a tripla C≡N.",
         "D": "C=N é dupla; a tripla C≡N, com os mesmos átomos, é mais forte."},
        "Os átomos (C e N) têm massas parecidas. Então o que decide é a força da ligação: simples, dupla ou tripla?",
        [rec("ass130", "correta", "Plataforma Assaad")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Ligação Covalente", "Força de ligações simples, duplas e triplas e absorção no infravermelho"),
         cl(QUI, "Compostos de Carbono", "Estrutura e propriedades de compostos orgânicos nitrogenados", "Grupo nitrila (ciano) e anel de piridina")],
        "**Objetivo:** aplicar uma regra dada no texto (força e massa) a uma estrutura química.\n\n**O que facilita:** o texto dá o critério; basta achar a ligação mais forte.\n\n**O que dificulta:** reconhecer que o \"NC\" desenhado no anel é um grupo ciano, com ligação tripla.\n\n" + inep(130),
        "Use molas de rigidez diferente com bolinhas presas para mostrar que a mola mais dura (ligação mais forte) vibra mais rápido.",
        "A espectroscopia no infravermelho é usada em bafômetros, em controle de qualidade de combustíveis e na análise de drogas apreendidas pela perícia.",
        recp("ass130"),
        fontes(130)),
}

salvar(PROVA, F)
