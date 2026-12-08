#!/usr/bin/env python3
"""ENEM 2019, reaplicação/PPL, 2º dia (caderno 7, azul): fichas das questões 111 a 120."""
from base import cl, mc, novo, rec, recp, salvar
from r2019rea_D2_comum import inep

PROVA = "2019_reaplicacao_D2_CD7"
BIO, QUI, FIS, MAT = "Biologia", "Química", "Física", "Matemática"

# páginas da Plataforma Assaad que apareceram nas buscas desta sessão para cada questão (ENEM 2019 PPL)
ASS = {
    111: "https://plataformaassaad.com.br/?p=21661",
    112: "https://plataformaassaad.com.br/?p=21664",
    113: "https://plataformaassaad.com.br/?p=21672",
    114: "https://plataformaassaad.com.br/?p=21675",
    115: "https://plataformaassaad.com.br/?p=21677",
    116: "https://plataformaassaad.com.br/questao-116-caderno-azul-enem-2019-ppl/",
    117: "https://plataformaassaad.com.br/questao-117-caderno-azul-enem-2019-ppl/",
    118: "https://plataformaassaad.com.br/questao-118-caderno-azul-enem-2019-ppl/",
    119: "https://plataformaassaad.com.br/questao-119-caderno-azul-enem-2019-ppl/",
    120: "https://plataformaassaad.com.br/?p=21688",
}
for n, u in ASS.items():
    novo(f"ass{n}", f"Questão {n} do ENEM 2019 PPL, caderno azul (dia 2): resolução comentada (Plataforma Assaad)", u, "comentario")

QC = {111: "https://www.qconcursos.com/questoes-do-enem/questoes/9f9bd862-b7",
      112: "https://www.qconcursos.com/questoes-do-enem/questoes/9fa17378-b7",
      115: "https://www.qconcursos.com/questoes-do-enem/questoes/a0118ccf-b7",
      117: "https://www.qconcursos.com/questoes-do-enem/questoes/a01b73b8-b7"}
for n, u in QC.items():
    novo(f"qc{n}", f"Questão {n} do ENEM 2019 PPL com comentários de estudantes (Qconcursos)", u, "comentario")
novo("ag119", "ENEM PPL 2019: algas, biocombustível e enzimas (resolução do Projeto Agatha)",
     "https://projetoagathaedu.com.br/resolucao-biologia/enzimas/08-enem-ppl-2019-as-algas-sao-uma-opcao-sustentavel-na-producao-de-biocombustivel-pois-possuem-estrutura-simples-e-se.php", "comentario")
novo("ag_qui19ppl", "Química: questões do ENEM PPL 2019 resolvidas (Projeto Agatha)",
     "https://projetoagathaedu.com.br/questoes-enem/quimica/por-ano/2019-2.php", "apostila")
novo("desc_eutrof", "Eutrofização: por que lagos \"morrem\" (Blog Descomplica)",
     "https://descomplica.com.br/blog/eutrofizacao-por-que-lagos-morrem-enem-2/", "artigo")
novo("prep_calagem", "Calagem (Prepara Enem)", "https://www.preparaenem.com/amp/quimica/calagem.htm", "artigo")
novo("blog_fermentacao", "Fermentação alcoólica e láctica no ENEM (Blog do Enem)",
     "https://blogdoenem.com.br/biologia-enem-fermentacao-alcoolica-lactica/", "artigo")


def fontes(n, *extra):
    return tuple(d[n] for d in (ASS, QC) if n in d) + extra


F = {
    "111": mc(
        "O esquema mostra dois lados de um ambiente marinho:\n- **Lado A**: menor fluxo de nutrientes; pouco plâncton; peixes e O₂ presentes no fundo.\n- **Lado B**: **maior fluxo de nutrientes**; muito plâncton na superfície, que afunda (setas); **O₂ ausente no fundo** (O₂ riscado).\n\nA pergunta: que processo diminui o oxigênio no lado B?",
        "A sequência no lado B é a da **eutrofização**:\n1. Excesso de nutrientes (nitrato, fosfato) → explosão de fitoplâncton.\n2. Esse plâncton morre e afunda.\n3. Bactérias **decompositoras aeróbicas** se multiplicam e **consomem o O₂** do fundo.\n4. Forma-se uma \"zona morta\" sem oxigênio.\n\nResposta **B**.",
        {"A": "Lixiviação é a lavagem de nutrientes do solo pela água; pode **levar** nutrientes ao mar, mas não é o processo que consome o O₂ no fundo.",
         "C": "Volatilização é a passagem de substâncias para a forma de vapor; não explica a falta de O₂.",
         "D": "Fermentação ocorre sem O₂, mas não é a causa do esgotamento; o O₂ some pela decomposição aeróbica da matéria orgânica.",
         "E": "Bioacumulação é o acúmulo de substâncias (como metais) nos organismos; não reduz o O₂ da água."},
        "Mais nutrientes → mais plâncton → mais matéria orgânica afundando. Quem decompõe essa matéria gasta o quê?",
        [rec("ass111", "correta", "Plataforma Assaad"), rec("qc111", "analise", "Qconcursos"), rec("desc_eutrof", "dica", "Descomplica")],
        [cl(BIO, "Ecologia e ciências ambientais", "Problemas ambientais: mudanças climáticas, efeito estufa; desmatamento; erosão; poluição da água, do solo e do ar", "Eutrofização marinha e zonas mortas"),
         cl(BIO, "Ecologia e ciências ambientais", "Ciclos biogeoquímicos", "Excesso de nutrientes e consumo de O₂ por decompositores")],
        "**Objetivo:** interpretar um esquema e reconhecer a eutrofização.\n\n**O que facilita:** o desenho mostra o maior fluxo de nutrientes e o O₂ riscado.\n\n**O que dificulta:** entender que o O₂ é consumido pelos decompositores (não pelas algas vivas, que até produzem O₂ na superfície).\n\n" + inep(111),
        "Deixe dois potes com água de aquário ao sol, um deles com um pouco de adubo; acompanhe a turvação e o cheiro ao longo de uma semana.",
        "Zonas mortas costeiras, como a do Golfo do México, são formadas pelo excesso de fertilizantes que chega ao mar pelos rios.",
        recp("ass111", "qc111", "desc_eutrof", "eutrofizacao"),
        fontes(111)),
    "112": mc(
        "Um estudante leu que, ao meio-dia solar, (I) a sombra de uma haste é **máxima** no solstício de inverno e (II) **mínima no solstício de verão**. Amigos em **Macapá** (Equador), **Salvador** (região tropical) e **Porto Alegre** (região temperada) registraram a menor sombra diária ao longo de um ano. No gráfico:\n- **Porto Alegre**: sombra máxima no SI e mínima (não nula) no SV.\n- **Salvador**: sombra zera duas vezes perto do verão, com um pequeno aumento no SV.\n- **Macapá**: sombra zera nos **equinócios** e tem máximos locais nos **dois solstícios**.\n\nA pergunta: que cidade(s) contradiz(em) a afirmação II?",
        "A afirmação II exige que o **mínimo** da sombra caia no solstício de verão.\n\n- **Porto Alegre** (fora dos trópicos): o Sol nunca fica a pino; o mínimo é no SV. **Confirma** II.\n- **Salvador** (entre o Equador e o Trópico): o Sol fica a pino em **dois dias** entre o equinócio e o SV (sombra zero); no SV o Sol já passou para o sul e a sombra volta a crescer um pouco. **Contradiz** II.\n- **Macapá** (no Equador): o Sol fica a pino nos **equinócios**; nos solstícios a sombra é maior. **Contradiz** II.\n\nResposta **C** (Macapá e Salvador).",
        {"A": "Salvador contradiz, mas Macapá também; ficou faltando uma cidade.",
         "B": "Porto Alegre é justamente a cidade em que a afirmação II **vale** (mínimo no SV).",
         "D": "Macapá contradiz, mas Porto Alegre confirma II.",
         "E": "Salvador contradiz, mas Porto Alegre confirma II."},
        "No gráfico, procure em que **data** cada curva atinge seu ponto mais baixo. É no SV?",
        [rec("ass112", "correta", "Plataforma Assaad"), rec("qc112", "analise", "Qconcursos")],
        [cl(FIS, "A Mecânica e o funcionamento do Universo", "Movimentos de corpos celestes", "Altura do Sol ao meio-dia, solstícios e equinócios em diferentes latitudes"),
         cl(FIS, "Conhecimentos básicos e fundamentais", "Ferramentas básicas: gráficos e vetores", "Leitura de gráfico do tamanho da sombra ao longo do ano")],
        "**Objetivo:** ler um gráfico e relacioná-lo à posição do Sol em diferentes latitudes.\n\n**O que facilita:** basta localizar o mínimo de cada curva.\n\n**O que dificulta:** identificar qual curva é de qual cidade e entender que, na zona tropical, o Sol fica a pino em dias diferentes do solstício.\n\n" + inep(112),
        "Faça um gnômon (lápis em pé numa cartolina) no pátio e registre a sombra ao meio-dia uma vez por semana ao longo do semestre.",
        "Em Macapá, o Marco Zero do Equador recebe visitantes nos equinócios, quando o Sol passa a pino e a sombra desaparece ao meio-dia.",
        recp("ass112", "qc112"),
        fontes(112)),
    "113": mc(
        "O **mármore** é formado principalmente de **carbonato de cálcio (CaCO₃)**. Peças expostas ao ar livre, sobretudo em **grandes cidades e zonas industriais**, perdem massa com o tempo.\n\nA pergunta: qual a causa dessa deterioração?",
        "Em cidades e zonas industriais, óxidos de enxofre e de nitrogênio (da queima de combustíveis) formam **chuva ácida**. O carbonato reage com o ácido e se dissolve, liberando CO₂:\n\nCaCO₃ + 2 H⁺ → Ca²⁺ + H₂O + CO₂\n\nA peça perde massa pouco a pouco. Resposta **E**.",
        {"A": "No CaCO₃, o cálcio já está oxidado (Ca²⁺); o O₂ do ar não o ataca como faz com o ferro.",
         "B": "O CaCO₃ só se decompõe em temperaturas muito altas (centenas de graus); a radiação solar não faz isso.",
         "C": "Ruídos não têm energia suficiente para desgastar a pedra de forma significativa.",
         "D": "A abrasão por partículas ocorre, mas é pequena e não explica a ligação com cidades e indústrias tão bem quanto a chuva ácida, que é a causa química principal."},
        "Carbonato + ácido → efervescência (CO₂). Que ácido cai sobre as estátuas nas cidades poluídas?",
        [rec("ass113", "correta", "Plataforma Assaad"), rec("ag_qui19ppl", "dica", "Projeto Agatha")],
        [cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Poluição atmosférica", "Chuva ácida e corrosão do mármore"),
         cl(QUI, "Água", "Ácidos, Bases, Sais e Óxidos: definição, classificação, propriedades, formulação e nomenclatura", "Reação de carbonato com ácido liberando CO₂")],
        "**Objetivo:** associar a deterioração do mármore à chuva ácida.\n\n**O que facilita:** a menção a grandes cidades e zonas industriais.\n\n**O que dificulta:** quase nada; o aluno precisa lembrar que carbonatos reagem com ácidos.\n\n" + inep(113),
        "Pingue vinagre num pedaço de giz de quadro (de carbonato) ou numa casca de ovo e observe a efervescência.",
        "Monumentos históricos, como as esculturas de Aleijadinho em Congonhas (MG), sofrem com a poluição e exigem restauração constante.",
        recp("ass113", "ag_qui19ppl", "poluicao_atm"),
        fontes(113)),
    "114": mc(
        "Bactérias **anaeróbicas** usam açúcares dos alimentos e fazem sua **oxidação parcial**, gerando **ácido lático**.\n\nA pergunta: que produto alimentício depende desse processo?",
        "O processo descrito é a **fermentação lática**. No **iogurte**, bactérias láticas (como *Lactobacillus* e *Streptococcus thermophilus*) transformam a lactose do leite em ácido lático; a acidez coagula as proteínas do leite e dá a textura e o sabor azedo. Resposta **C**.",
        {"A": "O pão cresce pela **fermentação alcoólica** de leveduras, que libera CO₂ (e etanol, que evapora no forno).",
         "B": "O vinho vem da **fermentação alcoólica** do suco de uva por leveduras.",
         "D": "O vinagre vem da **fermentação acética**: bactérias oxidam o etanol do vinho a ácido acético, com O₂ (processo aeróbico).",
         "E": "A cachaça vem da fermentação **alcoólica** do caldo de cana, seguida de destilação."},
        "Ácido **lático** → leite. Qual alimento é leite fermentado?",
        [rec("ass114", "correta", "Plataforma Assaad"), rec("blog_fermentacao", "dica", "Blog do Enem")],
        [cl(BIO, "Moléculas, células e tecidos", "Metabolismo energético: fotossíntese e respiração", "Fermentação lática na produção de iogurte"),
         cl(BIO, "Moléculas, células e tecidos", "Aplicações de biotecnologia na produção de alimentos, fármacos e componentes biológicos", "Biotecnologia tradicional com bactérias láticas")],
        "**Objetivo:** associar o tipo de fermentação ao alimento produzido.\n\n**O que facilita:** o termo \"ácido lático\" remete a leite.\n\n**O que dificulta:** separar fermentação lática, alcoólica e acética; o vinagre (D) atrai por ser ácido.\n\n" + inep(114),
        "Faça iogurte caseiro em sala: leite morno + uma colher de iogurte natural; meça o pH com papel indicador no início e no dia seguinte.",
        "Probióticos (bactérias láticas vivas) são um mercado crescente; a Anvisa exige comprovação para alegações de benefício à saúde nos rótulos.",
        recp("ass114", "blog_fermentacao", "fermentacao"),
        fontes(114)),
    "115": mc(
        "Experimento: meio copo de **leite** e **20 gotas de limão**, adicionadas lentamente.\n\nA pergunta: considerando o pH do limão, a composição do leite e o que os alunos observariam, que processo digestório está sendo simulado?",
        "- O suco de limão é **ácido** (pH ≈ 2), como o **suco gástrico** (com HCl).\n- O leite é rico em **proteínas** (principalmente caseína).\n- Ao adicionar o ácido, o leite **coalha**: as proteínas se desnaturam e precipitam, como acontece no estômago antes da ação da pepsina.\n\nO experimento simula a **ação do suco gástrico sobre as proteínas no estômago**. Resposta **E**.",
        {"A": "A bile emulsiona gorduras no duodeno e é **básica**, não ácida como o limão.",
         "B": "O suco pancreático atua no intestino, em meio **alcalino** (rico em bicarbonato).",
         "C": "A saliva tem pH quase neutro e atua sobre o amido, não sobre proteínas.",
         "D": "O suco entérico atua no intestino delgado, em meio alcalino; o experimento cria um meio ácido."},
        "Onde, no tubo digestório, o meio é **ácido** como o limão? E o que o leite tem em abundância?",
        [rec("ass115", "correta", "Plataforma Assaad"), rec("qc115", "D", "Qconcursos")],
        [cl(BIO, "Identidade dos seres vivos", "Embriologia, anatomia e fisiologia humana", "Digestão de proteínas no estômago (suco gástrico)"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Desnaturação de proteínas do leite pelo ácido")],
        "**Objetivo:** relacionar pH e tipo de nutriente para identificar a etapa digestiva simulada.\n\n**O que facilita:** limão = ácido = estômago.\n\n**O que dificulta:** o experimento só mostra a desnaturação (não há pepsina no limão); o aluno precisa aceitar a simulação como modelo.\n\n" + inep(115),
        "Faça o experimento em sala e compare com um copo de leite sem limão; depois discuta o que faltaria (a enzima pepsina) para a simulação ficar completa.",
        "Medicamentos que reduzem a acidez do estômago (como o omeprazol) são muito usados; seu uso prolongado sem orientação médica pode atrapalhar a digestão de proteínas.",
        recp("ass115", "qc115"),
        fontes(115)),
    "116": mc(
        "Na **calagem**, usa-se **calcário dolomítico** (CaCO₃ e MgCO₃) para reduzir a acidez do solo; ele também fornece cálcio e magnésio às plantas.\n\nA pergunta: por que esses compostos elevam o pH do solo?",
        "Os carbonatos são sais de **ácido fraco** (H₂CO₃) e base forte/moderada. Em água, o **ânion carbonato** sofre hidrólise e libera OH⁻:\n\nCO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻\n\nO OH⁻ neutraliza os H⁺ do solo e o pH sobe. Os cátions Ca²⁺ e Mg²⁺ praticamente não hidrolisam. Resposta **C**.",
        {"A": "CaCO₃ e MgCO₃ são **sais** (carbonatos), não óxidos. (A cal, CaO, seria um óxido.)",
         "B": "Ser \"fonte de oxigênio\" não tem relação com o pH; o oxigênio do carbonato não é liberado como O₂.",
         "D": "Substância anfótera reage como ácido e como base (ex.: Al(OH)₃); os carbonatos agem como base no solo.",
         "E": "Ca²⁺ e Mg²⁺ vêm de bases fortes/moderadas e quase não reagem com a água; se reagissem, tenderiam a **liberar H⁺**, baixando o pH."},
        "Sal de ácido fraco: quem se hidrolisa, o cátion ou o ânion? E o que essa hidrólise libera?",
        [rec("ass116", "correta", "Plataforma Assaad"), rec("prep_calagem", "dica", "Prepara Enem"), rec("ag_qui19ppl", "analise", "Projeto Agatha")],
        [cl(QUI, "Transformação Química e Equilíbrio", "Produto iônico da água, equilíbrio ácido-base e pH. Solubilidade dos sais e hidrólise", "Hidrólise do carbonato na calagem"),
         cl(QUI, "Relações da Química com as Tecnologias, a Sociedade e o Meio Ambiente", "Química na agricultura e na saúde", "Correção da acidez do solo com calcário dolomítico")],
        "**Objetivo:** explicar a basicidade de um sal pela hidrólise do ânion.\n\n**O que facilita:** o conceito de \"sal de ácido fraco\".\n\n**O que dificulta:** quem pensa que o cálcio é o responsável marca E; foi uma questão difícil. O comentário de estudante no Qconcursos sobre esta questão é confuso; prefira a explicação pela hidrólise do carbonato.\n\n" + inep(116),
        "Dissolva bicarbonato e carbonato de sódio (barrilha) em água e teste com indicador de repolho roxo; compare com sal de cozinha.",
        "Grande parte dos solos do Cerrado é ácida; a calagem foi decisiva para transformar a região num grande polo agrícola.",
        recp("ass116", "prep_calagem", "ag_qui19ppl"),
        fontes(116)),
    "117": mc(
        "O mangue tem três tipos de árvores (*Rhizophora mangle*, *Avicennia schaueriana* e *Laguncularia racemosa*). Uma característica morfológica comum está ligada à **pouca disponibilidade de oxigênio no solo**.\n\nA pergunta: que característica é essa?",
        "O solo do mangue é lodoso, encharcado e pobre em O₂. As árvores têm **raízes respiratórias** que crescem para cima, saindo da lama (geotropismo negativo), com poros (lenticelas) que fazem trocas gasosas com o ar: os **pneumatóforos**. Assim as raízes recebem O₂ mesmo enterradas em lama anóxica. Resposta **E**.",
        {"A": "As árvores do mangue têm frutos (o do mangue-vermelho germina ainda preso à planta); e frutos não resolvem a falta de O₂ no solo.",
         "B": "Plantas terrestres precisam de estômatos para trocas gasosas e transpiração; sua ausência não ajudaria.",
         "C": "Folhas largas não têm relação com o O₂ do solo; no mangue, as folhas costumam ser grossas e ter glândulas de sal.",
         "D": "Raízes-escoras (típicas de *Rhizophora*) dão **sustentação** no solo mole; além disso, não são comuns às três espécies."},
        "Qual estrutura leva o ar do lado de fora para as raízes enterradas na lama?",
        [rec("ass117", "correta", "Plataforma Assaad"), rec("qc117", "D", "Qconcursos"), rec("rhizophoraceae", "dica")],
        [cl(BIO, "Identidade dos seres vivos", "Funções vitais dos seres vivos e sua relação com a adaptação desses organismos a diferentes ambientes", "Pneumatóforos em plantas de mangue"),
         cl(BIO, "Ecologia e ciências ambientais", "Biomas brasileiros", "Manguezal: solo encharcado e pobre em oxigênio")],
        "**Objetivo:** associar uma adaptação morfológica à limitação ambiental do mangue.\n\n**O que facilita:** o texto aponta a falta de O₂ no solo.\n\n**O que dificulta:** confundir raízes-escoras (sustentação) com pneumatóforos (respiração); D é a principal armadilha.\n\n" + inep(117),
        "Mostre fotos de um manguezal na maré baixa, com os \"espetos\" dos pneumatóforos saindo da lama, e de raízes-escoras do mangue-vermelho; peça que a turma diga a função de cada uma.",
        "Os manguezais estocam muito carbono e protegem a costa; são Áreas de Preservação Permanente, mas ainda sofrem com aterros e carcinicultura.",
        recp("ass117", "qc117", "manguezal", "rhizophoraceae"),
        fontes(117)),
    "118": mc(
        "A figura mostra um ciclo com quatro etapas:\n1. Coleta e cultivo **in vitro** das células do paciente;\n2. **Transdução** com vetor (vírus) carregando o **gene terapêutico**;\n3. Seleção e expansão das células com o gene;\n4. **Reintrodução** das células modificadas no paciente.\n\nA pergunta: que processo é esse?",
        "Inserir um gene funcional em células de um paciente para tratar uma doença é **terapia gênica**. No caso mostrado, é a terapia gênica **ex vivo**: as células são modificadas fora do corpo (com um vírus usado como vetor) e depois devolvidas. Resposta **D**.",
        {"A": "Mutação é uma alteração espontânea ou induzida no DNA, não um procedimento planejado de inserir um gene terapêutico.",
         "B": "Clonagem produz cópias geneticamente idênticas; aqui as células são **modificadas** com um gene novo.",
         "C": "Crossing-over é a troca de trechos entre cromossomos homólogos na meiose, um processo natural.",
         "E": "\"Transformação genética\" é a captação de DNA por bactérias (ou o termo geral para criar transgênicos); o procedimento descrito, com finalidade de tratamento no paciente, é chamado de terapia gênica."},
        "Gene **terapêutico** + células devolvidas ao **paciente** = ?",
        [rec("ass118", "correta", "Plataforma Assaad")],
        [cl(BIO, "Moléculas, células e tecidos", "Noções sobre células-tronco, clonagem e tecnologia do DNA recombinante", "Terapia gênica ex vivo com vetor viral"),
         cl(BIO, "Moléculas, células e tecidos", "Aspectos éticos relacionados ao desenvolvimento biotecnológico", "Uso médico da engenharia genética")],
        "**Objetivo:** reconhecer as etapas da terapia gênica.\n\n**O que facilita:** a expressão \"gene terapêutico\" e a reintrodução no paciente.\n\n**O que dificulta:** E (transformação genética) também envolve inserir DNA, mas não é o nome do procedimento terapêutico.\n\n" + inep(118),
        "Peça que a turma pesquise um caso real de terapia gênica aprovada (por exemplo, para atrofia muscular espinhal) e monte um fluxograma como o da questão.",
        "Terapias gênicas já aprovadas no Brasil, como as para atrofia muscular espinhal, estão entre os medicamentos mais caros do mundo, o que gera debates sobre acesso pelo SUS.",
        recp("ass118", "crispr"),
        fontes(118)),
    "119": mc(
        "As **algas** são opção sustentável para biocombustível: estrutura simples, reprodução rápida, absorção de CO₂. Não têm tecidos diferenciados, mas, como os vegetais, **possuem parede celular**.\n\nA pergunta: que enzima é necessária para obter biocombustível de algas e vegetais?",
        "A parede celular de vegetais e da maioria das algas é feita de **celulose**. Para liberar os açúcares (que serão fermentados a etanol) ou o conteúdo celular, é preciso quebrar essa parede com a enzima **celulase**, que hidrolisa a celulose em glicose. Resposta **C**.",
        {"A": "Amilase quebra **amido** (reserva), não a parede celular.",
         "B": "Maltase quebra a **maltose** (dissacarídeo) em glicose; age depois da amilase, não na parede.",
         "D": "Fosfatase remove grupos fosfato de moléculas; não atua sobre polissacarídeos estruturais.",
         "E": "Quitinase quebra **quitina**, presente na parede de fungos e no exoesqueleto de artrópodes, não em algas e plantas."},
        "Do que é feita a parede celular de plantas e algas?",
        [rec("ass119", "correta", "Plataforma Assaad"), rec("ag119", "E", "Projeto Agatha")],
        [cl(BIO, "Moléculas, células e tecidos", "Aspectos bioquímicos das estruturas celulares", "Celulose da parede celular e a enzima celulase"),
         cl(QUI, "Energias Químicas no Cotidiano", "Biocombustíveis", "Biocombustíveis de algas e etanol de segunda geração")],
        "**Objetivo:** relacionar a composição da parede celular à enzima que a degrada.\n\n**O que facilita:** o texto destaca a parede celular.\n\n**O que dificulta:** lembrar que quitina é de fungos (E) e que amido é reserva, não estrutura (A).\n\n" + inep(119),
        "Compare papel (celulose) e farinha (amido) com lugol: só o amido fica azul-escuro. Discuta por que são polissacarídeos diferentes e exigem enzimas diferentes.",
        "O etanol de segunda geração, feito do bagaço e da palha da cana com celulases, já é produzido em escala industrial no Brasil.",
        recp("ass119", "ag119", "etanol_br"),
        fontes(119, "https://projetoagathaedu.com.br/resolucao-biologia/enzimas/08-enem-ppl-2019-as-algas-sao-uma-opcao-sustentavel-na-producao-de-biocombustivel-pois-possuem-estrutura-simples-e-se.php")),
    "120": mc(
        "Em 2014, uma **crise hídrica** em São Paulo afetou também o setor energético (as hidrelétricas dependem de água), agravada pelo uso de ar-condicionado e ventiladores. Buscam-se **fontes alternativas renováveis** e de **menor impacto ambiental**.\n\nA pergunta: qual fonte atende a isso? (A) urânio enriquecido; (B) carvão mineral; (C) gás natural; (D) óleo diesel; (E) biomassa.",
        "Das opções, só a **biomassa** (bagaço de cana, lenha de reflorestamento, resíduos agrícolas) é **renovável**: as plantas se regeneram e o CO₂ liberado na queima foi retirado do ar durante o crescimento. Ela também não depende de chuva nos reservatórios. Resposta **E**.",
        {"A": "O urânio é um recurso mineral **não renovável**, e a energia nuclear gera lixo radioativo.",
         "B": "Carvão mineral é **combustível fóssil**, não renovável e muito poluente.",
         "C": "Gás natural é **fóssil**; polui menos que carvão e diesel, mas não é renovável.",
         "D": "Óleo diesel vem do petróleo, **fóssil**, e emite muito CO₂ e material particulado."},
        "Quatro das opções vêm de **minas ou poços**. Qual vem de **plantas** que crescem de novo?",
        [rec("ass120", "correta", "Plataforma Assaad")],
        [cl(QUI, "Energias Químicas no Cotidiano", "Biomassa", "Biomassa como fonte renovável na matriz elétrica"),
         cl(FIS, "Energia, trabalho e potência", "Conceituação de trabalho, energia e potência", "Fontes renováveis e não renováveis de energia")],
        "**Objetivo:** distinguir fontes renováveis de não renováveis.\n\n**O que facilita:** é a única opção renovável.\n\n**O que dificulta:** quase nada; o gás natural (C) pode atrair por ser \"mais limpo\" que outros fósseis.\n\n" + inep(120),
        "Peça que a turma consulte a matriz elétrica brasileira do ano mais recente e calcule a fatia da biomassa e das demais renováveis.",
        "A bioeletricidade do bagaço de cana gera energia justamente na estação seca, quando os reservatórios das hidrelétricas estão mais baixos.",
        recp("ass120", "cana", "etanol_br"),
        fontes(120)),
}

salvar(PROVA, F)
