# Histórico do banco de questões ENEM

O que já foi feito, ano a ano, com os detalhes técnicos de cada importação (caminhos de
download, perfis de página, correções, microdados, fichas). Cópia integral do `docs/plano.md`
até 18/12/2026, quando o plano passou a ter só decisões e pendências. Acrescente aqui o
"feito" de cada etapa nova; consulte quando for repetir algo parecido (ex.: importar um ano).

---


## 1. Exportação em documento: formatação e cabeçalho
Feito: exportar a prova montada, ou o resultado da busca (até 300 questões),
em Word (.docx gerado no navegador), PDF (pela janela de impressão), HTML e
texto (.txt). As opções de conteúdo (origem, cartão-resposta, gabarito)
valem para todos os formatos.

Feito (03/12/2026): painel “Cabeçalho e formatação” na montagem da prova.
- Cabeçalho: escola, logotipo (reduzido a até 360 px), disciplina, professor(a), campo “Nota” opcional, instruções (uma por linha) e número das páginas no rodapé. Escola, disciplina, professor(a) e logotipo ficam guardados no navegador (`banco-enem-cabecalho`) para as próximas provas; o resto fica com cada prova.
- Formatação: fonte com ou sem serifa, tamanho 10/11/12/14, espaço entre linhas, margens (1; 1,5; 2,5 cm) e tamanho das imagens (75/100/125%).
- Word: 2 colunas nas questões (cabeçalho, cartão e gabarito em 1 coluna, por seções contínuas), estilos padrão com fonte e tamanho, rodapé “Página X de Y”. Testado convertendo no LibreOffice; não testado no Microsoft Word.

Feito (10/12/2026): modelo da escola (Prova Bimestral de Biologia) como formato padrão da prova, no Word e na página: folha A4 com as margens do modelo (0,5/0,52/1/0,75 cm), figura do cabeçalho enviada pela professora (guardada só no navegador, porque tem dados da escola e o repositório é público), título "TIPO DE AVALIAÇÃO – SÉRIE" e orientações editáveis (rótulo antes de ":" em negrito, __sublinhado__), corpo em Arial 9 com 2 colunas e linha divisória, "QUESTÃO n –" no começo do texto e alternativas "A)". Saíram do painel: escola, disciplina, professor(a), logotipo, campo Nota e margens.

Feito (07/12/2026): botão “Baixar prova” (arquivo HTML com as imagens dentro, que não imprime sozinho; tem um botão “Imprimir ou salvar em PDF” no topo, que some na impressão). Imprimir e PDF, dentro do claude.ai, baixam esse mesmo arquivo.

A fazer:
- Modelos prontos (ex.: “simulado”, “lista de exercícios”), se fizerem falta no uso.
- Alternativas em linha (quando curtas) e outra numeração das questões: não feitos.
- No PDF pela janela de impressão, o número das páginas depende do navegador (Chrome e Edge recentes mostram; Firefox não).
- Avaliar PDF gerado direto, sem a janela de impressão. Exige uma
  biblioteca externa; hoje o container não alcança os servidores de
  bibliotecas, então não há como testar daqui.

## 2. Comentários das questões (feedback padrão)
Feito (07/12/2026): fichas para todas as questões de 2025 e 2026 (8 provas,
1023 fichas ao todo no repositório, validador sem erros), escritas por 8
sessões em paralelo seguindo `docs/comentarios_enem.md`.

- **Revisão humana:** todas estão `revisado: false`. Prioridade para revisar:
  2025 reaplicação 2º dia (54 fichas sem resolução publicada para conferir) e
  2025 Belém (poucas resoluções publicadas).
- Feito (07/12/2026): 2023 e 2024 (740 fichas; 1763 no total). Revisão por
  amostra (72 fichas: 3 erros), links e fatos de atualidades conferidos por
  busca (7 corrigidos), e revisão em Python de todos os distratores com
  números das 4 provas do 2º dia de 2023/2024 (~950 textos, ~44 corrigidos,
  nenhum gabarito divergente).
- **A fazer:** a taxonomia não tem tópico para "sistemas lineares" nem
  "sensoriamento remoto" (as sessões usaram o mais próximo).
- **Custo real:** o limite de 5 h de uso acabou duas vezes com 8 sessões em
  paralelo; os créditos diários do Firecrawl acabaram no 2º lote, e o resto
  foi feito com WebSearch.

## 3. Classificação definitiva
Feito (07/12/2026): todas as questões do ENEM no banco têm classificação
vinda da ficha (nenhuma provisória). Texto antigo:
A classificação atual veio dos rótulos antigos e é provisória: tópico
aproximado, sem subtópico. A definitiva chega com a ficha de comentários de
cada questão (item 2). Se os comentários forem adiados por muito tempo, dá
para fazer só a classificação, prova por prova, mais barata.

## 4. Anos anteriores (2022 para trás)
Um ano de cada vez, descendo. Verificar antes: leiaute dos cadernos de cada
ano e se os microdados trazem `ITENS_PROVA` no mesmo formato.

Feito (07/12/2026): **2022** (regular e reaplicação, dias 1 e 2, caderno
azul; 370 questões, 380 fichas). Página versão 51.
- Leiaute igual ao de 2023, mas o caderno do 1º dia não tem a linha entre as
  colunas: o extrator agora detecta isso e usa o corredor vazio. Também:
  título grande que cruza o corredor vira faixa larga; o estruturador não
  põe mais seta de vetor em letra no meio de palavra.
- 27 correções pontuais em `edicoes.json` (figuras partidas por rótulos lidos
  como texto, alternativas desalinhadas, linhas duplicadas). Detectores
  usados (vale repetir nos próximos anos): recorte com conteúdo encostado na
  borda; texto curto colado em figura; figuras consecutivas; linha de eixo
  ("0 2 4 6 ... Tempo (min)") no texto; alternativa com "palavra. palavra".
- Microdados: 370/370 associadas, gabarito = oficial, cadernos azuis, escala
  com erro máx. 0,054. Q157 (regular D2) anulada; 7 itens descartados da nota.
- Fichas: 4 subagentes (um por prova); revisão em Python de todos os
  distratores do 2º dia (15 correções/acréscimos) e amostra de 12 fichas do
  1º dia (sem erros).
- Links completados em 08/12/2026 (página versão 53): as fichas escritas sem
  resolução publicada (regular D1 Q61-90, regular D2 Q145-180, reaplicação
  D1 Q76-90, reaplicação D2 Q151-180) ganharam o link da resolução da
  questão (Descomplica e/ou Plataforma Assaad). Nenhuma divergência de
  gabarito; reaplicação D2 Q166 e Q171 têm resolução da Assaad confusa.

Feito (08/12/2026): **2021** (regular e reaplicação, dias 1 e 2, caderno
azul; 370 questões, 370 fichas). Página versão 52.
- Fontes do PDF com nomes de glifo "gNN" (CFF) saíam como lixo: novo
  `scripts/fontes_cff.py` traduz os glifos (só para fontes de texto; fontes
  de símbolo ficam como estão) e desfaz o espaço falso depois de fi/fl.
- Estruturador: alternativa não pega mais a última linha da anterior quando
  as linhas encostam; letra itálica um pouco acima da linha volta para a
  linha. Conferido que 2022-2026 não mudam (8 provas testadas).
- 55 correções pontuais em `edicoes.json` (inclui '£' no lugar de espaço na
  reaplicação D1 Q34/Q39, cabeçalho sobreposto na Q6 do D1, alternativas
  recortadas de novo na reaplicação D2 Q100/Q136/Q171).
- Microdados: 370/370 associadas, cadernos azuis. Anuladas: Q34 reaplicação
  D1 e Q138 regular D2. O vetor de respostas de LC de 2021 traz as duas
  línguas; o importador agora reordena (escala com erro máx. 0,052).
- Fichas: 4 subagentes; revisão em Python de todos os distratores do 2º dia
  e amostra do 1º dia (respostas e distratores de todas conferidos por script).

Feito (08/12/2026): **2020** (regular e reaplicação, dias 1 e 2, caderno
azul; 370 questões, 370 fichas). Página versão 54.
- Extrator: a divisória que ocupa a página toda não é mais anulada por
  desenho vetorial escondido (Q172 regular D2 vinha vazia); ligaduras
  ﬀ/ﬃ/ﬄ desfeitas. Nada muda nas outras 31 provas testadas.
- 62 correções pontuais em `edicoes.json` (2 revisores olharam todas as
  questões com figura). Texto escondido de fórmulas químicas (letras
  cobertas por recorte do desenho, que o pdfplumber não enxerga) foi
  tratado à mão; regra geral arriscaria 2021-2026 (há texto "branco" e
  "Separation" legítimo em todos os anos).
- Microdados: 370/370; anuladas Q135 e Q157 (regular D2) e Q96
  (reaplicação D2); escala com erro máx. 0,052.
- Fichas: 4 subagentes + revisão em Python das contas do 2º dia (1 valor
  corrigido, ~12 origens de distratores achadas) + conferência por script
  do 1º dia e amostra lida. Todas as 370 têm link de resolução publicada.
- **Defeitos recorrentes corrigidos no código (08/12/2026, página versão 55):**
  - `enunciado` em texto corrido: o banco passa a usar a junção dos blocos
    já limpos quando eles guardam ≥ 85% das palavras do texto cru (850
    questões de 2020-2026); se o conteúdo principal está numa imagem
    (tirinha, tabela), o texto cru fica;
  - recorte de alternativa em desenho: rótulo acima do desenho (V⃗₀, "R$")
    fica com a própria alternativa; grade com fio separador (numerais
    maias) e linhas da grade começando na mesma altura; a margem do
    recorte não entra na vizinha (bolinha da letra, expoente) nem no
    cabeçalho da questão seguinte; tinta invisível (objeto escondido por
    recorte do PDF) não estica mais a imagem;
  - comparação antes/depois em 28 provas (2020-2026): 45 questões
    mudaram, todas conferidas visualmente; nenhuma piorou.
  - Ainda não resolvidos: linhas de texto com fração, raiz ou π viram
    figura; índice e carga química saem na ordem errada ("PO ³⁻₄");
    texto escondido de fórmula química entra no texto (2020).

Feito (08/12/2026): **2019** (regular e reaplicação, dias 1 e 2, caderno
azul; 370 questões, 370 fichas). Página versão 56.
- Download: em 2019 os PDFs ficam em `educacao_basica/enem/provas/2019/` e
  os gabaritos têm outro nome (`gabaritos/2019/gabarito_1_dia_caderno_1_azul_
  aplicacao_regular.pdf`; reaplicação em `ppl/2019/gabaritos/`). Baixados à
  mão para `.cache/enem/2019/` com os nomes que o extrator espera.
- Extrator: cabeçalho até 3 pt acima da coluna (Q48 da reaplicação D1 vinha
  vazia); fontes: ToUnicode que troca a caixa de poucas letras ("Oh",
  "PlATÃO") corrigido só para provas até 2019 (`fontes_cff.CORRIGIR_CAIXA`;
  em 2025 a troca é de propósito). 2020-2026 sem mudança.
- 79 correções pontuais em `edicoes.json` (2 revisores, todas as questões).
- Microdados: 370/370; nenhuma anulada; descartadas da nota: regular D1
  Q33, Q48, Q90; regular D2 Q122, Q145; reaplicação D2 Q129, Q166. Escala
  de MT 2019 não reproduzida (não usada; sem nota equivalente em MT).
- Fichas: 4 subagentes + revisão em Python do 2º dia (3 erros de
  explicação corrigidos, ~19 origens de distratores achadas) + conferência
  por script do 1º dia e amostra lida.
- Links completados (página versão 57): das 76 fichas sem resolução
  publicada, 75 ganharam link (Descomplica, Plataforma Assaad, Projeto
  Agatha; Q149 reaplicação D2 com Estratégia). Só a reaplicação D1 Q87
  (Leo Waibel) segue sem resolução publicada encontrada.
- Defeitos recorrentes ainda no código (vistos em 2019): linha com fração/
  fórmula vira figura; linhas em branco espúrias em poemas e listas;
  rótulos na borda da figura caem no texto.

Feito (09/12/2026): **2018** (regular D1 CD1 e D2 CD7; reaplicação azul
D1 CD13 e D2 CD19; 370 questões, 370 fichas). Página versão 58.
- Download: provas em `educacao_basica/enem/provas/2018/`; gabaritos em
  `gabaritos/2018/GAB_ENEM_2018_DIA_N_AZUL.pdf` e `..._DIA_N_P2_Azul.pdf`
  (reaplicação). O azul da reaplicação é o caderno 13 (D1) e 19 (D2).
- Extrator: dois perfis de página novos (2018a: 623 pt, 2018b: 628 pt).
  A base do perfil corta 1-3 pt da última linha em ~4 imagens de questão
  inteira (só a imagem de referência; o texto está completo).
- 56 correções pontuais em `edicoes.json` (2 revisores, todas as questões).
- Microdados: 370/370; anulada Q163 (regular D2); descartadas da nota:
  regular D2 Q163, reaplicação D2 Q106 e Q108. Escala de CN 2018 não
  reproduzida (não usada).
- Fichas: 4 subagentes (interrompidos pelo limite de uso e retomados) +
  revisão em Python do 2º dia (5 textos corrigidos, ~17 origens achadas).
- **Pendente:** a cota de buscas acabou de novo: cerca de 100 fichas sem
  link de resolução específica (regular D1 Q76-90; regular D2 ~50 de
  Q131-180; reaplicação D1 Q75 e Q82-90; reaplicação D2 ~28 de Q104-180).
  Todas resolvidas por dois caminhos. Completar numa próxima rodada.
- Links de 2018 (versão 59): 102 fichas ganharam resolução publicada (dia 1: 25; regular D2: 49 de 50; PPL D2: 28). A regular D2 Q146 segue só com o Descomplica (a página da Assaad usa outro enunciado). Q157 PPL D2 conferida em Python (673 = C, gabarito mantido). Regular D1 Q15: Descomplica indica C, gabarito D (já em DIVERGENTES).

Feito (09/12/2026): **2017** (regular D1 CD1 e D2 CD7; reaplicação azul
D1 CD1 e D2 CD7; 370 questões, 370 fichas). Página versão 64.
- Download: `curl` falha no certificado do INEP; usar `baixar()` de
  `scripts/comum.py`. Provas em `educacao_basica/enem/provas/2017/`
  (reaplicação D1 azul = `P2_01_azul.pdf`, caderno 1); gabaritos em
  `gabaritos/2017/cad_N_gabarito_azul_*.pdf`, `gab_enem2017_2_dia1_Azul.pdf`
  e `ppl/2017/gabaritos/GAB_ENEM_2017_2_APL_DIA_2_Azul_cad-7.pdf`.
- Leiaute igual ao perfil 2018b (628 pt); nenhum perfil novo.
- Reaplicação D1: Arial como Type0 Identity-H sem ToUnicode (texto saía
  "(cid:N)"). `fontes_cff.py` traduz o glifo pela ordem TrueType; nos
  outros anos só as capas mudam. Restam espaços perdidos entre palavras
  nesse caderno (corrigidos um a um; pode haver outros).
- 53 correções pontuais em `edicoes.json` (2 revisores, todas as questões).
- Microdados: 370/370, sem anuladas. Em 2017 o CO_POSICAO conta dentro da
  área (e o espanhol em 6-10 de LC); `posicoes_por_area` converte. Escala
  só de LC reproduzida (CH, CN, MT imprecisas, não usadas).
- Fichas: 4 subagentes + revisão (1º dia por amostra, 17 correções; 2º dia
  em Python, 7 + 3 correções e 11 origens de distratores achadas).
  Divergências registradas: regular D2 Q137 (aproximações do enunciado dão
  16 = D; exato daria 14), reaplicação D2 Q166 (enunciado ambíguo).
- Página: o limite de 511 arquivos obrigou a juntar mais imagens por pacote
  (30 recortes / 90 originais, nomes `recortes_`/`originais_`): 203 pacotes,
  259 arquivos publicados. Cabe ~12 anos a mais no mesmo esquema.
- **Pendente:** cerca de 170 fichas sem link de resolução específica (cota
  de buscas esgotada): regular D1 Q84-86; regular D2 Q111-180 (menos Q113,
  Q176); reaplicação D1 41 fichas (Q27-90); reaplicação D2 55 fichas.
  Todas resolvidas por dois caminhos. Completar numa próxima rodada.
- **Pendente (antigo, 2017-2019):** o campo `fonte` das questões aponta para
  `enem/provas_e_gabaritos/<nome>.pdf`, que não existe nesses anos.
- Links de 2017 (versão 65): as ~170 fichas ganharam resolução publicada (todas com página própria da questão; 129 buscas). PPL D2 Q146: a página do Descomplica pode marcar "Opção C" (gabarito D); ficou só nos recursos do professor. Divergências só em resumo de busca, não usadas: Assaad PPL D1 Q31 e Q81; PPL D2 Q164; Agatha regular D2 Q135.

Feito (10/12/2026): **2016** (regular D1 CD1 e D2 CD7, azul; 3ª aplicação
PPL D1 CD9 branco e D2 CD13 cinza; 370 questões, 370 fichas). Página versão 67.
- **Ordem antiga dos dias:** 1º dia CH (1-45) + CN (46-90); 2º dia LC
  (91-135, língua em 91-95) + MT. `area_da_questao`/`questao_de_lingua`
  seguem o ano; `ler_gabarito` aceita língua em 91-95; perfil de página
  "2016" (só até 2016). Os anos seguintes não mudaram (perfis e leitura dos
  24 gabaritos conferidos).
- Três aplicações em 2016: regular (nov.), 2ª aplicação (dez., escolas
  ocupadas; arquivos `P2_*`) e 3ª aplicação (PPL). Importadas a regular e a
  3ª, como "reaplicacao". A 2ª aplicação ficou de fora (pendente, se quiser).
- 55 correções pontuais em `edicoes.json` (2 revisores, todas as questões).
- Microdados: regular 185/185, escala das 4 áreas reproduzida; descartadas
  da nota (não anuladas): D1 Q25, D2 Q113 e Q129. A 3ª aplicação não está
  nos microdados (sem dificuldade/habilidade do INEP). O ITENS_PROVA usa a
  ordem de 2017+; o importador converte para o número do caderno.
- Fichas: 4 subagentes + revisão (interrompida pelo limite de uso e
  retomada): 2º dia em Python (≈28 origens de distratores achadas, Q140,
  Q120 e Q111 corrigidas); 1º dia por amostra (≈10 correções).
- **Pendente:** ~122 fichas sem link de resolução específica (cota de
  buscas): regular D1 38, regular D2 10, 3ª aplicação D1 30 e D2 44. Todas
  resolvidas por dois caminhos. Completar numa próxima rodada.
- Defeitos recorrentes vistos de novo: íons com índice e carga fora de
  ordem ("CO ²⁻₃"); circunflexo de ângulo vira seta (U+20D7); título da área
  seguinte entra na última alternativa (Q45, Q95-inglês); linhas com índice
  ou √ viram figura cortada.
- Próximo: links de 2016; depois 2015.

Regra 10 (habilidade argumentada na análise), sessão de revisão (14/12/2026):
- **2024 e 2025: revisado e publicado** (10 provas, 935 fichas; página versão 68,
  só os arquivos `comentarios/*.js`). Complementos em `scripts/fichas_enem/regra10/`.
- **2016 (regular): revisado e publicado** (185 fichas; página versão 69).
- **2023: revisado e publicado** (4 provas, 370 fichas; página versão 70).
- **2022: revisado e publicado** (4 provas, 370 fichas; página versão 71).
- **2021: revisado e publicado** (4 provas, 369 fichas; Q138 reg D2 anulada sem
  habilidade; página versão 72).
- **2020: revisado e publicado** (4 provas, 370 fichas; página versão 73).
- **2019: revisado e publicado** (4 provas, 370 fichas; página versão 74).
- **2018: revisado e publicado** (4 provas, 370 fichas; página versão 74).
- **2017: revisado e publicado** (4 provas, 370 fichas; página versão 75).
- **Banco de 200 (proprio_biologia): revisado e publicado** (200 fichas; página versão 76).
- Regra 10 concluída: `checar` dá 0 sem código e 0 sem argumento em todas as provas. Sem habilidade do INEP (regra não se aplica): 2016 reaplicação, 2026 e 2021 reg D2 Q138 (anulada).
- Nível de dificuldade é relativo à faixa de notas do banco: com 2011-2015 no
  banco, ~480 questões antigas mudam de nível e o "Dados do INEP" das fichas
  fica desatualizado.
- **Decisão (14/12/2026): o nível de dificuldade é calculado no final.**
  1) Ninguém recalcula nem corrige o nível das fichas até entrarem os anos que faltam
     (2014, 2011, 2010 e 2009). As outras partes das fichas seguem normalmente.
  2) Com o banco completo, `calibrar()` (`scripts/gerar_banco.py`) roda uma vez e os cortes
     das 7 faixas são gravados num arquivo fixo do repositório. Daí em diante `nivel()` usa
     esses cortes fixos e não recalcula a régua, nem para anos novos.
  3) Só então o parágrafo de nível das fichas ("Dados do INEP") é gerado, uma vez.

## 5. Manutenção e pendências técnicas
- **Botões da página:** testar de ponta a ponta. Abrir a página publicada
  como dona, com o conector Claude Code Remote ativo, e disparar.
- **Tarefas agendadas sem conectores:** a organização não permite gravar
  conectores nelas, então as sessões disparadas não têm o Firecrawl e usam
  a busca nativa (WebSearch), que ainda não foi testada nesse contexto.
- **Defeitos conhecidos:**
  - 2023 regular Q129 (Q135 corrigida em 07/12/2026);
  - 2025 regular Q107 (texto dentro do recorte);
  - imagem "como está na prova" desalinhada (alternativas lado a lado): corrigido no extrator em 07/12/2026 (13 imagens de 2024-2026);
  - texto que vem errado do próprio PDF (não corrigido de propósito):
    "UM/ESA" em 2023 reaplicação D1 Q64; "anemocoria" em 2024 reaplicação
    D2 Q131 (a ficha explica que é anemofilia);
  - alternativas com linhas trocadas pelo fio entre colunas: corrigido no
    extrator em 07/12/2026 (10 questões de 2025/2026 reextraídas);
  - ordem do "e" em listas de frações (corrigida à mão em 2025
    reaplicação Q148).
- **Matriz:** confirmar se há nova Matriz de Referência (Novo Ensino
  Médio) com vigência anunciada. Se houver, `scripts/taxonomia.py` precisa
  de uma versão nova.

## Questões autorais (estado em 29/11/2026)

- Importadas: Banco ENEM Biologia (200, público), Prova bimestral e Recuperação da 2ª série (20), Estudos dirigidos 1 e 2 (63). As 83 da 2ª série ficam em `data/privado/` (fora do git).
- Comentadas: as 83 da 2ª série (fichas em `data/privado/comentarios/`, geradas pelos scripts `lote*.py`; recursos com URL conferida em `recursos.py`).
- Comentadas: todas as 283 (fichas em `scripts/fichas_banco200/` para as 200 do Banco; ainda sem revisão humana, `revisado: false`).
- O Estudo dirigido 1 não tem gabarito no original: as respostas comentadas foram escritas a partir dos trechos do livro e estão marcadas como tal.

## Perfis professor e estudante (30/11/2026)

- A página publicada mostra o perfil **estudante** a quem só visualiza o link e o perfil **professor** ao dono e aos editores (com botão "Ver como" para alternar). Localmente, abre como professor; `?estudante` força a visão do aluno.
- Estudante: treino limpo (sem montagem de prova, edição ou manutenção), comentário em linguagem direta e motivadora, o erro do aluno aparece primeiro, com leituras para revisar.
- Professor: análise da questão, como trabalhar em sala e ligação com a atualidade (com links), mais a visão do estudante recolhida.
- Fichas no formato novo: campo `dica` (estudante) e bloco `professor` (`analise`, `em_sala`, `atualidades`, `recursos`). Todas as fichas (287) já estão no formato novo.
- Modo **administrador** (07/12/2026): mesmas pessoas que veem o professor (dono e editores; localmente, quem abre o arquivo). Só nele aparecem "Editar questão/imagem", o grupo "Edições" (+ Nova questão, baixar edições) e "Manutenção do banco". O professor fica só com comentários e montagem de prova.
- Limite: o conteúdo do professor vai junto no código da página; um aluno com conhecimento técnico consegue lê-lo. Não guardar ali nada que precise ser sigiloso.

## 6. Coordenação das sessões paralelas (estado em 14/12/2026)

Regras e divisão de arquivos: `docs/sessoes.md`. Situação de cada sessão: `docs/status/*.md`.
Sessões criadas em 10/12/2026 (tag `enem-paralelo`, todas no branch
`claude/enem-question-extraction-e6x0c5`):

| Sessão | ID |
|---|---|
| 1 Download | session_01JkFeWmhFNFaK8uoRpDabAe |
| 2 Correção | session_01JkFeWoQsAyuBqRxRbH4MJd |
| 3 Fichas | session_01JkFeWnvmjHjgC9XDpYA2iF |
| 4 Revisão | session_01JkFeWpNSrMzqRTZfxkEWUn |
| 5 Redação | session_01JkFeWmDWk7kmWikdDaaS9J |
| 6 Front | session_01JkFeWnK7dfvS3MVhybQ9CS |
| 7 Back | session_01JkFeWjzHzMyiggjfN9NvtL |

Pendências de coordenação (o detalhe está nos status):
- **2011-2015:** importados e corrigidos; banco regenerado com 2011-2026 (5935 questões,
  commit d1ba09a), ainda não publicado. Faltam fichas (sessão 3), revisão e publicação (sessão 4).
- **Bloqueados à espera da sessão 7:** 2014 3ª aplicação; 2011 2ª aplicação/PPL (sem gabarito
  publicado); 2010 (gabarito só marcado no caderno); 2009 (4 cadernos numa tabela); escala de
  CN 2011 não reproduzida. 2016 2ª aplicação: opcional, não importada.
- **Nível de dificuldade:** decisão na seção 4 (calcular no final, régua congelada). Não
  perguntar de novo.
- **Redação:** 22 comentários com `revisado: false`, aguardando leitura humana.
- **Back, em aberto:** defeito 7 (alternativa-imagem com título deslocado) não investigado;
  defeito 6 (rótulo de eixo fora da figura) só em parte; 121 questões editadas à mão não
  receberam a melhoria do extrator (lista em `docs/status/questoes-editadas-a-mao.md`);
  `questoes.html` ~linha 1246 tem a restrição `!o.blocos` que saiu do `gerar_banco`.
- **Fichas:** links pendentes de 2016 (~122) e de 2018/2019 (seção 4) — conferir em `docs/status/fichas.md`.
- **Front:** teste visual da página no navegador ainda não feito.
- A coordenadora não repassa relatórios das sessões filhas; a dona lê `docs/status/`.
