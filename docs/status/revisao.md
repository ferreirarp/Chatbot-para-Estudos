# Situação: sessão revisao

- 13/12/2026: **Atenção, todas as sessões:** os lotes `scripts/fichas_enem/r20*_lote*.py` de
  2019-2026 NÃO reproduzem mais o JSON atual. As revisões antigas (distratores, links,
  análises) foram gravadas direto em `data/enem/comentarios/*.json`. Rodar um lote antigo de
  novo desfaz essas correções em ~500 fichas (provas afetadas: 2019 reg D1; 2021 rea D2, reg D2;
  2022, 2023 e 2024 quase todas; 2025 todas; 2026 D1 e D2). Não rode lote antigo inteiro.
- 13/12/2026: **Regra 10** aplicada por complemento, não por edição dos lotes:
  `scripts/fichas_enem/regra10/<prova>.json` + `python3 scripts/fichas_enem/regra10.py aplicar`.
  O `salvar()` de `fichas_enem/base.py` e de `fichas_banco200/base.py` também aplica, então o
  argumento sobrevive se um lote for rodado de novo. Verificar: `regra10.py checar [prova]`
  (mesmo critério do aviso de `comentarios.py`, mais "código citado sem frase própria").
  Ponto de partida: 3 891 fichas a ajustar; sem habilidade do INEP (regra não se aplica):
  2016 3ª aplicação (185), 2026 (185), 2021 regular D2 Q138 (anulada).
- 13/12/2026: em andamento: 2025 (6 provas) e 2024 (4 provas).
- 14/12/2026: **Para a sessão 7 — nível de dificuldade é relativo e desalinha as fichas.**
  `gerar_banco.py` (linhas 43-78) divide a faixa de notas da área em 7 níveis; a faixa muda
  quando entra prova nova. Teste (sem commit): com 2011-2015 no banco, ~480 questões antigas
  mudam de nível (2024: 63; 2025: 84; 2016-2023: 28 a 62 por ano), e o texto "Dados do INEP"
  das fichas passa a contradizer a página. Sugestão: faixas fixas de nota (ex.: cortes a cada
  100 pontos) ou a ficha citar só a nota. Até decidir, a revisão não alinha nível à mão: o
  alinhamento será feito por script (`regra10.py checar` lista as divergências) quando o banco
  estabilizar. O teste também deu 446 avisos "dificuldade sem calibração", inclusive em
  2019 regular D2 Q177-180 — conferir se é esperado.
- 14/12/2026: regra 10 concluída em 2024 e 2025 (10 provas, 0 avisos). Em andamento:
  2016 regular D1/D2 e 2023 (4 provas). Depois: 2022, 2017-2021 e banco de 200.
- 14/12/2026: **2024: revisado e publicado. 2025: revisado e publicado** (regra 10; página
  versão 68, enviados só os 10 `comentarios/*.js`; banco e pacotes não mudaram, por isso
  `gerar_banco.py` não foi rodado — rodá-lo agora puxaria 2011-2015, ainda não corrigidos).
- 14/12/2026: 2016 regular D1: regra 10 concluída. Para a sessão 2/3: Q79 com resolução
  externa que aponta C (gabarito B; a ficha já registra).
- 14/12/2026: **2016 (regular): revisado e publicado** (regra 10 nas 185 fichas, com os links da
  sessão 3; página versão 69). 3ª aplicação 2016: sem habilidade do INEP, regra não se aplica.
  Relatos (as fichas já registram): D2 Q160 e Q172 dependem das aproximações dadas (log, √3).
- 14/12/2026: 2023 regular D2 e reaplicação D2: regra 10 concluída. Relatos para a sessão 2:
  2023 rea D2 Q179 fração quebrada no banco ("A/A¹ 2"); Q172 rótulos de data do gráfico soltos;
  Q125/Q157/Q180 alternativas só em figura. Q113 (tritanomalia) a ficha cita literatura contra
  o gabarito D, não conferida. 2023 reg D2 Q95: resolução do Objetivo defende E (gabarito B).
- 14/12/2026: **2023: revisado e publicado** (regra 10 nas 4 provas, 370 fichas; página
  versão 70, só os 4 `comentarios/*.js`). Relatos (as fichas já registram; nada corrigido):
  reg D1 Q26 gabarito C contestado (B); Q37 o Poliedro dá D (oficial C); Q18 a referência
  data "Alegria, alegria" de 1990 (é de 1967). Rea D1 Q81: o "Objetivo" repetia a H23 com
  código H12 (corrigido pela troca da regra 10). Habilidade com pouca ligação ao enunciado
  (o argumento diz isso): reg D1 6, 35, 41, 42, 53, 79, 86; rea D1 41, 48, 66, 87.
- 14/12/2026: 2022 regular D1, reaplicação D1 e D2: regra 10 concluída (falta regular D2).
  Para a sessão 2: reg D1 Q33 fim do enunciado repetido no banco; rea D1 1-inglês texto das
  alternativas B, C, D deslocado; rea D1 Q39 enunciado cita "texto" e o banco só tem imagem.
  Rea D2: Q130 sem nível no "Dados do INEP"; Q137 o gabarito supõe erro fixo de +8% da balança.
- 14/12/2026: **2022: revisado e publicado** (regra 10 nas 4 provas, 370 fichas; página
  versão 71). Reg D2: 7 paráfrases de habilidade corrigidas (101, 155, 159, 171, 153, 97, 108
  citavam o texto de outra H). Para a sessão 2: reg D2 Q157 (anulada) nenhuma alternativa bate
  com a função; Q143, Q156, Q160 sem resolução publicada (revisar com a figura).
  Para a sessão 7: as divergências de nível do `checar` subiram (ex.: 2022 reg D2 de 27 para
  63) depois que o banco foi regenerado com 2015 (commit 6790118) — efeito do nível relativo.
- 14/12/2026: 2021 regular D1: regra 10 concluída. Relatos: Q13 banco dá Impossível com nota
  962 (conferir); Q25 e Q38 Descomplica diverge do gabarito oficial (fichas seguem o oficial).
- 14/12/2026: **2021: revisado e publicado** (regra 10 nas 4 provas, 369 fichas; reg D2 Q138
  anulada e sem habilidade, regra não se aplica; página versão 72). 12 paráfrases de
  habilidade corrigidas (reg D2: 107, 108, 112, 139, 140, 145, 146, 155; rea D2: 91, 98, 143,
  152). Para a sessão 2: reg D2 Q179 alternativa E corrompida no banco ("_2_1_!_ 7!14!").
  Nível destoando da nota (sessão 7): reg D2 Q140 "Fácil" com nota 704; Q145 "Mediana" com 821.
- 14/12/2026: **2020: revisado e publicado** (regra 10 nas 4 provas, 370 fichas; página
  versão 73). Correções pelo complemento: reg D2 Q135/Q157 (anuladas) diziam "sem habilidade"
  mas o banco tem H13/H28; rea D2 Q142 dizia "C é o preço final" (C é o custo; trocado);
  6 paráfrases de habilidade (reg D2 132, 167, 170; rea D2 147, 151, 153). Para a sessão 2:
  reg D2 Q117 resolução publicada traz a alternativa D com outro texto (conferir no PDF).
  Rea D1 Q78: gabarito E depende de conhecimento externo ao texto (o argumento diz isso).
- 14/12/2026: **2019: revisado e publicado** (regra 10 nas 4 provas, 370 fichas; página
  versão 74). Rea D2 Q170: nota de bastidor ("o limite de buscas desta sessão acabou")
  retirada pelo complemento. Relatos (fichas já registram): reg D1 Q42 Agatha Edu aponta C
  (gabarito D); Q80 resolução cita fatos fora do texto; rea D1 Q25/Q43 resoluções externas
  divergem; rea D2 Q140 Assaad aponta E (oficial D). Para a sessão 2: reg D2 Q136-Q180 sem
  nível no banco; reg D2 Q170 dose "500 mg/kg" conferir no PDF.
- 14/12/2026: **2018: revisado e publicado** (regra 10 nas 4 provas, 370 fichas; página
  versão 74). Relatos: reg D1 Q51 argumento ontológico atribuído a Tomás (conferir); Q15
  Descomplica aponta C; rea D1 Q51 o enunciado diz "Pernault"/séc. XVIII (Perrault, 1674);
  rea D2 Q113 o caso real BRAF-KIAA1549 é duplicação em tandem (gabarito diz translocação).
  Para a sessão 7: o `checar` lê "fácil" dentro de "muito fácil" (falso aviso de nível em
  2018 rea D1 2-espanhol); alinhamento de nível segue pendente de script.
- 14/12/2026: **2017: revisado e publicado** (regra 10 nas 4 provas, 370 fichas; página
  versão 75). Na mesma versão: notas de bastidor ("limite de buscas da sessão", "nesta
  sessão") retiradas por trocas nos complementos de 2019 reg D2 (41), 2018 reg D2, 2024 reg
  D1, 2017 reg D2 e 2017 rea D1; nenhuma sobra nas fichas. Relatos (fichas já registram):
  reg D2 Q137 o gabarito 16 depende da aproximação log 1,013 ≈ 0,005 (exato: n ≥ 13,7);
  Q160 o 972 depende da leitura de "todas as cores"; rea D2 Q166 enunciado ambíguo (só o
  mercado A dá 1,5 L); rea D2 Q146 um recurso cita "Opção C" do Descomplica (gabarito D);
  rea D1 Q49 "desde 1870" (livro de Hobsbawm: 1780). Para a sessão 2: 2017 reg D1 Q46-90 e
  2017 rea D1/D2 sem dificuldade no banco.
- 14/12/2026: **Banco de 200 (proprio_biologia): revisado e publicado** (200 fichas, com a
  habilidade indicada no banco autoral; página versão 76). Q49: a análise chamava de
  "experimento com controle" uma comparação observacional (trocado). Relatos: Q129 a dica
  cita "Capítulo 24" de um livro que a ficha não nomeia; Q168 a dica supõe "2ª série";
  habilidade pouco ligada em Q24, Q32, Q39 e Q140 (H23, de Física).
- 14/12/2026: **Regra 10 concluída em todas as fichas.** `regra10.py checar`: 3 899 ok,
  0 sem código, 0 sem argumento; 371 sem habilidade no banco (2016 reaplicação, 2026, 2021
  reg D2 Q138), onde a regra não se aplica. Para a sessão 7: os avisos da regra 10 zeraram;
  ficam só as divergências de nível do "Dados do INEP" (efeito do nível relativo depois do
  banco com 2015), a alinhar por script ou por decisão sua. Também: o `checar` acusa
  "fácil" dentro de "muito fácil"/"para não zerar" (falso aviso).
- Pendências antigas para a sessão 2 (2024/2025, ainda não lançadas): 2025 rea D2 Q117
  "1 g/mol" e Q170 unidades a conferir; Q92 tabela; alternativas E coladas à referência;
  enunciados cortados em 2024 reg D2.
- 14/12/2026: **Decisão (14/12/2026): o nível de dificuldade é calculado no final.**
  1) Ninguém recalcula nem corrige o nível das fichas até entrarem os anos que faltam
     (2014, 2011, 2010 e 2009). As outras partes das fichas seguem normalmente.
  2) Com o banco completo, `calibrar()` (`scripts/gerar_banco.py`) roda uma vez e os cortes
     das 7 faixas são gravados num arquivo fixo do repositório. Daí em diante `nivel()` usa
     esses cortes fixos e não recalcula a régua, nem para anos novos.
  3) Só então o parágrafo de nível das fichas ("Dados do INEP") é gerado, uma vez.
  (registro em `docs/plano.md`, seção 4).
- Antes do /clear (registro do que estava só na memória da sessão):
  - Regra 10 ainda falta em 371 fichas sem habilidade do INEP (2016 reaplicação D1/D2,
    2026 D1/D2, 2021 reg D2 Q138). Aplicar quando a habilidade existir no banco.
  - Como aplicar: prompts reutilizáveis em `docs/status/revisao_prompts/` (`prompt_padrao.txt`
    para uma prova; `prompt_banco200.txt` para o banco próprio, dividido em partes de 50 e
    juntado num único `scripts/fichas_enem/regra10/<prova>.json`). Depois: `regra10.py aplicar`,
    `regra10.py checar`, `scripts/comentarios.py`, commit por prova, publicar só os .js mudados.
  - O scratchpad não guarda mais nada único: as parciais do banco de 200 já estão no complemento.
- 18/12/2026: **Nova ordem (dona):** antes das fichas não publicadas (2011-2015), refazer a
  revisão das fichas já publicadas (2016-2026 e banco de 200; 4 270 fichas, 3 899 com
  habilidade). Nada vai para a página sem revisão completa e o sim da dona (CLAUDE.md).
  Escopo da nova revisão: aguardando a escolha da dona.
- 18/12/2026: **Escopo escolhido (dona): opção A**, script em todas as fichas publicadas, depois
  leitura das apontadas e uma amostra por prova.
  - Etapa 1 feita: `scripts/fichas_enem/auditar_habilidade.py` (só lê; relatório em
    `docs/status/revisao_auditoria/habilidade.md`). Confere código do banco x "Dados do INEP",
    outro Hn citado, paráfrase parecida com outra H da área, e se o argumento usa palavras
    do enunciado. 3 899 fichas com habilidade: 26 apontadas, todas lidas.
  - 5 defeitos reais corrigidos por complemento (`regra10/<prova>.json`, "trocar"):
    2020 rea D1 Q62 (paráfrase da H29 era de outra H); 2021 rea D1 Q6 e Q7 (paráfrase da
    H30 era a da H28); 2021 rea D2 Q115 (argumento da H10 inventava "origem de substâncias";
    agora diz que a ligação é fraca); 2025 reg D2 Q94 ("Dados do INEP" sem código, agora H5).
  - 21 falsos alarmes que ficam no relatório (não reler): 20 "ligacao" de MT/física cujo
    argumento usa números e fórmulas do enunciado (o script só conta palavras) e 2020 rea D2
    Q177 "H4", que é nome de hotel.
  - **Não publicado** (regra da dona). Os 4 `comentarios/*.js` mudados esperam o sim dela.
  - Falta: etapa 2, amostra lida por prova (41 provas + banco de 200), conferindo se o
    argumento descreve de fato o que a questão exige. Começar por 2016 regular D1.
- 18/12/2026: **Acréscimo (dona):** depois das fichas de questões, esta sessão revisa também os
  comentários das redações (`data/redacao/comentarios/`), começando pelos já publicados; a
  sessão redação não revisa o próprio trabalho. Problemas de front/back vão para
  `docs/status/problemas-front-back.md` (sem consertar). Já registrados lá os defeitos de banco
  relatados nas revisões de 14/12 e o falso aviso de nível do `regra10.py checar`.
  Ordem desta sessão: (1) etapa 2 das fichas publicadas (amostra por prova), (2) redações
  publicadas, (3) fichas e redações não publicadas.
- 18/12/2026: **Etapa 2 feita** (amostra lida): `scripts/fichas_enem/amostra_habilidade.py`
  (sorteio fixo, 3 por prova, 6 do banco de 200); resultado em
  `docs/status/revisao_auditoria/amostra.md`: 126 fichas, todas ok. **Revisão da habilidade nas
  fichas publicadas concluída** (etapa 1: 5 corrigidas; etapa 2: 0). Próximo: comentários das
  redações publicadas (`data/redacao/comentarios/`).
- 18/12/2026, **antes do /clear (resumo para a próxima sessão revisão):**
  - Feito hoje: revisão da habilidade nas 4 270 fichas publicadas (opção A da dona). Etapa 1
    (script em todas): 5 corrigidas. Etapa 2 (amostra lida de 126): 0 corrigidas. Nada publicado.
    As 4 provas mudadas (2020 rea D1, 2021 rea D1, 2021 rea D2, 2025 reg D2: `.json` e `.js`)
    esperam a revisão completa e o sim da dona para ir à página.
  - **Próximo passo:** revisar os comentários das redações já publicadas
    (`data/redacao/comentarios/`, regras em `docs/redacao.md`); a dona ainda não deu o "pode
    começar" (pergunta feita no chat, sem resposta). Depois: fichas e redações não publicadas
    (2011-2015), quando a área fichas/redação as entregar.
  - Ferramentas desta área: `scripts/fichas_enem/auditar_habilidade.py` (auditoria só de
    leitura; relatório em `docs/status/revisao_auditoria/habilidade.md`, hoje com 21 falsos
    alarmes já conferidos) e `scripts/fichas_enem/amostra_habilidade.py` (`listar` /
    `mostrar <ano>`; sorteio fixo). Correções sempre por `regra10/<prova>.json` ("trocar") +
    `regra10.py aplicar` + `scripts/comentarios.py` (deve dar 0 erro).
  - Para rodar nas fichas de 2011-2015: `auditar_habilidade.py 2015_regular_D1_CD1 ...`
    (com nomes de prova ele não filtra por ano) e ajustar `amostra_habilidade.py`, que hoje
    sorteia só provas de 2016 em diante.
  - Sugestão (não feita): o teste "ligacao" do auditor ignora números e fórmulas, por isso
    deu 20 falsos alarmes em MT/física; contar também números do enunciado reduziria isso.
  - Problemas de back achados ficam em `docs/status/problemas-front-back.md` (3 itens da revisão).
- 18/12/2026: **Comentários das redações revisados (24, de 2015 a 2026).** Nenhum estava publicado: a
  página ainda não tem tela de redação (`questoes.html` não carrega `redacao.js`). Método:
  (1) `scripts/fichas_enem/auditar_redacao.py` (só lê; relatório em
  `docs/status/revisao_auditoria/redacao.md`; hoje 0 apontamentos) confere campos, palavras-chave
  x tema, fonte e link dos repertórios, os 5 elementos marcados da intervenção e recados internos;
  `--links` testa os links, mas a rede desta sessão bloqueia planalto, ibge, senado etc. (erro de
  conexão ali não é link quebrado; links **não testados**). (2) Leitura dos 24 contra o tema.
  (3) Fatos duvidosos conferidos por WebSearch.
  - 5 correções (direto no JSON + `scripts/redacao/empacotar.py`): 2023 rea, ADPF 976 dizia que o
    STF "por unanimidade reconheceu o estado de coisas inconstitucional" (não confirmado; agora só o
    que a fonte diz: referendo, plano da União, proibição do recolhimento de pertences);
    2017 rea, dado da ISAPS sem ano (agora "dados de 2024"); 2015 rea, nota do professor sobre a
    Lei do Piso ficou precisa (Lei 15.437/2026, nova fórmula de reajuste); 2025 reg, intervenção
    com "(ação e meio)" juntos (separados); 2025 rea, "Cuide de" → "Cuidado com".
  - Confirmados por busca: Lei 15.224/2025 revogou a 14.016 (2016 rea); sequenciamento coordenado
    por Sacchi e Jaqueline Goes (2021 rea, Agência FAPESP 02/03/2020).
  - Não conferidos (sem fonte acessível daqui; plausíveis): Ancine "8% dos municípios com cinema"
    (2019 reg); IBGE sub-registro 2,59%/2,06% (2021 reg); resgatados em café (214) e cebola (194)
    em 2024 (2025 Belém). Nenhum link testado.
  - `revisado` segue `false`: o campo é da professora. **Nada publicado.**
  - Próximo: fichas e redações não publicadas (2011-2015 e comentários de 2014 para trás), quando a
    sessão de fichas entregar. Até lá esta sessão não tem trabalho pendente.
- 18/12/2026: **2015 2º dia revisado (Linguagens e Matemática; regular CD7 e reaplicação CD13, 190 fichas).**
  Nada corrigido, nada publicado.
  - Habilidade: `auditar_habilidade.py 2015_regular_D2_CD7` deu 4 apontamentos "ligacao" (Q121, Q154,
    Q162, Q178), todos falsos alarmes (argumento cita dados do enunciado; as 3 de MT usam números).
    Contas de Q154 e Q162 refeitas: conferem. Atenção: o script grava por cima de
    `revisao_auditoria/habilidade.md`; restaurado o relatório das publicadas com `git checkout`.
    A reaplicação 2015 não tem habilidade do INEP no banco (regra 10 não se aplica, como 2016 rea).
  - Amostra lida (sorteio `random.Random(2015)`, 10 questões de Linguagens por prova, Q91-135;
    MT já tinha revisão independente da sessão fichas): reg 93-esp, 93-ing, 96, 97, 99, 102, 104,
    105, 108, 132; rea as mesmas posições. 20 de 20 ok (gabarito, distratores, dica).
    Observação sem correção: rea Q97 distrator C diz que a influência estrangeira não aparece no
    Texto II; vale para o trecho (o romance de Hatoum tem imigrantes, mas o fragmento não diz).
  - `scripts/comentarios.py`: 4 460 fichas, 0 erro.
  - Próximo: 2015 1º dia (CH e CN), quando a sessão fichas entregar; e os 13 comentários de
    redação 2007-2014, quando escritos.
- 19/12/2026: **2015 1º dia revisado (CH e CN; regular CD1 e 2ª aplicação CD9, 180 fichas).**
  Nada corrigido, nada publicado. **Com isso, 2015 inteiro está revisado** (4 provas, 370 fichas);
  falta só o sim da dona para publicar.
  - Habilidade: `auditar_habilidade.py 2015_regular_D1_CD1`: 90 com habilidade, 0 apontadas
    (relatório das publicadas restaurado com `git checkout` depois). 2ª aplicação: sem habilidade
    do INEP no banco (regra 10 não se aplica).
  - Amostra lida (`random.Random(2015)`: 8 de CH e 2 de CN por prova; CN já tinha contas
    refeitas pela sessão fichas): reg 5, 6, 11, 13, 14, 17, 33, 39, 54, 84; rea as mesmas
    posições + Q24 (pedido da sessão fichas). 21 de 21 ok. Rea Q11: valores da tabela conferidos
    na imagem (70 827 em 1849; 1 234 em 1852).
  - Rea Q24 (classificação): Geografia "Formas de organização social... ação do Estado" e História
    em segundo. O tema (código de posturas, disciplina do tempo urbano nos anos 1930-40) cabe nos
    dois; mantida. Não é erro.
  - `scripts/comentarios.py`: 0 erro.
  - Próximo: os 13 comentários de redação 2007-2014, quando a sessão fichas escrever.
- 19/12/2026 · pedido da back: a matriz de habilidades mudou de lugar: `data/enem/matriz_referencia.json` →
  `data/matrizes/enem2009.json`, com as habilidades dentro de `"areas"`. `scripts/fichas_enem/auditar_habilidade.py`
  (linha 29) ainda lê o caminho antigo e para com erro. Conserto: ler `data/matrizes/enem2009.json` e usar `["areas"]`.
  Com outras matrizes (1998-2008, autorais), usar `habilidade.matriz` da questão no banco para escolher o arquivo.
- 19/12/2026 (pedido da área download): **habilidade da matriz antiga com erro no próprio relatório do Inep**, para decidir lendo a questão e a descrição da habilidade (lista em `docs/status/listas/habilidades_1998_2008.json`, chave "duvidosos"). Só quando 1998-2008 forem importados.
  - 2001: uma destas H8 deve ser H16: Q7, Q13, Q17, Q47.
  - 2002: uma destas H2 deve ser H3: Q3, Q12, Q13, Q61.
  - 2004: Q22 sem número; ela é H5 ou H16, e uma destas H18 é a outra: Q21, Q23, Q24, Q49.
  - 2000: uma destas H18 deve ser H19: Q17, Q29, Q31, Q33.
- 19/12/2026: **`auditar_habilidade.py` consertado** (pedido da back): lê `data/matrizes/enem2009.json` ["areas"]
  (conteúdo idêntico à matriz antiga, conferido). Mesmo resultado de antes em 2015 reg D1 (0 apontadas). Fica
  pendente escolher a matriz pela `habilidade.matriz` da questão quando entrarem 1998-2008 e as autorais.
- 19/12/2026: **Comentários de redação 2007-2014 revisados (13).** Sem erro de conteúdo; nada editado; nada
  publicado. Método igual ao de 2015-2026: `auditar_redacao.py` + leitura de cada um contra a proposta (2008:
  conferido com o texto inteiro da proposta: 3 ações, "possibilidades e limitações", "sem ferir os direitos
  humanos"; o comentário avisa que o tema é resumo nosso). Fatos dos repertórios conferidos pelo conhecimento geral
  (datas e artigos de leis); não houve afirmação duvidosa que pedisse busca. Links não testados (rede bloqueada).
  - Auditor: 12 "palavra-chave fora do tema". 7 interpretativas viraram pedido no status de fichas (ajuste no
    script dela, `redacao_2007_2014.py`, para a correção não ser desfeita); 2008 e "criança" mantidas.
  - Minhas 5 correções de 18/12 (2015-2026) continuam no JSON (conferido).
  - Próximo: comentários de 2003-2006 quando escritos; 1998-2008 (questões) quando importados.
- 19/12/2026: **Comentários de redação 2002-2006 revisados (5).** Sem erro de fato; nada editado; nada publicado.
  Leitura contra a proposta; números e citações dos textos motivadores conferidos nos arquivos das propostas
  (2003: R$ 102 bi = 5× MEC; 2005: 5,438 milhões, Nordeste 42,2%; 2006: Scliar "entrei na universidade";
  2004: art. 5º IX e X). Leis citadas conferidas pelo conhecimento geral. Links não testados.
  - 2 ajustes pedidos no status de fichas (script dela): 2003 "a expressão ‘regras desse jogo’ vem do texto 3"
    (o texto 3 só fala em "jogo"); 2005 palavra-chave "direitos" (interpretativa).
  - Próximo: comentário de 2001 (e 1998-2000) quando escritos.
- 19/12/2026: **Comentário de redação 2001 revisado.** Sem erro; nenhum ajuste; nada publicado. Proposta, os 5 textos
  motivadores (tirinha do sabiá, Greenpeace, WWF/Gandhi, chefe Seattle, carta sobre Bush), CF arts. 225 e 170, VI e
  Lei 6.938/1981 art. 4º, I conferidos; palavras-chave todas do tema. Comentários revisados: 2001-2026 (43).
  Próximo: 1998-2000 quando escritos.
- 19/12/2026 · **pedido da sessão de fichas:** comentários de redação de **1998, 1999 e 2000** escritos e prontos para revisar
  (`data/redacao/comentarios/`, script `scripts/fichas_enem/redacao_1998_2006.py`). 2000 teve "criança e adolescente" trocado
  por "criança" e "adolescente" nas palavras-chave. `auditar_redacao.py`: os três "ok". Nada publicado.
