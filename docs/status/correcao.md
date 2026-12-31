# Situação: sessão correção (ENEM 2)

## 2026-12-27 · 2020 digital: conferência na tela e conserto de 9 questões (liberada em 27/12)
- As 185 foram vistas na página, em cópia de teste: 7 com defeito e 2 com detalhe de aparência, todas consertadas e revistas na tela.
- Em `edicoes.json`: D1 Q005 inglês, Q030, Q079; D2 Q110, Q124. Em `formatar_textos.py`: D1 Q001 inglês, D2 Q178. Em `questoes.html`: D2 Q121, Q140 e a regra das imagens.
- Outras provas que mudam: ver `problemas-front-back.md`, 27/12. **Liberada em 27/12 com o sim da Roberta:** as duas provas entraram em `provas_liberadas.txt` e o banco foi gerado de novo (6.855 questões; 185 a mais). 132 questões de Matemática de outras provas mudaram de nível, porque a escala é recalculada. Faltam as fichas (sem disciplina nem conteúdo). Nada publicado.

## RESUMO PARA RETOMAR (22/12/2026; ler antes de continuar)
**27/12: 2020 digital conferida (185 questões, D1 CD1 e D2 CD7), consertada, reconferida e liberada.** Gabarito
185/185. As 48 com defeito ou quebra foram consertadas por script e reconferidas com o PDF. Lista:
`docs/status/listas/correcao_2020_digital.md`.
**Próximo passo da 2020 digital:** fichas de comentário (sessão de fichas), quando a Roberta pedir.
**FEITO 22/12:** 2010 reconferido inteiro (4 cadernos; não liberado); 2016 2ª apl. conferida (D1+D2) e **liberada**
(decisão da Roberta); pedidos 5 e 6 (2014 3ª apl. Q148 gab. E; Q052 "AlI₃"). Nada publicado. Verificador: 585.
**RECONFERIDO 22/12 (depois da back):** gabarito em verde e as 10 questões da linha que virou figura (2010 e 2016 2ª
apl. D1) certos; banco regerado. Detalhes no fim do Registro.
As 3 da 2016 2ª apl. D2 (Q156 Q171 Q176) também foram consertadas e conferidas em 22/12.
**Espera a BACK:** só o cosmético, fiapos nas alternativas fatiadas 2010 2ª apl. D2 Q136/Q137.
**Espera o FRONT** (`front.md`): aviso na 2016 2ª apl. D1 Q052 ("anulada no caderno; o Inep a contou como A"); cuidado
com "_sublinhar_"/"*grifar*" literais da 2016 2ª apl. D2 Q121 no pedido do subscrito.
**Próximo passo exato:** nenhum obrigatório. Liberar 1998-2010 só com a revisão e o sim da Roberta.
**Estado:** nada publicado (só com a revisão completa e o sim da Roberta). Verificador 22/12: 585 pendências. 1998-2001 reconferidas em 22/12. Liberados no banco: 2009 regular D1/D2 e
2011-2026. **Não liberados:** 1998-2008 e 2010 (4 cadernos), todos já conferidos uma vez. A back atendeu o pedido de
21/12 (`back.md`, "PEDIDO DE 21/12 ATENDIDO", 22/12) e regravou a extração desses anos. O que sobrou para a back está em
`problemas-front-back.md` (Back, item de 22/12). A sessão de consertos da back foi arquivada; não há resposta a esperar.

**Pronto:**
- **2009 regular D1/D2** (20/12): ~45 correções à mão, liberada.
- **2010** (21/12): 4 cadernos conferidos; 29 correções à mão em `edicoes.json` (data 2026-12-21) e imagens
  `data/enem/2010/img/blocos/*_ed1.png`; lista no Registro (fim). Não liberada.
- **1998-2008** (21/12): conferidas; poucas correções à mão (1998 Q025; 2000 Q047 Q048; 2001 Q001 Q016; 2002 Q030;
  2005 Q026 Q046; 2006 Q049; 2007 Q048; 2008 Q006). Não liberadas.

**Pela metade / falta fazer (correção):**
1. Reconferir 1998-2008 depois dos consertos da back (**feito em 22/12: os 11 anos reconferidos, nenhum liberado**) (extração regravada em 21-22/12: textos de apoio comuns,
   Symbol de 1999, pé das imagens, aspas, poemas, créditos). Edições à mão antigas continuam valendo.
2. À mão, agora possível pelo `edicoes.json` (a back passou a aceitar id de texto de apoio e `"apagar": true`):
   ~~1998 T31, 1999 T03 e T24~~ (feitos 22/12); 2010 2ª apl. D2 Q9 →
   ~~2010 2ª apl. D2 Q009 `apagar` e 2ª apl. D1 T11~~ (feitos 22/12).
3. ~~2005 Q026~~: resolvido em 22/12 (imagem inteira completa; a edição à mão do texto escondido continua necessária).
4. ~~(feito 22/12, partes 1-3)~~ 2010: conferir de novo o que a back regravou em 22/12 (reg. D1 Q075 Q082; reg. D2 inteiro; 2ª apl. D1 Q010-Q012,
   Q052, Q060; alternativas da 2ª apl. D2) e fazer à mão a reg. D2 **Q095-ingles** (pedido da back: foto inteira do
   cartão-postal como figura + parágrafo "Os cartões-postais costumam ser ... tem o propósito de" como texto).
5. **PRONTO (22/12)** Pedido da sessão de fichas (21/12), decisão da Roberta: 2014 3ª apl. D2 **Q148** (`2014-terceira-D2-CD6-Q148`)
   gabarito A (oficial) → **E** (só a malha E dá 1 quadrado O e 5 N); ao aplicar, marcar "pronto" aqui.
6. **PRONTO (22/12)** Pedido da sessão de revisão (22/12): 2014 3ª apl. D1 **Q052** (`2014-terceira-D1-CD3-Q052`), alternativa E grafada
   "I Al ₃" no banco; o certo é "AlI₃" (iodeto de alumínio; a ficha já usa AlI₃). Corrigir em `edicoes.json`; marcar
   "pronto" aqui.
7. **PRONTO (22/12): pedido ao front em `front.md`** Aviso da back (22/12), decisão da Roberta de só avisar: 2016 2ª apl. D1 **Q52** (`2016-segunda-D1-CD2-Q052`, CN)
   está "Anulado" no PDF e gravada como `anulada: true` sem gabarito, mas **o Inep a contou na nota com gabarito A**
   (conferido nos microdados: com A, a nota de 300 candidatos bate com erro máx 0,05; detalhes em `back.md`, seção
   "Escala de notas"). Ao conferir a 2016 2ª aplicação, decidir se a página mostra isso (ex.: "anulada; o Inep pontuou
   como A"); o script não muda.
8. **PRONTO (27/12): gabarito, habilidade, dificuldade e TRI trocados (ver Registro, 27/12).** **Roberta decidiu (26/12) trocar o gabarito da Q146 para D e o da Q147 para C.** Pedido da sessão de fichas (26/12): 2012 2ª apl. D2 **Q146** e **Q147**
   (`2012-reaplicacao-D2-CD6-Q146`, `-Q147`). O banco segue o gabarito oficial do INEP (caderno 6 cinza; conferido no PDF
   `p2_dia2_cinza_2012.pdf` pelo firecrawl em 26/12): Q146 **C**, Q147 **D**. Mas as contas dão o contrário: Q146 (insetos,
   MMC: A aparece sozinha com P no ano 8, C no ano 12) = **D**; Q147 (reservatório: 30 - 140 min x 30 L = 25,8 m³) = **C**.
   O Descomplica (mesma ordem de alternativas) diz D e C. A habilidade do banco também parece trocada (Q146 H12, medidas
   de grandezas, combina com o reservatório; Q147 H4). Hipótese: as duas posições estão trocadas entre o gabarito/microdados
   e o PDF da prova. Aplicar em `edicoes.json`: Q146 gabarito C -> **D**; Q147 gabarito D -> **C**. A habilidade (e os
   dados de TRI) das duas: conferir se também estão trocados e, se estiverem, perguntar à Roberta antes de mudar.
   Ao aplicar, marcar "pronto" aqui. As fichas das duas só depois disso.
9. **PRONTO (27/12): gabarito, habilidade, dificuldade e TRI trocados (ver Registro, 27/12).** **Roberta decidiu (26/12) trocar o gabarito da Q157 para D e o da Q158 para A.** Pedido da sessão de fichas (26/12): 2012 2ª apl. D2 **Q157** e **Q158**, mesmo caso do
   pedido 8 (par vizinho trocado). Banco = gabarito oficial: Q157 **A**, Q158 **D**. Mas o gráfico da Q157 mostra a bola
   cruzando h = 35 m quatro vezes (picos de cerca de 50 e 40 m acima de 35; o terceiro, cerca de 32 m, abaixo) = **D**; e na
   Q158 a fatia da grande (50π cm²) é maior que a da média (37,5π cm²) pelo mesmo preço (R$ 4) = Alan, **A**. O Descomplica
   diz D e A. Habilidades também parecem trocadas (Q157 H9 "seleção de argumentos" combina com a pizza; Q158 H6).
   Aplicar em `edicoes.json`: Q157 gabarito A -> **D**; Q158 gabarito D -> **A**. Habilidade/TRI: como no pedido 8,
   conferir e perguntar à Roberta antes de mudar. Ao aplicar, marcar "pronto" aqui. Sugestão: conferir pela conta as
   Q161-Q180 desta prova, caso haja mais pares trocados.
10. **PRONTO (27/12): gabarito, habilidade, dificuldade e TRI trocados (ver Registro, 27/12).** **Roberta decidiu (26/12) trocar o gabarito da Q167 para D e o da Q168 para E.** Pedido da sessão de fichas (26/12): 2012 2ª apl. D2 **Q167** e **Q168**, terceiro par
   vizinho trocado (como os pedidos 8 e 9). Banco = gabarito oficial: Q167 **E**, Q168 **D**. Mas na dobradura da Q167
   NC = NA = ND e MB = MA = MD, então os isósceles garantidos são CND e DMB = **D** (NDM só seria isósceles se AN = AM);
   e o gráfico da Q168 é uma reta que cai de 8 di (10 anos) a 0 (60 anos): C = −0,16T + 9,6 = **E**. O Descomplica diz D e E.
   Habilidades também parecem trocadas (Q167 H20 "gráfico cartesiano" combina com a Q168; Q168 H7 "figuras" com a
   Q167). Nas Q161-166, Q169 e Q170, conta, banco e Descomplica concordam.
   Aplicar em `edicoes.json`: Q167 gabarito E -> **D**; Q168 gabarito D -> **E**. Habilidade/TRI: como nos pedidos 8 e 9,
   conferir e perguntar à Roberta antes de mudar. Ao aplicar, marcar "pronto" aqui.
11. **PRONTO (27/12): gabarito, habilidade, dificuldade e TRI trocados (ver Registro, 27/12).** **Roberta decidiu (26/12) trocar o gabarito da Q179 para D e o da Q180 para E.** Pedido da sessão de fichas (26/12): 2012 2ª apl. D2 **Q179** e **Q180**, quarto par
   vizinho trocado nesta prova (pedidos 8, 9 e 10). Banco = gabarito oficial: Q179 **E**, Q180 **D**. Mas 59% de 1 165 ≈
   687 = **D** na Q179; e o gráfico pedido na Q180 (sobe até o mês 5, desce até o mês 10, estável nos meses 11 e 12) é o
   **E** (o D fica estável de 5 a 10 e cai no fim). O Descomplica diz D e E. Habilidades talvez trocadas (Q179 H15,
   Q180 H24 "gráficos ou tabelas"; menos claro que nos outros pares). Nas Q171-178, conta, banco e Descomplica
   concordam. Sugestão: os 4 pares (146/147, 157/158, 167/168, 179/180) podem vir do mesmo defeito de leitura do
   gabarito desta prova; vale conferir o script que leu o gabarito e a tabela de habilidades/TRI.
   Aplicar em `edicoes.json`: Q179 gabarito E -> **D**; Q180 gabarito D -> **E**. Habilidade/TRI: como nos pedidos 8 a 10,
   conferir e perguntar à Roberta antes de mudar. Ao aplicar, marcar "pronto" aqui.
12. **PRONTO (31/12): gabarito C mantido por decisão da Roberta (31/12); ver Registro, 31/12. A ficha já pode ser feita, com a ressalva.** Pedido da sessão de fichas (27/12; Roberta escolheu pedir à correção): 2011 2ª apl. D1 **Q20**
   (`2011-reaplicacao-D1-CD3-Q020`, luditas em Nottingham, 1811; texto de E. P. Thompson). Banco = gabarito oficial: **C**
   ("conquista de direitos trabalhistas pela atuação combativa dos sindicatos"); Descomplica e Plataforma Assaad dão C
   (visto só em resumo do WebSearch, 27/12). Dúvida: o texto descreve amotinados destruindo armações de malha, o que é a
   alternativa **D** ("destruição de máquinas que deterioravam as condições de vida e de trabalho"); e nas primeiras
   décadas do século XIX as associações de trabalhadores eram proibidas na Inglaterra (Combination Acts, revogadas em
   1824; conhecimento geral, conferir). Não é par trocado: Q19 (A) e Q21 não mostram sinal de troca. Pedido: conferir o
   gabarito no PDF/gabarito do INEP (caderno 3) e se o item foi anulado ou descartado; depois a Roberta decide (manter C,
   trocar para D, como na Q163 de 2011 D2, ou outra saída). Ao decidir, marcar "pronto" aqui; a ficha da Q20 só depois.
13. **PRONTO (31/12): gabarito trocado de A para D por decisão da Roberta (31/12); ver Registro, 31/12. A ficha já pode ser feita.** Pedido da sessão de fichas (31/12): 2011 2ª apl. D2 **Q153** (`2011-reaplicacao-D2-CD6-Q153`, "O equilíbrio na
   conta dos saltos", A = Q × (12 + 3T/8) com Q = 1). Banco = **A** (fonte: microdados). Mas a função é do 1º grau: o
   gráfico é uma reta que passa por (0, 12) e (8, 15), que é a imagem `reaplicacao_D2_CD6_Q153_altD_ed1.png` (**D**); a
   imagem da A é uma curva que chega a 24 em T = 8. O Descomplica (página aberta em 31/12) dá **D** e chama de "gabarito
   oficial". Pedido: conferir no PDF do caderno 6 se as imagens das alternativas estão na ordem certa e qual é o
   gabarito oficial; depois a Roberta decide. Ao decidir, marcar "pronto" aqui; a ficha da Q153 só depois.

**Próximo passo exato:** `git pull` e seguir o item 4 (2010): **partes 1, 2 e 3 feitas em 22/12** (2010 reconferido inteiro; não liberado:
depende da revisão e do sim da Roberta). **2016 2ª aplicação** (pedido da download, 22/12): **1º e 2º dias conferidos e LIBERADA em 22/12** (decisão da Roberta: liberar já, antes da revisão dela; publicar continua dependendo da revisão e do sim). PDFs: `P2_02_AMARELO_CH_CN_2016_REG.pdf`
e `P2_07_AZUL_LC_MT_2016_REG.pdf` (chaves `(2016, "segunda", d, cd)` em `URLS_ATE_2019`). Dois pedidos à back de 22/12 (gabarito em verde; linha que virou figura) em
`back.md`.
1998-2008 está reconferido; a liberação desses anos depende da revisão e do sim da Roberta.

**Para conferir um ano não liberado:** acrescentar `<ano>/<arquivo>` em `data/enem/provas_liberadas.txt`, rodar
`python3 scripts/gerar_banco.py` e o comparador; antes do commit, `git checkout data/enem/provas_liberadas.txt
data/banco_questoes.js data/enem/relatorios/manutencao.json`. PDFs em `.cache/enem/<ano>/` (somem a cada container;
baixar com `baixar()` de `scripts/comum.py`; 2010: `dia1_caderno1_azul.pdf`, `dia2_caderno7_azul.pdf`,
`2010_PV_reaplicacao_PPL_D1_CD1.pdf`, `2010_PV_reaplicacao_PPL_D2_CD7.pdf`).

**Ferramentas da correção** (em `docs/status/listas/`; rodar da raiz):
- `comparar_pdf.py <ano_ini> <ano_fim>`: texto do banco × PDF (precisa dos PDFs em `.cache/enem/<ano>/`; só vê provas que
  estão no banco: para prova não liberada, gerar um banco temporário fora do repositório).
- `ocr_figuras.py`, `ocr_redacao.py`: OCR (precisa `apt-get install -y tesseract-ocr tesseract-ocr-por`).
- `folha_figuras.py`: folhas de contato; `ver_pdf.py`: coluna da questão no PDF; `painel.py [pasta/] <ids>`: PDF ao lado
  das figuras extraídas.
- `editar.py` (`editar(id, campos, nota)`, `origem(id)`): grava em `edicoes.json`. `aj.py`: `blocos(id)`,
  `gravar_blocos(id, blocos, nota)`, `alt_texto(id, {letra: texto}, nota)`.
- `refazer_figura.py`: `refazer()`, `recortar_entre()`, `recortar_largo()`, `limpar_bordas()`.
- `comparar_redacao.py`: proposta de redação × PDF. `scripts/ferramentas/checar.py <ano>`: verificador.

**Cuidados aprendidos:**
- Correção só em `data/enem/edicoes/edicoes.json`, nunca no JSON de origem. Caminho de figura dentro de uma edição sempre
  completo (`data/enem/<ano>/img/...`). Imagens novas `*_ed1.png` vão para o git junto com o `edicoes.json`.
- Ao conferir um bloco de texto, ler o começo E o fim.
- Defeito em 3+ questões: pedir à back (registrar em `problemas-front-back.md` ou `back.md`); se a prova já está liberada
  e for corrigido à mão, dizer isso à Roberta.

**Decisões da Roberta (valem para casos parecidos):** crédito/fonte dentro da figura → recortar sem o crédito e passar para
texto; fórmula que não dá para escrever em texto → fica como figura; índice sem Unicode → escrever com "_" (ex.: k_d,
V_c), esperando o front mostrar como subscrito; 2011 2ª apl. D2 Q163 com gabarito D (não o oficial B).

**Sugestões registradas para a Roberta decidir** (em `docs/status/problemas-front-back.md`): recorte que leva a linha de
texto do topo; figura larga cortada pela linha entre colunas; `paginas_pdf` das redações 2025-2026; tela de redação avisar
que o tema de 2008 é resumo nosso; defeitos repetidos de 2009 (Back, 20/12); tela de dúvidas aceitar tipos novos.
Sugestão à redação (não bloqueia): 2001, `descricao` do texto 1 — "pousa diante de um toco" → "chega voando diante de um toco".

---

## Registro (mais recente no fim; detalhes de 2011-2015 em `docs/status/listas/correcao_2011_2015.md`)
- 13-14/12: 2011-2015 regulares e 2ª aplicação corrigidas (método: figuras à vista, texto × PDF, amostra de texto);
  defeitos recorrentes enviados à back (arquivo acima).
- 16/12: dúvidas que dependem da Roberta reunidas em `data/enem/edicoes/duvidas.json` (aplicadas em 20/12).
- 18/12: revisão das publicadas 2016-2026 (28 corrigidas). Propostas de redação 2007-2026 e 2006 liberadas.
- 18/12: **2014 3ª aplicação** corrigida (35 questões; D2 Q099-Q101 embaralhadas, "E vazia", fórmula como figura, recortes).
  D2 Q176 fica como figura (numerais egípcios).
- 19/12: **2011 2ª aplicação** corrigida (32 questões; D2 Q107-Q108 sem a pintura de Léger, alternativas dentro do enunciado).
  Propostas de redação 2005-1998 liberadas (1998: fonte do PDF embaralhada, conferida decodificada).
- 19-20/12: 2010 e 2009 devolvidas à back duas vezes (defeitos em massa); a back consertou no script.
- 20/12: **2009 regular D1/D2** corrigida (~45 questões em `edicoes.json`, data 2026-12-20): créditos fora das figuras (D1
  Q022 Q078 Q086; D2 Q093 Q105 Q109 Q142 Q143 Q169); texto ao lado da figura em texto (D1 Q039; D2 Q137 Q173); D1 Q019 3
  figuras novas; D1 Q028 Q036 Q084 Q085, D2 Q091 Q164 Q179 (figuras); D2 Q144 Q148 Q171 Q174, D1 Q034 Q061 Q064, D2 Q129
  (alternativas). Mantidos: D2 Q172, Q086, D1 Q073, D2 Q143 (vêm do PDF). D2 Q101 anulada. Não feito: amostra visual das
  só-texto não acusadas.
- 20/12: 1998 conferida e devolvida à back; varredura de 1999-2008; pedido único "1998-2008" em `back.md`, atendido pela
  back no mesmo dia (cabeçalho "ENEM/98", alternativa E cortada, "RASCUNHO" em 2006-2008, 31 textos de apoio novos).

- 21/12: **2008 conferida (não liberada).** Método: banco temporário com 2008 (linha em `provas_liberadas.txt`, depois
  desfeita), `comparar_pdf.py 2008 2008` (Q001-Q008 saem "SEM JANELA": conferidas lendo o PDF), `painel.py` nas 22 questões
  com imagem inteira (todas fiéis ao PDF, só a Q034 com fio no pé), os 7 textos de apoio ao lado da página do PDF, e
  detectores de texto (alternativas no enunciado, "(cid:", ponto sem espaço, dígito solto, alternativa vazia/longa, linhas
  curtas). Gabaritos de 1998-2008 iguais a `gabaritos_1998_2008.json` (63/63 em todos os anos). Corrigido em `edicoes.json`:
  **Q006** A "CO oriundo da respiração das 2 árvores" → "CO₂ oriundo da respiração das árvores". Q037 (alternativas A, B, D
  vazias no texto) fica: são desenhos e a página mostra a imagem inteira. Para a back (não consertado à mão, 3+ casos ou
  impossível por `edicoes.json`): T12 (soneto com números de verso intercalados), T22 (crédito partido entre figura e texto),
  créditos dentro das figuras de T01 T30 T35 T48, Q006 Q047 Q055 Q020 (espaço faltando em créditos), Q020 Q061 (hífen +
  espaço), Q007 (marcador "(cid:377)"; o aluno vê), Q034 (fio no pé).
- 21/12: **2007 conferida (não liberada).** Ferramentas ajustadas: `comparar_pdf.py` e `painel.py` agora leem o cabeçalho
  de 2007 ("Questão11" colado; "Questão" no alto da página, que o comparador descartava como cabeçalho de página; número
  2 pt acima da palavra). Comparação texto × PDF: só textos compartilhados e títulos com letras dobradas no próprio PDF
  ("ÁÁllccooooll"). 31 imagens inteiras fiéis ao PDF, com o traço no pé (back). 8 textos de apoio vistos ao lado da página.
  Corrigido em `edicoes.json`: **Q048** nota de rodapé "“Torta II”1" e "1Torta II" → "¹" (único caso em 1998-2008). Q002
  (alternativas A e B vazias no texto) fica: são pinturas e a página mostra a imagem inteira. Para a back: traço no pé (26
  questões + T58), T27 (poema de duas colunas misturado), créditos em T23 T35 T45 T58; hífen + espaço já listado (Q017
  Q021 Q022 só-texto).
- 21/12: **2006 conferida (não liberada).** 33 imagens inteiras fiéis ao PDF (Q1, Q3, Q39 têm título-sombra, igual
  ao PDF; Q021 com traço no pé). 5 textos de apoio vistos ao lado da página (T09 e T23 ok). Questões só de texto: linhas
  curtas e marcas conferidas. Corrigido em `edicoes.json`: **Q049** vinha com as 5 alternativas coladas no fim do
  enunciado e `alternativas` vazio (único caso só-texto nos 11 anos) → separadas. Q036 "linha duplicada" do
  `checar.py` e Q044 "alt A desalinhada" ficam: são imagem inteira (padrão da figura e tabela). Para a back: T05 e Q008
  (números de verso/linha intercalados), T52 f2 (linha de texto virou figura por causa do ε), T56 (crédito na figura),
  Q021 (traço no pé); hífen + espaço da Q056 já listado.
- 21/12: **2005 conferida (não liberada).** O PDF de 2005 não tem a palavra "Questão": cada questão abre com um fio e
  o número à direita (x0 entre 138 e 148, coluna única). `painel.py` (função `recorte_sem_palavra`) e `comparar_pdf.py`
  (`sem_cab`, quando há menos de 10 "Questão" no PDF) agora leem esse formato; 2006-2008 continuam com 0 "SEM JANELA".
  39 imagens inteiras fiéis ao PDF (Q12, Q30, Q35 vistas de perto; Q44 e Q61, "alternativas sem texto", são pinturas e
  fórmulas que a imagem mostra). 4 textos de apoio vistos. Comparação texto × PDF: só textos compartilhados e Q036 (imagem).
  Corrigido em `edicoes.json`: **Q026** (linhas Freezer, Geladeira e Lâmpadas da tabela tinham ido para as alternativas
  B, D, E; enunciado reescrito com a tabela em linhas " | ") e **Q046** (pontos Braile "(cid:121)" → "●" e "·", como no
  PDF). `checar.py`: Q033 e Q036 "alt desalinhada" são imagem inteira; Q055 cid fica para a back. Para a back: poemas
  de duas colunas misturados (T01 T20 T58), pedaço de fio no pé (Q014 Q016 Q019 Q023), crédito na figura (T17), hífen +
  espaço (Q053 A).
- 21/12: **2004 conferida (não liberada).** O PDF de 2004 abre cada questão com "4." (número e ponto) em letra grande.
  `painel.py` e `comparar_pdf.py` passaram a reconhecer o número da questão pelo tamanho da letra (>= 12, fora da capa),
  regra que vale para 2004 e 2005; conferido com 2004-2008 liberadas de forma temporária: 0 "SEM JANELA" em todas, 2005
  com as mesmas 7 marcações de antes. (Atenção: o comparador só lê provas que estão em `provas_liberadas.txt`; a frase do
  registro de 2005 sobre 2006-2008 só foi testada de verdade agora.) Para 2003, 2001 e 1998 a regra não acha os números:
  olhar a página antes. 46 imagens inteiras fiéis ao PDF (Q14 e Q23, "alternativas sem texto", são gráficos e
  pinturas na imagem). 17 questões só de texto iguais ao PDF. Textos de apoio T20 e T26: poema inteiro virou só figura,
  com o crédito dentro (para a back). `checar.py 2004`: nada. Verificador `manutencao.py --so-verificar`: 593 pendências
  antes e depois (2 da 2004: Q14 e Q23, alternativas na imagem).
- 21/12: **2003 conferida (não liberada).** O PDF de 2003 abre cada questão com "04" em Garamond negrito tamanho 11 (sem
  "Questão", sem letra grande). Nova regra em `docs/status/listas/cab_sem_palavra.py`, usada por `painel.py` e
  `comparar_pdf.py`: o estilo de letra (fonte + tamanho) em que mais números de 1 a 63 aparecem é o do cabeçalho. Acha
  os 63 números, sem repetição, em 2003, 2004, 2005, 2002 e 1999 (em 2000 faltam 8, 10, 13: olhar antes). Conferido com
  2003-2008 liberadas de forma temporária: 0 "SEM JANELA"; 2005-2008 com as mesmas marcações; 2004 caiu de 4 para 1 (a
  regra anterior abria janela também no "20 e 21" das instruções; só afetava questões só de texto). 31 imagens
  inteiras fiéis ao PDF (Q35 e Q47 vistas de perto). 32 questões só de texto iguais ao PDF (Q003 e Q015 sem ponto de
  milhar, como no PDF). Textos de apoio: T04 (abertura e gráfico da Q04, usados também na Q05) ok; T24 ok; T10 (estrofes)
  e T57 (crédito na figura) para a back. Verificador: 593 antes e depois; a pendência da 2003 é Q063 "alternativa E
  vazia", que fica: questão em imagem inteira, a alternativa E (poema) aparece na imagem.
- 21/12: **2002 conferida (não liberada).** Cabeçalhos achados pelo `cab_sem_palavra.py` (63/63). 38 questões em imagem
  inteira, todas fiéis ao PDF (painéis lado a lado); Q020 e Q022 "alternativas vazias" são figuras na imagem (ficam).
  Só texto: iguais ao PDF; Q041 e Q044 marcadas pelo comparador só porque começam acima do número no PDF (texto certo,
  inclusive "254 e 255 dias", como no PDF); Q045 "palavras coladas" é a linha de pontos do próprio PDF (fica).
  Corrigida à mão: Q030 (4 marcadores • viraram "!"; único caso em 1998-2008). Para a back: Q009 termina com linha
  tracejada que pertence ao texto seguinte. Verificador: 593 antes e depois.
- 21/12: **2001 conferida (não liberada).** O número da questão em 2001 vem com cada dígito repetido 4 vezes ("8888");
  `cab_sem_palavra.py` agora junta (função `desdobrar`) e acha 63/63; `comparar_pdf.py` passou a usar o número já
  limpo (2005 conferida de novo: 7 marcações, 0 "SEM JANELA", igual a antes). 36 questões em imagem inteira, todas
  completas (número, enunciado, A-E); Q032 e Q058 "alternativas vazias" são figuras na imagem (ficam). 27 questões só de
  texto: todas as palavras existem no PDF; marcações do comparador em Q016/Q019/Q033/Q054/Q062 são da leitura em duas
  colunas (texto certo). Corrigidas à mão: Q001 (linha em branco após o título do poema), Q016 (rótulos do gráfico de
  pizza embaralhados viraram lista: Geladeira 30%, Chuveiro 25%, Lâmpadas 20%, TV 10%, Máquina de lavar 5%, Ferro 5%,
  Outros 5%). Para a back: o gráfico serve à Q16 e à Q17 e não aparece em nenhuma; a Q17 não se resolve sem ele.
  Verificador: 593 antes e depois.
- 21/12: **2000 conferida (não liberada).** Os números 8, 10 e 13 saem em Courier New no próprio PDF; o
  `cab_sem_palavra.py` agora aceita outra fonte do mesmo tamanho na coluna para os números que faltam, e só usa a coluna
  para desempatar número repetido (63/63 em 1999-2005; 1998 ainda sem 1 e 2). 2005 conferida de novo pelo comparador: 7
  marcações, 0 "SEM JANELA". 35 imagens inteiras: completas, mas muitas com a última linha cortada no pé (back); Q041 e
  Q043 "alternativas vazias" são gráficos/figuras na imagem (ficam). 28 questões só de texto: todas as palavras existem
  no PDF; Q001 e Q020 "palavras coladas" são linhas de pontos do próprio PDF (ficam). Corrigidas à mão: Q048 (texto do
  flúor e afirmações I-III estavam na alternativa E escondida da Q047) e Q047 (alternativa E). Para a back: Q012, Q038,
  Q040 sem o texto de apoio comum; aspas “ ” trocadas por "―"/"‖" em 10 questões e T52; pé cortado nas imagens de 2000 e
  2001 (este último não tinha sido visto na conferência de 2001). Verificador: 593 antes e depois.
- 21/12: **1999 conferida (não liberada).** 61 das 63 questões são imagem inteira; vistas todas (6 por folha). Q049 e
  Q063 (só texto) iguais ao PDF. Achados (todos para a back, nada à mão): (1) a fonte Symbol não vem embutida no PDF e as
  imagens saíram com símbolos trocados ("→" como "Æ" na Q009, "≤" como "£" na Q014 e Q025, "×" como "¥" na Q035, Q057
  e na 1ª linha do T03, setas como "≠" na Q056); Q025, Q035 e Q057 ficam ilegíveis; (2) texto de apoio comum sem
  rótulo fica só na primeira questão: Q004 (T03), Q015, Q021, Q023, Q026/Q027 (o texto das sombras foi parar no pé da
  imagem da Q025), Q029, Q033; (3) pedaço de linha separadora no pé de várias imagens; (4) T03 e T24 não podem ser
  feitos pela correção (`edicoes.json` não edita textos de apoio). Verificador: 593 antes e depois.
- 21/12: **1998 conferida (não liberada).** Os números 01 e 02 estão na 1ª página, que o `cab_sem_palavra.py` pulava;
  agora ela entra (63/63 em 1998-2005; 2005 conferida de novo pelo comparador: 7 marcações, 0 "SEM JANELA"). 43
  imagens inteiras completas; Q028 "alternativas vazias" são desenhos (fica); símbolos Symbol nas imagens certos. 20
  questões só de texto: todas as palavras no PDF. Corrigida à mão: Q025 (algarismos romanos lidos como ",1", ",,1",
  ",,,1", ",91"). Para a back: Q019, Q024, Q039, Q046, Q060 sem o texto de apoio comum; T31 não dá pela correção.
  Verificador: 593 antes e depois.
- 21/12: **2010 conferida (4 cadernos), não liberada.** Folhas de contato de todas as figuras e alternativas-imagem, comparador
  (21 marcações) e os itens "à mão" de `back.md`. À mão (29): reg. D1 Q004-Q006, Q066, Q080, Q082-Q084; reg. D2 Q100, Q108,
  Q121, Q138, Q142, Q148, Q150, Q152, Q153, Q165, Q167, Q168, Q180; 2ª apl. D1 Q073; 2ª apl. D2 Q091-espanhol, Q109, Q111,
  Q121, Q140, Q152, Q153. Achados para a back no item de 21/12 (2010). Verificador: 593 antes, 588 depois.
- 22/12: **1998 reconferida depois dos consertos da back (não liberada).** Banco temporário com 1998; `comparar_pdf.py
  1998 1998`: só falsos alarmes (rótulos de gráfico no texto escondido de Q057/Q062, textos de apoio fora da janela,
  Q025 com a edição à mão). 43 imagens inteiras vistas em folhas de contato: completas, sem fio nem corte no topo/pé.
  7 figuras de textos de apoio (T11 T18 T22 T25 T37 T50 T59) certas; T18 e T50 com texto junto do desenho (limite já
  registrado pela back). Ligação questão → texto de apoio: Q019 Q024 Q039 Q046 Q060 resolvidas pela back. Corrigido em
  `edicoes.json` (data 2026-12-22): **Q013** ligada ao **T11** ("Analisando o esquema" é o da usina; sem ele não tem
  resposta) e T11 `questoes` 11-13; **T31** sem as linhas "____" e com a lista de bases uma por linha (conteúdo igual
  ao PDF); **T52** "(SO2)" → "(SO₂)" (único índice químico sem subscrito em 1998). `checar.py 1998`: só Q029 "≈" (imagem,
  igual ao PDF). Verificador: 586 antes e depois. Não testado na página (só no banco gerado). Obs.: o banco do
  repositório está desatualizado em relação à classificação de 2013 (outra área); restaurado, não gerado por mim.
- 22/12: **1999 reconferida depois dos consertos da back (não liberada).** Banco temporário com 1999; `comparar_pdf.py
  1999 1999`: só textos de apoio fora da janela e rótulos de gráfico no texto escondido. 61 imagens inteiras vistas em
  folhas de contato: completas, sem fio no pé; símbolos Symbol certos (Q009 →, Q014/Q025 ≤, Q035/Q057 ×, Q056 setas).
  Figuras dos textos de apoio certas (T14 T26 T32 T35; o traço vertical do T32 e o "plantas" cortado do T35 estão no
  PDF). T03 igual ao PDF. Corrigido em `edicoes.json` (data 2026-12-22): **Q041** imagem inteira refeita do PDF
  (`regular_D1_CD1_Q041_ed1.png`, chave `imagem` da edição; o cabeçalho "Potência (MW)" e "Sistema Hidrográfico" da
  tabela saía deslocado desde a 1ª extração, não visto em 21/12); **Q037** ligada ao **T35** ("No diagrama estão
  representadas...") e T35 `questoes` 35-37; **T14** "pH⃗" → "pH" (único caso em 1998-2008; nos outros anos é vetor);
  **T24** parágrafo de José e Antônio como texto ("ao lado" → "abaixo") e figura só com o gráfico
  (`blocos/regular_D1_CD1_T24_ed1.png`), sem os fios soltos f2/f3. `checar.py 1999`: nada. Verificador: 586 antes e
  depois. Não testado na página.
- 22/12: **2000 reconferida depois dos consertos da back (não liberada).** Banco temporário com 2000; `comparar_pdf.py
  2000 2000`: só texto da própria questão acima do número (leiaute de 2000) e textos de apoio. 35 imagens inteiras em
  folhas de contato de duas colunas: completas, pé sem corte; topo de Q028/Q038/Q058/Q063 com pontinhas da linha de
  cima (mínimo, fica); Q017 termina na borda da coluna, como no PDF. Textos de apoio T11 T37 T39 T41 T52 e figuras
  certos; Q012, Q038, Q040 resolvidas pela back; aspas duplas certas. Lendo o começo de cada enunciado, achadas mais
  duas questões sem o texto comum (acima do número da anterior, leiaute "acima"): Q033 e Q055. Corrigido em
  `edicoes.json` (data 2026-12-22): **Q033** imagem inteira nova (crônica de Millôr + questão 33,
  `regular_D1_CD1_Q033_ed1.png`, campo `imagem`) e enunciado com a crônica; **Q055** idem (texto do repolho, escala,
  tabela + questão 55, `..._Q055_ed1.png`); **Q032** aspas simples "‗…‘" → "‘…’" (único caso em 1998-2008);
  **Q047** imagem inteira refeita só com a Q047 (`..._Q047_ed1.png`, chave `imagem`; tirava o texto do flúor da Q048
  e cortava a última linha). `checar.py 2000`: nada. Verificador: 586 antes e depois. Não testado na página.
- 22/12: **2001 reconferida depois dos consertos da back (não liberada).** Banco temporário com 2001; `comparar_pdf.py
  2001 2001`: só texto da própria questão acima do número e janelas vizinhas (ex.: nomes do gráfico da Q015). 36
  imagens inteiras completas, pé sem corte. T16 (gráfico de pizza, Q16-Q17) certo. Corrigido em `edicoes.json` (data
  2026-12-22): **Q023** imagem inteira nova (esquema do ciclo do enxofre, acima do nº 22, + questão 23,
  `regular_D1_CD1_Q023_ed1.png`) e enunciado com o texto do esquema ("as substâncias indicadas no esquema");
  **Q016**: retirada a minha edição de 21/12 (lista dos rótulos do gráfico no enunciado), que ficou repetida depois do
  T16; a extração nova está limpa e a imagem inteira completa. Q050 ("podem também resultar") lida inteira: tem
  texto e tabela próprios (fica). `checar.py 2001` e varredura de caracteres: nada. Verificador: 586 antes e depois.
  Não testado na página.
- 22/12: **2002 reconferida, faltando decidir 4 questões (não liberada).** Banco temporário com 2002; `comparar_pdf.py
  2002 2002`: só texto da própria questão acima do número (Q041, Q044). 34 imagens inteiras completas; 2002 não tem
  textos de apoio. `checar.py 2002` e varredura de caracteres: nada. **Sem o texto comum** (fica acima do número da
  questão anterior): Q011 (texto da fava-d'anta, acima do nº 10; a afirmação III depende dele; corrige o que eu
  disse em 21/12), Q032 (texto e tabela da corvina, acima do nº 31), Q042 (texto do Calendário Muçulmano, acima do
  nº 41), Q061 (gráfico da atmosfera, com a Q060). São 4 numa prova (7 com 2000-2001): pela regra, vão para a back;
  registrado em `problemas-front-back.md` (Back). Não corrigidas à mão. Verificador: 586 antes e depois.
- 22/12: a Roberta mandou o caso do texto comum para a back; abri uma sessão nova de back com o pedido (item 1 das
  pendências em `back.md`).
- 22/12: **2003 reconferida (não liberada).** Banco temporário com 2003; `comparar_pdf.py 2003 2003`: Q011 (poema do
  T10 contado fora do trecho), Q020 "1000c" e Q036 "106" (sobrescrito perdido no texto escondido, já registrado).
  31 imagens inteiras completas. Textos de apoio: T04 (texto + gráfico), T10 (estrofes agora certas: consertado pela
  back), T24, T57 (crédito agora como texto: consertado). `checar.py 2003` e varredura de caracteres: nada.
  **Achados (registrados, não corrigidos à mão):** Q021 precisa do texto do botulismo, que está só na Q020 (para a
  back, junto com 2002); a Q024 pergunta pelo "trecho sublinhado" e o sublinhado some no T24 (front e back:
  `problemas-front-back.md`). Q023, Q030, Q041 se leem sozinhas. Verificador: 586 antes e depois.
- 22/12: a back terminou o pedido do texto comum (commit 9dc1c41; ver 1º item das pendências em `back.md`); a
  Roberta preferiu seguir para 2004 e conferir o conserto depois (próximo passo).
- 22/12: **2004 reconferida (não liberada).** Banco temporário com 2004; `comparar_pdf.py 2004 2004`: só os poemas
  dos textos de apoio contados fora do trecho (Q021, Q027). 46 imagens inteiras completas. T20 ("Brasil") e T26
  ("Cidade grande") agora são texto, com o crédito como texto (consertado pela back; era o achado de 21/12); o
  travessão "―" (U+2015) do T20 é o do próprio PDF (fica). Enunciados lidos: nenhuma questão depende de texto de
  outra. `checar.py 2004` e varredura de caracteres: nada. Nenhuma correção à mão. Verificador: 586 antes e
  depois.
- 22/12: **2005 reconferida (não liberada).** Banco temporário com 2005; `comparar_pdf.py 2005 2005`: Q001/Q002 e
  Q059 acusam o poema do texto de apoio (no PDF ele está em duas colunas e a camada de texto mistura as linhas; no
  banco agora sai coluna por coluna: consertado pela back em T01, T20 e T58, achado de 21/12); Q036 "sexepedoemún" é
  o texto escondido dos gráficos (o aluno vê a imagem). 41 imagens inteiras completas, **inclusive a Q026** (item 3
  resolvido: a imagem está certa; a edição à mão do texto escondido segue necessária, porque a extração continua
  misturando a tabela com as alternativas). Q046 (Braile) também segue precisando da edição à mão ("(cid:121)").
  T17: crédito agora como texto (consertado); a linha "Dados: pesos moleculares…" continua dentro da figura (fica;
  o aluno vê). "nᵒ 6" do T17 é o "º" do PDF. `checar.py 2005`: Q033 e Q036 "alternativa desalinhada?" são questões em
  imagem inteira, certas na folha de contato. Varredura de caracteres: nada. Nenhuma correção nova. Verificador:
  586 antes e depois.
- 22/12: **2006 reconferida (não liberada).** Banco temporário com 2006; `comparar_pdf.py 2006 2006`: só textos de
  apoio contados fora do trecho, rodapé ("PROVA 2006", "PÁGINA 16") e texto escondido de mapas (Q022). 39 imagens
  inteiras completas; o traço no pé da Q021 (achado de 21/12) sumiu. Achados de 21/12 consertados pela back: T05
  (números dos versos agora no começo da linha, estrofes certas; o título "Aula de português" é figura por ter sombra
  no PDF, fica), Q008 (números das linhas no começo da linha, como pedem as alternativas "ℓ.1"), T52 (a linha "A
  eficiência energética ε…" voltou a ser texto; só a fórmula é figura), T56 (crédito como texto). Q049: a edição à
  mão segue necessária (a extração ainda cola as alternativas no enunciado). `checar.py 2006`: Q036 "linha
  duplicada" e Q044 "alt A desalinhada?" são questões em imagem inteira, certas na folha de contato. Varredura de
  caracteres (inclusive hífen + espaço nas alternativas): nada. Nenhuma correção nova. Verificador: 586 antes e
  depois.
- 22/12: **2007 reconferida (não liberada).** Banco temporário com 2007; `comparar_pdf.py 2007 2007`: só textos de
  apoio contados fora do trecho, títulos ("Lucro na adversidade", "Macunaíma") e texto escondido de gráficos. 33
  imagens inteiras completas; **o traço escuro no pé (26 de 31 imagens em 21/12) sumiu**. Achados de 21/12
  consertados pela back: T27 ("O canto do guerreiro" agora coluna por coluna, estrofes certas; "Macunaíma (Epílogo)"
  sem linhas em branco a mais), créditos de T23, T35, T45 e T58 agora como texto (T23 inteiro), pé da figura do T58
  limpo. Q048: a edição à mão (nota "¹") segue necessária. `checar.py 2007` e varredura de caracteres: nada. Nenhuma
  correção nova. Verificador: 586 antes e depois.
- 22/12: **2008 reconferida (não liberada).** Banco temporário com 2008; `comparar_pdf.py 2008 2008`: só textos de
  apoio contados fora do trecho, texto escondido de gráficos (Q029, Q047) e palavras do T01 "ausentes do PDF" que estão
  no PDF (alarme falso; o T01 confere com a página 3). 27 imagens inteiras completas. T12 (soneto): números dos versos
  1, 4, 7, 10 e 13 no começo da linha, estrofes certas. T01 (A Ema) com as duas figuras e os créditos como texto.
  Q006: a edição à mão segue necessária (o "₂" do CO₂ ainda cai no fim da alternativa A). `checar.py 2008` e varredura
  de caracteres: nada. Nenhuma correção nova. Verificador: 586 antes e depois.
- 22/12: **conserto da back de 22/12 conferido (commit 9dc1c41) e 2002 fechada (não liberada).** Banco temporário com
  1998, 2001, 2002 e 2003. Os 8 textos de apoio novos existem e estão ligados às questões certas: 1998 T03 (Q003-Q005,
  "Aí, Galera" inteiro com a introdução e o crédito), 2001 T10 (Q010-Q011) e T49 (Q049-Q050), 2002 T10 (fava-d'anta),
  T31 (corvinas: texto + tabela em figura + crédito), T41 (calendário muçulmano), T60 (texto + gráfico dos gases com
  a legenda), 2003 T20 (botulismo; "100⁰C" repete o zero sobrescrito do PDF). As imagens inteiras que ficaram (1998
  Q005, 2001 Q010 e Q050, 2002 Q011 e Q042) começam no número da questão, sem repetir o texto comum; as apagadas (2002
  Q031 e Q060, 2003 Q020) viraram questões em texto com as 5 alternativas. Minhas edições à mão ficaram intactas. Com
  isso o item 1 (reconferir 1998-2008) está feito. Verificador: 586 antes e depois.
- 22/12: **2010, parte 1 da reconferência (regular D1; não liberada).** Banco temporário com os 4 cadernos;
  `comparar_pdf.py 2010 2010` e `checar.py 2010` nos 4 (só textos de figura, rodapé "Rascunho" e o falso Q009 da 2ª
  apl. D2, a apagar na parte 3). Q075 (mapa à parte, texto e trechos I-IV agora texto) e Q082 (texto em volta da
  equação e do gráfico) certas depois do conserto 8a da back. Corrigido à mão em `edicoes.json` (`blocos`): **Q075**
  linhas em branco no meio dos trechos II e IV (vinham da coluna vizinha); **2ª apl. D1 Q018** linha em branco no
  meio do título "Vilhena… no / século XVIII…" (único outro caso em 2010, procurado nos 4 cadernos). **Para a back**
  (ver `back.md`): linha de texto que virou figura (reg. D1 Q053, Q067, Q073; 2ª apl. D2 Q168; minha edição da Q073
  foi desfeita pela regra dos 3 casos) e **gabarito marcado em verde** nas imagens do PDF "PV" (2013 regular D1, 52 de
  52 imagens, **já liberado**; 2010 2ª aplicação, todas; 3 recortes). Verificador: 586 antes e depois.
- 22/12: **2010, parte 2 da reconferência (regular D2; não liberada).** Mesmo banco temporário. `comparar_pdf.py`:
  só textos de figura e falsos alarmes (Q093-espanhol e Q126: texto-base dividido com a questão anterior; Q131
  "fi elmente" partido no PDF; Q177 expoentes colados). `checar.py`: só "rótulo?" em fim de frase antes de figura.
  "as homens" (Q132 D) está assim no PDF. Conferidas à vista as 16 questões mudadas pelo conserto 8a (painel PDF ×
  figuras) e as outras 33 figuras do D2 (folha de contato): certas. Figuras baixas e largas (Q152, Q168, Q170) são
  fórmulas e tabela; linhas em branco só depois de título. Corrigido à mão em `edicoes.json`: **Q095-inglês** foto
  inteira do cartão-postal (`regular_D2_CD7_Q095_ingles_ed1.png`), crédito e parágrafo "Os cartões-postais
  costumam ser ... tem o propósito de" como texto, alt. B "cartões-postais" sem espaço; **Q153** "π ~= 3" ->
  "π ≅ 3" (único caso em 2010). Verificador: 586 antes e depois.
- 22/12: **2010, parte 3 da reconferência (2ª aplicação; não liberada).** Mesmo banco temporário. 1º dia: Q011,
  Q012, Q052 (tabela de fios agora figura com texto em volta) e Q060 (só o fluxograma é figura) certas depois do
  conserto 8b. Corrigido à mão em `edicoes.json`: **Q010** crédito "Disponível em: http://www4.fct.unesp.br…" saiu
  de dentro do mapa e virou texto (`reaplicacao_D1_CD1_Q010_ed1.png`), alt. E "Centro-Oeste" sem espaço; **T11**
  título em 2 linhas "RELAÇÃO ENTRE PRODUÇÃO E ÁREA PLANTADA / NO BRASIL 1980-2008" e gráfico sem a 2ª linha
  (`reaplicacao_D1_CD1_T11_ed1.png`). 2º dia: alternativas-imagem das Q136 Q137 Q146 Q154 Q163 Q164 Q165 Q177
  certas (cada letra com a sua); **Q009** falsa apagada (`"apagar": true`; a Q091-espanhol está completa). Comparador
  e `checar.py`: só os conhecidos (texto-base dividido, números de tabela em figura, "rótulo?" em fim de frase); Q110
  são duas tirinhas seguidas, como no PDF. **Para a back** (anotado em `back.md` e `problemas-front-back.md`): 2ª apl.
  D2 Q159, Q160, Q164 também têm linha de texto que virou figura (mesmo pedido da Q168); fiapos cosméticos nas
  alternativas fatiadas das Q136 B/D e Q137 A-D. Verificador: 586 antes, 585 depois (saiu a Q009 falsa).
- 22/12: **pedidos 5 e 6 (2014 3ª aplicação, liberada).** `edicoes.json`: D2 **Q148** gabarito A (oficial) -> **E**
  (decisão da Roberta; nota com o motivo); D1 **Q052** alt. E "I Al ₃." -> "AlI₃.". Conferido que no banco gerado só
  mudam essas duas (fora os campos de fichas já commitados pela sessão de fichas, que não regravei no
  `banco_questoes.js`: as duas correções entram no banco na próxima geração). Verificador: 585 antes e depois.
- 22/12: **2016 2ª aplicação, 1º dia (CD2 amarelo; não liberada).** Banco temporário com `2016/segunda_D1_CD2` e
  `segunda_D2_CD7`. Comparador: só texto dentro de figura (Q024 mapa, Q074 ciclo, Q084 gráfico) e "SOₓ" (Q046, x
  subscrito no PDF). `checar.py`: Q053 e Q082 "rótulo?" falsos. **Q006** certa (5 mapas como alternativas, na ordem;
  gabarito B). **Q070** corrigida à mão: o "V" do eixo estava solto no texto; gráfico recortado de novo com ele
  (`segunda_D1_CD2_Q070_ed1.png`). Demais 30 figuras e alternativas-imagem (Q050 óculos, Q066 tabelas) conferidas em
  folha de contato: certas. **Para a back**: Q055 (2 primeiras linhas) e Q090 (pergunta "A razão das massas M/m é")
  viraram figura, mesmo pedido de 2010. **Item 7 (Q052)**: a página mostra "Anulada pelo INEP / sem resposta
  oficial"; dizer que o Inep pontuou como A exige mudança de front; **decisão da Roberta: pedir aviso ao
  front** (pedido em `front.md` e `problemas-front-back.md`). Verificador: 585 antes e depois.
- 22/12: **2016 2ª aplicação, 2º dia (CD7 azul; não liberada).** Comparador e `checar.py`: avisos de texto dentro de
  figura (Q122, Q167, Q168 com números dos mosaicos da Q167, Q175, Q177) e "rótulo?" falsos (Q096, Q136, Q137, Q156,
  Q158, Q172, Q175). Certas: Q096, Q105 (infográfico em 2 figuras + texto), Q121 ("_sublinhar_" e "*grifar*" são
  literais; aviso no pedido do subscrito em `front.md`), Q165 e Q169 (alternativas-imagem), Q167, Q168, Q175 (tabela
  como figura) e as outras 49 figuras na folha de contato. Corrigido à mão em `edicoes.json`: **Q122** carta passada
  de figura para texto; **Q150** alt. D recortada inteira (`..._Q150_altD_ed1.png`); **Q151** desenho do terreno e do
  rio em uma figura só (`..._Q151_ed1.png`); **Q161** "x (metro)" de volta na figura (`..._Q161_ed1.png`) e linha em
  branco tirada da lista. **Para a back**: Q156, Q171, Q176 (linha com fórmula virou figura; Q176 é o alerta
  "fórmula recortada como imagem" da extração). Verificador: 585 antes e depois.
- 22/12: **2016 2ª aplicação LIBERADA** (decisão da Roberta). `provas_liberadas.txt` + `gerar_banco.py`: entraram 185
  questões (90 + 95), nenhuma sumiu. Fora de 2016 mudaram só `dificuldade` (1 573, reescala), os campos de fichas já
  commitados pela sessão de fichas (639 de 2013-2014) e os pedidos 5 e 6 (2014 3ª apl. Q148 e Q052). Nada publicado.
  Verificador: 585 antes e depois.
- 22/12: **reconferência dos consertos da back (verde e linha que virou figura).** `gerar_banco.py`: 6 670 questões antes
  e depois, nenhuma entrou nem saiu; mudaram só 4, todas da 2016 2ª apl.: D1 Q055, Q073, Q090 (texto) e D2 Q104
  (sublinhado `++…++` nas alternativas, conserto da back; não reconferi). 2010 visto em banco temporário fora do
  repositório; 1998-2008 e 2010 continuam não liberados. **Verde:** contados os pixels de todas as imagens da 2010 2ª
  apl. D1 (126) e D2 (189) e da 2013 reg. D1 (156): nenhuma com verde; o mesmo teste acusa 30 de 30 imagens antigas
  sorteadas; 8 vistas à vista. **Linha que virou figura**, banco × PDF à vista, certas: 2010 reg. D1 Q053 ("PO₄⁻³", com o
  sinal antes do 3, está assim no PDF), Q067, Q073; 2ª apl. D2 Q159, Q160, Q164 (alternativas renumeradas, cada letra com
  a sua), Q168; 2016 2ª apl. D1 Q055, Q073, Q090 (figura só com as balanças). Todas as imagens citadas existem.
  **Não consertadas:** 2016 2ª apl. D2 Q156, Q171, Q176 (pedido detalhado em `back.md`). Verificador: 585 antes e depois.
- 22/12: **2016 2ª apl. D2 Q156, Q171, Q176 certas** (a Roberta pediu que esta sessão fizesse também a parte da back; como
  foi feito: `back.md`). Texto × PDF e as 2 figuras à vista; no banco regerado (6 670) só elas mudaram; todas as
  imagens da 2016 2ª apl. existem. Nada liberado nem publicado. Verificador: 585 antes e depois.
- 27/12: **pedidos 8 a 11 (2012 2ª apl. D2 CD6, liberada).** Gabarito trocado em `edicoes.json` por decisão da Roberta
  (26/12): Q146 C -> **D**, Q147 D -> **C**, Q157 A -> **D**, Q158 D -> **A**, Q167 E -> **D**, Q168 D -> **E**, Q179 E -> **D**,
  Q180 D -> **E**. Conferido no enunciado e nas figuras: as oito letras novas são as que resolvem as questões. Banco regerado
  (6 670 antes e depois): pela troca, só mudam essas oito (gabarito e a marca de editada); entraram junto as 20 fichas de
  2011 reg. D1 já commitadas pela sessão de fichas e ainda fora do banco. **As fichas das oito estão liberadas para a
  sessão de fichas.** **Habilidade/TRI: não mexi, falta a Roberta decidir.** O texto das habilidades combina melhor com a
  questão vizinha nos 4 pares (ex.: H20 "gráfico cartesiano" está na Q167, a dobradura; H7 "figuras planas" na Q168, o
  gráfico), o que indica que habilidade, dificuldade e TRI também estão trocadas. É inferência pelo texto: não deu para
  conferir nos microdados (o site do Inep está bloqueado na rede desta sessão). Nada publicado. Verificador: 586 antes e depois.
- 27/12: **2020 digital, D1 CD1 e D2 CD7 (não liberada).** Conferidas as 185 com os PDFs do Inep: gabarito 185/185 (D2 Q157
  anulada, como no oficial); texto comparado por script nas 185; as 76 com imagem vistas uma a uma. Resultado: 15 com
  defeito no texto ou na imagem, 33 com texto quebrado no meio, 100 só sem formatação, 37 certas. As suspeitas de figura do
  `download.md` eram falsas, menos D2 Q107 e Q143 (linha que virou figura). Nada corrigido à mão: os defeitos se repetem em
  3 ou mais questões e foram para a back. `edicoes.json` e `provas_liberadas.txt` não mudaram. Verificador: 586 antes e
  depois.
- 27/12 (tarde): **2020 digital consertada, a pedido da Roberta, e reconferida (não liberada).** As 48 questões (15 + 33)
  vistas lado a lado com a página do PDF: texto, alternativas e quebras certos. Nas 185, o teste de quebra no meio do
  parágrafo caiu de 35 para 0 e nenhum parágrafo ficou emendado. **Nomes de figura que mudaram** (regra da extração): D2 Q107
  (tabela agora `f1`), Q121 (alternativas `f6`-`f10`), Q143 (`f6`-`f10`), Q159 (`f6`-`f10`). Uma edição em `edicoes.json`:
  D2 Q108 ("superbactérias", partida no fim da linha do PDF). Verificador: 586 antes, 585 depois (saiu a D2 Q162).
- 27/12: **habilidade/TRI dos pedidos 8 a 11 conferidas nos microdados de 2012 (o acesso ao Inep voltou; corrige o registro
  acima). Nada mudado: falta a Roberta decidir.** No `ITENS_PROVA_2012.csv`, os oito itens só aparecem na prova 156 (cinza),
  com os mesmos gabaritos, habilidades e TRI que o banco usa: o script leu certo, a troca vem do arquivo do Inep. Nas
  respostas de 84 candidatos dessa prova (achados nas primeiras 964 mil linhas; não é o arquivo todo), a letra mais
  marcada na Q179 é D (42) e na Q180 é E (51), as letras novas; o gabarito do Inep (E e D) teve 5 e 7. Entre os 30 de
  maior nota, a letra nova também é a mais marcada em Q146 (11), Q147 (13) e Q168 (8), e empata em Q167 (10 D, 10 C); na
  Q157 e na Q158 as respostas não ajudam (2 e 8 de 30). **Conclusão (inferência forte):** a linha inteira do item (gabarito,
  habilidade, TRI) está na posição vizinha nos 4 pares; o arquivo não traz o texto do item, então não há prova direta.
  **Cuidado com a nota:** `oficial/2012_reaplicacao_D2_CD6.json` registra que a nota oficial é reproduzida (46 candidatos, erro
  máx. 0,047) com o gabarito do arquivo; logo o Inep parece ter corrigido esta prova com os pares trocados, e a
  calculadora, com as letras certas, não repete a nota oficial nessas oito.
- 27/12: **habilidade, dificuldade e TRI trocadas dentro dos 4 pares (pedidos 8 a 11).** Em `edicoes.json` (campos `habilidade`,
  `dificuldade`, `tri`), sem mexer em script nem em `data/enem/oficial/`. Agora: Q146 H4, Q147 H12, Q157 H6 (Mediana ->
  Difícil), Q158 H9 (Difícil -> Mediana), Q167 H7 (Mediana -> Fácil), Q168 H20 (Fácil -> Mediana), Q179 H24, Q180 H15. Apoio
  a mais para Q157/Q158: só 2 de 84 candidatos marcaram D na Q157, o que combina com o item mais difícil do par. No
  banco regerado, a troca só muda essas oito. Verificador: 586 antes e depois. **Fichas:** usar a habilidade do banco; o aviso da
  regra 10 vai pedir a antiga nas oito, porque `comentarios.py` lê `data/enem/oficial/` (anotado em `problemas-front-back.md`).
- 31/12: **pedido 13, 2011 2ª apl. D2 Q153: gabarito A (oficial) -> D em `edicoes.json`, com o sim da Roberta.** Os 5 gráficos
  estão na ordem da prova (imagem da página do caderno 6 cinza guardada no projeto). A = 12 + 3T/8 é reta por (0, 12) e
  (8, 15): só a D. O INEP descartou o item da nota (a TRI não convergiu), como na Q163. O PDF não traz gabarito e a página do INEP
  não lista gabarito da 2ª aplicação; o arquivo de microdados não foi reaberto nesta conferência. Habilidade (H15) mantida.
  No `banco_questoes.js` só mudou a letra da Q153, igual ao que o `gerar_banco.py` produz; as fichas feitas desde 27/12 ainda não
  estão nesse arquivo e entram quando ele for gerado de novo.
- 31/12: **pedido 12, 2011 2ª apl. D1 Q20: gabarito C mantido, por decisão da Roberta. Nada muda no banco.** Caderno 3 branco, 2ª
  aplicação; alternativas na mesma ordem da prova (texto do PDF lido em resumo, sem ver a imagem da página). O PDF não traz gabarito
  e o arquivo de microdados não foi reaberto; Descomplica e Plataforma Assaad, páginas abertas em 31/12, dão C. O item não foi
  descartado da nota (ao contrário da Q153 e da Q163), e a dúvida é de interpretação, não de conta.
  **Ressalva para a ficha:** explicar por que a D parece a resposta (o texto descreve a quebra de máquinas) e que a C só se sustenta
  lendo "principal consequência" como o ganho duradouro da luta operária; dizer ao professor que os sindicatos foram proibidos
  na Inglaterra até 1824 (Combination Acts), o que enfraquece a C para "as primeiras décadas do século XIX".
