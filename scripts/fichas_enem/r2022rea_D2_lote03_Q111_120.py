#!/usr/bin/env python3
"""ENEM 2022, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar

PROVA = "2022_reaplicacao_D2_CD7"
BIO, QUI, FIS = "Biologia", "Química", "Física"
ASS = "https://plataformaassaad.com.br/?p={p}"
AGQ = "https://projetoagathaedu.com.br/questoes-enem/resolucao-quimica/por-ano/2022-2.php"
AGF = "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/por-ano/2022-2.php"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão (questão -> id do post)
PID = {111: 19231, 112: 19232, 113: 19233, 114: 19234, 115: 19235, 116: 20035, 117: 20037, 118: 20039, 119: 20041, 120: 20040}
for n, p in PID.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2022 PPL, dia 2: resolução comentada (Plataforma Assaad)", ASS.format(p=p), "comentario")
novo("agq22", "Química no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", AGQ, "comentario")
novo("agf22", "Física no ENEM PPL 2022: questões resolvidas (Projeto Agatha Edu)", AGF, "comentario")
novo("ag_nitro", "Ciclo do nitrogênio: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://www.projetoagathaedu.com.br/questoes-enem/resolucao-biologia/ecologia/ciclo-do-nitrogenio.php", "comentario")
novo("ag_resp", "Respiração celular e fermentação: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/citologia/respiracao-celular-e-fermentacao.php", "comentario")
novo("ag_celulas", "Processos celulares: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-biologia/citologia/processos-celulares.php", "comentario")
novo("ag_impulso", "Impulso e quantidade de movimento: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/mecanica/impulso-e-quantidade-de-movimento.php", "comentario")
novo("ag_refr", "Refração e reflexão da luz: questões do ENEM resolvidas (Projeto Agatha Edu)", "https://projetoagathaedu.com.br/questoes-enem/resolucao-fisica/optica/reflexao-refracao.php", "comentario")
# leitura de apoio
novo("fibra", "Fibra óptica (Prepara Enem)", "https://www.preparaenem.com/fisica/fibras-opticas.htm", "artigo")
novo("fibra_ufpel", "Fibra óptica: boletim do PET Física UFPel (PDF)", "https://wp.ufpel.edu.br/petfisica/files/2024/12/BE_Fibra_Optica.pdf", "apostila")
novo("conama20", "Resolução Conama nº 20/1986 (texto, com notas de alteração e revogação)", "https://urbanismoemeioambiente.fortaleza.ce.gov.br/images/urbanismo-e-meio-ambiente/resolucao/resolucao_conama_020_de_1986.pdf", "dados")


def fontes(n, *extra):
    return (ASS.format(p=PID[n]),) + extra


F = {
    "111": mc(
        "Uma torneira elétrica puxa **30 A**. A ligação usa um par de fios de cobre com seção de **4 mm²** e **28 m de comprimento total**. A tensão no quadro de distribuição é **220 V**, e a resistividade do cobre é **1,7 × 10⁻⁸ Ω·m**.\n\nA pergunta: contando a resistência dos fios, qual tensão chega à torneira?",
        "**1. Resistência dos fios (2ª lei de Ohm):** R = ρ·L/A = 1,7 × 10⁻⁸ × 28 ÷ (4 × 10⁻⁶) ≈ **0,119 Ω** (4 mm² = 4 × 10⁻⁶ m²).\n\n**2. Queda de tensão nos fios:** U = R·i = 0,119 × 30 ≈ **3,6 V**.\n\n**3. Tensão na torneira:** 220 − 3,6 ≈ **216 V**. Resposta **C**.",
        {"A": "211 V exigiria uma queda de 9 V (fios com 0,3 Ω). Não identificamos um erro comum com os dados do enunciado que leve a esse valor.",
         "B": "213 V sai de **dobrar** o comprimento (56 m), achando que cada um dos dois fios tem 28 m: queda de 7,1 V e 212,9 V. Mas o texto diz que 28 m é o comprimento **total**.",
         "D": "Usar só metade do comprimento (14 m) dá queda de 1,8 V e 218,2 V, cuja alternativa mais próxima é 219 V. O comprimento total é 28 m.",
         "E": "220 V ignora a resistência dos fios, justamente o que a questão manda considerar."},
        "Fio comprido e corrente alta = **queda de tensão**. Calcule R = ρL/A, depois U = R·i, e **subtraia** dos 220 V.",
        [rec("ass111", "correta", "Plataforma Assaad"), rec("agf22", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Resistência elétrica e resistividade", "Resistência de fios de cobre: R = ρL/A"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Lei de Ohm", "Queda de tensão na fiação de um chuveiro/torneira elétrica")],
        "**Objetivo:** calcular a resistência de um fio e a queda de tensão que ela provoca.\n\n**O que facilita:** os dados estão todos no enunciado.\n\n**O que dificulta:** converter mm² para m² (10⁻⁶) e interpretar \"comprimento total\"; quem dobra o comprimento cai em B (conta conferida em Python). Teve baixíssimo índice de acerto.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); dificílima.",
        "Pergunte por que eletricistas usam fios mais grossos para chuveiros. Peça que os alunos refaçam a conta com fio de 2,5 mm² e 6 mm² e comparem a queda de tensão e a potência perdida (R·i²) nos fios.",
        "Fios finos demais para aparelhos de alta corrente aquecem e são uma das causas de incêndios elétricos em residências; a norma brasileira de instalações (NBR 5410) define a seção mínima dos condutores.",
        recp("agf22"),
        fontes(111, AGF)),
    "112": mc(
        "Misturando **500 mL de água** com **500 mL de etanol**, obtém-se só **970 mL** de solução, e um pouco de energia é liberada.\n\nA pergunta: por que o volume diminui?",
        "Água e etanol têm grupos **–OH** e fazem **ligações de hidrogênio** entre si. Na mistura, as moléculas de etanol e de água se atraem fortemente e se **encaixam** nos espaços umas das outras, ficando mais próximas do que estavam nos líquidos puros. A liberação de energia mostra que as interações formadas são mais intensas que as desfeitas. Resposta **E**.",
        {"A": "As moléculas não encolhem; o que muda é a **distância** entre elas.",
         "B": "A massa molecular de cada substância não muda numa simples mistura; não há reação.",
         "C": "Nenhuma ligação covalente é formada ou quebrada: água e etanol continuam sendo as mesmas moléculas.",
         "D": "A mistura até libera um pouco de calor; não há motivo para a agitação diminuir, e isso não explicaria a contração."},
        "Quando a mistura ocupa **menos** volume que a soma das partes, pense em moléculas que **se atraem mais** e se aproximam.",
        [rec("ass112", "correta", "Plataforma Assaad"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Materiais, suas propriedades e usos", "Forças intermoleculares", "Ligações de hidrogênio entre água e etanol e contração de volume"),
         cl(QUI, "Água", "Solubilidade", "Miscibilidade água-etanol")],
        "**Objetivo:** explicar uma propriedade macroscópica (volume) por interações intermoleculares.\n\n**O que facilita:** o próprio texto fala em \"afinidade\".\n\n**O que dificulta:** confundir interação intermolecular com ligação covalente (C) ou imaginar que as moléculas encolhem (A).\n\n**Dados do INEP:** H19 (avaliar métodos, processos ou procedimentos das ciências naturais que contribuam para diagnosticar ou solucionar problemas de ordem social, econômica ou ambiental); difícil.",
        "Faça a experiência com provetas: 50 mL de água + 50 mL de álcool 96° dão menos de 100 mL. Compare com a analogia de misturar bolinhas de gude com areia.",
        "Por causa dessa contração, a indústria e os postos medem o teor de álcool em massa ou em porcentagem (graus INPM ou °GL) com densímetros, e não somando volumes.",
        recp("agq22"),
        fontes(112, AGQ)),
    "113": mc(
        "O **fenol** e vários derivados são tóxicos e estão na lista de poluentes prioritários da agência ambiental dos EUA. No Brasil, a Resolução Conama nº 20/1986 limitava o fenol em **0,5 ppm** no lançamento em água doce.\n\nA pergunta: qual é a solução recomendável para descartar efluentes industriais com fenol?",
        "A melhor saída é **não descartar o fenol**: separá-lo da água (por extração) e **reaproveitá-lo na produção**. Assim o efluente fica dentro do limite, a fábrica economiza matéria-prima e o poluente não vai para o ambiente. Resposta **D**.",
        {"A": "Incinerar todo o efluente (que é principalmente água) gasta muita energia e pode gerar poluentes atmosféricos.",
         "B": "Evaporar o fenol só o transfere da água para o ar, continuando a poluir.",
         "C": "Piscinas de contenção apenas guardam o problema e têm risco de vazamento e contaminação do solo.",
         "E": "Diluir não elimina o poluente: a quantidade total de fenol lançada no rio é a mesma. É \"maquiar\" o limite."},
        "Em questões ambientais, a resposta preferida costuma ser **reduzir, reaproveitar ou reciclar** na fonte, e não diluir, esconder ou mudar o poluente de lugar.",
        [rec("ass113", "correta", "Plataforma Assaad"), rec("conama20", "enunciado")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição e tratamento de água", "Recuperação de fenol de efluentes industriais"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Contaminação e proteção do ambiente", "Limites legais de lançamento e reaproveitamento na produção")],
        "**Objetivo:** avaliar alternativas de destinação de resíduos sob o ponto de vista ambiental.\n\n**O que facilita:** as alternativas erradas são práticas claramente ruins.\n\n**O que dificulta:** E parece cumprir a lei (o teor fica abaixo de 0,5 ppm) e atrai quem pensa só no número; A também soa como \"destruir\" o poluente.\n\n**Observação:** a Resolução Conama nº 20/1986 foi revogada pela nº 357/2005, que hoje trata do enquadramento dos corpos de água.\n\n**Dados do INEP:** H27 (avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos); dificílima.",
        "Discuta com a turma a hierarquia de resíduos (não gerar, reduzir, reutilizar, reciclar, tratar, dispor). Peça que classifiquem as cinco alternativas da questão nessa escala.",
        "Indústrias como refinarias e siderúrgicas geram efluentes com fenóis; técnicas de recuperação e tratamento biológico são estudadas para reduzir esse lançamento.",
        recp("conama20"),
        fontes(113)),
    "114": mc(
        "No **ciclo do nitrogênio**, vários seres vivos ajudam a aumentar os compostos nitrogenados no solo.\n\nA pergunta: como as **minhocas** participam desse ciclo?",
        "As minhocas comem restos de plantas e animais e outros detritos. Ao digerir e excretar essa **matéria orgânica**, elas a fragmentam e liberam compostos nitrogenados simples, como a **amônia**, que depois as bactérias transformam em nitrito e nitrato. Elas participam da etapa de **decomposição (amonificação)**. Resposta **D**.",
        {"A": "Oxidar nitrito a nitrato é trabalho de **bactérias nitrificantes** (como *Nitrobacter*), não de minhocas.",
         "B": "Reduzir nitrito a amônia é feito por certos microrganismos; não é uma etapa realizada pelas minhocas.",
         "C": "Oxidar amônia a nitrito também é feito por **bactérias nitrificantes** (como *Nitrosomonas*).",
         "E": "Fixar N₂ do ar é feito por **bactérias fixadoras** (como *Rhizobium*, nas raízes de leguminosas) e algumas cianobactérias."},
        "No ciclo do nitrogênio, as reações químicas \"finas\" (fixar, nitrificar, desnitrificar) são feitas por **bactérias**. Animais como a minhoca entram na **decomposição** da matéria orgânica.",
        [rec("ass114", "correta", "Plataforma Assaad"), rec("decomposicao", "dica"), rec("ag_nitro", "analise", "Projeto Agatha Edu")],
        [cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Ciclo do nitrogênio: minhocas na decomposição e liberação de amônia")],
        "**Objetivo:** situar um organismo (minhoca) na etapa correta do ciclo do nitrogênio.\n\n**O que facilita:** E (fixação) é bem conhecida como função de bactérias.\n\n**O que dificulta:** a alternativa C também fala em \"amônia liberada da matéria orgânica\" e confunde quem não separa decomposição de nitrificação.\n\n**Dados do INEP:** H9 (compreender a importância dos ciclos biogeoquímicos ou do fluxo de energia para a vida); difícil.",
        "Monte um minhocário com garrafa PET e observe por algumas semanas. Ligue ao uso de húmus de minhoca como adubo e desenhe o ciclo marcando, em cada etapa, quem faz o trabalho.",
        "A vermicompostagem (compostagem com minhocas) é usada em casas, escolas e prefeituras para transformar restos de comida em adubo e reduzir o lixo orgânico enviado a aterros.",
        recp("decomposicao", "ag_nitro"),
        fontes(114)),
    "115": mc(
        "A **fibra óptica** tem duas camadas de vidro: a interna (núcleo) com índice **n₁** e a externa com índice **n₂**. A ideia é que a luz sofra **reflexão interna total** e fique presa no núcleo.\n\nA pergunta: que **ângulo de refração** e que **relação entre n₁ e n₂** a fabricação deve garantir?",
        "**Relação entre índices:** a reflexão total só acontece quando a luz tenta passar de um meio **mais** refringente para um **menos** refringente. A luz está no núcleo (n₁) e tentaria ir para a casca (n₂), então é preciso **n₁ > n₂**, ou seja, **n₂ < n₁**.\n\n**Ângulo:** a reflexão total começa quando o raio refratado sairia **rasante** à superfície, com ângulo de refração de **90°** (é o ângulo limite). A partir daí, a luz não sai mais e é toda refletida.\n\nResposta: 90° e n₂ < n₁, **E**.",
        {"A": "A relação está certa, mas 45° não tem nada de especial: a condição limite é refração a 90°.",
         "B": "Refração nula e n₂ > n₁ erram as duas coisas: com a casca mais refringente nunca haveria reflexão total.",
         "C": "A relação está certa, mas ângulo de refração nulo significa luz atravessando reto, perpendicular à superfície: o oposto da reflexão total.",
         "D": "O ângulo de 90° está certo, mas com n₂ > n₁ a luz passaria para a casca; não há reflexão total indo para um meio mais refringente."},
        "Reflexão total: luz indo do meio **mais** refringente para o **menos** refringente, com ângulo de incidência maior que o ângulo limite (aquele que dá refração a **90°**).",
        [rec("fibra", "correta"), rec("fibra_ufpel", "dica"), rec("ass115", "analise", "Plataforma Assaad"), rec("ag_refr", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Oscilações, ondas, óptica e radiação", "Reflexão e refração", "Reflexão interna total e ângulo limite em fibras ópticas")],
        "**Objetivo:** aplicar as condições da reflexão interna total a uma tecnologia.\n\n**O que facilita:** o texto já diz que o objetivo é a reflexão total.\n\n**O que dificulta:** lembrar que o ângulo limite corresponde a refração de 90° e escolher a relação certa; as alternativas combinam as duas partes e pegam quem acerta só uma. Foi a questão de menor acerto do lote.\n\n**Dados do INEP:** H1 (reconhecer características ou propriedades de fenômenos ondulatórios ou oscilatórios); dificílima.",
        "Faça a \"luz engarrafada\": um jato de água saindo de uma garrafa furada, iluminado por um laser por trás. A luz acompanha o jato curvo por reflexão total, como numa fibra óptica.",
        "Cabos submarinos de fibra óptica levam a maior parte do tráfego de internet entre continentes; o Brasil tem cabos ligando o Nordeste à Europa e aos Estados Unidos.",
        recp("fibra", "fibra_ufpel"),
        fontes(115, AGF)),
    "116": mc(
        "Um sistema iluminado tem uma **célula autotrófica** (faz fotossíntese) e uma **heterotrófica**. Recebem água, glicose e **oxigênio marcado (¹⁸O₂)**.\n\nA pergunta: depois de 24 horas, onde o isótopo ¹⁸O será detectado?",
        "As duas células **respiram**. Na respiração aeróbica, o **O₂ é o aceptor final de elétrons** na cadeia respiratória: ele recebe elétrons e H⁺ e vira **água**. Assim, o ¹⁸O₂ fornecido aparece na **água produzida na respiração**. Resposta **A**.",
        {"B": "A glicólise não usa O₂; o piruvato tem os oxigênios que vieram da glicose.",
         "C": "Etanol vem da fermentação, que não usa O₂; e com O₂ disponível as células fazem respiração aeróbica.",
         "D": "Na fotossíntese, os oxigênios da glicose vêm do **CO₂**; o O₂ é **produto** da fotossíntese, não reagente. (Só depois de várias etapas, passando por água e CO₂, o isótopo poderia chegar à glicose; não é o destino direto.)",
         "E": "Os oxigênios do CO₂ liberado no ciclo de Krebs vêm das moléculas orgânicas e da água, não diretamente do O₂ respirado."},
        "Na respiração: **O₂ → H₂O** (o oxigênio respirado vira água). Na fotossíntese: **H₂O → O₂** (o oxigênio liberado vem da água).",
        [rec("ass116", "correta", "Plataforma Assaad"), rec("ag_celulas", "analise", "Projeto Agatha Edu")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Destino do O₂ marcado: água formada na cadeia respiratória")],
        "**Objetivo:** rastrear o oxigênio entre respiração e fotossíntese usando isótopos.\n\n**O que facilita:** o O₂ só é reagente na cadeia respiratória.\n\n**O que dificulta:** a presença da célula autotrófica e da luz leva muitos a pensar na glicose da fotossíntese (D) ou no CO₂ (E).\n\n**Dados do INEP:** H14 (identificar padrões em fenômenos e processos vitais dos organismos); dificílima.",
        "Escreva as equações gerais da fotossíntese e da respiração lado a lado e pinte com cores diferentes os oxigênios de cada origem (O₂, H₂O, CO₂). Conte a história dos experimentos com ¹⁸O que mostraram que o O₂ da fotossíntese vem da água.",
        "Isótopos estáveis como ¹⁸O e ¹³C são usados em pesquisas de metabolismo e em estudos de clima: a proporção de ¹⁸O em geleiras e conchas ajuda a reconstruir temperaturas do passado.",
        recp("ag_celulas"),
        fontes(116)),
    "117": mc(
        "O esquema mostra duas fermentações a partir da glicose:\n- **alcoólica** (leveduras): glicose → 2 ácido pirúvico → 2 etanol + 2 CO₂ (exemplo: vinho);\n- **lática** (lactobacilos): glicose → 2 ácido pirúvico → 2 ácido lático (exemplo: iogurte).\n\nA pergunta: o que esses dois processos têm em comum?",
        "Nas duas fermentações a glicose é quebrada **só em parte**. Os produtos finais (etanol e ácido lático) ainda são moléculas orgânicas com energia: podem ser **metabolizados** por outros organismos ou células (o etanol é usado pelo fígado; o lactato é reaproveitado pelo corpo). Resposta **E**.",
        {"A": "Só a fermentação alcoólica libera gás (CO₂); a lática não libera.",
         "B": "A descarboxilação (saída de CO₂ do ácido pirúvico) só aparece na alcoólica.",
         "C": "Leveduras são **fungos** (eucariontes); só os lactobacilos são procariontes.",
         "D": "Oxidação completa (até CO₂ e H₂O) é característica da respiração aeróbica; na fermentação ela é **incompleta**."},
        "Para \"o que têm em comum\", teste cada alternativa nos **dois** lados do esquema. Se falhar em um, está fora.",
        [rec("fermentacao", "correta"), rec("ass117", "analise", "Plataforma Assaad"), rec("ag_resp", "analise", "Projeto Agatha Edu")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fermentação alcoólica e lática: oxidação parcial da glicose"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Leveduras no vinho e lactobacilos no iogurte")],
        "**Objetivo:** comparar dois processos fermentativos e identificar o que é comum.\n\n**O que facilita:** o esquema traz os dois lado a lado.\n\n**O que dificulta:** a alternativa correta é abstrata (\"produtos metabolizáveis\"), e A e B são verdadeiras para um dos lados; quem olha só a fermentação alcoólica erra.\n\n**Dados do INEP:** H29 (interpretar experimentos ou técnicas que utilizam seres vivos, analisando implicações para o ambiente, a saúde, a produção de alimentos, matérias-primas ou produtos industriais); difícil.",
        "Prepare duas garrafas com água morna, açúcar e fermento biológico, uma com balão na boca. O balão enche (CO₂). Compare com o iogurte caseiro, que azeda sem produzir gás.",
        "Alimentos fermentados (iogurte, kefir, kombucha, pães de fermentação natural) ganharam espaço no mercado, e pesquisas investigam seus efeitos na microbiota intestinal.",
        recp("fermentacao", "ag_resp"),
        fontes(117)),
    "118": mc(
        "Quatro lâmpadas idênticas (A, B, C e D) estão ligadas a uma fonte ideal, conforme o desenho. A lâmpada **A queima** (para de conduzir).\n\nA pergunta: o que acontece com B, C e D?",
        "Primeiro, entenda o circuito **antes** da queima. Siga os fios a partir dos polos da fonte:\n- o fio vertical da direita liga o alto do circuito **direto ao polo negativo**;\n- **A e B** estão em **série** entre o polo + e esse fio: cada uma recebe metade da tensão;\n- **C** está ligada **direto** entre o polo + e o polo −: recebe a tensão total, independente das outras;\n- **D** tem os dois terminais ligados ao **mesmo fio** (ao mesmo ponto elétrico): está em **curto-circuito** e já estava **apagada**.\n\n**Depois que A queima:** o ramo A-B fica aberto e **B apaga**; C continua com a tensão total, **mesmo brilho**; D continua em curto, **apagada**. Resposta **B**.",
        {"A": "Diz que D \"apaga\", como se estivesse acesa antes. Mas D está em curto-circuito desde o começo: nunca acendeu.",
         "C": "C está ligada direto à fonte ideal; a tensão nela não muda, então o brilho não aumenta. E D não acende.",
         "D": "D está em curto e não acende em nenhum momento; não pode \"permanecer acesa\".",
         "E": "B está em série com A: se A queima, o ramo é interrompido e B **apaga**."},
        "Antes de mexer no circuito, procure **fios que ligam dois pontos diretamente**: um componente com os dois terminais no mesmo fio está em curto e não acende.",
        [rec("ass118", "correta", "Plataforma Assaad"), rec("agf22", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "Fenômenos Elétricos e Magnéticos", "Circuitos elétricos simples", "Associação mista de lâmpadas e lâmpada em curto-circuito"),
         cl(FIS, "Fenômenos Elétricos e Magnéticos", "Representação gráfica de circuitos", "Leitura de esquema com fio de resistência nula")],
        "**Objetivo:** analisar um circuito misto e perceber um curto-circuito.\n\n**O que facilita:** com fonte ideal, C não depende das outras.\n\n**O que dificulta:** perceber que D está em curto (seus dois terminais estão no mesmo fio); quase todas as alternativas erradas supõem D acesa. Teve um dos menores índices de acerto da prova.\n\n**Dados do INEP:** H5 (dimensionar circuitos ou dispositivos elétricos de uso cotidiano); dificílima.",
        "Peça que os alunos redesenhem o circuito pintando com a mesma cor todos os fios que estão no mesmo potencial. D aparece com as duas pontas da mesma cor: em curto.",
        "Disjuntores e fusíveis existem porque curtos-circuitos fazem a corrente subir muito; numa instalação real, um curto como o de D desarmaria a proteção.",
        recp("agf22"),
        fontes(118)),
    "119": mc(
        "Uma esteira rolante anda com **velocidade constante**. A massa total cai de **1.200 kg para 1.000 kg** em **0,10 s**, e uma força impulsiva constante de **250 N** é aplicada para manter a velocidade.\n\nA pergunta: qual é essa velocidade constante, em m/s?",
        "Use o **teorema do impulso**: impulso = variação da quantidade de movimento.\n\n**Impulso:** I = F·Δt = 250 × 0,10 = **25 N·s**.\n\n**Variação da quantidade de movimento:** com velocidade constante, só a massa muda: ΔQ = Δm·v = 200·v.\n\n**Igualando:** 200·v = 25 → v = **0,125 m/s**. Resposta **D**.",
        {"A": "0,011 = 25 ÷ 2.200: soma as duas massas em vez de usar a variação (200 kg).",
         "B": "0,021 ≈ 25 ÷ 1.200: usa a massa inicial no lugar da variação de massa.",
         "C": "0,025 = 25 ÷ 1.000: usa a massa final no lugar da variação de massa.",
         "E": "0,500 é 4 vezes o valor correto; não identificamos um erro comum com os dados do enunciado que leve exatamente a esse número."},
        "Massa mudando com velocidade constante: **F·Δt = Δm·v**. Use a **variação** da massa, não a massa inicial ou final.",
        [rec("ass119", "correta", "Plataforma Assaad"), rec("ag_impulso", "analise", "Projeto Agatha Edu")],
        [cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Lei da conservação da quantidade de movimento (momento linear) e teorema do impulso", "Impulso para manter a velocidade de sistema com massa variável"),
         cl(FIS, "O movimento, o equilíbrio e a descoberta de leis físicas", "Força e variação da quantidade de movimento", "F·Δt = Δm·v")],
        "**Objetivo:** aplicar o teorema do impulso a um sistema com variação de massa.\n\n**O que facilita:** a conta é curta.\n\n**O que dificulta:** a situação é pouco comum (massa variável); A, B e C saem de usar a massa errada (contas conferidas).\n\n**Dados do INEP:** H20 (caracterizar causas ou efeitos dos movimentos de partículas, substâncias, objetos ou corpos celestes); dificílima.",
        "Discuta exemplos de sistemas com massa variável: foguete perdendo combustível, caminhão-pipa, esteira de supermercado. Peça que os alunos expliquem qual força aparece em cada caso.",
        "Esteiras de aeroportos e de centros de distribuição usam sensores e motores controlados eletronicamente para manter a velocidade mesmo quando a carga muda o tempo todo.",
        recp("ag_impulso"),
        fontes(119)),
    "120": mc(
        "A tabela lista gases secundários da atmosfera: ozônio (O₃), metano (CH₄), dióxido de enxofre (SO₂), monóxido de carbono (CO) e monóxido de nitrogênio (NO). Um purificador usa uma **pasta de calcário (CaCO₃)** e remove um desses gases transformando-o em **sal**.\n\nA pergunta: qual gás é removido?",
        "O carbonato de cálcio tem caráter **básico**: ele reage com **óxidos ácidos**. Na lista, o óxido ácido típico é o **SO₂**:\n\nSO₂ + CaCO₃ → CaSO₃ + CO₂\n\nO sulfito de cálcio (CaSO₃) é um sal sólido; com mais oxigênio, vira sulfato de cálcio (gesso). Resposta **C**.",
        {"A": "O ozônio não é óxido ácido nem forma sal com o carbonato.",
         "B": "O metano é apolar e pouco reativo; não reage com o calcário.",
         "D": "O CO é um óxido **neutro**: não reage com bases nem com o calcário.",
         "E": "O NO também é óxido **neutro**; não forma sal com CaCO₃."},
        "Base (ou carbonato) captura **óxido ácido**. Decore os neutros: **CO, NO e N₂O** não reagem com bases.",
        [rec("ass120", "correta", "Plataforma Assaad"), rec("poluicao_atm", "dica"), rec("agq22", "analise", "Projeto Agatha Edu")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Dessulfurização de gases com calcário"),
         cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Óxidos ácidos × óxidos neutros")],
        "**Objetivo:** classificar óxidos e prever a reação do SO₂ com carbonato.\n\n**O que facilita:** SO₂ é o poluente clássico da chuva ácida.\n\n**O que dificulta:** saber que CO e NO são neutros; quem não sabe pode escolher qualquer óxido.\n\n**Dados do INEP:** H27 (avaliar propostas de intervenção no meio ambiente aplicando conhecimentos químicos); difícil.",
        "Ligue a questão à chuva ácida: mostre o efeito de vinagre sobre giz ou mármore e explique que o purificador faz a mesma reação, só que de propósito, para segurar o SO₂ antes que saia da chaminé.",
        "Usinas termelétricas a carvão usam sistemas de dessulfurização com calcário; o gesso produzido pode até ser vendido para a construção civil.",
        recp("poluicao_atm"),
        fontes(120, AGQ)),
}

salvar(PROVA, F)
