#!/usr/bin/env python3
"""ENEM 2018, reaplicação/PPL, 2º dia (caderno 19, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar
from r2018rea_D2_comum import inep

PROVA = "2018_reaplicacao_D2_CD19"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad com título "Questão N, caderno azul do ENEM PPL 2018" nas buscas desta sessão
ASS = {111: 23326, 112: 23336, 113: 23335, 114: 23334, 115: 23333,
       116: 23332, 117: 23328, 118: 23331, 119: 23330, 120: 23329}
ASS = {n: f"https://plataformaassaad.com.br/?p={p}" for n, p in ASS.items()}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2018 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

# resoluções do Projeto Agatha cujo título traz "enem 2018 ppl" e o início do enunciado
AG = {
    113: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/genetica-1/14-enem-2018-ppl-em-pacientes-portadores-de-astrocitoma-pilocitico-um-tipo-de-tumor-cerebral-o-gene-braf-se.php",
    114: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/dinamica/04-enem-2018-ppl-com-um-dedo-um-garoto-pressiona-contra-a-parede-duas-moedas-de-r-0-10-e-r-1-00-uma-sobre.php",
    115: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/ecologia-2/28-enem-2018-ppl-podemos-esperar-que-evoluindo-de-ancestrais-que-disputavam-os-mesmos-recursos-as.php",
    116: "https://projetoagathaedu.com.br/resolucao-questoes-enem/quimica/funcoes-inorganicas/03-enem-ppl-2018-sobre-a-diluicao-do-acido-sulfurico-em-agua-o-quimico-e-escritor-primo-levi-afirma-que-esta.php",
    118: "https://projetoagathaedu.com.br/resolucao-questoes-enem/biologia/citologia-1/09-enem-2018-ppl-a-ricina-substancia-toxica-extraida-da-mamona-liga-se-ao-acucar-galactose-presente-na-membrana.php",
    120: "https://projetoagathaedu.com.br/resolucao-questoes-enem/fisica/ondulatoria-1/11-enem-2018-ppl-o-principio-basico-de-producao-de-imagens-em-equipamentos-de-ultrassonografia-e-a-producao-de.php",
}
for n, u in AG.items():
    novo(f"ag{n}", f"ENEM 2018 PPL, questão {n} (caderno azul): resolução do Projeto Agatha", u, "comentario")

novo("fapesp_braf", "Novos biomarcadores auxiliam na avaliação de tumor cerebral (Agência FAPESP, fonte do texto da questão)",
     "https://agencia.fapesp.br/21771/", "artigo")
novo("usp_gordura_trans", "Gordura trans: formação na hidrogenação parcial de óleos (material da EEL-USP)",
     "https://sistemas.eel.usp.br/docentes/arquivos/427823/LOT2007/gorduratrans.pdf", "apostila")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, AG) if n in d) + extra


F = {
    "111": mc(
        "A figura mostra um processo de produção de **etanol** a partir do bagaço e das folhas da cana, em etapas numeradas: **1** moagem da cana; **2** lavagem do bagaço; **3** hidrólise da celulose; **4** fermentação do caldo; **5** destilação da mistura (depois vem o armazenamento).\n\nA pergunta: em qual etapa ocorre a **síntese** do combustível?",
        "O etanol é **produzido** (sintetizado) quando leveduras transformam os açúcares em álcool, na **fermentação alcoólica**:\n\nC₆H₁₂O₆ → 2 C₂H₅OH + 2 CO₂\n\nIsso acontece na etapa **4** (fermentação do caldo). As etapas anteriores preparam os açúcares e a destilação só separa o etanol que já existe. Resposta **D**.",
        {"A": "Etapa 1 (moagem) é física: tritura a cana e separa caldo e bagaço; não forma etanol.",
         "B": "Etapa 2 (lavagem do bagaço) é só limpeza/extração; não há reação que produza etanol.",
         "C": "Etapa 3 (hidrólise da celulose) quebra a celulose em **glicose**; produz o açúcar que será fermentado, não o etanol.",
         "E": "Etapa 5 (destilação) é um método de **separação**: aumenta a pureza do etanol já formado na fermentação."},
        "Quem \"fabrica\" o álcool são as leveduras. Em que etapa elas trabalham?",
        [rec("ass111", "correta", "Plataforma Assaad")],
        [cl(QUI, "Compostos de Carbono", "Fermentação", "Fermentação alcoólica na produção de etanol de segunda geração"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Etanol celulósico: hidrólise, fermentação e destilação")],
        "**Objetivo:** distinguir transformação química (síntese) de processos físicos de separação e de preparação.\n\n**O que facilita:** os nomes das etapas aparecem na figura.\n\n**O que dificulta:** a hidrólise (3) também é química e a destilação (5) é onde o etanol \"aparece\" puro; o aluno precisa identificar onde ele é **formado**.\n\n" + inep(111),
        "Faça uma fermentação caseira (água, açúcar e fermento biológico numa garrafa com bexiga na boca) e observe a bexiga encher de CO₂.",
        "O etanol de segunda geração (2G), feito do bagaço e da palha, já é produzido em escala industrial no Brasil e aumenta o etanol obtido por hectare plantado.",
        recp("ass111", "etanol_br"),
        fontes(111)),
    "112": mc(
        "Na **hidrogenação parcial** de óleos vegetais, processos paralelos convertem gorduras **cis** em **trans**, associadas a doenças vasculares.\n\nA pergunta: que tipo de reação a indústria deve evitar para reduzir esses subprodutos?",
        "Na hidrogenação, o H₂ se **adiciona** às duplas ligações C=C (é ela que endurece o óleo). Mas, nas duplas que **não** recebem hidrogênio, o catalisador pode fazer a ligação \"girar\" e passar da configuração cis para trans.\n\nTransformar uma molécula em seu isômero (cis → trans) é uma **isomerização**. É essa reação paralela que gera as gorduras trans. Resposta **E**.",
        {"A": "A adição de H₂ é a reação principal e desejada da hidrogenação; ela elimina duplas ligações e não cria isômeros trans.",
         "B": "Não há transferência de prótons entre ácido e base na formação de gordura trans.",
         "C": "Na substituição, um átomo ou grupo troca de lugar com outro; a conversão cis → trans não troca nenhum grupo.",
         "D": "A hidrogenação pode ser vista como redução, mas a conversão cis → trans não muda o número de oxidação dos carbonos."},
        "Cis e trans são isômeros. Como se chama a reação que transforma um isômero em outro?",
        [rec("ass112", "correta", "Plataforma Assaad"), rec("usp_gordura_trans", "analise", "EEL-USP")],
        [cl(QUI, "Compostos de Carbono", "Óleos e gorduras, sabões e detergentes sintéticos", "Gordura trans formada por isomerização na hidrogenação parcial"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química nos alimentos", "Gordura vegetal hidrogenada e saúde cardiovascular")],
        "**Objetivo:** nomear a reação que converte isômeros cis em trans.\n\n**O que facilita:** o próprio texto fala em \"conversão das gorduras cis em trans\".\n\n**O que dificulta:** a palavra hidrogenação puxa para \"adição\" (A), que é a reação principal, não a que gera o subproduto.\n\n" + inep(112),
        "Mostre modelos moleculares de ácido oleico (cis) e elaídico (trans) e discuta por que o formato \"reto\" da trans deixa a gordura mais sólida.",
        "A Anvisa determinou a eliminação dos óleos parcialmente hidrogenados nos alimentos no Brasil a partir de 2023, seguindo recomendação da OMS.",
        recp("ass112", "usp_gordura_trans", "anvisa_rotulagem"),
        fontes(112, "https://sistemas.eel.usp.br/docentes/arquivos/427823/LOT2007/gorduratrans.pdf")),
    "113": mc(
        "No **astrocitoma pilocítico** (um tumor cerebral), o gene **BRAF** se quebra e parte dele se **funde** ao gene **KIAA1549**, que fica em outra região do genoma. Uma sonda fluorescente mostra as duas cores separadas na célula normal e sobrepostas quando há a fusão.\n\nA pergunta: como se classifica essa alteração cromossômica?",
        "O número de cromossomos não muda; muda a **estrutura**: um pedaço de material genético saiu do seu lugar e foi parar junto de outro gene, em outra posição. Isso é uma **translocação**, alteração **estrutural**. Resposta **E**.\n\n(Atenção: no caso real, a fusão BRAF-KIAA1549 surge de uma **duplicação em tandem** de um trecho do cromossomo 7, que junta os dois genes. O enunciado não traz essa informação: descreve um pedaço que se quebra e se une a outro gene em outra região, e o gabarito oficial classifica isso como translocação.)",
        {"A": "Deleção é a **perda** de um segmento; aqui o pedaço do BRAF não se perde, ele se une ao KIAA1549.",
         "B": "Euploidia é a alteração de conjuntos inteiros de cromossomos (como 3n); a quantidade de cromossomos não mudou.",
         "C": "Duplicação é a repetição (cópia extra) de um segmento; o enunciado não fala em cópia, e sim num pedaço que se quebra e se funde a outro gene de outra região, por isso o gabarito é translocação. Curiosamente, o mecanismo real dessa fusão é uma duplicação em tandem no cromossomo 7: a alternativa só é descartada pela leitura do texto da questão.",
         "D": "Aneuploidia é ganho ou perda de cromossomos inteiros (como na síndrome de Down); aqui nenhum cromossomo foi a mais ou a menos."},
        "Mudou a **quantidade** de cromossomos ou a **posição** de um pedaço de DNA?",
        [rec("ass113", "correta", "Plataforma Assaad"), rec("ag113", "analise", "Projeto Agatha"),
         rec("fapesp_braf", "enunciado", "Agência FAPESP")],
        [cl(BIO, "Hereditariedade e diversidade da vida", "Mutações gênicas e cromossômicas", "Alteração cromossômica estrutural: translocação/fusão BRAF-KIAA1549"),
         cl(BIO, "Hereditariedade e diversidade da vida", "Neoplasias e a influência de fatores ambientais", "Biomarcador genético de tumor cerebral")],
        "**Objetivo:** classificar alterações cromossômicas em numéricas e estruturais.\n\n**O que facilita:** a palavra \"funde\" e a descrição de genes em regiões distintas apontam para mudança de posição.\n\n**O que dificulta:** \"se quebra\" pode sugerir deleção (A). Biologicamente, a fusão BRAF-KIAA1549 resulta de uma duplicação em tandem no cromossomo 7; o gabarito oficial (E) trata o evento como translocação, como descrito no texto.\n\n" + inep(113),
        "Use tiras de papel coloridas representando cromossomos e peça aos alunos que simulem deleção, duplicação, inversão e translocação.",
        "Exames de FISH (hibridização fluorescente) e de sequenciamento detectam fusões gênicas e ajudam a escolher terapias-alvo para tumores, como os inibidores da via BRAF/MEK.",
        recp("ass113", "ag113", "fapesp_braf"),
        fontes(113, "https://agencia.fapesp.br/21771/")),
    "114": mc(
        "Um garoto pressiona com o dedo duas moedas contra a parede, uma sobre a outra, mantendo-as paradas: a de **R$ 0,10** (peso **0,05 N**) encosta no dedo e a de **R$ 1,00** (peso **0,09 N**) encosta na parede. O atrito exercido pela parede impede que as moedas caiam.\n\nA pergunta: qual é a força de atrito entre a parede e a moeda de R$ 1,00?",
        "Considere as **duas moedas juntas** como um só sistema em equilíbrio. Na vertical, o peso total é 0,05 + 0,09 = **0,14 N**, para baixo. Segundo o enunciado, quem impede a queda é o **atrito da parede**, que atua na moeda de R$ 1,00.\n\nPara a resultante ser zero, esse atrito deve valer **0,14 N**, para cima. Resposta **E**.\n\n(A moeda de R$ 0,10 é segurada pelo atrito com a de R$ 1,00, que por sua vez se apoia na parede.)",
        {"A": "0,04 N = 0,09 − 0,05: subtraiu os pesos, como se um anulasse o outro (conferido). Os dois pesos apontam para baixo e se somam.",
         "B": "0,05 N é só o peso da moeda de R$ 0,10; seria o atrito entre as duas moedas, não entre a moeda de R$ 1,00 e a parede.",
         "C": "0,07 N = 0,14 ÷ 2: dividiu o peso total entre dois atritos (dedo e parede) (conferido), mas o enunciado atribui à parede a sustentação das moedas.",
         "D": "0,09 N é só o peso da moeda de R$ 1,00; esquece que ela também sustenta a moeda de R$ 0,10 apoiada nela."},
        "Trate as duas moedas como um bloco só. Quanto pesa o bloco e quem o segura?",
        [rec("ass114", "correta", "Plataforma Assaad"), rec("ag114", "analise", "Projeto Agatha")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força de atrito, força peso, força normal de contato e tração", "Atrito estático sustentando corpos apertados contra a parede"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Condições de equilíbrio estático de ponto material e de corpos rígidos", "Equilíbrio de um sistema de dois corpos")],
        "**Objetivo:** aplicar a condição de equilíbrio a um sistema de corpos em contato.\n\n**O que facilita:** os pesos são dados e a soma é simples.\n\n**O que dificulta:** pensar só na moeda encostada na parede (D) ou dividir a carga entre dedo e parede (C). O gabarito considera que o dedo só aperta (força horizontal) e que a parede sustenta todo o peso, como diz o enunciado.\n\n" + inep(114),
        "Repita a situação com duas moedas reais e um dinamômetro de mola preso à moeda de cima; discuta o papel da força normal (o aperto) no atrito máximo.",
        "O mesmo raciocínio explica por que alpinistas conseguem subir em chaminés de rocha empurrando as paredes: a força normal permite um atrito capaz de sustentar o peso.",
        recp("ass114", "ag114"),
        fontes(114)),
    "115": mc(
        "Um texto de ecologia afirma que espécies que descendem de ancestrais que disputavam os mesmos recursos tendem a desenvolver características que **reduzem a competição**; espécies que coexistem mostram diferenças de comportamento, fisiologia ou morfologia.\n\nA pergunta: que fenômeno evolutivo explica a manutenção dessas diferenças?",
        "Quando duas espécies competem, indivíduos que usam recursos um pouco diferentes (outro alimento, outro horário, outra altura da árvore) sofrem menos competição, sobrevivem e se reproduzem mais.\n\nGeração após geração, essas características se tornam mais comuns: é a **seleção natural**, que leva à **diferenciação de nichos** e mantém as diferenças entre as espécies. Resposta **C**.",
        {"A": "A mutação gera variação, mas é aleatória; sozinha não explica por que as diferenças que reduzem a competição se mantêm e se espalham.",
         "B": "O fluxo gênico (migração entre populações) tende a **homogeneizar** as populações, o oposto de manter diferenças.",
         "D": "A deriva genética é o acaso mudando frequências, sobretudo em populações pequenas; não favorece de modo direcionado traços que reduzem a competição.",
         "E": "Hardy-Weinberg descreve uma população **sem** evolução (frequências constantes); não explica mudança nem diferenciação."},
        "Qual mecanismo favorece, de forma não aleatória, os indivíduos que competem menos?",
        [rec("ass115", "correta", "Plataforma Assaad"), rec("ag115", "analise", "Projeto Agatha")],
        [cl(BIO, "Origem e evolução da vida", "Teoria sintética da evolução", "Seleção natural e diferenciação de nicho entre competidores"),
         cl(BIO, "Ecologia e ciências ambientais", "Habitat e nicho ecológico", "Partilha de recursos e redução da competição interespecífica")],
        "**Objetivo:** reconhecer a seleção natural como mecanismo direcional que produz adaptação.\n\n**O que facilita:** é o único fator evolutivo das alternativas que favorece traços vantajosos.\n\n**O que dificulta:** mutação e deriva também são fatores evolutivos; o aluno precisa ver que só a seleção explica uma tendência adaptativa consistente.\n\n" + inep(115),
        "Apresente o exemplo clássico das mariquitas de MacArthur, que se alimentam em partes diferentes da mesma árvore, e peça um esquema de partilha de nicho.",
        "Os tentilhões de Galápagos, estudados por Peter e Rosemary Grant, mostram em décadas de observação como a competição e a seca alteram o tamanho dos bicos.",
        recp("ass115", "ag115", "selecao_natural"),
        fontes(115)),
    "116": mc(
        "Primo Levi lembra a regra de diluir o **ácido sulfúrico**: \"verter o ácido na água e não o contrário\"; senão, o líquido \"está sujeito a iras furibundas\" (fica furioso).\n\nA pergunta: por que essa regra é necessária?",
        "A dissolução do H₂SO₄ concentrado em água é **muito exotérmica**: libera grande quantidade de calor.\n\n- Se se põe **água no ácido**, a pouca água que cai sobre o ácido aquece de repente, **ferve** e espirra ácido para todos os lados.\n- Se se põe **o ácido na água**, aos poucos, a grande quantidade de água absorve o calor sem ferver.\n\nPor isso, o alerta se justifica porque a diluição **libera muito calor**. Resposta **A**.",
        {"B": "A mistura não é explosiva no sentido químico (não há combustão nem gás formado); o perigo são os respingos causados pela fervura local.",
         "C": "Água não neutraliza ácido; quem neutraliza é uma base. A solução diluída continua ácida.",
         "D": "Ácido sulfúrico e água se misturam completamente; não se separam em fases.",
         "E": "O motivo não tem a ver com vapores do ácido; tem a ver com o calor liberado na diluição."},
        "O que acontece com a temperatura quando o ácido sulfúrico se mistura com água?",
        [rec("ass116", "correta", "Plataforma Assaad"), rec("ag116", "analise", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Transformações químicas e energia calorífica", "Dissolução exotérmica do ácido sulfúrico"),
         cl(QUI, "Água", "Concentração das soluções", "Diluição segura de ácidos concentrados")],
        "**Objetivo:** relacionar uma regra de segurança de laboratório ao calor de dissolução.\n\n**O que facilita:** a ideia de \"fúria\" do texto sugere liberação brusca de energia.\n\n**O que dificulta:** B (explosiva) parece próxima; o aluno precisa saber que o risco vem do calor, que ferve a água e espirra ácido.\n\n" + inep(116),
        "Com luvas e óculos, dissolva um pouco de soda cáustica (também exotérmica) em água num béquer e meça a temperatura; discuta as regras de diluição de ácidos e bases.",
        "Acidentes com ácido sulfúrico ocorrem em transporte rodoviário e indústrias; as fichas de segurança (FISPQ) trazem o procedimento de diluição e de primeiros socorros.",
        recp("ass116", "ag116"),
        fontes(116)),
    "117": mc(
        "Uma argila tem **45% em massa de sílica** (SiO₂) e **10% de água**. Na estufa, **só a água** é removida.\n\nA pergunta: qual é o teor de sílica na argila seca?",
        "Tome **100 g** de argila: 45 g de sílica, 10 g de água e 45 g de outros componentes.\n\nDepois da secagem restam 100 − 10 = **90 g**, ainda com **45 g** de sílica.\n\nTeor = 45 ÷ 90 = **0,50 = 50%**. Resposta **B**.",
        {"A": "45% é o teor antes da secagem; ignora que a massa total diminuiu.",
         "C": "55% = 45 + 10: somou a água perdida ao teor de sílica (conferido); a água sai, não vira sílica.",
         "D": "90% = 100 − 10 é a **massa restante** em porcentagem, não o teor de sílica (conferido).",
         "E": "100% seria se tudo que não é água fosse sílica; mas há 45% de outros componentes."},
        "Use 100 g de argila. Quanto sobra depois de tirar a água? Quanto disso é sílica?",
        [rec("ass117", "correta", "Plataforma Assaad")],
        [cl(QUI, "Água", "Concentração das soluções", "Porcentagem em massa após a remoção de um componente"),
         cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem sobre um novo total")],
        "**Objetivo:** recalcular uma porcentagem em massa quando o total muda.\n\n**O que facilita:** os números redondos e a base de 100 g.\n\n**O que dificulta:** perceber que a porcentagem sobe porque o total diminui, embora a massa de sílica não mude.\n\n" + inep(117),
        "Pese uma porção de argila (ou areia molhada), seque no forno e pese de novo; calcule o teor de umidade e recalcule a composição.",
        "A indústria cerâmica usa o controle de umidade na secagem para evitar trincas em tijolos e telhas.",
        recp("ass117"),
        fontes(117)),
    "118": mc(
        "A **ricina**, substância tóxica da mamona, liga-se à galactose da membrana, entra na célula por endocitose e **destrói os ribossomos**, matando a célula em minutos.\n\nA pergunta: o que a ricina inibe diretamente?",
        "Os **ribossomos** são as estruturas que fazem a **tradução**: leem o RNA mensageiro e unem aminoácidos para formar **proteínas**.\n\nSem ribossomos funcionais, a célula para de produzir enzimas e proteínas estruturais essenciais e morre. Resposta **D**.",
        {"A": "A síntese de RNA (transcrição) ocorre no núcleo, feita pela RNA polimerase; não depende dos ribossomos.",
         "B": "A duplicação do DNA é feita pela DNA polimerase, também no núcleo; ribossomo não participa.",
         "C": "Lipídios são produzidos principalmente no retículo endoplasmático liso, não pelos ribossomos.",
         "E": "Carboidratos são sintetizados e modificados por enzimas (e pelo complexo golgiense), não diretamente pelos ribossomos."},
        "Qual é a função dos ribossomos?",
        [rec("ass118", "correta", "Plataforma Assaad"), rec("ag118", "analise", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Síntese proteica", "Ribossomos e tradução: ação da ricina"),
         cl(BIO, "Moléculas, células e tecidos", "Estrutura e fisiologia celular: membrana, citoplasma e núcleo", "Endocitose e organelas citoplasmáticas")],
        "**Objetivo:** associar organela e função (ribossomo → síntese de proteínas).\n\n**O que facilita:** o texto diz explicitamente que a ricina destrói os ribossomos.\n\n**O que dificulta:** confundir os ácidos nucleicos (A, B) com o produto da tradução.\n\n" + inep(118),
        "Monte um mapa de organelas e funções e peça que os alunos prevejam o efeito de \"desligar\" cada uma delas.",
        "A mamona é cultivada no Brasil para produzir óleo de rícino (usado em lubrificantes e biodiesel); a ricina fica na torta que sobra, que precisa ser destoxificada.",
        recp("ass118", "ag118"),
        fontes(118)),
    "119": mc(
        "Prata escurecida (com **Ag₂S**) recupera o brilho envolvida em **papel-alumínio** em água quente com sal. A reação (não balanceada) é:\n\nAg₂S(s) + Al(s) → Al₂S₃(s) + Ag(s)\n\nMassas molares: Ag = 108; S = 32 g/mol.\n\nA pergunta: que massa de prata é regenerada a partir de **2,48 g de Ag₂S**?",
        "**1. Balanceando:** 3 Ag₂S + 2 Al → Al₂S₃ + **6 Ag**. Cada mol de Ag₂S devolve **2 mol de Ag** (isso já se vê pela fórmula).\n\n**2. Massa molar do Ag₂S:** 2 × 108 + 32 = **248 g/mol** → 2,48 g = **0,01 mol**.\n\n**3. Prata:** 0,02 mol × 108 = **2,16 g**. Resposta **D**.\n\n(Conferido em Python: 2,48/248 × 216 = 2,16.)",
        {"A": "0,54 g = 1,08 ÷ 2: inverteu a proporção, como se 2 mol de Ag₂S dessem 1 mol de Ag (conferido).",
         "B": "1,08 g = 0,01 × 108: esqueceu que cada Ag₂S tem **dois** átomos de prata (conferido).",
         "C": "1,91 g ≈ 2,48 × 216 ÷ 280: calculou a massa molar como 2 × (108 + 32) = 280, aplicando o índice 2 também ao enxofre (conferido em Python: 1,913).",
         "E": "3,82 g ≈ 2,48 × 432 ÷ 280: o mesmo erro da massa molar (280) e ainda contou 4 Ag por fórmula (conferido: 3,826). A massa de prata não pode passar de 2,48 g, a massa do próprio Ag₂S."},
        "Calcule quantos mol de Ag₂S há em 2,48 g. Quantos átomos de prata cada Ag₂S tem?",
        [rec("ass119", "correta", "Plataforma Assaad")],
        [cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Massa de prata regenerada a partir de Ag₂S"),
         cl(QUI, "Transformações Químicas e Energia", "Reação de oxirredução", "Alumínio reduzindo sulfeto de prata")],
        "**Objetivo:** fazer cálculo estequiométrico (massa → mol → massa) numa reação de oxirredução.\n\n**O que facilita:** 2,48 g dá exatamente 0,01 mol.\n\n**O que dificulta:** lembrar o fator 2 da prata (sem ele dá B) e calcular a massa molar corretamente. Conferi em Python que C e E saem de usar 280 g/mol; o valor de E é maior que a massa do próprio Ag₂S, o que já o tornaria impossível.\n\n" + inep(119),
        "Faça a limpeza de uma colher de prata escurecida com papel-alumínio, água quente e sal; discuta quem se oxida e quem se reduz.",
        "Esse método de limpeza é menos agressivo que pastas abrasivas, porque devolve a prata à peça em vez de remover a camada escurecida.",
        recp("ass119"),
        fontes(119)),
    "120": mc(
        "No ultrassom, quanto maior a diferença de **impedância acústica** (Z = ρ·v, densidade × velocidade do som) entre duas estruturas, mais intensa a reflexão e mais fácil diferenciá-las. A tabela traz:\n- Cérebro: ρ = 1 020 kg/m³; v = 1 530 m/s\n- Músculo: 1 040; 1 580\n- Gordura: 920; 1 450\n- Osso: 1 900; 4 040\n\nA pergunta: que estruturas são as mais facilmente diferenciáveis?",
        "Calculando Z = ρ·v (em 10⁶ kg/(m²·s)):\n- cérebro ≈ **1,56**; músculo ≈ **1,64**; gordura ≈ **1,33**; osso ≈ **7,68**.\n\nA maior diferença é entre o **maior** valor (osso) e o **menor** (gordura): 7,68 − 1,33 ≈ **6,34**. Resposta **A** (osso e gordura).\n\n(Conferido em Python.)",
        {"B": "Cérebro e osso têm grande diferença (≈ 6,12), mas menor que osso e gordura, porque o cérebro tem Z maior que a gordura.",
         "C": "Gordura e cérebro: diferença ≈ 0,23, pequena.",
         "D": "Músculo e cérebro: diferença ≈ 0,08, a menor de todas; seriam as estruturas mais difíceis de distinguir.",
         "E": "Gordura e músculo: diferença ≈ 0,31, pequena perto da do osso."},
        "Calcule ρ × v para cada tecido. Escolha o par com o maior e o menor valor.",
        [rec("ass120", "correta", "Plataforma Assaad"), rec("ag120", "analise", "Projeto Agatha")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Ondas em diferentes meios de propagação", "Impedância acústica e reflexão no ultrassom"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Reflexão de ondas sonoras entre meios diferentes")],
        "**Objetivo:** calcular uma grandeza definida no texto e comparar valores de uma tabela.\n\n**O que facilita:** o osso se destaca muito; basta achar o menor Z para pareá-lo.\n\n**O que dificulta:** B é tentadora, pois inclui o osso; é preciso conferir que a gordura tem impedância menor que o cérebro.\n\n" + inep(120),
        "Peça aos alunos que montem uma planilha com Z de cada tecido e calculem todas as diferenças entre pares; relacione com o que aparece mais claro numa imagem de ultrassom.",
        "O gel aplicado na pele antes do ultrassom elimina o ar, cuja impedância é muito diferente da pele e refletiria quase todo o pulso antes de ele entrar no corpo.",
        recp("ass120", "ag120"),
        fontes(120)),
}

salvar(PROVA, F)
