#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 131 a 140."""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D2_comum import inep

PROVA = "2019_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão para cada questão (ENEM 2019 PPL)
ASS = {
    131: "https://plataformaassaad.com.br/?p=22109",
    132: "https://plataformaassaad.com.br/?p=22115",
    133: "https://plataformaassaad.com.br/?p=22120",
    134: "https://plataformaassaad.com.br/?p=22123",
    135: "https://plataformaassaad.com.br/?p=22131",
    136: "https://plataformaassaad.com.br/?p=22137",
    137: "https://plataformaassaad.com.br/?p=22142",
    138: "https://plataformaassaad.com.br/?p=22146",
    139: "https://plataformaassaad.com.br/?p=22154",
    140: "https://plataformaassaad.com.br/?p=22162",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

QC = {132: "https://www.qconcursos.com/questoes-do-enem/questoes/9fc97cae-b7",
      133: "https://www.qconcursos.com/questoes-do-enem/questoes/9fb9c52b-b7",
      134: "https://www.qconcursos.com/questoes-do-enem/questoes/9fbd0b28-b7",
      135: "https://www.qconcursos.com/questoes-do-enem/questoes/9fc14f29-b7",
      136: "https://www.qconcursos.com/questoes-do-enem/questoes/a0b2f667-b7",
      137: "https://www.qconcursos.com/questoes-do-enem/questoes/a0b764c2-b7",
      138: "https://www.qconcursos.com/questoes-do-enem/questoes/a07fc4a4-b7",
      139: "https://www.qconcursos.com/questoes-do-enem/questoes/a0a76221-b7",
      140: "https://www.qconcursos.com/questoes-do-enem/questoes/a0aac665-b7"}
for n, u in QC.items():
    novo(f"qc{n}", f"Questão {n} do ENEM 2019 PPL com comentários de estudantes (Qconcursos)", u, "comentario")
novo("ag_qui19ppl", "Química: questões do ENEM PPL 2019 resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2019-2.php", "apostila")
novo("ag_mat_razao19ppl", "Razão, proporção e porcentagem: ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/razao-proporcao-e-porcentagem-2019-ppl.php", "apostila")
novo("ag_mat_geo19ppl", "Geometria: questões do ENEM PPL 2019 (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/matematica/geometria-2019-ppl.php", "apostila")
novo("ag_planif", "Planificação de sólidos geométricos: questões do ENEM resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/resolucao-matematica-2/espacial/planificacao-de-solidos.php", "apostila")
novo("prep_energia_lig", "Energia de ligação (Prepara Enem)", "https://www.preparaenem.com/amp/quimica/energia-ligacao.htm", "artigo")
novo("itatiaia_fungicida", "Fungicidas podem afetar fungos essenciais às abelhas sem ferrão (Itatiaia)",
     "https://www.itatiaia.com.br/agro/fungicidas-podem-afetar-fungos-essenciais-as-abelhas-sem-ferrao/", "artigo")
novo("fapesp_alcool", "Limite considerado como consumo moderado de álcool cai no mundo (Revista Pesquisa FAPESP)",
     "https://revistapesquisa.fapesp.br/limite-considerado-como-consumo-moderado-de-alcool-cai-no-mundo/", "artigo")
novo("desc_2017_safra", "Questão 176 do ENEM 2017, 2ª aplicação: questão parecida sobre a safra de 2012 (Descomplica)",
     "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/segundo-dia/estimativas-ibge-para-safra-nacional-de-cereais-leguminosas-e-oleaginosas-em-2012-apontavam/", "comentario")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, QC) if n in d) + extra


F = {
    "131": mc(
        "Combustão do hidrogênio: **2 H₂(g) + O₂(g) → 2 H₂O(g)**. Um cilindro tem **1 kg de H₂**, todo queimado. Energias de ligação (kJ/mol): **H–H 437**, **H–O 463**, **O=O 494**. Massa molar do H₂ = 2 g/mol.\n\nA pergunta: qual a variação de entalpia, em kJ, da combustão de todo o hidrogênio do cilindro?",
        "**1. ΔH da equação (2 mol de H₂):**\n- Ligações rompidas (absorvem energia): 2 H–H + 1 O=O = 2·437 + 494 = **1 368 kJ**.\n- Ligações formadas (liberam energia): 2 H₂O têm 4 O–H = 4·463 = **1 852 kJ**.\n- ΔH = 1 368 − 1 852 = **−484 kJ** por 2 mol de H₂, ou −242 kJ por mol de H₂.\n\n**2. Quantidade:** 1 000 g ÷ 2 g/mol = **500 mol** de H₂.\n\n**3. Total:** 500 × (−242) = **−121 000 kJ**. Resposta **B**.",
        {"A": "−242 000 kJ: multiplica 500 mol pelo ΔH da **equação** (−484 kJ, que vale para 2 mol de H₂), contando o dobro (conferido).",
         "C": "−2 500 kJ: sai de não balancear a equação (H₂ + O₂ → H₂O, com 1 H–H, 1 O=O e 2 O–H: 437 + 494 − 926 = +5 kJ) e multiplicar por 500, ainda com o sinal trocado (conferido: 5 × 500 = 2 500).",
         "D": "+110 500 kJ: conta só **uma** ligação O–H por molécula de água (2·463 em vez de 4·463): (1 368 − 926)/2 × 500 (conferido).",
         "E": "+234 000 kJ: usa uma H–H, uma O=O e uma O–H (437 + 494 − 463 = 468) vezes 500 (conferido). O sinal positivo também contradiz o fato de a combustão liberar energia."},
        "ΔH = (energia das ligações **rompidas**) − (energia das ligações **formadas**). Cada H₂O tem **duas** ligações O–H.",
        [rec("ass131", "correta", "Plataforma Assaad"), rec("prep_energia_lig", "dica", "Prepara Enem"), rec("ag_qui19ppl", "analise", "Projeto Agatha")],
        [cl(QUI, "Transformações Químicas e Energia", "Entalpia", "ΔH por energias de ligação na combustão do H₂"),
         cl(QUI, "Representação das transformações químicas", "Cálculos estequiométricos", "Proporção entre massa de combustível e energia liberada")],
        "**Objetivo:** calcular ΔH por energias de ligação e escalar para uma massa dada.\n\n**O que facilita:** a equação é simples e já vem balanceada.\n\n**O que dificulta:** contar 4 ligações O–H e lembrar que o ΔH calculado vale para 2 mol de H₂ (A é a armadilha). Conferi todos os distratores em Python: D conta uma O–H por água; E usa 1 H–H, 1 O=O e 1 O–H; C sai da equação não balanceada com sinal trocado.\n\n" + inep(131),
        "Desenhe as moléculas com as ligações em cartões e peça que a turma \"quebre\" e \"forme\" ligações, somando as energias em duas colunas.",
        "O hidrogênio verde, produzido por eletrólise com energia renovável, é aposta do Brasil para descarbonizar indústrias; vários projetos foram anunciados no Nordeste.",
        recp("ass131", "prep_energia_lig", "ag_qui19ppl"),
        fontes(131)),
    "132": mc(
        "Um foguete viaja no espaço com velocidade **v** (horizontal, para a direita) e propulsores desligados. Os propulsores empurram **perpendicularmente** a v (para baixo, na figura). O piloto os liga no ponto **A** e os desliga quando a velocidade passa de **√2·|v|**, antes do ponto **B** (B fica abaixo do ponto à direita de A). As interações externas são desprezíveis.\n\nA pergunta: qual figura mostra a trajetória antes e depois de B? (A: reta inclinada desde A; B: reta até B e depois horizontal; C: curva a partir de A que vira reta inclinada, mais íngreme que 45°; D: curva que fica vertical em B; E: curva em S que volta a ficar horizontal.)",
        "**Com os propulsores ligados** (de A até um pouco antes de B): a força é constante e perpendicular à velocidade inicial. A velocidade horizontal continua v e a vertical cresce uniformemente: a trajetória é um **arco de parábola**, como um lançamento horizontal.\n\n**Desligando:** pela **inércia** (1ª lei de Newton), sem forças, o foguete segue em **linha reta** com a última velocidade. Como |v_final| > √2·v e a horizontal ainda é v, a vertical é maior que v: a reta é **mais inclinada que 45°**.\n\nCurva a partir de A seguida de reta íngreme: figura **C**.",
        {"A": "A trajetória não pode ser reta logo depois de A: a força perpendicular **curva** o movimento (parábola).",
         "B": "Sem força, o foguete não muda sozinho para a horizontal em B; além disso, o trecho A–B seria curvo, não reto.",
         "D": "Para ficar vertical, a velocidade horizontal teria de zerar; mas nenhuma força atua na horizontal, então ela continua v.",
         "E": "Depois de desligar, não há força para curvar a trajetória de volta à horizontal: deve ser uma reta."},
        "Com propulsor: força constante → parábola. Sem propulsor: nenhuma força → **reta**. A velocidade horizontal muda em algum momento?",
        [rec("ass132", "correta", "Plataforma Assaad"), rec("qc132", "analise", "Qconcursos")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Conceito de inércia", "Movimento retilíneo após o desligamento dos propulsores"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Casos especiais de movimentos e suas regularidades observáveis", "Trajetória parabólica sob força constante perpendicular")],
        "**Objetivo:** prever a trajetória com e sem força resultante.\n\n**O que facilita:** a ideia de inércia no espaço.\n\n**O que dificulta:** perceber que a componente horizontal não muda (descarta D) e interpretar o √2·|v| como velocidade vertical maior que a horizontal (reta com mais de 45°). Uma resolução encontrada na internet cita \"2|v|\" no lugar de √2·|v|; a imagem da prova traz √2·|v|, e a conclusão é a mesma.\n\n" + inep(132),
        "Role uma bolinha sobre uma mesa e sopre lateralmente com um canudo por um instante; observe a curva enquanto sopra e a reta depois.",
        "Manobras de satélites e sondas usam exatamente esse princípio: os motores ligam por pouco tempo e a nave segue por inércia.",
        recp("ass132", "qc132"),
        fontes(132)),
    "133": mc(
        "A abelha sem ferrão **mandaguari** cultiva um **fungo** no ninho. As **larvas dependem** de comer filamentos do fungo para sobreviver, e o fungo depende da abelha para se reproduzir.\n\nA pergunta: o que o uso de **fungicida** causaria à colmeia?",
        "O fungicida mata o fungo. Sem o fungo, as larvas não sobrevivem (o texto diz que a sobrevivência **depende** dele). Menos larvas chegam à fase adulta e a colônia não se renova: **redução da população**. Resposta **D**.\n\nÉ um caso de **mutualismo obrigatório**: prejudicar um dos parceiros prejudica o outro.",
        {"A": "O fungo não é praga: é essencial para as larvas. Eliminá-lo não \"controla\" nada útil.",
         "B": "O texto não fala de resíduos; o efeito principal é biológico (morte das larvas).",
         "C": "Mesmo que o espaço ocupado pelo fungo ficasse livre, isso não beneficiaria uma colônia cujas larvas morrem.",
         "E": "É o contrário: o fungo **é** alimento das larvas; eliminá-lo reduz o alimento."},
        "Se as larvas precisam do fungo para sobreviver, o que acontece com elas sem o fungo?",
        [rec("ass133", "correta", "Plataforma Assaad"), rec("qc133", "analise", "Qconcursos"), rec("itatiaia_fungicida", "dica", "Itatiaia")],
        [cl(BIO, "Ecologia e ciências ambientais", "Interações entre os seres vivos", "Mutualismo obrigatório entre abelha mandaguari e fungo"),
         cl(BIO, "Ecologia e ciências ambientais", "Conservação da biodiversidade", "Efeito de fungicidas sobre abelhas nativas")],
        "**Objetivo:** prever o efeito de um agrotóxico numa relação de mutualismo.\n\n**O que facilita:** o texto diz claramente que as larvas dependem do fungo.\n\n**O que dificulta:** quase nada; A pode atrair quem associa fungicida a \"controle de pragas\".\n\n" + inep(133),
        "Peça que a turma pesquise outros casos de insetos que cultivam fungos (formigas-cortadeiras, cupins) e compare com a mandaguari.",
        "Estudos com participação da Embrapa mostraram que fungicidas afetam o fungo simbionte das larvas da mandaguari, um alerta para o uso de defensivos perto de abelhas nativas.",
        recp("ass133", "qc133", "itatiaia_fungicida", "polinizador", "mutualismo"),
        fontes(133, "https://www.itatiaia.com.br/agro/fungicidas-podem-afetar-fungos-essenciais-as-abelhas-sem-ferrao/")),
    "134": mc(
        "Cinco frascos sem rótulo contêm **propanona, água, tolueno, tetracloreto de carbono e etanol**. Resultados:\n- Frascos **1, 3 e 5**: miscíveis entre si;\n- Frascos **2 e 4**: miscíveis entre si;\n- Frascos **3 e 4**: **não inflamáveis**.\n\nA pergunta: em que frasco está a água?",
        "**1. Grupos por polaridade:** água, etanol e propanona são **polares** e se misturam entre si; tolueno e CCl₄ são **apolares** e se misturam entre si. Logo, {1, 3, 5} = água, etanol e propanona; {2, 4} = tolueno e CCl₄.\n\n**2. Inflamabilidade:** dos cinco, só a **água** e o **CCl₄** não queimam. O frasco 4 (grupo apolar) é o CCl₄, e o frasco 3 (grupo polar) é a **água**. Resposta **C**.\n\n(Os frascos 1 e 5 são etanol e propanona, mas os dados não permitem dizer qual é qual.)",
        {"A": "O frasco 1 é inflamável (etanol ou propanona); a água não é.",
         "B": "O frasco 2 está no grupo dos apolares e é inflamável: é o tolueno.",
         "D": "O frasco 4 não é inflamável, mas está no grupo **apolar**: é o tetracloreto de carbono, que não se mistura com água.",
         "E": "O frasco 5 é inflamável (etanol ou propanona)."},
        "Separe primeiro por **polaridade** (quem se mistura com quem) e depois use a **inflamabilidade**.",
        [rec("ass134", "correta", "Plataforma Assaad"), rec("qc134", "analise", "Qconcursos"), rec("ag_qui19ppl", "dica", "Projeto Agatha")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Polaridade de moléculas", "Miscibilidade: semelhante dissolve semelhante"),
         cl(QUI, "Materiais, suas propriedades e usos", "Propriedades de materiais", "Inflamabilidade de solventes comuns")],
        "**Objetivo:** identificar substâncias combinando miscibilidade e inflamabilidade.\n\n**O que facilita:** a água é a substância mais conhecida dos cinco.\n\n**O que dificulta:** saber que o CCl₄ não é inflamável (D é a armadilha) e que o tolueno é apolar.\n\n" + inep(134),
        "Monte com a turma uma tabela das cinco substâncias (polar/apolar, inflamável ou não) e resolva o \"quebra-cabeça\" em grupo; depois misture água e óleo para mostrar imiscibilidade.",
        "O tetracloreto de carbono foi muito usado em extintores e lavagem a seco, mas foi banido por ser tóxico e destruir a camada de ozônio.",
        recp("ass134", "qc134", "ag_qui19ppl"),
        fontes(134)),
    "135": mc(
        "Uma figura comum em livros mostra o Sol (raios paralelos), a Terra e a Lua em oito posições numa órbita **desenhada no mesmo plano**. Por ela, parece que haveria eclipse **duas vezes a cada volta** da Lua (na Lua nova, solar; na Lua cheia, lunar). Mas isso não acontece.\n\nA pergunta: por que a periodicidade real é diferente?",
        "A órbita da Lua é **inclinada cerca de 5°** em relação ao plano da órbita da Terra em torno do Sol. Por isso, na maioria das Luas novas e cheias, a Lua passa um pouco **acima ou abaixo** da linha Sol–Terra, e não há alinhamento. Os eclipses só ocorrem quando a Lua nova ou cheia coincide com os pontos em que sua órbita cruza o plano da órbita terrestre (os nós). Resposta **B**.",
        {"A": "Eclipses lunares acontecem à noite e são bem visíveis; isso não explica a periodicidade.",
         "C": "A variação da distância Terra–Lua muda o tamanho aparente da Lua (por exemplo, eclipse anular ou total), mas não impede o alinhamento.",
         "D": "É verdade que um eclipse solar é visível só numa faixa da Terra, mas ele **ocorre** do mesmo jeito; a pergunta é sobre a ocorrência, não sobre a visibilidade.",
         "E": "O Sol ser extenso explica a sombra e a penumbra, não a ausência de eclipses todo mês."},
        "A figura do livro é **plana**. E no espaço real, as duas órbitas estão no mesmo plano?",
        [rec("ass135", "correta", "Plataforma Assaad"), rec("qc135", "A", "Qconcursos")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Movimentos de corpos celestes", "Eclipses e inclinação da órbita lunar"),
         cl(FIS, "Oscilações, ondas, óptica e radiação", "Feixes e frentes de ondas", "Sombra e penumbra em eclipses")],
        "**Objetivo:** perceber a limitação de uma representação plana e explicar a periodicidade dos eclipses.\n\n**O que facilita:** o texto avisa que a figura engana.\n\n**O que dificulta:** imaginar em três dimensões; D é tentadora por ser uma afirmação verdadeira, mas não responde à pergunta.\n\n" + inep(135),
        "Use uma lâmpada (Sol), uma bola (Terra) e uma bolinha num arame inclinado (Lua) para mostrar que o alinhamento só acontece em certas posições.",
        "Eclipses são previstos com séculos de antecedência; o Brasil terá eclipses solares visíveis em parte do território nas próximas décadas, divulgados pelos observatórios.",
        recp("ass135", "qc135"),
        fontes(135)),
    "136": mc(
        "O esquema mostra o álcool em **200 mL** de bebidas: vinho (12%) tem **2,4 unidades de álcool**. Na tabela de risco, **mulheres de médio risco** consomem **15 a 35 unidades por semana**.\n\nA pergunta: qual o número **máximo** de taças de vinho de **300 mL** por semana para uma mulher de médio risco?",
        "**1. Unidades por taça:** 200 mL → 2,4 unidades; 300 mL → 2,4 × 1,5 = **3,6 unidades**.\n\n**2. Máximo de taças:** 35 ÷ 3,6 ≈ 9,7. Como 10 taças dariam 36 unidades (já é alto risco), o máximo é **9 taças**. Resposta **D**.",
        {"A": "Zero taças corresponde a não beber; qualquer número de 5 a 9 taças ainda está dentro do médio risco, então 0 não é o máximo.",
         "B": "4 ≈ 15 ÷ 3,6 = 4,2: usa o **limite inferior** da faixa (15 unidades) em vez do superior (conferido).",
         "C": "7 taças dão 25,2 unidades, valor dentro da faixa, mas não o máximo. Não reproduzi um erro de conta que leve exatamente a 7 (talvez a ideia de \"uma por dia\").",
         "E": "14 ≈ 35 ÷ 2,4 = 14,6: usa as unidades de uma dose de **200 mL**, esquecendo que a taça tem 300 mL (conferido)."},
        "Converta a taça de 300 mL em unidades (regra de três com os 200 mL) e divida o limite **superior** por isso.",
        [rec("ass136", "correta", "Plataforma Assaad"), rec("qc136", "analise", "Qconcursos"), rec("ag_mat_razao19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos numéricos", "razões e proporções", "Regra de três: unidades de álcool por volume de bebida"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Leitura de infográfico e tabela de faixas de risco")],
        "**Objetivo:** usar proporção e interpretar uma faixa (limite máximo) num infográfico.\n\n**O que facilita:** os dados do vinho estão explícitos.\n\n**O que dificulta:** ajustar de 200 mL para 300 mL e arredondar **para baixo** (9,7 → 9). Conferi em Python: 15/3,6 = 4,2 (B); 35/2,4 = 14,6 (E).\n\n" + inep(136),
        "Leve rótulos de bebidas com teor alcoólico e peça que a turma calcule as unidades de álcool de uma lata de cerveja e de uma dose de destilado.",
        "Estudos recentes reduziram o limite considerado seguro para o consumo de álcool; a OMS afirma que não há nível de consumo totalmente sem risco.",
        recp("ass136", "qc136", "ag_mat_razao19ppl", "fapesp_alcool"),
        fontes(136)),
    "137": mc(
        "Caixas (comprimento × largura × altura, em cm): **1**: 12 × 12 × 13; **2**: 23 × 20 × 25; **3**: 25 × 25 × 25; **4**: 26 × 25 × 24; **5**: 23 × 26 × 26. Deve-se embalar uma **esfera de raio 11 cm** na caixa que a comporte e tenha a **menor área total**.\n\nA pergunta: qual modelo escolher?",
        "**1. Caber:** a esfera tem diâmetro **22 cm**; todas as dimensões da caixa devem ser ≥ 22 cm. Eliminam-se a caixa 1 (12 cm) e a caixa 2 (largura 20 cm).\n\n**2. Área total** (2·(ab + ac + bc)):\n- Caixa 3: 2·(625 + 625 + 625) = **3 750 cm²**\n- Caixa 4: 2·(650 + 624 + 600) = **3 748 cm²**\n- Caixa 5: 2·(598 + 598 + 676) = **3 744 cm²**\n\nMenor área: **caixa 5**. Resposta **E**.",
        {"A": "A caixa 1 tem a menor área (2·(144 + 156 + 156) = 912 cm²), mas é pequena demais (12 cm < 22 cm). Quem compara as dimensões com o **raio** (11 cm) em vez do diâmetro acha que ela serve e a escolhe (conferido).",
         "B": "A caixa 2 tem largura de 20 cm, menor que o diâmetro de 22 cm, então a esfera não cabe. Quem só descarta a caixa 1 (por ser claramente pequena) e não confere a largura da 2 a escolhe, pois é a de menor área entre as demais (3 070 cm², conferido).",
         "C": "O cubo de 25 cm (3 750 cm²) parece a escolha \"natural\" para uma esfera, mas tem área 6 cm² maior que a caixa 5.",
         "D": "A caixa 4 (3 748 cm²) perde para a 5 por apenas 4 cm²; exige fazer as contas com cuidado."},
        "Primeiro descarte as que não comportam o **diâmetro** (22 cm). Depois calcule a área total das restantes.",
        [rec("ass137", "correta", "Plataforma Assaad"), rec("qc137", "analise", "Qconcursos"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "comprimentos, áreas e volumes", "Área total de paralelepípedos"),
         cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Esfera inscrita: diâmetro como dimensão mínima da caixa")],
        "**Objetivo:** aplicar uma restrição (caber) e otimizar uma grandeza (área).\n\n**O que facilita:** as contas de área são diretas.\n\n**O que dificulta:** usar o diâmetro, e não o raio, e comparar áreas muito próximas (3 744, 3 748 e 3 750). Conferi as áreas em Python.\n\n" + inep(137),
        "Leve caixas de tamanhos diferentes e uma bola; peça que os alunos meçam, calculem a área de papelão e verifiquem na prática qual serve.",
        "Empresas de comércio eletrônico usam algoritmos para escolher a menor caixa possível, economizando papelão e frete.",
        recp("ass137", "qc137", "ag_mat_geo19ppl"),
        fontes(137)),
    "138": mc(
        "Uma formiga vai do ponto **X** (lado de fora de um copo cilíndrico) até um grão de açúcar em **V** (lado de dentro), pelo caminho **XYZWV**: sobe de X até a borda em Y (XY perpendicular à borda), anda pela borda até Z, desce por dentro até W (ZW perpendicular à borda) e vai de W a V pelo caminho **mais curto**. X, W e V estão à mesma distância da borda; X e V são diametralmente opostos. O copo é cortado no segmento PQ e planificado.\n\nA pergunta: como fica o trajeto na planificação da superfície lateral?",
        "**1. Forma da planificação:** a superfície lateral de um cilindro reto se planifica num **retângulo** (altura × comprimento da circunferência). Isso elimina as figuras com bordas curvas (B, D e E).\n\n**2. Trajeto:** XY e ZW são segmentos **verticais** até a **borda superior**; YZ fica **sobre a borda**. W e V estão à mesma altura, e o caminho mais curto entre eles na superfície é, no retângulo, um **segmento horizontal**.\n\nA figura **A** mostra retângulo, X abaixo de Y na borda de cima, Z na borda, W abaixo de Z e WV horizontal. Resposta **A**.",
        {"B": "A planificação está com bordas curvas (não é retângulo), e o trecho WV aparece curvo, o que não é o menor caminho no plano.",
         "C": "O retângulo está certo, mas o trajeto foi desenhado como se Y e Z estivessem na borda de **baixo** (figura de cabeça para baixo e espelhada); a borda do copo é a de cima.",
         "D": "Bordas curvas: a superfície lateral do cilindro não vira um setor ou figura curva, vira um retângulo; WV também aparece curvo.",
         "E": "Bordas curvas e trajeto invertido (pontos na borda de baixo)."},
        "A lateral de um cilindro, aberta, vira que figura? E o caminho mais curto entre dois pontos na mesma altura, no plano, é...?",
        [rec("ass138", "correta", "Plataforma Assaad"), rec("qc138", "analise", "Qconcursos"), rec("ag_planif", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "características das figuras geométricas planas e espaciais", "Planificação da superfície lateral do cilindro"),
         cl(MAT, "Conhecimentos geométricos", "posições de retas", "Menor caminho sobre a superfície cilíndrica (segmento na planificação)")],
        "**Objetivo:** visualizar a planificação de um cilindro e transportar um trajeto para ela.\n\n**O que facilita:** três alternativas têm bordas curvas e caem de imediato.\n\n**O que dificulta:** a orientação (borda de cima × de baixo) separa A de C. Conferi pela imagem por dois critérios: a forma (retângulo) e a posição relativa dos pontos.\n\n" + inep(138),
        "Recorte um rolo de papel-toalha, desenhe o caminho da formiga antes de cortar e depois abra para ver o retângulo com o trajeto.",
        "Problemas de menor caminho em superfícies aparecem em logística e em jogos; a planificação transforma um problema 3D num problema plano.",
        recp("ass138", "qc138", "ag_planif"),
        fontes(138)),
    "139": mc(
        "Cinco pilastras cilíndricas de **raio 10 cm** serão revestidas, cada uma, com **6 faixas pretas e 5 brancas** (cada faixa dá uma volta completa). As lojas vendem só **peças inteiras**:\n- I: 3 m, R$ 11\n- II: 7 m, R$ 19\n- III: 10 m, R$ 33\n- IV: 14 m, R$ 37\n- V: 22 m, R$ 61\n\nUse π = 3. A pergunta: em que loja a compra sai mais barata?",
        "**1. Uma faixa:** 2·π·r = 2 × 3 × 10 = **60 cm = 0,6 m**.\n\n**2. Total:** pretas 6 × 5 = 30 faixas (**18 m**); brancas 5 × 5 = 25 faixas (**15 m**). Cada cor exige peças próprias.\n\n**3. Custo por loja** (peças por cor, arredondando para cima):\n- I (3 m): pretas 6 + brancas 5 = 11 peças → **R$ 121**\n- II (7 m): 3 + 3 = 6 peças → **R$ 114**\n- III (10 m): 2 + 2 = 4 peças → **R$ 132**\n- IV (14 m): 2 + 2 = 4 peças → **R$ 148**\n- V (22 m): 1 + 1 = 2 peças → **R$ 122**\n\nMais barata: **loja II**. Resposta **B**.",
        {"A": "A loja I tem a peça mais barata (R$ 11), mas exige 11 peças: R$ 121.",
         "C": "A loja III custa R$ 132: sobra muito material (20 m comprados para 18 m de preto e outros 20 m para 15 m de branco).",
         "D": "A loja IV tem o **menor preço por metro** (37 ÷ 14 ≈ R$ 2,64/m), mas, com peças inteiras, a compra sai R$ 148 (conferido). É a armadilha de quem compara só o preço por metro.",
         "E": "A loja V exige o menor número de peças (2), mas custa R$ 122, R$ 8 a mais que a II."},
        "Calcule quantos metros de **cada cor** são necessários e, em cada loja, quantas peças inteiras é preciso comprar.",
        [rec("ass139", "correta", "Plataforma Assaad"), rec("qc139", "analise", "Qconcursos"), rec("ag_mat_geo19ppl", "dica", "Projeto Agatha")],
        [cl(MAT, "Conhecimentos geométricos", "circunferências", "Comprimento da circunferência de uma pilastra"),
         cl(MAT, "Conhecimentos numéricos", "operações em conjuntos numéricos (naturais, inteiros, racionais e reais)", "Arredondamento para peças inteiras e comparação de custos")],
        "**Objetivo:** combinar comprimento da circunferência com arredondamento para cima e comparação de custos.\n\n**O que facilita:** π = 3 deixa a faixa em 60 cm.\n\n**O que dificulta:** tratar as cores separadamente e não decidir pelo preço por metro (D). Conferi todos os custos em Python, por cor e também comprando cores juntas (a loja II continua a mais barata).\n\n" + inep(139),
        "Peça que os alunos meçam o contorno de uma lata com barbante e calculem quantas voltas cabem num rolo de fita de 1 m.",
        "Comparar o preço por unidade é útil, mas, quando só se vendem embalagens inteiras, o custo real depende da sobra; o mesmo vale para pisos, azulejos e tecidos.",
        recp("ass139", "qc139", "ag_mat_geo19ppl"),
        fontes(139)),
    "140": mc(
        "Um gráfico de setores mostra a participação das regiões na safra de 2012: **Centro-Oeste 38,3%**, **Sul 37,2%**, **Sudeste 11,4%**, Nordeste 10,4% e Norte 2,7%. As duas maiores produtoras (Centro-Oeste e Sul) devem produzir juntas **119,8 milhões de toneladas**.\n\nA pergunta: qual a produção estimada do **Sudeste**, em milhões de toneladas?",
        "**1. Porcentagem das duas maiores:** 38,3% + 37,2% = **75,5%** ↔ 119,8 milhões de t.\n\n**2. Regra de três para o Sudeste:** 11,4% ↔ x → x = 119,8 × 11,4 ÷ 75,5 ≈ **18,1** milhões de t.\n\n(Outro caminho: total = 119,8 ÷ 0,755 ≈ 158,7 milhões de t; 11,4% disso ≈ 18,1.) Resposta **D**.",
        {"A": "11,4 é a **porcentagem** do Sudeste, não a produção em toneladas.",
         "B": "13,6 ≈ 13,66 = 11,4% de 119,8: aplica a porcentagem sobre a produção das duas regiões, como se 119,8 fosse o total do país (conferido).",
         "C": "15,7 ≈ 119,8 × 11,4 ÷ 86,9: sai de dividir por 86,9% (Sul + Centro-Oeste + Sudeste) em vez de 75,5% (conferido o número; é uma possível origem).",
         "E": "35,6 ≈ 119,8 × 11,4 ÷ 38,3 = 35,66: trata os 119,8 milhões de t como a produção de **uma só** região (a maior, Centro-Oeste, 38,3%) em vez da soma das duas maiores (75,5%); é a alternativa mais próxima desse valor (conferido)."},
        "119,8 milhões correspondem a quantos por cento do total? Use essa correspondência numa regra de três.",
        [rec("ass140", "correta", "Plataforma Assaad"), rec("qc140", "analise", "Qconcursos"), rec("desc_2017_safra", "C", "Descomplica")],
        [cl(MAT, "Conhecimentos numéricos", "porcentagem e juros", "Porcentagem de um total desconhecido a partir de uma parte"),
         cl(MAT, "Conhecimentos de estatística e probabilidade", "representação e análise de dados", "Gráfico de setores da safra por região")],
        "**Objetivo:** usar porcentagens de um gráfico de setores para achar um valor absoluto.\n\n**O que facilita:** é uma regra de três.\n\n**O que dificulta:** perceber que 119,8 não é o total do país, só 75,5% dele (B é a armadilha). **Divergência publicada:** a resolução da Plataforma Assaad chega a 18,1, mas indica a letra E; numa questão quase igual do ENEM 2017 (2ª aplicação), 18,1 era de fato a letra E; neste caderno, 18,1 é a letra **D**, que é o gabarito oficial. Conferi em Python os valores de B, C e E (E sai de dividir por 38,3% em vez de 75,5%).\n\n" + inep(140),
        "Peça que a turma busque a safra mais recente no IBGE (LSPA) e refaça o gráfico de setores por região, comparando com 2012.",
        "A safra brasileira de grãos passou de 300 milhões de toneladas na década de 2020; o Centro-Oeste continua sendo a maior região produtora.",
        recp("ass140", "qc140", "desc_2017_safra"),
        fontes(140, "https://descomplica.com.br/gabarito-enem/questoes/2017-segunda-aplicacao/segundo-dia/estimativas-ibge-para-safra-nacional-de-cereais-leguminosas-e-oleaginosas-em-2012-apontavam/")),
}

salvar(PROVA, F)
