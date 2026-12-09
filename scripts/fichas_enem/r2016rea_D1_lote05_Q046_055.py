#!/usr/bin/env python3
"""ENEM 2016, 3ª aplicação (PPL), 1º dia (caderno 9, branco): fichas das questões 46 a 55 (Ciências da Natureza).

Contas conferidas em Python antes de gravar:
- Q49: 4e-6 m³ / 2000 m² = 2e-9 m (ordem 10^-9 m).
- Q54: 1 mg de C2H4 = 1/28 mmol; KMnO4 = 2/3 disso x 158 g/mol = 3,76 mg; proporção 1:1 daria 5,64 mg;
  proporção 3:2 (invertida) daria 8,46 mg.
- Q55: 1 W x 30 x 86 400 s = 2,592 MJ; / 0,3 = 8,64 MJ; 2,592 x 0,7/0,3 = 6,05 MJ; 45 W x 30 dias = 116,6 MJ;
  45 W / 0,3 = 388,8 MJ (nenhuma conta simples conferida dá exatamente 377 MJ).
"""
from base import cl, salvar
from r2016rea_D1_comum import BIO, FIS, PROVA, QUI, ficha

F = {
    "46": ficha(
        46, "diferenças entre célula vegetal e animal",
        "Um pesquisador preparou, para o microscópio óptico, um fragmento do **caule de uma margarida** e um "
        "fragmento de **pele de rato**. Por descuido, as amostras se misturaram.\n\n"
        "A pergunta: que estruturas celulares, se reconhecidas, permitiriam separar as amostras?",
        "Só a célula **vegetal** tem **parede celular** (de celulose, que dá contorno bem marcado à célula) e "
        "**cloroplastos** (no caule verde). A célula animal não tem nenhum dos dois. Resposta **E**.",
        {"A": "Ribossomos e mitocôndrias existem nas células animais e vegetais.",
         "B": "Centríolos são típicos de células animais (ausentes na maioria das plantas); e lisossomos não são "
              "\"muito numerosos nas plantas\".",
         "C": "Envoltório nuclear e nucléolo existem em todas as células eucarióticas, de planta e de animal.",
         "D": "Lisossomos e peroxissomos existem também em células animais."},
        "Procure estruturas que existam em um tipo de célula e faltem no outro.",
        [cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo",
            "Célula vegetal x célula animal")],
        "distinguir célula vegetal de animal por estruturas exclusivas.",
        "parede celular e cloroplasto são as diferenças mais conhecidas.",
        "C traz estruturas verdadeiras, mas comuns às duas células; não servem para separar.",
        "Observe ao microscópio epiderme de cebola e células da mucosa da boca e compare.",
        "A microscopia de baixo custo (inclusive com celulares) tem levado aulas práticas de citologia a mais escolas."),
    "47": ficha(
        47, "estado físico de combustíveis a 25 °C",
        "Quadro com temperaturas de fusão e ebulição: **butano** (-135 °C e -0,5 °C), **etanol** (-112 °C e 78 °C), "
        "**metano** (-183 °C e -162 °C), **metanol** (-98 °C e 65 °C) e **octano** (-57 °C e 126 °C).\n\n"
        "A pergunta: quais são líquidos a 25 °C?",
        "É líquido a 25 °C quem **já fundiu** (fusão abaixo de 25 °C) e **ainda não ferveu** (ebulição acima de "
        "25 °C). Todos fundem abaixo de 25 °C; ferver acima de 25 °C só etanol (78), metanol (65) e octano (126). "
        "Butano e metano já são gases. Resposta **B**.",
        {"A": "Butano (ebulição -0,5 °C) e metano (-162 °C) são gases a 25 °C.",
         "C": "Metano é gás a 25 °C (ferve a -162 °C).",
         "D": "Metano é gás; e faltam etanol e octano.",
         "E": "Butano é gás (por isso o gás de cozinha é butano e propano)."},
        "Compare 25 °C com a temperatura de ebulição: se a ebulição for menor que 25 °C, a substância já virou gás.",
        [cl(QUI, "Materiais, suas propriedades e usos", "Estados físicos de materiais",
            "Leitura de temperaturas de fusão e ebulição")],
        "determinar o estado físico pela comparação com as temperaturas de fusão e ebulição.",
        "basta comparar 25 °C com a coluna de ebulição.",
        "confundir os sinais negativos: -0,5 °C é menor que 25 °C, então o butano já ferveu.",
        "Desenhe uma reta de temperatura e marque, para cada substância, as faixas sólido-líquido-gás.",
        "O GLP (gás de cozinha) é butano e propano liquefeitos sob pressão no botijão; ao sair, vira gás."),
    "48": ficha(
        48, "empuxo em um navio petroleiro",
        "Um **navio petroleiro** transporta milhares de toneladas de carga e, mesmo assim, flutua.\n\n"
        "A pergunta: nessa situação, como é o empuxo?",
        "O navio flutua em **equilíbrio** (não afunda nem sobe): a força para cima (empuxo) anula a força para baixo "
        "(peso). Logo, **empuxo = peso do petroleiro** (com a carga). Resposta **B**.",
        {"A": "Se o empuxo fosse maior que o peso, o navio subiria até ficar com menos volume submerso.",
         "C": "Pelo princípio de Arquimedes, o empuxo é **igual** ao peso da água deslocada, nunca maior.",
         "D": "O empuxo é o peso da **água** deslocada, não o peso do pedaço do navio que está submerso.",
         "E": "Empuxo é força (em newtons); massa é medida em kg. Grandezas diferentes não podem ser iguais."},
        "O navio está parado na vertical. O que isso diz sobre as forças que atuam nele?",
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Empuxo", "Flutuação e equilíbrio")],
        "aplicar a condição de flutuação (empuxo igual ao peso) e o princípio de Arquimedes.",
        "é uma situação de equilíbrio, sem contas.",
        "D e E trocam palavras do princípio de Arquimedes (\"água deslocada\" por \"volume do navio\", força por massa).",
        "Coloque um pote plástico na água e vá enchendo com moedas: ele afunda mais (desloca mais água) até o limite.",
        "A marca de Plimsoll no casco dos navios mostra o limite de carga para cada tipo de água."),
    "49": ficha(
        49, "experimento de Franklin e o tamanho das moléculas",
        "Em 1774, **Benjamin Franklin** jogou uma colher de chá (**4 mL**) de óleo de oliva num lago; o óleo se "
        "espalhou por cerca de **2 000 m²**, formando um filme fino. Supondo que a camada tenha **uma única molécula "
        "de espessura**, é possível estimar o tamanho das moléculas.\n\n"
        "A pergunta: qual a ordem de grandeza do tamanho das moléculas?",
        "Volume = área x espessura. Em metros cúbicos: 4 mL = 4 x 10⁻⁶ m³. Espessura = 4 x 10⁻⁶ / 2 000 = "
        "**2 x 10⁻⁹ m**. Como a camada tem uma molécula de espessura, o tamanho é da ordem de **10⁻⁹ m** (um "
        "nanômetro). Resposta **D**.",
        {"A": "10⁻³ m é um milímetro: o filme seria visível a olho nu como uma camada grossa.",
         "B": "10⁻⁵ m (centésimo de milímetro) é o tamanho de uma célula, mil vezes maior que o resultado.",
         "C": "10⁻⁷ m aparece se o volume for convertido errado (4 mL como 4 x 10⁻⁴ m³ dá 2 x 10⁻⁷ m).",
         "E": "10⁻¹¹ m é menor que um átomo (cerca de 10⁻¹⁰ m); uma molécula não pode ser menor que um átomo."},
        "Use volume = área x espessura, com tudo em metros. Lembre: 1 mL = 10⁻⁶ m³.",
        [cl(FIS, "Conhecimentos básicos e fundamentais", "Noções de ordem de grandeza",
            "Estimativa do tamanho molecular pelo filme de óleo")],
        "estimar ordem de grandeza a partir da relação volume = área x espessura.",
        "a conta é uma divisão só.",
        "a conversão de mL para m³ (1 mL = 10⁻⁶ m³), onde está a maior parte dos erros.",
        "Repita o experimento com uma gota de óleo em água com talco (versão clássica de laboratório escolar).",
        "A nanotecnologia trabalha justamente na escala de 10⁻⁹ m, a mesma das moléculas de Franklin."),
    "50": ficha(
        50, "competição entre duas populações herbívoras",
        "Duas populações herbívoras com **hábitos ecológicos semelhantes** viviam na mesma floresta: X numerosa, Z "
        "pequena. A floresta foi fragmentada e as populações **separadas**. Depois disso, X manteve seu tamanho e "
        "**Z cresceu** até ficar parecida com X.\n\n"
        "A pergunta: qual era a relação entre X e Z quando viviam juntas?",
        "Hábitos semelhantes significam disputar os mesmos recursos. Quando Z ficou livre de X, cresceu: X a "
        "prejudicava. Essa disputa por recursos, com prejuízo para as espécies, é a **competição** "
        "(interespecífica). Resposta **C**.",
        {"A": "As duas são herbívoras: uma não come a outra.",
         "B": "No parasitismo um vive às custas do outro, no corpo do hospedeiro; não é o caso.",
         "D": "No comensalismo uma espécie se beneficia e a outra é indiferente; aqui Z era prejudicada.",
         "E": "Na protocooperação as duas ganham; Z cresceu ao ser separada, logo perdia com a convivência."},
        "Se Z cresceu quando ficou longe de X, a convivência era boa ou ruim para Z? E \"hábitos semelhantes\" sugere o quê?",
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Competição interespecífica")],
        "identificar competição interespecífica pelo efeito da separação das populações.",
        "a expressão \"hábitos ecológicos semelhantes\".",
        "D e E exigem saber quem ganha e quem perde em cada relação.",
        "Monte uma tabela de relações ecológicas com sinais (+, -, 0) para cada espécie.",
        "Espécies invasoras costumam deslocar nativas por competição, como o peixe-leão no litoral brasileiro.",
        extra_prof=("din_pop",)),
    "51": ficha(
        51, "teste do teor de álcool na gasolina",
        "Adicionar álcool à gasolina em quantidade diferente da legal é uma forma de adulteração. Um teste simples: "
        "adicionar uma **solução salina aquosa** à amostra de gasolina.\n\n"
        "A pergunta: por que esse método funciona?",
        "O etanol é **polar** e faz ligações de hidrogênio com a água; a gasolina é apolar. Ao agitar, o **álcool "
        "migra para a fase aquosa** (água + sal + álcool) e sobra uma fase de **gasolina pura**. Pelo aumento do "
        "volume da fase aquosa, mede-se quanto álcool havia. Resposta **B**.",
        {"A": "A água não interage com a gasolina (apolar); e não se forma fase de álcool puro.",
         "C": "A gasolina não interage com a solução salina; quem interage é o álcool.",
         "D": "O sal fica na água, não na gasolina; a fase de cima é gasolina pura, sem sal.",
         "E": "A água não passa para a gasolina; ela fica com o álcool na fase polar."},
        "Semelhante dissolve semelhante: o etanol prefere a água ou a gasolina?",
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Teste da proveta para etanol na gasolina"),
         cl(QUI, "Água", "Solubilidade", "Extração do etanol pela fase aquosa")],
        "explicar a separação do etanol da gasolina pela polaridade.",
        "a regra \"semelhante dissolve semelhante\".",
        "as alternativas trocam quem interage com quem; é preciso ler com cuidado.",
        "Faça o teste da proveta (50 mL de gasolina + 50 mL de água salgada) e calcule o teor de etanol.",
        "A mistura obrigatória de etanol anidro na gasolina subiu para 30% (E30) em 2025."),
    "52": ficha(
        52, "remoção da dioxina do ar por solvente apolar",
        "Substâncias tóxicas lançadas pela indústria podem ser removidas do ar por **filtração** em materiais porosos, "
        "**dissolução** em água ou em **solventes orgânicos de baixa polaridade**, ou **neutralização** em soluções "
        "ácidas ou básicas. Um dos poluentes mais tóxicos é a **2,3,7,8-tetraclorodioxina** (figura: dois anéis "
        "benzênicos ligados por duas pontes de oxigênio, com quatro átomos de cloro em posições simétricas).\n\n"
        "A pergunta: por qual tanque o ar deve passar para remover esse poluente?",
        "A molécula é **simétrica**: os efeitos dos cloros e dos oxigênios se anulam, e ela é **apolar**; também não "
        "tem caráter ácido nem básico. Dissolve-se em solvente orgânico de baixa polaridade, como o **hexano**. "
        "Resposta **A**.",
        {"B": "O metanol é polar (tem o grupo OH); não dissolve bem uma substância apolar.",
         "C": "A água é muito polar; a dioxina é praticamente insolúvel nela.",
         "D": "Ácido clorídrico neutraliza bases; a dioxina não é base.",
         "E": "Hidróxido de amônio neutraliza ácidos; a dioxina não é ácido."},
        "Olhe a simetria da molécula. Ela é polar ou apolar? Qual das opções é solvente apolar?",
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Dioxina e solventes apolares"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica",
            "Tratamento de gases industriais")],
        "escolher o solvente adequado pela polaridade da molécula.",
        "o texto já lista os métodos e cita \"solventes orgânicos de baixa polaridade\".",
        "a presença de cloro e oxigênio (elementos eletronegativos) faz alguns acharem que a molécula é polar; a simetria anula os dipolos.",
        "Monte o modelo da dioxina e mostre como os vetores de polaridade se cancelam.",
        "Dioxinas se formam na queima de lixo com plástico clorado (PVC), um argumento contra a queima a céu aberto.",
        extra_prof=("ag16p_quim", "poluicao_atm")),
    "53": ficha(
        53, "reação do bafômetro com dicromato",
        "Um **bafômetro** simples contém dicromato de potássio em sílica umedecida com ácido sulfúrico. A reação "
        "é a **oxidação do álcool a aldeído** e a **redução do dicromato** (alaranjado) a **cromo(III)** (verde) ou "
        "cromo(II) (azul). Figura: sopro passa por um frasco com álcool e borbulha numa solução ácida de dicromato.\n\n"
        "A pergunta: qual a equação balanceada que representa o teste?",
        "Procure: dicromato (Cr₂O₇²⁻) como reagente, **etanol** (CH₃CH₂OH) como reagente, **aldeído** (CH₃CHO) e "
        "**Cr³⁺** como produtos. A alternativa B traz Cr₂O₇²⁻ + 8 H⁺ + 3 CH₃CH₂OH → 2 Cr³⁺ + 7 H₂O + 3 CH₃CHO. "
        "Conferindo: carga +6 dos dois lados; H: 8 + 18 = 14 + 12 = 26; O: 7 + 3 = 7 + 3 = 10. Resposta **B**.",
        {"A": "Forma ácido acético, não aldeído; e a carga não fecha (0 à esquerda, +4 à direita).",
         "C": "Usa cromato (CrO₄²⁻) em vez de dicromato, e a carga não fecha (0 contra +3).",
         "D": "Está balanceada, mas o reagente é o aldeído e o produto é o ácido: não é a oxidação do álcool "
              "descrita no texto.",
         "E": "Usa cromato e aldeído como reagente; e não está balanceada."},
        "Elimine pelo que o texto pede (álcool vira aldeído, dicromato vira Cr³⁺) e só depois confira o balanceamento.",
        [cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Bafômetro de dicromato"),
         cl(QUI, "Representação das transformações químicas", "Balanceamento de equações químicas",
            "Balanço de carga em equações iônicas")],
        "identificar a equação de oxirredução correta pelos produtos e pelo balanceamento.",
        "o texto diz exatamente quais são reagentes e produtos.",
        "D está balanceada e tem dicromato e Cr³⁺; só a leitura atenta (álcool, não aldeído) a elimina.",
        "Faça o balanceamento pelo método íon-elétron com a turma, conferindo carga e átomos no fim.",
        "Os bafômetros atuais usam célula de combustível eletroquímica, mas o princípio (oxidar o etanol) é o mesmo.",
        extra_prof=("ag16p_quim",)),
    "54": ficha(
        54, "permanganato para eliminar etileno de frutos climatéricos",
        "O amadurecimento de frutos **climatéricos** é acelerado pelo gás **etileno** (C₂H₄). Na indústria, o "
        "**KMnO₄** oxida o etileno a etilenoglicol: 2 KMnO₄ + 3 C₂H₄ + 4 H₂O → 2 MnO₂ + 3 HOCH₂CH₂OH + 2 KOH. O "
        "amadurecimento começa com **1,0 mg de C₂H₄ por kg de ar**. Massas molares: H 1, C 12, O 16, K 39, Mn 55 "
        "g/mol.\n\n"
        "A pergunta: qual a massa mínima de KMnO₄ por kg de ar, sem desperdício?",
        "Massas molares: C₂H₄ = 28 g/mol; KMnO₄ = 39 + 55 + 64 = 158 g/mol. A proporção é 2 KMnO₄ : 3 C₂H₄. Então "
        "massa de KMnO₄ = 1,0 mg x (2 x 158) / (3 x 28) = 316/84 ≈ **3,8 mg**. Resposta **C**.",
        {"A": "0,7 mg sai de aplicar a proporção 2/3 direto à massa (1,0 x 2/3 ≈ 0,7), esquecendo as massas molares.",
         "B": "1,0 mg seria supor massas iguais de KMnO₄ e etileno.",
         "D": "5,6 mg sai da proporção 1:1 em mol (158/28 ≈ 5,6), ignorando os coeficientes 2 e 3.",
         "E": "8,5 mg sai da proporção invertida, 3 KMnO₄ : 2 C₂H₄ (1,0 x 3 x 158 / (2 x 28) ≈ 8,5)."},
        "Faça a regra de três em massa: 2 x 158 g de KMnO₄ reagem com 3 x 28 g de C₂H₄.",
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos",
            "Estequiometria em massa com coeficientes diferentes"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos gerais do metabolismo celular",
            "Etileno e amadurecimento de frutos")],
        "aplicar estequiometria em massa, respeitando os coeficientes da equação.",
        "a equação já vem balanceada e as massas molares são dadas.",
        "D e E: os distratores são exatamente os erros de proporção (1:1 e invertida).",
        "Coloque uma banana madura junto de frutas verdes num saco fechado e compare com frutas fora do saco.",
        "Sachês com permanganato (\"absorvedores de etileno\") são usados no transporte de frutas para reduzir perdas.",
        extra_prof=("ag16p_quim", "frutificacao", "maturacao")),
    "55": ficha(
        55, "energia gerada na usina para um televisor em stand-by",
        "Manual de um televisor: consumo de potência **45 W**; **potência em repouso (stand-by) 1 W**. O televisor "
        "ficou **30 dias em stand-by**. A eficiência entre geração e transmissão na usina é de **30%**.\n\n"
        "A pergunta: quanta energia a usina produziu para manter o televisor em stand-by?",
        "Energia consumida: E = P x t = 1 W x (30 x 24 x 3 600 s) = 2 592 000 J = 2,592 MJ. Essa energia é só 30% "
        "do que a usina gerou: E_usina = 2,592 / 0,3 = **8,64 MJ**. Resposta **C**.",
        {"A": "2,59 MJ é a energia que chega ao televisor; falta dividir pela eficiência de 30%.",
         "B": "6,05 MJ é só a parte perdida (70%): 2,592 x 0,7/0,3. Falta somar a energia que chega à TV.",
         "D": "117 MJ usa a potência de funcionamento (45 W) em vez da de repouso, sem a eficiência.",
         "E": "377 MJ não sai de nenhuma conta simples que conferimos; usar 45 W e dividir por 0,3 dá 389 MJ, "
              "perto, mas a TV estava em repouso (1 W)."},
        "Use a potência em repouso (1 W), converta 30 dias em segundos e lembre que só 30% da energia gerada chega à casa.",
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Potência e consumo de energia em dispositivos elétricos",
            "Consumo em stand-by e rendimento da geração"),
         cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Rendimento")],
        "calcular energia consumida e relacioná-la ao rendimento da cadeia de geração.",
        "a conta é curta: potência x tempo, depois dividir pelo rendimento.",
        "escolher a potência certa (repouso, não funcionamento) e lembrar de dividir pela eficiência, não multiplicar.",
        "Peça aos alunos que somem o stand-by de todos os aparelhos de casa e calculem o custo mensal.",
        "Normas de eficiência energética limitam o consumo em stand-by de eletrônicos vendidos no Brasil."),
}

salvar(PROVA, F)
