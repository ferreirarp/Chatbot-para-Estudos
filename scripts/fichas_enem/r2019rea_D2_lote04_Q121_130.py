#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 121 a 130."""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D2_comum import inep

PROVA = "2019_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão para cada questão (ENEM 2019 PPL)
ASS = {
    121: "https://plataformaassaad.com.br/?p=22048",
    122: "https://plataformaassaad.com.br/?p=22067",
    123: "https://plataformaassaad.com.br/?p=22070",
    124: "https://plataformaassaad.com.br/?p=22075",
    125: "https://plataformaassaad.com.br/?p=22081",
    126: "https://plataformaassaad.com.br/?p=22084",
    127: "https://plataformaassaad.com.br/?p=22088",
    128: "https://plataformaassaad.com.br/?p=22093",
    129: "https://plataformaassaad.com.br/?p=22101",
    130: "https://plataformaassaad.com.br/?p=22106",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

QC = {121: "https://www.qconcursos.com/questoes-do-enem/questoes/a00a6ba6-b7",
      123: "https://www.qconcursos.com/questoes-do-enem/questoes/a02267db-b7",
      124: "https://www.qconcursos.com/questoes-do-enem/questoes/a025f258-b7",
      126: "https://www.qconcursos.com/questoes-do-enem/questoes/a02d390f-b7",
      128: "https://www.qconcursos.com/questoes-do-enem/questoes/9ff495c2-b7",
      129: "https://www.qconcursos.com/questoes-do-enem/questoes/9ff7f623-b7"}
for n, u in QC.items():
    novo(f"qc{n}", f"Questão {n} do ENEM 2019 PPL com comentários de estudantes (Qconcursos)", u, "comentario")
novo("ag130", "ENEM PPL 2019: teoria do refúgio e especiação (resolução do Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-biologia/amazonia/02-enem-ppl-2019-a-principal-explicacao-para-a-grande-variedade-de-especies-na-amazonia-e-a-teoria-do-refugio-nos.php", "comentario")
novo("ag_qui19ppl", "Química: questões do ENEM PPL 2019 resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2019-2.php", "apostila")
novo("ag_diluicao", "Diluição de soluções: questões do ENEM (Projeto Agatha)",
     "https://www.projetoagathaedu.com.br/questoes-enem/quimica-3/dissolucao/diluicao-de-solucoes.php", "apostila")
novo("fapesp_refugios", "Refúgios abalados: novas explicações para a diversidade amazônica (Revista Pesquisa FAPESP)",
     "https://revistapesquisa.fapesp.br/refugios-abalados/", "artigo")

DESC = ("\n\n**Item descartado da nota:** o INEP retirou esta questão do cálculo da nota de 2019 (o algoritmo da TRI não convergiu para ela, "
        "segundo os microdados). Isso é um problema estatístico do item, não um erro de conteúdo: o gabarito oficial (B) continua valendo para estudo.")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, QC) if n in d) + extra


F = {
    "121": mc(
        "Para ir à rede de esgoto, o resíduo deve ser **neutro** e livre de solventes inflamáveis e de elementos tóxicos (Pb, Cr, Hg). Há frascos de **volumes iguais**:\n- I: H₂CrO₄ 0,1 mol/L\n- II: NaOH 0,2 mol/L\n- III: HCl 0,1 mol/L\n- IV: H₂SO₄ 0,1 mol/L\n- V: CH₃COOH 0,2 mol/L\n- VI: NaHCO₃ 0,1 mol/L\n\nA pergunta: que mistura de dois resíduos pode ser descartada?",
        "Com volumes iguais (V), compare os mol de H⁺ e de OH⁻:\n- **II + IV**: NaOH dá 0,2·V mol de OH⁻; H₂SO₄ é diácido e dá 2 × 0,1·V = 0,2·V mol de H⁺. Quantidades **iguais**: H⁺ + OH⁻ → H₂O, e sobra só Na₂SO₄ em água, **neutro**. Sem metais tóxicos.\n\nResposta **C**.",
        {"A": "O resíduo I contém **cromo** (H₂CrO₄), elemento tóxico proibido na rede de esgoto.",
         "B": "NaOH 0,2·V mol de OH⁻ e HCl só 0,1·V mol de H⁺: sobra base, a mistura fica **básica**.",
         "D": "Ácido acético (0,2·V) e bicarbonato (0,1·V) reagem 1:1: sobra ácido acético, a mistura fica **ácida**.",
         "E": "H₂SO₄ dá 0,2·V mol de H⁺ e o bicarbonato neutraliza só 0,1·V: sobra ácido, a mistura fica **ácida**. É a armadilha de quem conta só **1 H⁺** por H₂SO₄: aí teria 0,1·V de H⁺ para 0,1·V de bicarbonato e acharia a mistura neutra."},
        "Volumes iguais: compare **mol de H⁺** com **mol de OH⁻**. Lembre que o H₂SO₄ libera **dois** H⁺.",
        [rec("ass121", "correta", "Plataforma Assaad"), rec("qc121", "analise", "Qconcursos"), rec("ag_qui19ppl", "dica", "Projeto Agatha")],
        [cl(QUI, "Água", "Principais propriedades dos ácidos e bases: indicadores, condutibilidade elétrica, reação com metais, reação de neutralização", "Neutralização total entre NaOH e H₂SO₄ em volumes iguais"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Descarte de resíduos químicos de laboratório")],
        "**Objetivo:** usar estequiometria de neutralização (considerando a acidez do H₂SO₄) e critérios ambientais de descarte.\n\n**O que facilita:** o resíduo I é eliminado pelo cromo.\n\n**O que dificulta:** lembrar que o H₂SO₄ libera 2 H⁺ por molécula; quem conta 1 H⁺ acha que IV + VI fica neutro (0,1·V de H⁺ para 0,1·V de bicarbonato) e marca E.\n\n" + inep(121),
        "Misture volumes iguais de soluções de NaOH e H₂SO₄ nas concentrações da questão (diluídas) com indicador e mostre a cor neutra; repita com HCl no lugar do H₂SO₄.",
        "Universidades e indústrias têm programas de gestão de resíduos químicos; o descarte irregular na pia é infração ambiental.",
        recp("ass121", "qc121", "ag_qui19ppl"),
        fontes(121)),
    "122": mc(
        "Biólogos descobriram um animal de uma região **extremamente árida** do Brasil. A **urina** dele é **hipertônica** (mais concentrada) em relação ao sangue.\n\nA pergunta: que adaptação permite a esse animal viver ali?",
        "Urina hipertônica significa eliminar os resíduos com **pouca água**: o animal economiza água na excreção. Num ambiente árido, a mesma estratégia vale para as outras vias de perda, e a alternativa que segue essa lógica é a **diminuição da transpiração** (menos água perdida pela pele). Resposta **A**.",
        {"B": "Fezes hidratadas desperdiçam água; animais de deserto produzem fezes **secas**.",
         "C": "Hábitos diurnos expõem o animal ao calor e aumentam a perda de água; adaptações típicas de deserto são hábitos **noturnos**.",
         "D": "Eliminar muita água na urina é o oposto de urina hipertônica (concentrada).",
         "E": "Amônia é muito tóxica e exige **muita água** para ser eliminada; animais de ambientes secos excretam ureia ou ácido úrico."},
        "O animal \"economiza\" água na urina. Qual alternativa também economiza água?",
        [rec("ass122", "correta", "Plataforma Assaad")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Conservação de água em animais de regiões áridas"),
         cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Excreção: urina hipertônica e excretas nitrogenados")],
        "**Objetivo:** relacionar urina concentrada a outras estratégias de economia de água.\n\n**O que facilita:** três distratores (B, D, E) desperdiçam água.\n\n**O que dificulta:** a questão não diz explicitamente que o animal transpira menos; o aluno deve escolher a adaptação coerente com a economia de água.\n\n" + inep(122),
        "Compare dados de concentração da urina de um rato-canguru, de um humano e de um peixe de água doce; peça que a turma explique as diferenças pelo ambiente.",
        "Roedores da Caatinga, como o mocó, sobrevivem longos períodos sem beber água graças a rins que concentram a urina e a hábitos que reduzem a perda hídrica.",
        recp("ass122", "caatinga"),
        fontes(122)),
    "123": mc(
        "Um novo larvicida para o *Aedes aegypti* vem com **10% (v/v)** de princípio ativo. Todo o conteúdo do frasco deve ser diluído em água até **1 L**, para obter **2%** em volume.\n\nA pergunta: que volume de larvicida deve haver no frasco?",
        "Na diluição, a quantidade de princípio ativo não muda:\n\nC₁·V₁ = C₂·V₂ → 0,10·V₁ = 0,02 × 1 000 mL → **V₁ = 200 mL**.\n\nConferindo: 200 mL a 10% têm 20 mL de princípio ativo; em 1 000 mL, 20 mL é 2%. Resposta **D**.\n\nOutro caminho: de 10% para 2%, a solução fica 5 vezes mais diluída, então o volume aumenta 5 vezes: 1 000 ÷ 5 = 200 mL.",
        {"A": "10 mL de larvicida têm 1 mL de princípio ativo: em 1 L, daria só **0,1%** (20 vezes menos que o pedido).",
         "B": "50 mL têm 5 mL de princípio ativo: em 1 L, daria **0,5%**. Não reproduzi um erro comum que leve a esse valor.",
         "C": "100 mL é 10% de 1 L (confunde a porcentagem do produto com a fração do volume final); daria só **1%** de princípio ativo.",
         "E": "500 mL têm 50 mL de princípio ativo: em 1 L, daria **5%**, mais que o dobro do pedido."},
        "Quantos mL de princípio ativo há em 1 L a 2%? Que volume da solução a 10% contém essa quantidade?",
        [rec("ass123", "correta", "Plataforma Assaad"), rec("qc123", "analise", "Qconcursos"), rec("ag_diluicao", "dica", "Projeto Agatha")],
        [cl(QUI, "Água", "Concentração das soluções", "Diluição: C₁V₁ = C₂V₂ com porcentagem em volume"),
         cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Larvicidas no controle do Aedes aegypti")],
        "**Objetivo:** aplicar a conservação do soluto na diluição.\n\n**O que facilita:** números redondos (fator 5).\n\n**O que dificulta:** perceber que o volume do frasco já faz parte do 1 L final. Conferi em Python cada alternativa pela concentração final que produziria (0,1%, 0,5%, 1%, 2%, 5%); só 200 mL dá 2%.\n\n" + inep(123),
        "Faça diluições de suco concentrado com a turma (1 parte de suco para 4 de água) e relacione com a fórmula C₁V₁ = C₂V₂.",
        "A resistência do Aedes aegypti a inseticidas levou o Ministério da Saúde a trocar produtos ao longo dos anos; o descarte correto dos frascos também faz parte do protocolo.",
        recp("ass123", "qc123", "ag_diluicao", "larvicida", "resist_pest"),
        fontes(123)),
    "124": mc(
        "Um apontador a laser de luz **monocromática** estava fraco. Trocadas as baterias, a **intensidade aumentou** e a **cor não mudou**. A luz tem amplitude, comprimento de onda, fase, frequência e velocidade.\n\nA pergunta: qual propriedade está ligada ao aumento do brilho?",
        "A **cor** da luz é determinada pela **frequência** (e, num mesmo meio, pelo comprimento de onda). Como a cor não mudou, essas grandezas não mudaram. A velocidade da luz no ar é praticamente constante.\n\nO **brilho** (intensidade) é a energia transportada por segundo por unidade de área, que é proporcional ao **quadrado da amplitude**. Pilhas novas → mais energia → onda de **maior amplitude**. Resposta **A**.",
        {"B": "Se a frequência mudasse, a **cor** mudaria; o texto diz que a cor ficou igual.",
         "C": "A fase indica em que ponto do ciclo a onda está; não determina o brilho.",
         "D": "A velocidade da luz no ar não depende da fonte nem das pilhas.",
         "E": "Comprimento de onda também define a cor; como a cor não mudou, ele não mudou."},
        "Cor não mudou → frequência e comprimento de onda não mudaram. O que sobra para o brilho?",
        [rec("ass124", "correta", "Plataforma Assaad"), rec("qc124", "dica", "Qconcursos")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Pulsos e ondas", "Amplitude e intensidade da luz"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Período, frequência, ciclo", "Frequência e cor da luz monocromática")],
        "**Objetivo:** distinguir as grandezas de uma onda pelo efeito observável (cor × brilho).\n\n**O que facilita:** o texto diz que a cor não mudou.\n\n**O que dificulta:** associar \"intensidade\" a amplitude, e não a frequência (B), erro comum de quem pensa em \"mais energia = mais frequência\" (isso vale para a energia de **cada fóton**, não para o brilho).\n\n" + inep(124),
        "Use a analogia com o som: aumentar o volume (amplitude) não muda a nota (frequência). Mostre num aplicativo de osciloscópio no celular.",
        "Apontadores laser muito potentes podem causar lesões na retina; o Inmetro regulamenta a potência máxima desses produtos no Brasil.",
        recp("ass124", "qc124", "rad_em"),
        fontes(124)),
    "125": mc(
        "Em invernos rigorosos, acendiam-se fogueiras em **salas fechadas**. Se as pessoas dormiam antes de apagar o fogo, podiam **morrer mesmo sem incêndio**.\n\nA pergunta: qual a causa principal desse risco?",
        "Numa sala fechada, o O₂ vai sendo consumido pela fogueira e a queima da lenha passa a ser **incompleta**, produzindo **monóxido de carbono (CO)**, gás incolor e inodoro. O CO se liga à hemoglobina com afinidade muito maior que o O₂ e impede o transporte de oxigênio: a pessoa adormecida perde a consciência e morre por intoxicação, sem perceber. Resposta **E**.",
        {"A": "A fuligem suja e irrita, mas não é a causa principal de morte silenciosa.",
         "B": "O calor de uma fogueira doméstica aquece o ambiente; não mata sem incêndio.",
         "C": "Quem consome o oxigênio, principalmente, é a fogueira, não a respiração das pessoas; e antes de faltar O₂, o CO produzido já é letal.",
         "D": "O texto diz \"mesmo sem a ocorrência de incêndio\"; queimaduras por faíscas não explicam essas mortes."},
        "Pouco oxigênio → combustão **incompleta** → que gás tóxico se forma?",
        [rec("ass125", "correta", "Plataforma Assaad"), rec("intox_co", "dica")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Monóxido de carbono em ambientes fechados"),
         cl(QUI, "Transformações Químicas e Energia", "Transformações químicas e energia calorífica", "Combustão completa e incompleta")],
        "**Objetivo:** relacionar combustão incompleta à produção de CO e seu efeito no organismo.\n\n**O que facilita:** é tema frequente em notícias de acidentes com aquecedores.\n\n**O que dificulta:** quase nada; C pode atrair quem pensa só em \"falta de ar\".\n\n" + inep(125),
        "Compare a chama azul (completa) e amarela (incompleta) de um fogão a gás e discuta por que aquecedores a gás devem ficar em local ventilado.",
        "Ainda ocorrem mortes por CO com aquecedores a gás em banheiros fechados e com geradores dentro de casa; detectores de CO são recomendados.",
        recp("ass125", "intox_co"),
        fontes(125)),
    "126": mc(
        "Um herbicida de **largo espectro** inibe uma **enzima vegetal** necessária para fazer aminoácidos essenciais; ele pode prejudicar também a soja cultivada.\n\nA pergunta: como se desenvolve a resistência da soja a esse herbicida?",
        "A soja resistente é obtida por **transgenia**: introduz-se nela um **gene de outra espécie** (por exemplo, de uma bactéria) que codifica uma versão da enzima **não inibida** pelo herbicida. A planta continua fabricando os aminoácidos mesmo com o produto aplicado. É o caso da soja tolerante ao glifosato. Resposta **D**.",
        {"A": "Expor a planta ao herbicida não a faz \"desenvolver\" resistência; essa é uma visão lamarckista. Resistência por seleção natural levaria muitas gerações e não é o método de desenvolvimento usado.",
         "B": "Dar aminoácidos no solo não induz a formação de moléculas de resistência; características não são criadas pelo ambiente desse modo.",
         "C": "Mutagênese por raios X produz mutações **aleatórias**; não há como \"programar\" a mutação certa. O método usado para a soja comercial é a transgenia.",
         "E": "Enzimas adicionadas ao fertilizante seriam degradadas e não entrariam funcionando nas células da planta."},
        "Qual alternativa descreve um organismo **transgênico**?",
        [rec("ass126", "correta", "Plataforma Assaad"), rec("qc126", "analise", "Qconcursos")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Soja transgênica tolerante a herbicida"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Gene de outra espécie que codifica enzima não inibida")],
        "**Objetivo:** reconhecer a transgenia como técnica para obter plantas tolerantes a herbicidas.\n\n**O que facilita:** as alternativas A, B e E usam raciocínio lamarckista ou biologicamente impossível.\n\n**O que dificulta:** C (mutagênese) é uma técnica real de melhoramento, mas não permite obter a mutação desejada de forma dirigida. Um dos comentários publicados observa que o termo técnico mais preciso seria \"tolerância\".\n\n" + inep(126),
        "Organize um debate sobre transgênicos: vantagens agronômicas, uso de herbicidas e rotulagem (o símbolo \"T\" amarelo nos produtos).",
        "O Brasil é um dos maiores produtores de soja transgênica do mundo; o uso intenso de herbicidas já selecionou plantas daninhas resistentes.",
        recp("ass126", "qc126", "pesticida", "resist_pest"),
        fontes(126)),
    "127": mc(
        "As fêmeas do *Aedes aegypti* têm **olfato refinado**: detectam pessoas pelas **moléculas de odor do suor** e voam até elas para picar.\n\nA pergunta: que medida interfere na localização do hospedeiro **por meio do olfato**?",
        "Repelentes em **cremes ou pomadas** têm princípios ativos (como DEET, icaridina ou IR3535) que **mascaram ou bloqueiam** a percepção dos odores humanos pelo mosquito. Assim ele não \"encontra\" a pessoa pelo cheiro. Resposta **E**.",
        {"A": "Telas impedem fisicamente a entrada do mosquito, mas não interferem no olfato.",
         "B": "Eliminar criadouros reduz a população de mosquitos, mas não afeta a localização do hospedeiro pelo cheiro.",
         "C": "Borrifar água em locais abertos não engana o olfato e pode até criar acúmulos de água.",
         "D": "Banhos reduzem o suor por algum tempo, mas o corpo continua liberando odores e CO₂; não é a medida que atua sobre o olfato de forma eficaz."},
        "Qual medida age **no cheiro** que o mosquito sente?",
        [rec("ass127", "correta", "Plataforma Assaad")],
        [cl(BIO, "Qualidade de vida das populações humanas", "Principais doenças que afetam a população brasileira: caracterização, prevenção e profilaxia", "Repelentes contra o Aedes aegypti"),
         cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Olfato de insetos hematófagos")],
        "**Objetivo:** escolher a medida que atua sobre a percepção olfativa do vetor.\n\n**O que facilita:** o enunciado restringe a \"essa modalidade sensorial\" (olfato).\n\n**O que dificulta:** as outras medidas (A, B) também são úteis contra a dengue, mas por outros mecanismos.\n\n" + inep(127),
        "Peça que a turma leia rótulos de repelentes, identifique o princípio ativo e o tempo de proteção, e compare as recomendações para crianças e gestantes.",
        "Com o aumento dos casos de dengue, a Anvisa e o Ministério da Saúde reforçam o uso de repelentes registrados, especialmente por gestantes.",
        recp("ass127", "aedes", "dengue"),
        fontes(127)),
    "128": mc(
        "O **ouro de tolo** tem **90% de pirita (FeS₂)**, usada para fazer ácido sulfúrico com **rendimento global de 90%**:\n- 4 FeS₂ + 11 O₂ → 2 Fe₂O₃ + 8 SO₂\n- 2 SO₂ + O₂ → 2 SO₃\n- SO₃ + H₂O → H₂SO₄\n\nMassas molares: FeS₂ 120 g/mol; H₂SO₄ 98 g/mol.\n\nA pergunta: que massa de H₂SO₄, em kg, sai de **2,0 kg** de ouro de tolo?",
        "**1. Pirita:** 2,0 kg × 0,90 = 1,8 kg = 1 800 g → 1 800 ÷ 120 = **15 mol** de FeS₂.\n\n**2. Proporção global:** cada FeS₂ tem 2 S, e cada S vira um H₂SO₄ (4 FeS₂ → 8 SO₂ → 8 SO₃ → 8 H₂SO₄). Logo, 1 FeS₂ → **2 H₂SO₄**: 30 mol.\n\n**3. Massa teórica:** 30 × 98 = 2 940 g = 2,94 kg.\n\n**4. Rendimento:** 2,94 × 0,90 ≈ **2,6 kg**. Resposta **C**.",
        {"A": "0,33 kg sai de usar a proporção errada 4 FeS₂ : 1 H₂SO₄ (ler só os coeficientes 4 e 1), com os dois 90% aplicados: 2,0 × 0,9 × 0,9 × 98 ÷ 480 ≈ 0,33 (conferido).",
         "B": "0,41 kg sai da mesma proporção errada 4:1, sem descontar nenhum dos 90%: 2,0 × 98 ÷ 480 ≈ 0,41 (conferido).",
         "D": "2,9 kg (2,94) é o valor **teórico**: faltou aplicar o rendimento de 90% (ou a pureza de 90%) (conferido).",
         "E": "3,3 kg (3,27) ignora **as duas** porcentagens: 2,0 kg ÷ 120 × 2 × 98 (conferido)."},
        "Siga o enxofre: cada FeS₂ tem **dois** S, e cada S vira um H₂SO₄. Depois aplique os dois 90%.",
        [rec("ass128", "correta", "Plataforma Assaad"), rec("qc128", "analise", "Qconcursos"), rec("ag_qui19ppl", "dica", "Projeto Agatha")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Reações sucessivas, pureza e rendimento (pirita → ácido sulfúrico)"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Indústria Química: obtenção e utilização do cloro, hidróxido de sódio, ácido sulfúrico, amônia e ácido nítrico", "Produção de ácido sulfúrico a partir da pirita")],
        "**Objetivo:** fazer estequiometria com reações em sequência, pureza e rendimento.\n\n**O que facilita:** basta seguir o enxofre (1 FeS₂ → 2 H₂SO₄).\n\n**O que dificulta:** aplicar **dois** fatores de 90% (pureza e rendimento). Conferi todos os distratores em Python: D e E esquecem um ou os dois 90%; A e B usam a proporção errada 4:1.\n\n" + inep(128),
        "Mostre uma amostra de pirita (ou foto) e peça que a turma monte o \"caminho do enxofre\" até o ácido sulfúrico, somando as equações.",
        "O ácido sulfúrico é o produto químico mais fabricado do mundo; no Brasil, grande parte vai para a produção de fertilizantes fosfatados.",
        recp("ass128", "qc128", "ag_qui19ppl"),
        fontes(128)),
    "129": mc(
        "Etanol: densidade **0,8 g/cm³**, massa molar **46 g/mol**, calor de combustão **≈ −1 300 kJ/mol**. Um carro econômico faz até **20 km/L**.\n\nA pergunta: que energia é consumida para percorrer **400 km** nessa condição?",
        "**1. Volume:** 400 km ÷ 20 km/L = **20 L** = 20 000 cm³.\n\n**2. Massa:** 20 000 × 0,8 = **16 000 g**.\n\n**3. Mol:** 16 000 ÷ 46 ≈ **348 mol**.\n\n**4. Energia:** 348 × 1 300 ≈ 452 000 kJ = **452 MJ**. Resposta **B**." + DESC,
        {"A": "565 MJ sai de esquecer a densidade (tomar 20 000 g em vez de 16 000 g): 20 000 ÷ 46 × 1 300 ≈ 565 000 kJ (conferido).",
         "C": "520 kJ = 400 × 1 300 ÷ 1 000: multiplica a distância pelo calor de combustão, conta sem sentido físico (conferido o número).",
         "D": "390 kJ não reproduzi por nenhum erro comum testado. Seria a energia de só 0,3 mol de etanol (cerca de 17 mL), o suficiente para uns 350 m: mil vezes menos que o necessário.",
         "E": "348 é o **número de mol** de etanol (16 000 ÷ 46 ≈ 348), não a energia; a alternativa ainda troca a unidade para kJ (conferido)."},
        "Siga a cadeia: km → L → g (densidade) → mol (massa molar) → kJ (calor de combustão).",
        [rec("ass129", "correta", "Plataforma Assaad"), rec("qc129", "analise", "Qconcursos"), rec("ag_qui19ppl", "dica", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Equações termoquímicas", "Energia liberada na combustão do etanol"),
         cl(QUI, "Representação das transformações químicas", "Grandezas Químicas: massa, volume, mol, massa molar, constante de Avogadro", "Volume → massa → mol com densidade e massa molar")],
        "**Objetivo:** encadear conversões (volume, massa, mol) e calcular a energia de combustão.\n\n**O que facilita:** os números são redondos (20 L).\n\n**O que dificulta:** usar a densidade e acertar a unidade (kJ → MJ). Conferi em Python: sem densidade sai 565 MJ (A); 348 é o número de mol (E); 520 = 400 × 1,3 (C); 390 kJ (D) não tem origem reproduzida.\n\n" + inep(129) + " A ficha mantém o gabarito oficial (B).",
        "Peça que a turma calcule, com o consumo do carro da família, a energia gasta numa viagem e compare com o consumo mensal de energia elétrica da casa (kWh → MJ).",
        "O etanol brasileiro de cana emite bem menos CO₂ no ciclo de vida que a gasolina; o programa RenovaBio estimula sua produção.",
        recp("ass129", "qc129", "ag_qui19ppl", "etanol_br"),
        fontes(129)),
    "130": mc(
        "Pela **teoria do refúgio**, nas glaciações dos últimos 100 000 anos as florestas da Amazônia **encolheram** em núcleos **isolados** durante as secas. Os animais de cada núcleo se **diferenciaram geneticamente**, formando espécies ou subespécies diferentes.\n\nA pergunta: que processo evolutivo é esse?",
        "O ponto central é a **separação geográfica** (núcleos de floresta isolados) seguida de diferenciação genética até formar novas espécies. Especiação com **barreira geográfica** é a **especiação (evolução) alopátrica** (\"pátria\" = lugar; \"alo\" = outro, diferente). Resposta **C**.",
        {"A": "Anagênese é a transformação de **uma** linhagem ao longo do tempo, sem se dividir; o texto descreve a origem de **várias** espécies a partir de uma.",
         "B": "Coevolução é a evolução recíproca de espécies que interagem (como planta e polinizador); não é o caso.",
         "D": "Especiação simpátrica ocorre **sem** separação geográfica; o texto destaca justamente o isolamento dos núcleos.",
         "E": "Convergência adaptativa é quando espécies diferentes ficam parecidas por viverem em ambientes semelhantes; o texto fala do contrário: populações iguais que ficam diferentes."},
        "Os grupos ficaram **separados no espaço**. Qual tipo de especiação depende de barreira geográfica?",
        [rec("ass130", "correta", "Plataforma Assaad"), rec("ag130", "D", "Projeto Agatha")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Especiação alopátrica e teoria dos refúgios amazônicos"),
         cl(BIO, "Ecologia e ciências ambientais", "Biogeografia", "Glaciações e fragmentação da floresta amazônica")],
        "**Objetivo:** identificar a especiação alopátrica num caso brasileiro.\n\n**O que facilita:** o texto descreve explicitamente o isolamento.\n\n**O que dificulta:** confundir os termos (anagênese, simpátrica). Vale comentar que a teoria dos refúgios é debatida hoje (a formação dos rios também explica a diversidade), mas a questão pede só o processo evolutivo.\n\n" + inep(130),
        "Mostre o mapa de distribuição de espécies de saguis ou macacos amazônicos separados por grandes rios e discuta isolamento geográfico.",
        "Pesquisas recentes discutem se os refúgios florestais ou os rios amazônicos explicam melhor a enorme diversidade da Amazônia.",
        recp("ass130", "ag130", "fapesp_refugios", "deriva"),
        fontes(130, "https://revistapesquisa.fapesp.br/refugios-abalados/")),
}

salvar(PROVA, F)
