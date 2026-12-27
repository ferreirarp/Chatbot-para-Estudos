# Situação: sessão back

## RESUMO PARA RETOMAR (atualizado em 22/12/2026; ler antes de continuar)
**22 e 23/12, quebras de linha do PDF, banco e página (pedido direto da Roberta, regra aprovada por ela): PRONTO.** Nada em andamento.
`gerar_banco.py` agora chama `scripts/juntar_linhas.py` depois das edições. Os JSONs extraídos não mudaram. O que a
correção reconfere está na seção "Quebras de linha do PDF" (mais abaixo). Verificador: 585 antes e depois, mesma lista.

**Sessão de 22/12 (pedidos diretos da Roberta) encerrada. Nada em andamento, nada sem commit.** Feito (detalhes no
1º item de "Pendências abertas"):
- 2005 Q024: título do gráfico cortado no topo (e moldura da 2005 Q015): `ajustar_bordas()`.
- Sublinhado do PDF vira `++trecho++` no texto e a página (`questoes.html`, autorizada pela Roberta) mostra
  sublinhado: 1998-2008 em todo texto (2003 T24/Q024 e outros ~95 trechos); 2009+ só em questão que cita
  "sublinhad" (hoje só 2016 segunda D2 Q104). Função `marcar_sublinhados()` em `extrair_prova_regular.py`.
- Conferidas 2016 segunda D2 Q104 (consertada) e Q121 (sem defeito).
Pendências que ficaram (decisão da Roberta): item (2) da correção em `problemas-front-back.md` (sublinhado) pode
ser marcado resolvido por ela; sublinhado de ênfase em 2009+ fora das questões que citam "sublinhad" não é marcado
(de propósito). PDFs de 2009+ estão em `.cache/enem/` (não vão para o git); rascunho de comparação em
`.cache/rascunho/` (pode apagar). Verificador: 585 (22/12). Próximo passo: só com pedido novo.
**22/12, sessão nova (pedido da correção): texto comum sem rótulo em 1998-2008: PRONTO** (1998 Q03-05, 2001 Q10-11 e
Q49-50, 2002 Q10-11, Q31-32, Q41-42, Q60-61, 2003 Q20-21; detalhes no 1º item de "Pendências abertas"). Nada liberado.

**Sessão de 21-22/12 encerrada.** Pedido da correção de 21/12 (1998-2008 e 2010) feito e enviado (consertos 1-8,
último commit 9bed04d). Nada em andamento, nada sem commit. Próximo passo da back: só quando a Roberta escolher um item
de "Pendências abertas" (abaixo) ou chegar pedido novo. Verificador: 586 pendências (22/12).
**22/12, sessão nova (pedido da download): escala de notas do `importar_microdados.py`: ENCERRADO.** Nada em
andamento, nada sem commit (último commit 460de26). Detalhes na seção "Escala de notas" abaixo. Em resumo:
- Conserto: o script reaproveita a escala gravada de cada área e nunca apaga uma área (`--refazer-escala` força o
  cálculo; se falhar, fica a antiga). Rodado na 2016: só `2016_segunda_D1_CD2.json` mudou (45 notas de CN).
- Achado: a 2016 2ª aplic. D1 Q52 ("Anulado" no PDF) foi contada pelo Inep com gabarito A. Aviso deixado em
  `correcao.md` (item 7); decisão da Roberta: só avisar, o script não muda.
- Escalas que faltam (2011 CN, 2013 MT, 2017 CH/CN/MT, 2018 CN, 2019 MT): diagnóstico e investigação extra sem
  conserto possível (parâmetros publicados não reproduzem as notas). **Decisão da Roberta: ficam sem nota
  equivalente**; motivo no código (`SEM_ESCALA`) e no campo `sem_escala` dos arquivos de escala. Rascunho de pedido ao
  Inep (`docs/status/pedido-inep-parametros.md`) guardado, sem uso.
- Pedido à front registrado em `problemas-front-back.md` (Front, 22/12): trocar a mensagem "Ainda não calibrada" nessas
  ~620 questões. A Roberta decide quando.
- Verificador: 586 antes e depois. Próximo passo da back: nenhum; só quando chegar pedido novo.

**PEDIDO DE 21/12 ATENDIDO (22/12/2026), pronto por ano** (detalhes nos consertos 1-8 abaixo; a correção confere e
libera):
- **1998: pronto.** Textos de apoio T31 etc.: a correção já pode editar pelo `edicoes.json` (conserto 1).
- **1999: pronto.** T03 e T24 idem.
- **2000: pronto**, exceto a imagem inteira da Q047 (última linha cortada), não regravada porque tem correção à mão.
- **2001: pronto**, exceto a imagem inteira da Q016 (mesmo motivo).
- **2002, 2003, 2004, 2006, 2007, 2008: pronto.**
- **2005: pronto**, exceto a imagem inteira da Q026 (mesmo motivo).
- **2010: pronto**, exceto a reg. D2 Q095-ingles (uma questão só; pedida à correção como edição à mão). Questão falsa
  2ª apl. D2 Q9: sai com o `apagar` do `edicoes.json` (conserto 1), gravado pela correção.

**Pedido original (correção, 21/12/2026):** consertar no script os defeitos achados na correção de **1998-2008 e 2010** (nenhum desses anos foi liberado). Lista completa e exemplos: itens de 21/12 em `docs/status/problemas-front-back.md` (seção Back, um por ano). Principais: texto/figura de apoio comum que fica só na 1ª questão (1998-2001; 2010 "Figura para as questões" / "responda às questões N e M"); símbolos da fonte Symbol trocados nas imagens de 1999; pé da imagem cortando a última linha (2000, 2001); aspas trocadas em 2000; questão inteira numa imagem (2010, 10 questões); alternativas-imagem repetidas (2010, 9); questão falsa 2010 2ª apl. D2 Q9; textos de apoio 1998 T31, 1999 T03 e T24 (a correção não edita textos de apoio). Ao terminar, marcar "pronto" aqui, por ano. A correção já corrigiu à mão o que está listado em cada item (não desfazer).

**Andamento do pedido (21/12):** consertos em ordem combinada com a Roberta: 1. `edicoes.json` edita textos de apoio e
apaga questão; 2. texto/figura comum só na 1ª questão (1998-2001, 2010); 3. Symbol nas imagens de 1999; 4. pé da imagem
(fios, traços, última linha cortada); 5. crédito na figura dos textos de apoio; 6. poemas (colunas, números de verso,
linhas em branco); 7. detalhes de texto (aspas 2000, hífen+espaço, espaço em crédito, cid, linha com ε/π como figura);
8. 2010 (questão inteira numa imagem, alternativas-imagem repetidas).
- **1: PRONTO** (`gerar_banco.py`: `aplicar_edicao_texto()` e `apagar` em `aplicar_edicoes()`; `manutencao.py` pula a
  questão apagada). Banco gerado idêntico ao do script antigo; testado com edições fictícias fora do repositório. Formato
  avisado no topo de `correcao.md`. Anos ainda não liberados: nada muda no banco até a correção gravar as edições.
- Verificador: 593 pendências antes (último registro), 588 agora; a queda vem das correções à mão já gravadas pela
  correção, não desta mudança (Q009 sai da conta quando a correção gravar o `apagar`).
- **2a (1998-2001): PRONTO.** Só a lista conferida `docs/status/listas/textos_compartilhados_1998_2008.json` mudou
  (tipo "acima": nesses anos o número fica ao lado da pergunta, abaixo do apoio; "dentro" não serve). 13 textos novos
  ou ampliados: 1998 T18 T45 T59 (novos), T22→Q24, T37→Q39; 1999 T14 T20 T22 T26 T28 T32; 2000 T11 T37 T39; 2001 T16
  (2001 passa a ter `textos_base`). Antes × depois: só as questões da lista mudaram (e 1999 Q25 E perdeu o texto das
  sombras); 63/63 com 5 alternativas nos 4 anos. Figuras novas conferidas à vista. Imagens apagadas: 1998 Q059 e
  2000 Q011 (sem referências). Limites: 1998 T18 e 1999 T26 têm texto ao lado de desenho dentro da figura; 1998 Q018
  com um pedaço da base da balança no topo da imagem (conserto 4).
- **2b (2010): PRONTO.** `extrair_prova_regular.py`: "Figura/Gráfico/Quadro para as questões N e M" vira título de
  texto de apoio (só perfis de 2010, `FUNDO_2010`); nova lista conferida `docs/status/listas/titulos_texto_base_conferidos.json`
  para avisos ilegíveis no PDF (fonte "(cid:N)"): 2010 2ª apl. D1 "A partir do gráfico a seguir, responda às questões 11
  e 12" (p. 4). `estruturar_questoes.py`: `TITULO_TEXTO_BASE` tira também esses dois títulos do texto. Antes × depois: 2010
  D2 (os dois) iguais; 1998-2008 iguais ao repositório; só mudaram Q004-Q006 (reg. D1) e Q010-Q012 (2ª apl. D1).
  **Gravado só a 2ª apl. D1** (Q010 E volta a ser texto; T11 com o gráfico, ligado a Q011-Q012; imagem apagada
  `reaplicacao_D1_CD1_Q010_f2.png`, sem referências). **Reg. D1 não gravada**: Q004-Q006 têm correção à mão em
  `edicoes.json` (regra: não gravar por cima); a extração nova dela daria T05 (figura da erosão) ligado a Q005-Q006 e
  a Q004 E sem a figura. Se a correção quiser trocar a edição à mão pela extração, pede aqui. Limite: o T11 tem a 2ª
  linha do título ("NO BRASIL 1980-2008") dentro da figura (mesmo defeito da reg. D2 Q167).
- **3 (1999, símbolos da fonte Symbol nas imagens): PRONTO.** `extrair_prova_antiga.py` (`symbol_padrao`): a Symbol de
  1999 vem sem a fonte embutida; o script grava no cache uma cópia do PDF com ela declarada como fonte padrão
  (`.cache/enem/1999/1999_amarela_symbol.pdf`) e desenha as imagens por essa cópia; o texto continua lido do
  original (lido pela cópia piorava). Antes × depois 1998-2008: todos os JSON iguais; mudaram só 7 imagens de 1999
  (Q009, Q025, Q035, Q056, Q057, T03_f1, T14_f2 — quadro dos indicadores da Q014), conferidas à vista: →, ≤, ×, ↑
  certos. Gravadas (1999 sem correção à mão). 3 imagens de 2003/2007 saíram com ~50-550 pixels de borda de letra
  diferentes, mas o script antigo rodado sozinho dá o mesmo: é efeito da ordem de execução no desenho, não do
  conserto; não gravadas. Resto (vai com o 7): o texto escondido de busca de Q009/Q025/Q035/Q057 ainda tem "®",
  "£", "´" no lugar de →, ≤, ×.
- **4 (pé e topo das imagens inteiras, 1998-2008): PRONTO.** `extrair_prova_antiga.py` (`ajustar_bordas`, só para a
  imagem inteira; o texto não muda): topo e pé de cada pedaço pelo conteúdo da questão (letras e desenhos com centro
  dentro). Não conta: fio de separação (traços de até 1,5 pt que, na mesma altura, somam 10% da largura ou mais),
  exceto borda de quadro (ponta de traço vertical da questão); no 1º pedaço, desenho que começa acima da borda;
  pedaço sem conteúdo sai (faixa de topo de coluna: 2006-2008). O pé desce até 1,8 pt quando a letra passa do corte
  (2000, 2001). Resolve: fios de 1998, 1999, 2000 Q059, 2001, 2002 Q009, 2005 Q014/Q016/Q019/Q023; traço de 2007
  (26 questões) e 2006 Q021; última linha cortada (2000, 2001); 1998 Q018 (base da balança); fio duplo do cabeçalho
  de 1999 no fim das questões que mudam de página. Antes × depois 1998-2008: JSON todos iguais; ~410 imagens
  mudaram (quase todas só perdem branco de sobra); medidas as faixas tiradas e postas com tinta e conferidas à vista
  ~45 (incl. as listadas pela correção e tabelas de 2006). Gravadas 410 (5 de 2003/2007 diferiam do repositório só
  pelo ruído de desenho do conserto 3). **Não gravadas (correção à mão no texto):** 2000 Q047 (última linha
  cortada), 2001 Q016, 2005 Q026. Não incluído: figuras recortadas dos blocos (ex.: pé da figura da 2007 T58).
- **5 PRONTO (21/12):** crédito dentro da figura dos textos de apoio (1998-2008) vira texto, abaixo (ou acima) da
  figura. `estruturar_questoes.py`: `CREDITO_FORA` e `FIO_DE_TABELA_NAO_E_FRACAO` (desligados por padrão; ligados só
  em `extrair_prova_antiga.py`) e `_tirar_credito` (linha com marca de fonte, linha menor alinhada à direita, ou 1ª
  linha de crédito de duas; só sai se não houver desenho embaixo dela, para não tirar linha de tabela). Mudaram 12
  textos de apoio: 2003 T57, 2005 T17 (crédito no topo), 2006 T56, 2007 T23/T35/T45/T58, 2008 T01 (f1 e f2)/T22/
  T30/T35/T48; 13 figuras regravadas (mesmos nomes), nenhuma apagada. Questões (JSON) de 1998-2008 iguais; 2010
  regular D1 igual ao commit anterior. Conferidas à vista as 13 figuras (topo e pé). Verificador: 587 antes e depois.
  Fica na figura: crédito que é parte do desenho (ex.: "Fonte: Ministério da Saúde/SUS" dentro do gráfico da 2008 T48).
- **6 PRONTO (22/12):** poemas (1998-2008). `estruturar_questoes.py`: `POEMA_ANTIGO` (desligado por padrão; ligado
  só em `extrair_prova_antiga.py`) com `_numeros_de_verso` (número da margem vai para a frente do verso), `_colunas`
  (coluna da esquerda inteira, depois a da direita), `_versos` (linha em branco só onde o espaço vertical é maior, na
  volta para a 2ª coluna ou depois de crédito) e `_sem_moldura` (quadro isolado só de texto não é figura); em
  `gravar_textos_base`, poema numerado de 3 em 3 ganha `estilo: "linhas"` e o crédito vira bloco próprio. Mudaram 10
  textos de apoio: 2003 T10, 2004 T20 e T26 (agora texto; figuras `T20_f1` e `T26_f1` apagadas, sem outras
  referências), 2005 T01, T20, T58, 2006 T05, 2007 T27, 2008 T12 e 1998 T31 (saíram 2 linhas em branco soltas da
  lista "Bases nitrogenadas"). Questões (JSON) e demais imagens de 1998-2008 iguais; 2010 regular D1 igual.
  Conferidos no PDF os espaços de 2005 T20 e T58 (as linhas em branco seguem o original, mesmo onde o poema não tem
  estrofe). Verificador: 587 antes e depois. Fora: 2006 Q008 e a linha vazia no estilo "linhas" (Front, registrados
  em `problemas-front-back.md`).
- **7 PRONTO (22/12):** detalhes de texto (1998-2008). `extrair_prova_antiga.py`: `corrigir_caracteres` (antes de
  qualquer leitura; não muda imagens): fonte Symbol pela tabela Adobe (`SYMBOL_ALTO`: 1999 "®"→"→", "£"→"≤", "´"→"×";
  1998 "(cid:176)"→"°", "(cid:223)"→"⇓", "(cid:190)"→"—"; letras gregas, 1998 Q029 "2p R"→"2π R"), "(cid:N)"
  conferidos no PDF (`CID_CONHECIDO`: 2005 Q055 e 2008 Q007 "•", 2008 Q024 "μ") e aspas de 2000 (fonte Franklin
  Gothic: "―"/"‖"→"“"/"”"); hífen de palavra composta no fim da linha da alternativa junta sem espaço; tolerância de
  espaço proporcional à letra (`x_tolerance_ratio=0.25`: "et al. O", ". In:", "GTÁGUAS, MPF"; de quebra "os filhos",
  "1983 1987" em 2007). `estruturar_questoes.py`: `TEXTO_ANTIGO` (letra grega maior que a linha não a faz fórmula:
  2006 T52). 47 itens mudaram (lista no aviso de `correcao.md`); imagens apagadas: 1998 T31_f1 e f2 (setas viraram
  "⇓" no texto), 1999 T03_f1 (1ª linha agora é texto), 2006 T52_f3 (a fórmula passou a ser a T52_f2); sem outras
  referências. Ficam: 2002 Q023 e 2006 Q053 "´" (está assim no PDF), 2004 Q022/T20 "―" (travessão de verdade),
  2005 Q046 "(cid:121)" (Braile, correção à mão), 1999 Q025 "1 2" no texto escondido (fração 1/2 empilhada; antes
  "12"), 2006 Q040 "km ," no texto escondido. 2008 Q006 tem edição à mão só nas alternativas (mudou só o enunciado).
  2010 regular D1 igual. Verificador: 587 antes e depois.
- **8a PRONTO (22/12):** 2010, figura escaneada que cobria a questão. Causa: no regular D2 várias figuras são uma
  folha A4 escaneada inteira (2479 x 3508 px), quase toda branca, posta fora do lugar e recortada pelo PDF (às vezes
  3 folhas sobrepostas, cada uma mostrando um pedaço); no D1 Q075, um mapa de fundo branco que desce sob o texto. A
  caixa da imagem cobria a questão e o texto entrava na figura. `extrair_prova_regular.py` (só perfis de 2010,
  `FUNDO_2010`): `caixas_da_tinta` troca a imagem pelos pedaços que aparecem de fato na página (tinta da folha que
  também está na página, sem tinta da página onde a folha é branca). Mudou: reg. D1 Q075 (só o mapa; texto e
  trechos I-IV agora são texto) e Q082 (texto em volta do gráfico); reg. D2 Q095-espanhol, Q136 (alternativas-imagem
  agora diferentes; figura da lousa no enunciado), Q138, Q144, Q147, Q149 e Q151 (figuras que faltavam), Q150 (sem
  figura falsa), Q153 (figura dos tanques), Q156, Q158, Q160, Q162, Q164, Q166, Q173 (texto fora da figura).
  Imagens apagadas: reg. D2 Q136_f7 a f11 (sem outras referências). 2ª aplicação D1 e D2: iguais. Verificador: 587
  antes, 586 depois. D1 gravado só nas Q075 e Q082 (Q004-006 têm correção à mão no próprio JSON).
- **8b (alternativas repetidas) PRONTO (22/12):** na 2ª apl. D2 as 5 alternativas vêm numa imagem só, em coluna
  (cubos, frações, raízes, equações); cada letra pegava a imagem inteira. `estruturar_questoes.py`, chave
  `ALTERNATIVAS_FATIADAS` (ligada só para 2010 em `main`): a imagem é cortada por letra, no meio da faixa branca mais
  alta entre duas letras; a letra tem de estar num pedaço da própria questão (Q137 pegava as letras e os cubos da
  Q136); o cabeçalho "Questão N" só apara o recorte se estiver na mesma coluna (cortava a alternativa E da Q137).
  Corrigidas: 2ª apl. D2 Q136 Q137 Q146 Q154 Q163 Q164 Q165 Q177 (só imagens; JSON igual). Reg. D1 Q080 e Q083:
  imagens regravadas, mas valem as edições à mão. Verificador: 586 antes e depois. Nota: não há
  `regular_D1_CD1_textos_base.json` no repositório (o script gera um, com a T05 das Q004-006 corrigidas à mão);
  não gravei.
- **8b (questão inteira) PRONTO para 2ª apl. D1 Q052 e Q060 (22/12):** (1) a moldura da página da 2ª aplicação
  (`eh_moldura`) agora é tirada da página em `tirar_faixas_da_borda`; na questão de largura total o meio dela caía
  dentro da questão e tudo virava figura (Q060: o fluxograma fica figura, o texto volta a ser texto). (2)
  `estruturar_questoes.py`, só 2010: 3 ou mais fios horizontais longos (60% da largura) não decorativos formam uma
  tabela, que vira figura com a linha de títulos recuada logo acima (Q052: tabela feita só de fios; antes cada fio
  era "traço solto" e a tabela inteira virava figura junto com o texto). Efeitos colaterais conferidos: imagens de
  questão inteira da 2ª aplicação regravadas (margens um pouco diferentes, conferidas por amostra);
  `elementos_visuais` "figura/gráfico" -> "formula" em D1 Q011 Q056 Q057 Q065 Q084 e D2 Q107 (era a moldura);
  D2 Q109 perdeu o "alternativa continua em outra coluna" (a edição da correção continua valendo); D2 Q111 virou
  texto (como a edição da correção) e a imagem `reaplicacao_D2_CD7_Q111_f1.png` foi apagada (sem referência em 2010).
  Regular D1/D2: sem mudança. Verificador: 586 antes e depois.
- 8b reg. D2 Q095-ingles: NÃO consertado no script (uma questão só). A foto do cartão-postal ocupa a coluna esquerda
  (x 46-380, y 489-761) e o texto e as alternativas ficam na direita; o script corta a figura onde começam as
  alternativas (y 602), leva junto o parágrafo da direita e perde a metade de baixo do cartão. Pedido à correção:
  edição à mão (figura inteira + texto "Os cartões-postais costumam ser ... tem o propósito de").

**Estado (antes do pedido acima):** nenhum pedido aberto da correção. Tudo commitado e enviado. Nada publicado (só com a revisão completa e o
sim da Roberta). Verificador (`python3 scripts/manutencao.py --so-verificar`): **593 pendências**, estável.

**Feito em 18-20/12 (detalhes técnicos em "Referência técnica" abaixo):**
1. **Tipo de aplicação `segunda`** (2ª aplicação de 2016, rótulo "2ª aplicação", `reaplicacao: true`), aceito nas
   mesmas regex da `terceira`. **Pedido à front** em `docs/status/problemas-front-back.md` (20/12): a página aceitar
   `segunda` na regex dos caminhos de imagem e nos rótulos. Ainda não feito pela front.
2. **2010 (4 cadernos), PRONTO para correção:** faixas da borda, rótulos escondidos (Courier, "MT - PROVA I",
   "Rascunho"), alternativas desalinhadas, imagem que passa da página (1ª rodada); depois a faixa cinza do "Questão N"
   que virava figura e levava o 1º parágrafo (73 questões + T125 mudaram; nenhuma palavra perdida).
3. **2009 regular, PRONTO para correção (pedido da correção de 20/12, FEITO):** páginas 16 e 25 do D1 (e a 5, mesmo
   defeito) lidas como 1 coluna → `CORREDOR_DE_RESERVA`; faixa "Questão N" guardada como 1ª figura (54 questões → 0)
   → `FOLGA_CABECALHO` 4 pt; divisória desenhada como retângulo. Nomes de figura mudaram onde a faixa era a f1.
4. **1998-2008, PRONTO para correção (3 partes):** (a) cabeçalho "ENEM/98", Q01 sem a redação, faixa "RASCUNHO" de
   2006-2008; (b) alternativa E cortada no pé da página (1998, 2002, 2005) e 2005 Q26 com a tabela; (c) **textos de apoio
   compartilhados: 31 textos novos** (1998: 13; 1999: 3; 2000: 2; 2003: 4; 2004: 2; 2005: 2; 2006: 1; 2008: 3), lista
   conferida dos casos sem título em `docs/status/listas/textos_compartilhados_1998_2008.json`. Antes disso (19-20/12):
   extrator à parte, textos de 2005-2008, negrito falso, alternativas na mesma linha/em grade, divisória de 2007.
5. Menores: rótulo "Questão N" fora do texto (2009, 2012 PPL, 2014 3ª); `.gitignore` (`data/redacao/pacotes/`);
   `gerar_banco.py` (`completar_caminhos()` nas edições); `regra10.py` (faixa entre aspas); várias matrizes de
   habilidades (`data/matrizes/`, campo `matriz`, matriz enem1998); lista de provas liberadas.

**Para a correção fazer à mão (já anotado em `correcao.md`):** 1998 T31 (quadro do DNA em texto, com "____" e setas
"⇓" como recortes minúsculos; talvez trocar por imagem); 1999 T24 (2 fios duplos de separação como figuras soltas);
1999 T03 (1ª linha recortada como fórmula); 2005 Q26 E ("R$ 230. Lâmpadas 0,10 6": tirar a linha da tabela); 2007 Q37
(resto do quadro do rascunho no canto); 2010 reg. D1 Q083 (foto com caixa transparente; texto parcial com alerta),
reg. D2 Q167 (2ª linha do título cortada), 2ª apl. D2 Q121 (linha com travessão como fórmula) e Q111 (texto inteiro
como figura); 2010 reg. D1 Q084, D2 Q138 Q142, 2ª apl. D1 Q073 (alternativa vazia); reg. D2 Q150 D, Q163 C; 2ª apl. D2
"Q9" (falsa); 2009 D1 Q014 Q083 (texto começa com "Questão N"); 12 "alternativa sem texto" de 1998-2008.

**Decisões da Roberta (vigentes):** ordem de trabalho e publicação do `CLAUDE.md`; lista de provas liberadas
(`data/enem/provas_liberadas.txt`, a correção acrescenta ao liberar); várias matrizes (`data/matrizes/`, campo
`matriz`); extrator à parte para 1998-2008; prova de 1998-2008 como `regular_D1_CD1` com `area: null` (página mostra
"Prova geral (1998-2008)": pedido à front); nível de dificuldade só no final (`docs/plano.md`, seção 4); back parada
ao fim de cada pedido, sem trabalho novo sem o sim dela.

**Próximo passo:** nenhum obrigatório. A Roberta escolhe entre as pendências abaixo (sugestão: 2010, 5 questões
inteiras numa imagem só, por ser defeito em 3+ questões de um ano ainda em correção).

## Quebras de linha do PDF (22/12/2026)
**Problema:** 2.550 das 6.470 questões do ENEM no banco apareciam com a linha partida no meio do parágrafo (contagem por
prova, antes da regra: `docs/status/listas/quebras_de_linha_do_pdf.md`).
**Regra** (`scripts/juntar_linhas.py`): se a 1ª palavra da linha de baixo não caberia na de cima, a quebra é da margem do
PDF e a linha é juntada; se caberia, a quebra fica. Poema, lista, tabela, fala, título e referência têm proteção.
**Resultado (23/12):** 11.412 textos mudaram (6.457 questões e textos-base; autorais, nenhum). Só mudaram espaços e quebras: o
script para com erro se alguma letra mudar. Conferido com a margem real do PDF em 4 provas fora do ajuste: 3.210 junções
certas e 17 erradas. Visto na página (Chromium) com 2 questões da 2023 regular D1 e da 2020 regular D1.
**Marca `"corrido": true`** no bloco juntado: evita juntar de novo um bloco copiado para `edicoes.json`. Bloco escrito à
mão com quebras de propósito que a regra junte: pôr `"corrido": true` nele em `edicoes.json` e gerar o banco.
**Desfazer tudo:** tirar a linha `juntar_no_banco(...)` de `gerar_banco.py` e gerar o banco, ou `git revert` do commit.

**A CORREÇÃO DEVE RECONFERIR** (comparar com o PDF; conserto à mão em `edicoes.json`, com `"corrido": true` no bloco):
1. Poemas ou textos centralizados com versos juntados: 2016 reg. D1 Q86; 2015 reg. D2 Q91-inglês; 2022 reapl. D1
   Q2-espanhol; 2023 reg. D1 Q3-inglês.
2. Rótulos, títulos ou itens colados: 2012 reg. D2 Q107 ("INTELIGÊNCIA"/"AMOR"); 2012 reapl. D2 Q156 ("Analisando" colado
   ao item Tipo V); 2013 reg. D2 Q123 (título e subtítulo; **resolvida em 26/12**, `formatar_textos.py`); 2023 reg. D2 Q109 (fração solta).
3. Suspeitas a olhar: 2016 reapl. D2 Q124; 2018 reg. D1 Q36; 2019 reapl. D1 Q32; 2025 Belém D1 Q43; 2026 reg. D1 Q29 e Q42.
4. Em qualquer prova, ao revisar: parágrafos emendados quando a última linha do 1º enche a margem (erro mais comum) e
   poemas de versos longos.
5. 1998-2008, se forem liberadas: a regra vale para elas, mas não foi comparada com o PDF desses anos.
**Página, 23/12 (pedido da Roberta): PRONTO.** `paragrafos()` de `questoes.html` (e a cópia em `revisao_humana.py`) não
adivinha mais: mostra as quebras do banco. Antes colava versos, itens ou falas em ~110 questões. Ao mudar a página
apareceram falhas da regra que ela escondia, consertadas no script: 40 textos pulados por engano (referência comprida
em letra miúda), espaço desigual entre falas (7) e 18 questões com quebra que a regra não reconhece, numa lista
conferida: `docs/status/listas/quebras_a_juntar.json` (para juntar mais um caso, acrescentar ali e gerar o banco).
Verificador: 585, mesma lista. Exportação para o Word: usa a mesma função, não testada. Nada publicado; ao publicar,
ver o aviso em `problemas-front-back.md` (Front, 23/12). Páginas de revisão humana antigas: gerar de novo.

## Escala de notas em `importar_microdados.py` (pedido da download, 21/12; análise de 22/12, código NÃO mudado)
**Situação (22/12):** conserto 1 FEITO e rodado (Roberta aprovou). `importar()` reaproveita cada área de
`N_escala_notas.json`, estima só as que faltam e nunca apaga área gravada; `--refazer-escala` força o cálculo e mantém
a gravada se a nova falhar. `--ano 2016` rodado: as 4 áreas reaproveitadas; mudou só
`2016_segunda_D1_CD2.json` (45 `nota_equivalente` de CN preenchidas + `validacao_escala` CN). `segunda_D2_CD7.json`
mudou só no 3º decimal do `erro_maximo` da validação e foi restaurado com `git checkout`; regular, escala e matriz iguais.
**Causa dos erros de CN da 2ª aplic. (confirmada nos microdados, teste só de leitura):** a D1 Q52 (posição 97 no
`ITENS_PROVA`, item 29265, gabarito "X", `IN_ITEM_ABAN` 0) foi contada pelo Inep **com gabarito A**. Com A, a escala
da regular reproduz as notas dos 300 candidatos testados (erro máx 0,051, nenhum acima de 1 ponto); tirando a questão,
289 de 300 erram até 7,3 pontos; contando certa para todos, 216. Portanto a escala está certa e as notas equivalentes
gravadas valem. A `validacao_escala` CN do arquivo (348 de 360 acima de 1 ponto) reflete só o jeito como o script trata
o "X" ao conferir candidatos; não afeta nenhuma nota gravada.
**Em aberto (decisão da Roberta):** (a) o script continua tratando "X" como fora do cálculo na conferência; ensinar
"anulada no PDF, contada com A pelo Inep" só serve para a conferência ficar limpa; (b) a download marcou a Q52 como
`anulada: true`, sem gabarito; o Inep pontuou com A. **Decisão da Roberta (22/12): só avisar; script não muda.**
Aviso registrado em `correcao.md` (item 7 da lista "Pela metade").

**Por que a escala é refeita e descartada (lido no código):**
- A cada `--ano N`, `importar()` junta os códigos de prova de **todos** os arquivos do ano (regular, reaplicação,
  segunda...) por área (`codigos_area`) e chama `estimar_escala()` de novo para cada área. Não lê o
  `N_escala_notas.json` já gravado.
- A amostra **não é aleatória**: são as primeiras 60.000 linhas do arquivo de resultados (`amostra_participantes`, em
  cache) e, dentro delas, os primeiros 3.000 candidatos com código da área (`pares_theta_nota`). Metade ajusta k e m,
  metade (1.500) valida. O que muda entre execuções é o **conjunto de códigos**: com a 2016 2ª aplicação, a CN passou
  de [291] para [291, 332, 352], e candidatos dessas provas entraram na conta.
- Critério: mais de 0,5% dos 1.500 com erro > 1 ponto (> 7) → `return None` ("não usada"). Foram 38.
- O que é gravado quando falha: a área **some** de `N_escala_notas.json` (o arquivo é reescrito só com as que deram
  certo) e `gravar()` põe `nota_equivalente: null` em **todas** as provas do ano nessa área, inclusive as que já
  tinham nota (por isso a regular 2016 perdeu as de CN).
- Causa dos 38 (hipótese, não conferida: o cache dos microdados não está neste contêiner): os 38 são candidatos da 2ª
  aplicação, cuja nota não bate com o θ calculado. Suspeita: a D1 Q52 (CN) anulada, que o script tira do cálculo
  (gabarito "X"); o Inep pode tê-la tratado de outro jeito. Isso afetaria a conferência das notas dos candidatos, não
  a escala em si (k e m valem para o ano; os parâmetros b das provas do ano estão na mesma escala — inferência).

**Outros anos (conferido nos arquivos gravados):**
- Escalas boas hoje: todas as áreas de 2009, 2010, 2012, 2014-2016, 2020-2025. Todas correm o mesmo risco se o ano for
  reimportado (por exemplo, ao incluir uma prova nova).
- **Faltam** (área sem escala, `nota_equivalente: null` nas questões com parâmetro b): 2011 CN (regular e reaplicação),
  2013 MT (regular e reaplicação), 2017 CH, CN e MT (regular e reaplicação), 2018 CN (regular e reaplicação), 2019 MT
  (regular e reaplicação), 2016 CN só na 2ª aplicação D1 (45). Nesses anos a reaplicação também tem códigos, então a
  mesma mistura pode ser a causa; não conferido.
- 2024 LC: aceita com 1 candidato com erro de 8 pontos (dentro do limite de 0,5%). Não é defeito.

**Conserto proposto (o mais simples):**
1. `importar()` lê `N_escala_notas.json` se existir e **reaproveita** cada área já gravada (não estima de novo).
   Só estima as áreas que faltam. Uma área já gravada nunca é apagada. Opção `--refazer-escala` para forçar o cálculo
   novo, e mesmo assim, se o novo falhar, fica o antigo.
2. A conferência por prova (`validar_prova`) continua: na 2016 2ª aplic. CN ela vai dizer se a escala da regular
   reproduz as notas desses candidatos (se não reproduzir, aparece "ATENÇÃO" na saída, mas a nota equivalente é
   gravada, porque depende só de k, m e b).
3. Fica para depois (outro pedido, se a Roberta quiser): estimar as escalas que faltam (2011 CN, 2013 MT, 2017,
   2018 CN, 2019 MT) só com os candidatos da regular.

**Como preencher a CN da 2016 2ª aplic. D1 sem mexer na regular:** depois do conserto, `python3
scripts/importar_microdados.py --ano 2016` (baixa os microdados de novo: o cache não está neste contêiner). A CN é
reaproveitada de `2016_escala_notas.json`; os arquivos da regular são regravados iguais.
**Como conferir:** `git status data/` e `git diff --stat data/enem/oficial/` devem mostrar só
`2016_segunda_D1_CD2.json` (45 `nota_equivalente` preenchidas e `validacao_escala` com CN). Se aparecer
`2016_escala_notas.json`, `2016_regular_*` ou `data/matrizes/enem2009.json` mudados, desfazer com `git checkout` desses
arquivos e não gravar.

**Escalas que faltam (2011 CN, 2013 MT, 2017 CH/CN/MT, 2018 CN, 2019 MT): diagnóstico de 22/12, só leitura.**
Saída em `docs/status/listas/diagnostico_escalas_faltantes_2026-12-22.txt`. Resultado:
- Não é mistura de provas: só com a prova regular a escala também falha (~95% dos candidatos com erro > 1 ponto;
  erro mediano de 8 a 43 pontos, máximo de 50 a 180). A reaplicação nem tem candidatos na amostra.
- Não é ordem das questões: o gabarito montado pelo `ITENS_PROVA` é igual ao `TX_GABARITO_<área>` de cada candidato.
- Não é a constante D da TRI: com D = 1,7 fica pior; a área de controle (2016 CN) só bate com D = 1 (erro máx 0,1).
- Não é questão "X" nem descartada (só 2011 CN tem 1 descartada; 2013, 2017 e 2018 CN não têm nenhuma).
- Os parâmetros são os mesmos em todas as cores da mesma prova.
- Conclusão (inferência): nesses anos e áreas, os parâmetros a, b, c publicados no `ITENS_PROVA` não são os usados
  pelo Inep no cálculo da nota, ou o cálculo usou outro modelo. Não há conserto simples no script. Gravar uma escala
  "aproximada" daria nota equivalente com erro de dezenas de pontos.
- Recomendação: deixar `nota_equivalente: null` nessas áreas (como está). Nada gravado; código não mudado.
- **Investigação extra (22/12, a pedido da Roberta, só leitura):** (1) tirar uma questão por vez não resolve
  (2018 CN: erro mediano cai de 8,3 só para 4,4; 2017 CH: de 12,7 para 11,1) — o erro está espalhado, não em 1-2
  questões; (2) parâmetros "redondos" (3 casas) não explicam (2017 CN, 2017 MT, 2018 CN e 2011 CN não têm nenhum);
  (3) priori N(μ, σ) diferente de N(0, 1) não resolve (2018 CN: melhor mediana 6,7 com μ = -0,5 e σ = 0,85);
  (4) nenhuma questão desses anos reaparece em outro ano do cache (2011, 2013, 2016-2019) para comparar parâmetros.
- Contexto encontrado em busca (fonte: decisões da CMRI/CGU de 2022, gov.br/casacivil, decisões 112, 113 e 115/2022):
  o Inep retirou os microdados de 2017-2019 para adaptá-los a um modelo simplificado, prometeu republicá-los depois
  com os parâmetros dos itens, e negou ou adiou pedidos dos parâmetros a, b, c de 2017-2021 ("em testes e validação").
  Isso é compatível (não prova) com parâmetros republicados diferentes dos usados no cálculo original; não explica
  2011 CN e 2013 MT.
- Recomendação mantida: deixar `nota_equivalente: null`. Caminhos restantes, mais caros: pedir os parâmetros ao Inep
  (Lei de Acesso à Informação) ou reestimar os parâmetros a partir das respostas (projeto grande, fora do escopo).
- **22/12 (decisão final da Roberta): ficam sem nota equivalente, sem pedido ao Inep.** O porquê está em comentário no
  `importar_microdados.py` (`SEM_ESCALA`, com o erro mediano de cada área) e no campo novo `sem_escala` de
  `2011/2013/2017/2018/2019_escala_notas.json` (gravado pela função `sem_escala_do_ano`, a mesma que o script usa;
  `gerar_banco.py` só lê `areas`, então o banco não muda). O script não tenta estimar essas áreas, a não ser com
  `--refazer-escala`. O rascunho `docs/status/pedido-inep-parametros.md` fica guardado, sem uso.
- **22/12: a Roberta escolheu pedir ao Inep.** Rascunho pronto em `docs/status/pedido-inep-parametros.md` (ela envia
  pelo Fala.BR). Quando chegar a resposta: rodar `--refazer-escala` com os parâmetros novos só nas áreas listadas.

## Pendências abertas da back (a Roberta decide a ordem)
- **PEDIDO DA CORREÇÃO, 22/12 (PRONTO em 22/12, ver o fim do item): 2016 2ª apl. D2 (`segunda_D2_CD7`) Q156, Q171 e Q176, linha de texto que
  ainda é figura.** Conferido no JSON e no PDF depois dos consertos de 2010 e da D1: estas 3 não mudaram. A prova já
  está liberada no banco. Nenhuma tem edição em `edicoes.json`. O certo, como texto:
  - Q156 f1: "dado por 4/3 π·(R)³."; f2: "utilizados frascos cilíndricos com raio da base R/3, cujo / volume será dado
    por π(R/3)² · h, sendo h a altura da nova".
  - Q171 f1: "atinge um valor máximo T_M. Para maior durabilidade dos"; f2: "temperatura do eletrônico ultrapassa um
    nível crítico T_C," (M e C maiúsculos não têm índice no Unicode: usar "_", decisão de 20/12; o "Tₘ" do texto
    seguinte é o m minúsculo, outra grandeza: não confundir com T_M). O rótulo "Temperatura (ºC)" está solto no fim do
    texto e deve ficar na figura f3 (eixo do gráfico).
  - Q176 f1: "plantio, modelado pela função y(t) = aᵗ⁻¹, na qual y representa a altura da planta em metro, t é
    considerado em ano, e". O gráfico (f2) está certo.
  **PRONTO (22/12; feito pela sessão de correção, a pedido da Roberta).** As linhas entraram em
  `docs/status/listas/linhas_texto_conferidas.json`, com 2 campos opcionais novos lidos por `estruturar_questoes.py`:
  `caixa` (área com pedaços soltos de fração, que deixam de virar figura: Q156) e `rotulo` (a linha entra na figura
  logo abaixo: "Temperatura (ºC)" da Q171). Sem esses campos nada muda. Antes × depois: 2016 2ª apl. D2 só as 3
  questões; 2016 2ª apl. D1 e 2010 2ª apl. D2 iguais; 2010 reg. D1 só Q004-Q006 e T05 (diferença antiga, não gravada).
  As outras provas não estão na lista e não foram reextraídas. Figuras apagadas: Q156_f1, Q156_f2, Q171_f2, Q171_f3,
  Q176_f2. **Renumeradas: Q171 f3 → f1 e Q176 f2 → f1** (nenhuma edição as cita). Verificador: 585 antes e depois.
  Nota: a 2010 2ª apl. D2 `Q164_f2` (√288 e √313 juntas) não é usada, mas o script a gera de novo; não apagada.
- **Pedidos da correção, 22/12 (reconferência de 2010), detalhes em `problemas-front-back.md` (Back, 22/12):** (1)
  **gabarito marcado em verde** nas imagens de 2013 regular D1 (liberado) e da 2010 2ª aplicação (imagens inteiras e 3
  recortes); (2) **2010: linha de texto virou figura no meio da frase** em reg. D1 Q053, Q067, Q073 e 2ª apl. D2 Q159, Q160, Q164, Q168. **Também em 2016 2ª apl. D1 (correção, 22/12):** Q055 (2 primeiras linhas, com "Al₂O₃·3H₂O") e Q090 (a pergunta "A razão das massas M/m é" ficou dentro da figura da balança). Também em 2016 2ª apl. D2: Q156 (2 linhas com "4/3·π·(R)³" e "π(R/3)²·h"), Q171 (2 linhas com "T_M" e "T_C"; o rótulo "Temperatura (ºC)" ficou fora do gráfico) e Q176 (linha com "y(t) = a^(t−1)").
  Nenhuma dessas questões tem edição à mão em `edicoes.json`. Ao terminar, marcar "pronto" aqui.
  - **(1) gabarito marcado: PRONTO (22/12).** Varridos os 82 cadernos de 2009-2026 (anotações do PDF e círculos
    coloridos pequenos): só 3 têm a resposta marcada. 2010 2ª apl. D1 e D2: círculo desenhado com traço verde
    (RGB 0,25098/0,66667/0,33333); 2013 reg. D1: anotação "Circle" (+ "Popup") por cima da página. Em 2021-2022 os
    círculos coloridos são enfeite da capa; em 2023-2026, figuras de verdade. 1998-2008: nenhuma imagem com verde.
    Conserto: `extrair_prova_regular.py` (`GABARITO_MARCADO`, `sem_gabarito()`) grava no cache uma cópia do PDF
    sem a marca (`*_sem_gabarito.pdf`: o traço verde vira "n", não pinta; as anotações saem) e as imagens são
    desenhadas dela (`bruto.path`, como o Symbol de 1999); o texto continua lido do original. O mesmo em
    `estruturar_questoes.py` (recortes). Antes × depois nas 3 provas: JSON idênticos, mesmos nomes de imagem, só
    pixels verdes mudaram (nenhum fora deles). Gravadas 225 imagens (repo = saída antiga). 2013 reg. D1 tinha mais 17
    imagens inteiras (questões com fórmula) que o extrator de hoje não gera mais (feitas por versão antiga, 7-8 px
    mais altas): nelas foram trocados só os pixels do círculo (parte de cima igual pixel a pixel ao desenho atual;
    Q045 achada por posição). Resultado: 473 imagens das 3 provas, nenhuma com verde. Nomes de figura não mudaram.
    Verificador: 586 antes e depois.
  - **(2) linha de texto que virou figura, 2010: PRONTO (22/12)** nas 8 questões (reg. D1 Q053, Q067, Q073; 2ª apl.
    D2 Q159, Q160, Q164, Q168). Três causas, consertos em `estruturar_questoes.py`: (a) estado físico em índice
    ("CH₄₍g₎"): não existe "g" em índice no Unicode e a linha virava fórmula; em 2010 (só `FUNDO_2010`), g/l/s/v entre
    parênteses em índice numa linha de frase (15+ minúsculas de tamanho normal) não faz mais a linha virar fórmula e
    sai "CH₄(g)", "H₂O(v)"; fórmula sozinha na linha continua recorte (2ª apl. D1 Q062, Q073, Q083 e reg. D1 Q082
    conferidas, sem mudança); (b) seta ⇌ da fonte MT-Extra ("\x83") vira "⇌" (2010); (c) fórmula gravada como imagem
    dentro da linha (Q053, Q164) ou fonte sem tabela de letras ("(cid:N)": Q159, Q160, Q168): texto conferido à vista
    em `docs/status/listas/linhas_texto_conferidas.json` (página, top, x0, texto); a imagem pequena dentro da linha é
    ignorada e a conferência com o PDF pula essas linhas. Antes × depois nas 4 provas de 2010: só as 8 mudaram;
    marca "fórmula recortada" saiu delas. Gravado: reg. D1 só as 3 questões (o repo já diferia da saída nas Q004-Q006
    e T05, edição antiga; não mexi); 2ª apl. D2 o arquivo inteiro (repo = saída antiga). Figuras apagadas: reg. D1
    Q053_f1, Q067_f1, Q073_f1; 2ª apl. D2 Q159_f2, Q160_f1, Q168_f2. **Renumeradas: 2ª apl. D2 Q164 f3-f8 → f2-f7**
    (a f2 era a linha; nenhuma edição em `edicoes.json` cita essas figuras). Teste do banco com 2010 (desfeito): os 8
    textos aparecem. Verificador: 586 antes, 585 depois.
  - **2016 2ª apl. D1 Q055 e Q090: PRONTO (22/12).** Opção `LINHA_2016` no perfil "2016" (só 2016): (a) o ponto
    de multiplicação da Symbol (corpo 12,7 numa linha de 9,8) definia o tamanho da linha e tudo virava índice →
    fórmula; agora vale a regra de 1998-2008 (símbolo solto maior não define o tamanho) e o "." da Symbol sai "·"
    (Q055: "bauxita (Al₂O₃·3H₂O)"); (b) o "M" de "M/m" descia 0,1 pt além do traço e a fração não era reconhecida;
    a linha ficava com um buraco e entrava na figura como "rótulo" (Q090); agora a letra pode encostar no traço (até
    0,5 pt). Antes × depois nos 6 cadernos de 2016: 9 questões mudaram, todas para melhor (conferido à vista com as
    figuras antigas); gravadas só as 3 da 2ª apl. D1 sem edição e com repo = saída antiga: Q055, Q090 e Q073
    ("²³⁵U + n →", antes "⁺"). As outras 6 já têm edição à mão e ficaram como estão: reg. D1 Q058 e Q076 (fórmula
    em texto), Q064 (2 equações viram texto; falta o espaço em "e⁻ →CH₃COO⁻"), reg. D2 Q168 e Q180 ("10² · 26²"),
    2ª apl. D2 Q149 (alternativas 1/2 … 3/2 em texto). Figura apagada: Q055_f1; Q090_f1 regravada só com as
    balanças. Prova já liberada: o banco (`banco_questoes.js`) precisa ser gerado de novo por quem publica.
    Verificador: 585 antes e depois.
- **PEDIDO DA CORREÇÃO, 22/12 (a Roberta mandou fazer agora): texto comum sem rótulo que fica só na 1ª questão, 1998-2008.**
  Detalhes e lista em `problemas-front-back.md` (Back, item de 22/12) e `correcao.md` (registro 22/12, 2002). Casos
  conhecidos não consertados: 2002 Q011 (precisa do texto "Nativas do Brasil…", acima do nº 10), Q032 (texto e tabela
  da corvina, acima do nº 31), Q042 (texto do Calendário Muçulmano, acima do nº 41), Q061 (gráfico da atmosfera, com a
  Q060); 2003 Q021 (texto do botulismo, só na Q020, p. 9). Já corrigidos à mão pela correção (não regravar): 2000 Q033 Q055, 2001 Q023. Pedido: consertar no script e
  varrer 1998-2008 atrás de outros casos. Ao terminar, marcar "pronto" aqui.
  **PRONTO (22/12/2026, nada liberado; a correção reconfere).** Conserto na lista conferida
  `docs/status/listas/textos_compartilhados_1998_2008.json` (lida por `extrair_prova_antiga.py`) e uma opção nova no
  script, `"figura_ao_lado": true` (função `figura_ao_lado()`): a imagem que começa ao lado do texto de apoio e desce
  ao lado da 1ª questão vai inteira, com a legenda, para o texto de apoio; a questão fica só com o lado esquerdo.
  Questões consertadas (texto de apoio novo ligado a todas):
  - **1998:** Q003-Q005 → T03 (texto "Aí, Galera"; Q04 "O texto mostra", Q05 "pegá eles sem calça"). Achado na varredura.
  - **2001:** Q010-Q011 → T10 ("A possível escassez de água"); Q049-Q050 → T49 ("A refrigeração e o congelamento de
    alimentos"; Q50 "também… geladeira"). Achados na varredura.
  - **2002:** Q010-Q011 → T10 (fava-d'anta); Q031-Q032 → T31 (texto e tabela da corvina); Q041-Q042 → T41 (Calendário
    Muçulmano); Q060-Q061 → T60 (texto e gráfico da atmosfera inteiro, com `figura_ao_lado`). 2002 passa a ter
    `textos_base`.
  - **2003:** Q020-Q021 → T20 (tipo "dentro": condições do botulismo; Q21 "mencionadas no item anterior"). Achado na varredura.
  - 2000 Q033, Q055 e 2001 Q023: o conserto **não** cria texto de apoio para elas; a edição à mão da correção continua
    valendo.
  Varredura: detector de texto acima do número dentro do bloco da questão, em 1998-2008 (em 2003-2008 o número fica no
  topo; só apareceram os já listados), e busca por "o texto/a tabela/o gráfico/o esquema/a figura/questão anterior/item
  anterior" em questões sem texto de apoio. Cada candidato foi conferido no PDF. Não entraram (a questão se resolve
  sozinha): 1998 Q029 (bicicleta; tem a própria figura e dados), 1998 Q044, 1999 Q040 e Q062, 2001 Q031, 2002 Q045,
  2007 Q041.
  Antes × depois (1998-2008, saída antiga igual ao repositório): mudaram só as questões acima; 63/63 questões e o mesmo
  número de questões com 5 alternativas em cada ano; 1999, 2000 e 2004-2008 iguais. Figuras novas conferidas à vista
  (2002 T31_f1 tabela, T60_f1 gráfico com legenda; 2001 Q010 sem o texto de cima). Imagens apagadas, sem referências:
  2002 Q031 e Q060, 2003 Q020. Gravado só onde o repositório era igual à saída antiga e sem edição em `edicoes.json`.
  Banco temporário de 2002 gerado e desfeito: T10/T31/T41/T60 chegam ligados às questões. Verificador: 586 antes, 586
  depois.
  **2005 Q024 (título do gráfico "Produção de grãos" cortado no topo): PRONTO (22/12, pedido da Roberta).**
  `ajustar_bordas()` em `extrair_prova_antiga.py`: no 1º pedaço, imagem que começa até 20 pt acima da borda, com o centro
  dentro do pedaço e nada visível entre o topo dela e a borda, entra inteira (o gráfico começava 9 pt acima do "24").
  Antes × depois 1998-2008: todos os JSON iguais; mudaram só 2 imagens inteiras, conferidas à vista e gravadas (sem
  edição em `edicoes.json`): 2005 Q024 (título inteiro) e 2005 Q015 (moldura de cima da tirinha, que saía cortada).
  Verificador: 586.
  **2003 Q024 (sublinhado perdido no T24; item (2) da correção em `problemas-front-back.md`, 22/12): PRONTO (22/12,
  pedido da Roberta, que autorizou mexer também na página).**
  - Back: `marcar_sublinhados()` em `extrair_prova_antiga.py` marca as letras com traço fino colado embaixo (sem
    linha de tabela); o texto sai com `++trecho++` (textos de apoio: `_texto_linha` em `estruturar_questoes.py`;
    enunciado e alternativas: `_com_sublinhado`). `RE_AVISO`/`RE_AVISO_TITULO` aceitam `++Instruções:++`.
  - Front (`questoes.html`): `fmt` mostra `++trecho++` como sublinhado (`<u>`; o Word já exportava `<u>`); a busca
    e o resumo tiram a marca. A regra só vale com a marca colada no trecho: "++" sozinho na linha (2014 Q148) e
    "+++++++" (2006 Q036) continuam iguais. `__x__` continua itálico.
  - Antes × depois 1998-2008: tirando as marcas, todos os JSON iguais; nenhuma imagem mudou; mesmos avisos.
    96 trechos em 1998, 2000-2005 (ênfase como "apenas", "respectivamente", "nunca"; 2003 T24 inteiro); 2006-2008
    sem sublinhado detectado. Conferidos no PDF: 2003 T24, 2005 Q33, 2004 Q37. Banco temporário com 2003 liberada:
    Q024 mostra o trecho sublinhado (Playwright); banco e `provas_liberadas.txt` restaurados. Verificador: 586.
  - **2009+ (pedido da Roberta, 22/12): PRONTO.** `marcar_sublinhados()` foi para `extrair_prova_regular.py`
    (o extrator antigo e o `estruturar_questoes.py` usam a mesma). Em 2009+ ela só age dentro das questões cujo
    texto cita "sublinhad" (`marcar_sublinhados_da_questao`, chamada em `texto_da_questao` e em `estruturar`):
    a varredura dos 72 cadernos de 2009+ (PDFs no `.cache`) achou 35 traços candidatos, e fora a Q104 eram
    traço sobre a linha de baixo (X romano, segmento PC, raiz), barra de fração, seta de reação, cota de medida
    ou rótulo dentro de figura (já mostrado como imagem).
    - Única questão de 2009+ que cita "sublinhad" com traço: 2016 segunda D2 Q104. Alternativas agora:
      "++daquilo++", "++tudo isso++", "++que++", "conquistá-++la++.", "++essa++". Antes × depois da prova
      inteira (extrator + estruturar, regra desligada × ligada): só as alternativas da Q104 mudaram; o
      "antes" era idêntico ao repositório. A Q121 cita "sublinhar", mas não tem traço (sem mudança; atenção
      para o front: se um dia o "_" virar subscrito, dúvida `indice_sublinhado`, ela não pode ser afetada).
    - Regra ajustada (vale também para 1998-2008): basta 2 letras (antes 3; pegava "la"); traço curto (< 60 pt)
      com letra colada embaixo e numerador isolado é fração; pontuação só entra se estiver em cima do traço.
      Antes × depois 1998-2008: só marcas mudaram: 2 sublinhados novos conferidos no PDF (2002 Q56 "De"/"NA",
      2003 Q17 "só") e vírgula/ponto que ficavam fora do traço saíram da marca.
    - Verificador: 585 (a queda de 1 veio de outra sessão; `manutencao.json` não mudou com este trabalho).
- ~~2010, questão inteira numa imagem / alternativas-imagem repetidas~~: feitos em 22/12 (consertos 8a e 8b), menos
  a reg. D2 Q095-ingles (edição à mão pedida à correção).
- **Divisória recusada** (2011 D2 p. 4, 2013 PPL D2 p. 22, 2015 PPL D1 p. 28) e páginas sem divisória em 2011-2015
  (anos já corrigidos à mão: comparar antes de aplicar).
- **Recorte de figura de 2021-2026** (pedido da correção, 18/12): linha de texto do topo dentro da figura (2ª linha de
  título centralizado, fim de frase antes de tabela); figura larga partida pela linha entre colunas; recortes que pegam
  a linha vertical entre colunas quando a palavra começa perto do meio (2021: x0 = 289, meio ~297). As 10 publicadas já
  corrigidas à mão em `edicoes.json`.
- **Defeito 6** (rótulo de eixo fora da figura), só em parte. Uma versão que absorvia linhas miúdas resolvia 2021 reapl
  D2 Q136, 2019 reapl D2 Q138, 2023 reg D1 Q076, 2017 reg D2 Q119, 2018 reapl D2 Q171, mas cortava outras figuras.
- **Defeito 7** (alternativa-imagem com título deslocado): não investigado.
- **14 questões com conflito** de 14/12 (repositório já diferente da extração antiga; melhoria não aplicada): 2023-reapl-D2
  Q127; 2023-reg-D2 Q110 Q145; 2024-reapl-D2 Q152 Q166; 2024-reg-D2 Q119 Q128 Q131 Q132 Q148; 2025-reapl-D2 Q121;
  2025-reg-D2 Q130; 2026-reg-D2 Q104 Q142. E 121 editadas à mão fora da melhoria (`docs/status/questoes-editadas-a-mao.md`).
- **2010 2ª aplicação, perda real de texto** apontada pela download em 16/12 (D1 Q10 Q59; D2 Q108 Q112 Q113 Q114): não
  reconferida depois das reextrações de 20/12. D1 Q10: fonte sem mapa de caracteres (só OCR).
- **Avisos falsos de ligadura** (~935 no campo `revisar` dos dados antigos): somem ao reestruturar cada prova (comparar
  antes com `comparar_extracao`).
- **`importar_microdados.amostra_dirigida()`** reaproveita cache pela metade se o processo for interrompido: gravar em
  arquivo temporário e renomear no fim (sugestão da download, 18/12).
- **Regra 10:** virar erro (não aviso) quando os avisos zerarem; a sessão de fichas avisa aqui.
- **Banco:** `data/banco_questoes.js` não regerado depois das mudanças de dados (fica para o fechamento da revisão).
- **Outras áreas (pedidos já anotados nelas):** front: aceitar `segunda` e `terceira` na regex de imagens e mostrar
  `rotulo_aplicacao`; `!o.blocos` em `questoes.html` (~linha 1246); filtro/editor por matriz e "Prova geral (1998-2008)".
  Revisão: `auditar_habilidade.py` lê o caminho antigo da matriz. Fichas: `comentarios_enem.md` cita o caminho antigo.

## Referência técnica (o que existe no código e por quê)
**Extrator atual (`scripts/extrair_prova_regular.py`), perfis por largura de página (`PERFIS`; `ate_ano` limita o ano):**
- Escolha pela largura mais comum das páginas (`configurar_geometria`). Formato desconhecido para com erro.
- 2011-2015: perfis "2011" (BASE 762,5) e "2015" (BASE 769,5); "2014" BASE 774 — rodapé fora da questão.
- 2011 2ª apl. D1: "2011r". 2014 3ª aplicação: "2014t" e aplicação `terceira` (arquivos `terceira_D*_CD*.json`).
- 2010: "2010a" (reg. D1), "2010b" (reg. D2), "2010r" (2ª apl., A4). `BOLINHAS` (letras desenhadas viram caractere),
  `FUNDO_2010` (`tirar_faixas_da_borda`: faixas da borda, curvas cinza da faixa do "Questão N" e do logotipo —
  `CINZA_DECORACAO_2010` —, imagem que passa da página; `tirar_rotulos_2010`: Courier, "MT - PROVA I", "Rascunho"),
  `ALTERNATIVAS_POR_LINHA`, `CORREDOR_SEM_LINHA` (2010r). Moldura de página ignorada (`eh_moldura`).
- 2009: perfil "2009" (A4), `CORREDOR_DE_RESERVA` (página com colunas deslocadas usa o corredor medido nela),
  `tirar_divisoria_desenhada`, `FOLGA_CABECALHO` 4 pt, letras "Circled-Letters", `AREAS_2009` (D1 CN 1-45, CH 46-90).
- Gabarito de 2009-2011 pelo `ITENS_PROVA` (`gabarito_dos_itens()` em `importar_microdados.py`; gabarito `None` em
  `URLS_ATE_2019` de `scripts/comum.py`; cor lida em "CADERNO n COR" na capa).
- Textos compartilhados: "Texto(s) para as questões X e Y" e "Texto para as Questões de X a Y" viram `texto_base`
  (`<chave>_textos_base.json`, gravado por `ES.gravar_textos_base()`); dentro da parte de língua levam a língua.
- Separador de fim de questão de 2013-2014 (`separadores()`); conferência do estruturador desfaz ligaduras.

**Extrator de 1998-2008 (`scripts/extrair_prova_antiga.py`):** reaproveita o atual sem mudá-lo (troca, enquanto roda,
`cabecalhos`, `e_pagina_de_redacao`, `zonas_da_pagina`, `titulos_de_secao` e `ES.TITULO_TEXTO_BASE`). Uso:
`python3 scripts/extrair_prova_antiga.py 1998-2008 [--saida pasta]`. Saída `data/enem/<ano>/regular_D1_CD1.json`
(+ `_textos_base.json`), habilidade em `data/enem/oficial/<ano>_regular_D1_CD1.json`.
- `PERFIS` por ano (área do texto, marca do número, jeito da alternativa). 1998: questão começa na fileira separadora
  acima do número; o título "QUESTÕES OBJETIVAS" separa a Q01 da redação; `TOPO` 48. BASE de 1998/2002/2005 logo acima
  do rodapé (805/800/740).
- `mover_inicios` + `fim_das_alternativas`: texto depois da alternativa E (abaixo dela, na mesma página) abre a questão
  seguinte. `cortar_no_rascunho` (2006-2008): questão termina acima do rótulo "RASCUNHO" (não usar em 1999: rótulo no
  meio da página). `dedupe_chars` (negrito falso). `partes_da_linha` (alternativas na mesma linha/grade).
- Textos compartilhados sem título: lista `docs/status/listas/textos_compartilhados_1998_2008.json` (tipos "acima",
  "dentro", "pe") + avisos `RE_AVISO` ("Gráfico/Diagrama/Figura/Quadro para as questões", "As questões X e Y
  referem-se", "Para responder às questões"). `marcar_textos_compartilhados()` põe títulos invisíveis e acerta marcas
  (depois do `mover_inicios`); `acertar_textos_compartilhados()` ajusta cabeçalho e título do texto.
- Listas lidas: `docs/status/listas/gabaritos_1998_2008.json`, `habilidades_1998_2008.json` (chave "duvidosos").
  PDFs em `.cache/enem/<ano>/<ano>_amarela.pdf`.

**Banco e matrizes:** `gerar_banco.py` inclui só `data/enem/provas_liberadas.txt`; lê qualquer `*_textos_base.json`;
`matriz_da_prova(ano)` (<= 2008 → enem1998, senão enem2009); habilidade com `matriz` e, na enem1998, `competencias`.
`importar_microdados.py` grava a matriz em `data/matrizes/enem2009.json`. URLs de prova/gabarito até 2019 em
`URLS_ATE_2019` (`scripts/comum.py`); `scripts/ferramentas/baixar_provas.py` baixa os PDFs para `.cache/enem/`.

**Como testar uma mudança do extrator (feito em todas as entregas):** rodar o código antigo (cópia de `scripts/` do
último commit, numa pasta de rascunho com link para `.cache` e `docs/status/listas`) e o novo para fora do repositório;
comparar JSON, textos compartilhados e imagens (hash) com `scripts/ferramentas/comparar_extracao/` (`LEIAME.md`); para
2009-2011 o gabarito vem do JSON atual (sem microdados no cache). Folha visual antes|depois das imagens que mudaram.
Só gravar onde o repositório é igual à saída antiga e não há edição em `edicoes.json`; apagar imagens órfãs e buscar
referências a elas. `aplicar.py` não conhece `texto_base` nem `*_textos_base.json` (copiar o ano inteiro quando o
repositório é igual à saída antiga).

**Notas de outras sessões que continuam valendo:** 2009 2ª aplicação sem PDF publicado (não importar); 2010 caderno 4
(rosa) da 2ª aplicação tem 568,4 pt (cairia no perfil 2023; só o azul é usado); 2016 `segunda`: D1 CD2 amarelo, D2 CD7
azul, microdados 332/337/341/346, `ler_gabarito` do D2 devolve entrada falsa `2: "A"`; num ano novo até 2019,
acrescentar a linha em `URLS_ATE_2019` em vez de baixar à mão.

## Registro 21/12 (tarde)
- CLAUDE.md juntado e compactado (106 → 90 linhas) com as propostas dos 5 status; regras por área em
  `docs/regras/` (download, extracao, correcao, fichas). Seções de propostas apagadas dos status. Verificador: 593
  pendências antes e depois.

## Pedido da área download: tipo de aplicação `digital` para a prova digital de 2020 (26/12/2026) — **pronto (26/12, back)**
Roberta decidiu importar (26/12). Contexto: `docs/status/listas/aplicacoes_2016_2026.md`.
- **O que falta no banco:** a aplicação digital de 2020 (31/01 e 07/02/2021): 185 questões que não estão em nenhuma
  prova importada. Códigos de prova nos microdados 2020: 687-690 CH, 691-694 LC, 695-698 MT, 699-702 CN (dicionário:
  "Azul/Amarela/Branca/Rosa/Cinza (Digital)"). Conferir com `python3 docs/status/listas/itens_fora_do_banco.py 2020`.
- **PDFs na página do Inep de 2020** (links lidos em 26/12): `2020_PV_digital_D1_CD1..CD4` em duas versões, inglês e
  espanhol (nomes exatos com `_ingles`/`_espanhol` a tirar da página, não montar), `2020_PV_digital_D2_CD5..CD8` e
  gabaritos `2020_GB_digital_*`.
- **Pedido:** criar o tipo `digital` (rótulo sugerido "Aplicação digital") em `APLICACOES` de
  `extrair_prova_regular.py`, nas entradas de `comum.py` (cadernos sugeridos: D1 CD1 azul, D2 CD7 azul, como na regular;
  conferir a cor pelo dicionário) e no que o `importar_microdados.py` precisar.
- **Atenção:** no D1 digital o PDF vem separado por língua; o dicionário tem `TP_VERSAO_DIGITAL` ("provas de LC com
  mesmo código mas itens ordenados de maneiras distintas conforme a língua"). A associação por posição em LC pode
  precisar disso. Escala de notas: a digital tem códigos próprios; ver se usa a escala da regular de 2020.
- Quando pronto: marcar "pronto" aqui; a download extrai, estrutura, importa e roda o `checar.py`.
- **Etapa 1 (26/12, só leitura): nomes na página do Inep de 2020** (lida com Firecrawl), todos em
  `https://download.inep.gov.br/enem/provas_e_gabaritos/`, seção "Aplicação digital":
  - D1, cadernos 1 a 4, **prova e gabarito separados por língua**: `2020_PV_digital_D1_CD<n>_ingles.pdf`,
    `2020_GB_digital_D1_CD<n>_ingles.pdf`, `2020_PV_digital_D1_CD<n>_espanhol.pdf`, `2020_GB_digital_D1_CD<n>_espanhol.pdf`.
  - D2, cadernos 5 a 8, um arquivo só: `2020_PV_digital_D2_CD<n>.pdf` e `2020_GB_digital_D2_CD<n>.pdf`.
  - Sem versão ampliada na digital. A cor de cada caderno ainda não foi conferida (etapa 2, dicionário/ITENS_PROVA).
- **Etapa 2 (26/12, só leitura; ITENS_PROVA 2020 e amostra de 1.740 candidatos da digital, no cache, fora do git):**
  - **Cores** (lidas nos gabaritos digitais): D1 CD1 azul, CD2 amarelo, CD3 branco, CD4 rosa; D2 CD5 amarelo, CD6 cinza,
    CD7 azul, CD8 rosa. Cadernos a usar: **D1 CD1 e D2 CD7 (azuis)**, como na regular. Códigos azuis: CH 687, LC 691,
    MT 695, CN 699. Posições como na regular: LC 1-45, CH 46-90, CN 91-135, MT 136-180.
  - **LC digital tem duas ordens** (`TP_VERSAO_DIGITAL` 0 = inglês, 1 = espanhol): cada versão tem 45 linhas (5 da
    língua + 40 comuns) e as 40 comuns estão em posições diferentes (no 691, só 3 de 40 na mesma posição). O script
    atual guarda as linhas por posição e uma versão sobrescreveria a outra.
  - **Candidatos:** o arquivo não tem `TP_VERSAO_DIGITAL`; a versão é a da língua (`TP_LINGUA` 0 → versão 0, 1 → versão
    1; conferido pelo `TX_GABARITO_LC` em 1.710 de 1.710). O vetor de LC tem 50 posições: inglês 1-5, espanhol 1-5
    ("99999" na não escolhida) e as 40 comuns na ordem da versão do candidato.
  - **Escala:** a da regular 2020 reproduz as notas da digital nas 4 áreas (CH 1.698, LC 1.702, MT 1.600, CN 1.600
    candidatos; erro máximo 0,053; nenhum acima de 1 ponto). Pode ser reaproveitada como está.
  - Itens anulados: MT item 14444 ("X", nas 4 cores); LC item 43033 "Anulado pela TRI" (gabarito E, fora da nota).
  - Gabarito em PDF: `ler_gabarito` lê o D1 CD1 inglês (90 respostas, sem separação por língua, porque o arquivo só tem
    uma) e o D2 CD7 (91 entradas: há 1 número a mais lido do texto; conferir na etapa 3).
  - Nenhum item da digital aparece em outra prova de 2020: as 185 questões novas conferem com o pedido.
- **Etapa 3 (26/12): código. PRONTO na parte pedida (tipo, endereços, importação); o extrator ainda NÃO lê a prova digital.**
  - `extrair_prova_regular.py`: tipo `digital` ("Aplicação digital") em `APLICACOES`; `arquivos()` dá o nome com `_ingles`
    no D1 digital; `arquivos_espanhol()`/`urls_espanhol()` dão a versão com espanhol (de onde vêm só as questões 1-5 de
    espanhol). Campo `reaplicacao` da digital: `false` (como Belém).
  - `comum.py`: D1 CD1 (inglês) e D2 CD7 em `URLS_ATE_2019`; D1 CD1 espanhol em `URLS_ESPANHOL`, com os nomes lidos na
    página do Inep (etapa 1).
  - `importar_microdados.py`: as linhas de LC com `TP_VERSAO_DIGITAL` ficam também em `VERSOES_DIGITAIS` (ordem completa
    de cada versão). No caderno do banco valem a ordem da versão 0 (PDF com inglês) e, da versão 1, só as 5 de
    espanhol; as comuns do banco seguem a numeração do PDF com inglês. Na escala, cada candidato é lido na ordem da
    versão da língua dele, sem o bloco "99999". Nome `digital_D*_CD*.json` aceito aqui, em `gerar_banco.py`,
    `baixar_provas.py`, `empacotar_recortes.py` e `aplicar_edicoes.py`.
  - **Teste (cópia em rascunho, com cadernos digitais de mentira feitos dos gabaritos em PDF):** D1 95/95 e D2 90/90
    questões associadas (códigos 691/687 e 699/695); escala da regular conferida em 500 candidatos da digital (LC e CH)
    e 483 (CN e MT), erro máximo 0,053, nenhum acima de 1 ponto. Descartadas da nota: LC 34 (item 43033, "Anulado pela
    TRI") e MT 157 (item 14444, anulada).
  - **Nada mudou nos anos importados:** os 5 arquivos `data/enem/oficial/2020_*.json` e a matriz saíram idênticos byte a
    byte; só 2020 tem `TP_VERSAO_DIGITAL` (conferido nos ITENS_PROVA de 2019 e 2021-2025; 2009-2018 não conferidos, mas
    são anteriores à prova digital). `gerar_banco.py` com os scripts novos: a única diferença no banco vem de fichas
    gravadas por outras sessões depois da última geração (não commitada; restaurado).
  - Verificador: 585 pendências antes e 585 depois.
  - **Falta (back, precisa do sim da Roberta antes): o extrator não lê o formato da prova digital.** O PDF é A4
    (595,9 pt de largura, sem perfil), com **uma questão por página**, 98 páginas, e cabeçalho "Questão 02 - Linguagens,
    Códigos e suas Tecnologias" em ArialMT sem negrito (o `cabecalhos()` só acha "QUESTÃO" em negrito). Hoje
    `extrair_prova_regular.py --aplicacao digital` para com "Formato de página desconhecido". Precisa de: perfil novo de
    página (uma coluna), cabeçalho novo e leitura das questões 1-5 de espanhol no segundo PDF. A download não consegue
    extrair até isso ser feito.
  - Gabarito do D2 CD7: `ler_gabarito` lê um "2: A" a mais (fora de 91-180, vindo do texto da página); as 90 de 91-180
    conferem com o ITENS_PROVA (associação 90/90). Ver na extração se esse número extra atrapalha.
- **Etapa 4 (26/12): extrator lê a prova digital. PRONTO para a download extrair, estruturar e importar.**
  - `extrair_prova_regular.py`: perfil `2020d` (só vale com `--aplicacao digital`; campo `aplicacao` no perfil e
    `configurar_geometria(pdf, ano, aplicacao)`), uma coluna por página. `preparar_pagina_digital()` tira a faixa preta
    do cabeçalho e a do rodapé, deixa só "Questão NN" (em negrito, como nos outros anos), tira o título da área, as
    molduras de largura total (D1 Q53-Q56) e uma sobra escondida (2ª página da Q16), e passa as letras dentro dos
    círculos para a fonte dos marcadores. Na digital a última questão pode seguir na página seguinte (D2 Q180).
  - **1º dia:** `juntar_versoes_digitais()` baixa as versões com inglês e com espanhol e monta no cache
    `2020_PV_digital_D1_CD1.pdf` (páginas até a Q5 do inglês, Q1-Q5 do espanhol, resto do inglês) e junta os dois
    gabaritos. Assim o estruturador e as ferramentas usam um caderno só, como nos outros anos. As 5 de espanhol levam em
    `fonte` os endereços da versão com espanhol. `baixar_provas.py` monta o caderno do mesmo jeito.
  - **Teste em rascunho (nada gravado em `data/`):** D1 95 questões, 0 alertas; D2 90 questões, 2 alertas no
    extrator (Q121 e Q173: alternativas em gráfico dispostas em duas colunas), que o estruturador resolve (5
    alternativas em imagem cada). Recortes conferidos à vista (Q001 inglês, Q121, Q180): sem círculo nem faixa.
    Importação com os cadernos extraídos: 95/95 e 90/90 associadas, escala conferida (erro máx. 0,053).
  - **Outros anos:** extrator antigo × novo em 2009 regular D1 (A4, como a digital) e 2020 regular D1: saídas
    idênticas (JSON e imagens). Verificador: 585 pendências antes e depois.
  - Comandos para a download: `python3 scripts/extrair_prova_regular.py --ano 2020 --dia 1 --caderno 1 --aplicacao digital`
    (e `--dia 2 --caderno 7`), depois `estruturar_questoes.py` com os mesmos argumentos e `importar_microdados.py --ano 2020`.

## 2020 digital: conserto das 48 (27/12/2026) — **pronto, prova não liberada**
Pedido da Roberta; feito pela sessão que conferiu a prova. Causa e conserto de cada grupo:
- **Palavras coladas ou partidas** (D1 Q006 Q032 Q051 Q055; D2 Q100 Q108 Q133 Q152 Q162 Q167): o PDF às vezes não grava o
  espaço, grava em letra menor ou grava um espaço de largura zero no meio da palavra. `acertar_espacos()` em
  `extrair_prova_regular.py` decide pelo vão que se vê na página. Também acertou espaços na D1 Q036 e na D2 Q123 Q127 Q151
  Q153 Q178. Só roda na digital (`PAGINA_DIGITAL`).
- **Linha que virou figura** (D2 Q107 Q121 Q143 Q159): transcrita em `listas/linhas_texto_conferidas.json`.
- **Imagem cortada** (D2 Q121 Q123): `incluir_figuras_da_borda()`, também só na digital.
- **Quebras no meio do texto** (35 questões): `juntar_linhas.py` descartava as linhas da digital por serem largas demais e media
  a coluna errado; o limite passou de 36 para 60 só para ela.
- **D2 Q140**: `formatar_textos.py` tomava "*******@" por negrito feito à mão e pulava a questão; expressão corrigida.
- **D2 Q108** "superbac-/térias": edição em `edicoes.json` (caso único).
- **Formatação** rodada: `data/enem/formatacao/2020_digital_D1_CD1.json` e `2020_digital_D2_CD7.json`.
- **Imagens:** 9 recortes que a reextração deixou sem uso foram apagados; sobram 51 órfãs antigas (item de 26/12).
- **Outras provas:** banco gerado com os scripts antigos × novos: 6 670 questões, nenhuma diferença. Extrator antigo ×
  novo em 2020 regular D1 e reaplicação D2: saídas idênticas. `banco_questoes.js` do repositório não foi regravado.
- **Ao liberar:** em banco de teste com a digital, 1 192 questões de Matemática de outras provas mudam de posição na escala
  de dificuldade e 132 mudam de nível; é o cálculo que já existia, não este conserto.
