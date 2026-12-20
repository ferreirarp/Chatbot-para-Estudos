## RESUMO PARA RETOMAR (sessão back de 18-20/12/2026; ler antes de continuar)
**Estado:** a back parou em 20/12 por decisão da Roberta. Tudo commitado e enviado. Nada publicado.

**Pedidos abertos da correção (fazer primeiro, nesta ordem sugerida):**
1. ~~2010~~ **PRONTO em 20/12** (entrada "2010: faixa cinza do Questão N" abaixo). Sobrou, com outra causa: 5 questões
   inteiras (texto + figura) numa imagem só (regular D2 Q160 Q162 Q164 Q173; 2ª apl. D1 Q060) e 2ª apl. D2 Q111.
2. 1998-2008: **as 3 partes PRONTAS em 20/12** (3ª: texto de apoio; entrada abaixo). **1ª parte PRONTA em 20/12** (cabeçalho "ENEM/98" + Q01 com a redação; faixa "RASCUNHO" de 2006-2008;
   entrada abaixo). **2ª parte (alternativa E cortada) PRONTA em 20/12.** Falta: texto de apoio compartilhado. Pedido original:
   "Pedido da correção (20/12/2026): 1998-2008" (logo abaixo): recorte da imagem da questão — faixa "ENEM/98" no topo
   (1998), alternativa E cortada embaixo, texto de apoio compartilhado só na 1ª questão (e o da seguinte no pé da
   anterior), faixa "RASCUNHO" no recorte (2006-2008). 1998 PARADA.
Ao terminar cada um: marcar "pronto para correção" em `docs/status/correcao.md`, com os nomes de figura que mudarem.

**Feito em 20/12 (detalhes nas entradas datadas abaixo, mais novas primeiro):**
- Tipo de aplicação `segunda` (2ª aplicação de 2016).
- 2010 reextraído: faixas da borda, rótulos escondidos (Courier, "MT - PROVA I", "Rascunho"), alternativas
  desalinhadas (leitura linha a linha, `ALTERNATIVAS_POR_LINHA`), imagem que passa da página. Só perfis de 2010.
- 2009 reextraído: colunas deslocadas (p. 5, 16, 25; `CORREDOR_DE_RESERVA`), divisória desenhada como retângulo,
  faixa "Questão N" como 1ª figura (`FOLGA_CABECALHO` 4 pt; 54 → 0). Só perfil de 2009.
- Rótulo "Questão N" fora do texto (2009 D1 Q14 Q83; 2012 PPL D2 Q96; 2014 3ª D2 Q99 Q100); conferido em 72 provas.
- 1998-2008: textos compartilhados de 2005-2008 (`gravar_textos_base()`); negrito falso (`dedupe_chars`); alternativas
  na mesma linha e em grade; linha da fronteira entre questões; divisória mais alta (2007 Q31-Q41). 5 alternativas de
  texto: 599 → 665 de 693. Alerta novo "alternativa sem texto".
- `.gitignore` (`data/redacao/pacotes/`), `gerar_banco.py` (`completar_caminhos()` nas edições), `regra10.py` (faixa).
- Pedido escrito em `docs/status/correcao.md` ("Pedido da back (20/12/2026)"): a correção já respondeu com os 2 pedidos acima.
- Sempre conferido: código antigo × novo nos outros anos (2009-2026 e 1998-2008) sem mudança fora do alvo.

**Decisões da Roberta (18-20/12):** lista de provas liberadas; várias matrizes (`data/matrizes/`, campo `matriz`);
extrator à parte para 1998-2008; prova de 1998-2008 como `regular_D1_CD1` com `area: null`; ordem de 20/12 (segunda →
2010 → textos de 1998-2008) cumprida; back parada no fim de 20/12.

**Próximo passo exato:** nada aberto da correção. 1998-2008 (3 partes) e 2010 PRONTOS em 20/12. Pendências da back
abaixo ("Outras pendências") e, de 2010, as 5 questões inteiras numa imagem só (a Roberta decide).

**Outras pendências da back (grandes, em anos já corrigidos à mão; a Roberta decide):** divisória recusada (2011 D2
p. 4, 2013 PPL D2 p. 22, 2015 PPL D1 p. 28) e páginas sem divisória em 2011-2015; recortes de figura de 2021-2026
(linha de texto no topo, figura larga partida). Sem script (correção, à vista): 12 "alternativa sem texto" e 5
"alternativa E longa" de 1998-2008.

**Ferramentas de conferência** (rascunho da sessão, não versionadas): rodar extrator+estruturador numa pasta fora do
repositório com o código antigo e o novo e comparar JSON e imagens (como `scripts/ferramentas/comparar_extracao/`,
com o gabarito tirado do JSON atual para 2009-2011 em vez dos microdados).

**Avisos:** `aplicar.py` não conhece `texto_base` nem `*_textos_base.json`. O banco salvo não foi regerado (fica para o
fechamento da revisão). PDFs em `.cache/enem` (fora do git; baixar com `scripts/ferramentas/baixar_provas.py`; 1998-2008
em `<ano>/<ano>_amarela.pdf`). `auditar_habilidade.py` (revisão) ainda lê o caminho antigo da matriz (pedido em `revisao.md`).

## 20/12/2026 (back): 1998-2008, 3ª parte (texto de apoio compartilhado) — PRONTO para correção
- Lista conferida: `docs/status/listas/textos_compartilhados_1998_2008.json` (25 casos: "acima" do número da 1ª questão,
  "dentro" da questão anterior até uma linha, "pe" = no pé da anterior).
- `extrair_prova_antiga.py`: `marcar_textos_compartilhados()` (depois do `mover_inicios`) põe títulos invisíveis
  (`TITULOS_EXTRA`, via `titulos_antigos()` no lugar de `E.titulos_de_secao`) e acerta as marcas; o `segmentar()` faz do
  título ao número seguinte um texto compartilhado, como os "Texto para as questões" de 2005-2008. Avisos que o extrator
  atual não conhecia (`RE_AVISO`): "Diagrama/Gráfico/Figura/Quadro para as questões", "(Instruções:) As questões (de
  números) X e Y referem-se", "Para responder às questões X e Y". `acertar_textos_compartilhados()`: sem faixa de
  cabeçalho nos títulos invisíveis (a 1ª linha é conteúdo), só o número no tipo "dentro", e o título do aviso sai do texto
  (`ES.TITULO_TEXTO_BASE` trocado durante o script).
- Resultado: 31 textos compartilhados novos (1998: 13; 1999: 3; 2000: 2; 2003: 4; 2004: 2; 2005: 2; 2006: 1; 2008: 3),
  nenhum com alerta além de "fórmula recortada" (1998 T31, 1999 T03). As questões-fonte perdem o apoio do próprio texto
  (10 ficam só texto; imagem apagada). "pe": 1999 Q39, 2001 Q30, 2004 Q25 começam no apoio (sai do pé da Q38/Q29/Q24).
  2005 T01: o poema "A Dança e a Alma", antes fora de qualquer questão. 2008 Q47 e Q34 perdem a figura das Q48-49 e
  Q35-36. 2002 e 2007 idênticos. Conferidas à vista as 20 figuras novas. Verificador 593 → 593.
- À mão (correção): 1998 T31 (quadro do DNA em texto, com "____" e setas "⇓" como recortes minúsculos; talvez trocar
  por imagem); 1999 T24 (2 fios duplos de separação como figuras soltas); 1999 T03 (1ª linha recortada como fórmula).

## 20/12/2026 (back): 1998-2008, 2ª parte (alternativa E cortada embaixo) — PRONTO para correção
- Causas (`extrair_prova_antiga.py`): (1) a E da última linha da página desce até 803 (1998), 798 (2002) e 738 (2005); a
  `BASE` era 803/797/738 e o pedaço que encosta nela perde 2 pt (`MARGEM` do `segmentar`). `BASE` → 805/800/740, logo
  acima do rodapé (fio em 805; fio em 799,2; texto em 740,2). (2) 2005 Q26: tabela ao lado das alternativas; a linha
  "Lâmpadas" (na altura da E) era lida como início da Q27. `fim_das_alternativas()` agora só aceita a sobra que começa
  abaixo da linha da E na mesma página (as linhas de `linhas_da_questao()` ganharam `bottom`).
- Resultado (1998-2008 inteiros, antigo × novo): 45 questões; 43 só ganham 2-3 pt no pé da imagem (as do pé da página;
  conferido à vista: E inteira, sem rodapé). Texto: 2005 Q26 com as 5 alternativas (era 4) e Q27 começando em "As
  cobras..." (virou só texto; imagem apagada). 1999-2001, 2003-2004, 2006-2008 idênticos. Verificador 594 → 593.
- À mão: 2005 Q26 E = "R$ 230. Lâmpadas 0,10 6" (a linha da tabela ao lado entra no texto da alternativa).

## 20/12/2026 (back): 1998-2008, 1ª parte (cabeçalho de 1998, Q01 com a redação, faixa "RASCUNHO") — PRONTO para correção
- `extrair_prova_antiga.py`: (1) 1998 `TOPO` 32 → 48 (o cabeçalho "ENEM/98", texto e fios, vai de 19,8 a 45,5; o texto
  da prova começa em 53). (2) 1998: o título "QUESTÕES OBJETIVAS" conta como fileira separadora no `achar_marcas()`
  (`fim_do_titulo_objetivas()`): a Q01 começa em "Observe nas questões 1 e 2" e não leva mais a proposta de redação.
  (3) 2006-2008: `cortar_no_rascunho()` termina a questão logo acima do rótulo "RASCUNHO" (quadrinho + traço + branco) e
  descarta os pedaços seguintes (2007 Q12 levava o alto da página seguinte). Só ano ≥ 2006: em 1999 p. 3 o "RASCUNHO"
  fica no meio da página e cortava 113 palavras da Q07.
- Resultado (código antigo × novo, 1998-2008 inteiros; repositório = extração antiga): 27 questões mudaram, nenhuma
  palavra perdida além do lixo do cabeçalho ("(1(0îäå" em 21 de 1998; a letra da redação em Q01) e de "RASCUNHO" na
  alternativa E. 1999-2005 idênticos; `*_textos_base.json` idênticos. 2006 Q20 Q55, 2007 Q24, 2008 Q31 viraram só texto
  (eram "tabela/fórmula" só pelo quadro do rascunho; imagem apagada). Conferido à vista: 10 imagens de 1998 e as 6 de
  2006-2008. Verificador 594 → 594.
- Resto mínimo: 2007 Q37 (o rótulo fica abaixo da área da questão; um traço do quadro aparece no canto de baixo).

## 20/12/2026 (back): 2010: faixa cinza do "Questão N" virava figura — PRONTO para correção
- Causa: a faixa cinza do cabeçalho (e o logotipo do alto) é desenhada como curvas preenchidas cujas caixas passam da
  margem e descem 55-300 pt abaixo do rótulo. O estruturador só descarta decoração que caiba inteira na faixa do
  cabeçalho, então ela contava como desenho: virava figura e levava junto o 1º parágrafo (ou a questão marcada como
  "figura/gráfico" sem ter figura).
- Conserto (`extrair_prova_regular.py`, `tirar_faixas_da_borda()`, só perfis de 2010 com `FUNDO_2010`): tira da página
  as curvas preenchidas no cinza da decoração (`CINZA_DECORACAO_2010`: CMYK 30% no regular, RGB na 2ª aplicação) que
  passam da área do texto (margem ou alto). Os outros anos não passam por esse código.
- Resultado (4 cadernos; código antigo × novo, gabarito tirado do JSON atual): 73 questões + texto-base T125 (reg. D2)
  mudaram. 26 viraram só texto (eram "figura" só pela faixa); nas outras o texto do início voltou e a figura ficou só
  com o desenho. Nenhuma palavra perdida (só "identificar -se" → "identificar-se" em reg. D2 Q109). Vistas à vista as
  13 com figura que mudou: Q063 (célula a combustível), 2ª apl. Q076 Q081 Q155 certas. Verificador 595 → 594; imagens
  órfãs 42 → 41. Gravado direto (2010 sem edição em `edicoes.json`; JSON do repositório = extração antiga).
- Tentado e desfeito: rejeitar em `_alternativas_raster()` a mesma imagem para várias letras (11 questões de 2010 têm as
  5 "alternativas em imagem" iguais). Piorou reg. D1 Q083 (texto sumia sem alerta) e 2ª apl. D2 Q146. Fica pendente.
- Para a correção, à mão: reg. D1 Q083 (foto com caixa transparente sobre o texto; sai com "texto difere do PDF"; a
  imagem inteira está certa); reg. D2 Q167 (2ª linha do título "das Copas do Mundo" cortada no topo da figura e fora
  do texto); 2ª apl. D2 Q121 (uma linha com travessão recortada como fórmula, com alerta).
- **Sobrou, outra causa (não investigada):** questão inteira numa imagem só, sem alerta — reg. D2 Q160 Q162 Q164 Q173,
  2ª apl. D1 Q060 (5: pela regra, script); 2ª apl. D2 Q111 (texto inteiro como figura; perto do rótulo só um traço
  horizontal em 96 pt e o logotipo em outro cinza).

## Pedido da correção (20/12/2026): 1998-2008 — recorte da imagem da questão (defeitos repetidos)
Em 1998 a página mostra a **imagem inteira da questão** (49 de 63 têm `imagem`, sem `blocos`), então o recorte é o que o
aluno vê. Conferidas as 49 imagens em folhas de contato (PDF em `.cache/enem/1998/1998_amarela.pdf`). Nenhuma edição feita;
1998 fica fora de `provas_liberadas.txt` até o conserto. Provavelmente vale para 1999-2008 (mesmo extrator): não conferido.
1. **Faixa do cabeçalho "ENEM/98" no topo da imagem** (10): Q01 Q06 Q13 Q24 Q26 Q36 Q50 Q54 Q56 Q63. A Q01 ainda leva
   toda a proposta de redação e a faixa "QUESTÕES OBJETIVAS" (deve começar em "Observe nas questões 1 e 2...").
2. **Alternativa E cortada embaixo** (5): Q02 Q23 Q29 Q32 Q55.
3. **Texto de apoio compartilhado só na 1ª questão** (a seguinte fica sem o texto, quadro ou gráfico a que se refere) (12+):
   Q02 (de Q01: "Observe nas questões 1 e 2..."), Q21 (de Q20), Q23 (tabela da Q22), Q26 e Q27 (árvore da Q25), Q32 (quadro da
   Q31), Q34 (poema, a localizar), Q38 (texto da Q37), Q48 e Q49 (trechos da Q47), Q51 (gráfico da Q50), Q53 (texto da Q52),
   Q56 (depoimentos da Q55). Sugestão: texto-base em imagem, como os de 2005-2008.
- Menor: Q63 com grande área em branco embaixo. Texto extraído (oculto em "Ver texto extraído") com "(cid:" em Q17 Q31 Q50 Q63.
- Ainda não conferido em 1998: as 14 questões só de texto (ficam para depois do conserto, porque a reextração pode mudá-las).

**Varredura de 1999-2008 (correção, 20/12; sem edição).** Vistos o topo e o pé dos 381 recortes em folhas de contato e as
imagens inteiras das ~25 suspeitas. PDFs em `.cache/enem/<ano>/<ano>_amarela.pdf`.
1. Cabeçalho da página no topo: **só em 1998** (nos outros anos os recortes começam no número da questão).
2. **Alternativa E cortada embaixo:** 2002 Q13 Q35; 2005 Q26 (tabela e alternativa E cortadas: o resto — linha "Lâmpadas" e
   "(E) R$ 230." — está no topo da Q27) Q36.
3. **Texto de apoio da questão seguinte no pé da anterior** (a seguinte fica sem ele): 1999 Q38 (texto "SAPATARIA PAPALIA" e
   foto são da Q39, que ficou só com o comando e as alternativas); 2001 Q29 (textos I e II de Hobbes/Bobbio são da Q30, que é
   só texto e diz "Hobbes (texto I)"). 2004 Q24 leva no pé o título "FRANK & ERNEST/Bob Thaves" da tirinha da Q25 (menor).
4. **Texto de apoio compartilhado não ligado** (questão sem `texto_base` que cita o texto, gráfico ou tabela de outra) —
   candidatas por busca no enunciado, a confirmar: 1999 Q04 Q05 (texto da Q03), Q25 (gráfico da Q24), Q36 (diagrama da Q35);
   2000 Q42 (modelo da Q41), Q53; 2001 Q30; 2003 Q25 ("questão anterior"), Q58 ("tabela da questão anterior"); 2004 Q21
   (poema); 2005 Q01 Q02 (poema), Q59 ("texto 2"); 2008 Q36 (o PDF diz "Gráfico para as questões 35 e 36"). Em 2005-2008 os
   `texto_base` já montados não foram conferidos.
5. **2006-2008: a faixa "RASCUNHO" e a área em branco abaixo dela entram no recorte** (vistos 2006 Q20 Q27 Q55; 2007 Q12
   Q24 Q37; 2008 Q31; parece ser o padrão desses anos). Não esconde nada, mas ocupa até metade da imagem.

## Pedido da correção (20/12/2026): 2010 — início do texto salvo como figura junto com a faixa "Questão N"
- **2010 volta para a back; a correção de 2010 está PARADA** (nenhuma edição em `edicoes.json`).
- Defeito: em 2010 o 1º parágrafo (às vezes o texto todo até a fonte) depois do cabeçalho sai como **figura**, com a
  ponta direita da faixa cinza "Questão N" no topo da imagem; no texto do banco esse trecho **falta** (o PDF tem o
  texto como texto; conferido com pdfplumber em regular D1 Q013 e Q020). É o mesmo das 2ª apl. D1 Q058 e D2 Q111,
  que a back deixou para a mão, mas não são 2: são dezenas, então vale a regra das 3+ questões (script).
- Vistas no painel (PDF × figura), defeito confirmado: regular D1 Q013 Q020 Q027 Q036 Q044 Q063; 2ª apl. D1 Q058;
  2ª apl. D2 Q147. Em Q063 a figura leva o parágrafo **e** o esquema da célula a combustível juntos.
- Candidatas pela medição (questão abre com figura e as primeiras palavras do PDF não estão no texto do banco;
  algumas podem ser tabela/mapa legítimo, ex.: reg. D2 Q136 Q143, 2ª apl. D1 Q076):
  - regular D1: Q013 Q020 Q027 Q036 Q044 Q063 Q068 Q072 Q078 Q087
  - regular D2: Q113 Q131 Q136 Q143 Q159 Q160 Q162 Q164 Q166 Q173 Q176
  - 2ª apl. D1: Q018 Q024 Q058 Q060 Q076 Q081 Q085 (Q058 não sai na medição, mas está no painel)
  - 2ª apl. D2: Q103 Q108 Q111 Q121 Q133 Q139 Q147 Q155 Q163 Q169 Q177
- Suspeita (não testada): a faixa cinza do cabeçalho (desenho em degradê) não é descartada em 2010 e se junta ao texto
  logo abaixo numa região de "desenho"; em 2009 a `FOLGA_CABECALHO` resolveu caso parecido.
- 2009 não tem esse defeito (só D1 Q039 e D2 Q137, texto ao lado da figura; a correção faz à mão).
- Ferramenta de medição (rascunho da correção, não versionada): janela de 60 pt abaixo do cabeçalho no PDF × texto do banco.
- Ao terminar, marcar "pronto para correção" em `docs/status/correcao.md`, com os nomes de figura que mudarem.

## 20/12/2026 (back): 3 consertos pequenos de `problemas-front-back.md` (Back)
- `.gitignore`: linha `data/redacao/pacotes/` (pacotes de imagens do `scripts/redacao/empacotar.py`).
- `gerar_banco.py`: `completar_caminhos()` nas edições: figura com caminho relativo ganha `data/enem/<ano>/` e vira
  aviso; figura citada que não existe também vira aviso. Hoje nenhuma das 1054 edições tem caminho relativo e
  nenhuma figura falta: banco gerado idêntico ao anterior (6305 questões). Testado com edição de mentira.
- `fichas_enem/regra10.py` (`checar`): "muito fácil (faixa "para não zerar")" era lido como "fácil" (o parêntese da
  faixa saía junto com o da habilidade); agora vale a faixa entre aspas. 2018 PPL D1: avisos de nível 25 → 21; no
  total 1044 → 1042 (2 fichas passam a mostrar a diferença real). As outras contagens do `checar` iguais.

## 20/12/2026 (back): 2007, divisória das colunas (resto da pendência 2)
- 2007 p. 12, 13 e 14: o extrator antigo pegava a 1ª linha vertical alta perto do meio, que era a borda de um
  quadro de figura (x 343, 260, 341), e não a divisória (x 297, quase a página toda). As colunas se misturavam e
  as questões 31-41 saíam trocadas (Q31 e Q39 vazias). `zonas_da_pagina` agora fica com a mais alta (no empate,
  a mais perto do meio), para linha e para retângulo fino.
- Resultado: só 2007 muda (12 questões; os outros 10 anos idênticos). 2007: com 5 alternativas 55 → 59;
  enunciado vazio 3 → 0; "alternativa E longa" 2 → 0; com alerta 11 → 4. Total 1998-2008: 5 alternativas 665
  de 693, com alerta 41. Conferidas à vista as 10 imagens que mudaram (Q30-Q34, Q37, Q38, Q40, Q42, T35).
- Verificador: 598 → 595 pendências.

## 20/12/2026 (back): 1998-2008, alternativas na mesma linha (pendência 2)
- Causa principal: alternativas curtas na mesma linha ("(A) I. (B) II. (C) III.") ou em grade (A e D numa linha,
  B e E na outra); o extrator só via a letra no começo da linha. `partes_da_linha()` quebra a linha que começa
  com letra nas outras letras dela ("(B)" de 1998-2005; letra em círculo de 2007-2008; letra isolada de 2006, só
  na fonte das letras de alternativa, `FONTE_LETRA`, porque os rótulos A-E do desenho da 2006 Q10 têm outra
  fonte). Depois da A, a montagem aceita as letras fora de ordem (grade).
- Achados no caminho, também consertados:
  (a) linha na fronteira entre duas questões entrava nas duas (o recorte do pdfplumber corta a caixa do caractere
  e o centro mudava): agora cada caractere fica na questão onde está o centro, medido antes do recorte. Isso
  tirou do começo de muitas questões a última linha da anterior e o cabeçalho "ENEM 2005", e acertou 2000 Q44-Q52
  (o texto de cada uma estava empurrado para a seguinte);
  (b) fim das alternativas (que acha o início da questão seguinte): margem = letra mais à esquerda; linha que
  começa com letra ou sem palavras (índices "1 2 1 3", 2004 Q38) não é início de questão;
  (c) alerta novo "alternativa sem texto (X)": letras achadas e texto vazio (alternativas em desenho).
- Resultado (11 anos, 693 questões): com 5 alternativas de texto 599 → 661; com algum alerta 109 → 48; enunciado
  vazio 5 → 3; "alternativa E longa" 7 → 7; "alternativa sem texto" 12 (alerta novo). Nenhuma questão que tinha 5
  alternativas piorou. Mudaram 160 questões (2000: 41, 2005: 37); conferidas por amostra (as linhas que saíram do
  começo de uma questão estavam duplicadas e continuam na anterior) e 8 imagens de questão à vista (o recorte
  deixou de incluir o começo da seguinte). Textos compartilhados, habilidades e as outras imagens iguais.
- 1998-2008 não têm edição em `edicoes.json`. Verificador: 651 → 598 pendências.

## 20/12/2026 (back): rótulo "Questão N" no texto (pendência 6)
- Eram 3 causas, não 1: (a) estruturador, "Questão" e o número em linhas separadas (corpos 7 e 8 pt; 2009 D1 Q14
  Q83): `_linhas` tira o par colado lado a lado; (b) "QUESTÃO 96." com ponto (2012 PPL D2 Q96): a regra aceita o
  ponto; (c) extrator, rótulo colado no começo da linha ("QUESTÃO 99 Nessa...", 2014 3ª apl. D2 Q99 Q100):
  `texto_da_questao` tira o rótulo da própria questão do começo da linha (também "QUESTÃO 96 .").
- 2007 Q33 Q41 não é rótulo: divisão trocada das questões (pendência 2).
- Teste nas 3 provas (código antigo × novo): mudam só as 5 questões. 1998-2008 (2005-2008, com os textos
  compartilhados) idênticos. Gravadas só as 5 questões, campo a campo e só onde o repositório era igual à saída
  antiga: 2012 PPL D2 e 2014 3ª apl. D2 diferem da extração atual em outras questões e não foram sobrescritos.
  Q96, Q99 e Q100 têm edição manual em `edicoes.json` que substitui esses campos (continua valendo). A figura
  `reaplicacao_D2_CD6_Q096_f1.png` (citada na edição) é a mesma pintura, agora sem a borda de cima cortada.
- Conferência completa (20/12): as 72 provas de 2009-2026 (79 arquivos), código antigo × novo: mudam só as 5
  questões; imagens iguais, menos 2 (a da Q96 acima e 2009 D1 `regular_D1_CD1_Q039_f1.png`, que perdeu a faixa
  "Questão 39" no topo do recorte; trocada no repositório).
- Verificador: 656 → 651 pendências.

## 20/12/2026 (back): 2009 reextraído — pedido da correção (pág. 16 e 25; faixa "Questão N")
- Colunas misturadas: as páginas 5, 16 e 25 do D1 não têm o corredor no lugar de sempre (coluna da esquerda até
  x 305, ou a da direita começando em 299) e saíam em uma coluna. Perfil "2009" com `CORREDOR_DE_RESERVA`: se mais
  da metade da página fica em largura total, usa o corredor medido na página (`corredor_da_pagina`) quando ele
  deixa a página em 2 colunas. Só essas 3 páginas mudam. A pág. 5 (Q12-Q14) não estava no pedido; tinha o mesmo defeito.
- A linha entre as colunas de 2009 é um retângulo fino (x 297 ou 316), não uma linha: virava "desenho" dentro da
  coluna (D1 Q42: alternativa E salva como imagem). `tirar_divisoria_desenhada()` tira esses retângulos em 2009.
- Faixa "Questão N" como 1ª figura (54 questões, com a D1 Q045): a caixa sobe até 3,6 pt acima do texto e a
  faixa descartada só cobria 3 pt. `FOLGA_CABECALHO` = 4 pt no perfil de 2009 (outros anos: 3, sem mudança). 54 → 0.
  Em 39 questões a faixa era a única "figura" (classificada como fórmula): passam a ser só texto (sem imagem).
  **Nomes de figura:** onde a faixa era a f1, as figuras seguintes foram renumeradas (f2 → f1). 2009 não tem edição
  em `edicoes.json`, então nada aponta para os nomes antigos. 93 imagens antigas apagadas.
- Alternativas de texto pela leitura linha a linha (`ALTERNATIVAS_POR_LINHA`, antes só em 2010) agora também em
  2009. Critério refeito: troca se alguma alternativa saiu vazia ou se as primeiras letras (até 6, sem algarismos
  nem índices) diferem. Assim "CO₂", frações e "10 doses. Rascunho" não disparam a troca. Questão só de texto sem 5
  alternativas (D2 Q154, alternativas em grade) também passa pelo estruturador em 2009-2010.
- Resultado 2009: D1 Q12 Q13 Q14 Q42 Q43 Q44 Q45 Q73 Q74 Q75 com 5 alternativas e sem alerta (antes Q42 e Q73 vazias,
  Q43-Q45 e Q75 entrelaçadas). Conferidas à vista as 5 que perderam a imagem por serem só texto (Q42 Q44 Q72 Q74 Q75).
- 2010 refeito com o critério novo: igual ao commit anterior, menos 2010 regular D2 Q163 C ("y = π R.", espaço a
  mais; conferir à mão) e 2ª apl. D2 "Q9" (a falsa) agora com "alternativas incompletas: conferir".
- Sem mudança fora de 2009-2010: 2011 (4 provas), 2017 (D1, D2) e 1998-2008 idênticos ao código anterior.
- Verificador: 667 → 656 pendências.

## 20/12/2026 (back): textos compartilhados de 2005-2008 montados (pendência 1)
- O trecho do `estruturar_questoes.py` que grava os textos-base virou a função `gravar_textos_base()` (mesmo código;
  2009, 2011 e 2017 reconferidos: JSON e imagens idênticos). `extrair_prova_antiga.py` chama essa função no fim de
  cada ano: `data/enem/<ano>/regular_D1_CD1_textos_base.json` + figuras em `img/blocos/*_T*.png`.
- 18 textos: 2005 T17 T20; 2006 T05 T23 T52 T56; 2007 T03 T10 T23 T27 T35 T45 T49 T58; 2008 T01 T12 T30 T50.
  Ligados às questões pelo `texto_base` que já existia (1998-2004 não têm "Texto para as questões"). Conferidos o
  texto e as 17 figuras à vista. Um aviso: 2006 T52 "fórmula recortada como imagem" (a fórmula fica como figura).
- Negrito falso (cada letra desenhada 2 ou 4 vezes): `dedupe_chars(tolerance=1.0)` no extrator antigo, depois de
  achar as marcas (a marca "8888" de 2001 depende das cópias). Cópias a até 0,7 pt; letras dobradas legítimas a
  1,2 pt ou mais ("Lello", "William" ficam). Corrigiu 2 textos (2007 T10, T35) e 13 questões: 1998 Q025 Q031 Q063;
  2001 Q027 Q036 Q039 Q052 Q063; 2005 Q050; 2006 Q022; 2007 Q014 Q026 Q041 (só texto; imagens iguais).
- Teste do banco com lista temporária (2005-2008 liberadas, saída fora do repositório): os textos entram e ficam
  ligados às questões. Nada publicado; `provas_liberadas.txt` não mudou.
- Verificador: 671 → 667 pendências.

## 20/12/2026 (back): 2010 reextraído — defeitos do pedido da correção consertados no script
- Causas achadas (todas só nos perfis de 2010; flag nova `FUNDO_2010` nos perfis "2010a", "2010b", "2010r"):
  1. Faixa decorativa alta na borda da página (regular D2, x 493-605 e 9-105) contava como desenho: virava figura
     falsa e tapava o espaço entre as alternativas. `tirar_faixas_da_borda()` tira curva/retângulo alto, mais estreito
     que meia página, que passa da margem do texto (a moldura da 2ª aplicação fica).
  2. Texto escondido das figuras no regular D2: fonte Courier (linhas de 80 "_" e marcas "006", "45") e rótulos
     "MT - PROVA I" em Helvetica; também o rótulo "Rascunho". `tirar_rotulos_2010()` tira esses caracteres.
  3. Linhas muito juntas (caixa de uma linha encosta na da seguinte): o estruturador dividia as alternativas no
     lugar errado. Em 2010, sem alternativa em desenho, quando as 2 primeiras palavras de alguma alternativa diferem,
     vale a leitura linha a linha do extrator (`estruturar_questoes.py`; índices como "10⁹" contam como "109").
  4. Imagem que passa da borda da página (D2 Q144) passa a contar só a parte visível (senão a figura sumia).
- Resultado (4 cadernos): "Rascunho" 19 → 0; "_" 16 → 0; rodapé 3 → 0; alternativas desalinhadas 56 → 0 (as 5
  que o medidor ainda acusa estão certas: índices e texto que não é da alternativa); alternativa vazia 15 → 4
  (regular D1 Q084; D2 Q138 Q142; 2ª apl. D1 Q073); questões com "revisar" 65 → 26. Figuras: regular D2 perdeu a
  figura falsa em 6 questões só de texto (Q093-ingles Q106 Q123 Q125 Q134 Q137) e ganhou a figura real que faltava
  em 4 (Q147 Q160 Q162 Q164); conferido à vista. 35 imagens antigas apagadas.
- Sem mudança fora de 2010: código antigo × novo em 2009 (D1, D2), 2011 (4 provas) e 2017 (D1, D2): JSON e 931
  imagens idênticos. Extrator de 1998-2008 não liga a flag (não testado à parte).
- 2010 não tinha edição em `edicoes.json`; o JSON do repositório era igual à extração antiga (reaplicação: só avisos
  de ligadura de versão anterior). Verificador: 823 → 671 pendências.
- Fica para a correção, à mão: as 4 alternativas vazias acima, regular D2 Q150 D ("enco 8 m enda", caractere solto no
  PDF), 2ª apl. D2 "Q9" e Q121 "(cid:". Rodapé citado em 2ª apl. D2 Q147 Q153 Q175 não aparece mais no texto atual.
- Ferramentas de medição usadas (rascunho da sessão, não versionadas): contagem dos sinais e comparação das
  alternativas com a leitura linha a linha.

## 19/12/2026 (back): provas de 1998-2008 — ETAPA 4b (extrator à parte) EM ANDAMENTO
- Decisão da Roberta (19/12): extrator à parte. `scripts/extrair_prova_antiga.py` reaproveita o
  `extrair_prova_regular.py` sem mudá-lo (só troca, enquanto roda, a busca do número da questão e a divisão
  em colunas). Por isso não precisa de aviso à download nem de comparação nos anos já importados.
- Perfil por ano (`PERFIS`): área do texto, marca do número (fonte/corpo/regex; 2001 "8888"; 1998 começa na
  fileira separadora acima do número) e jeito da alternativa ("(A)", letra em círculo, letra isolada).
  Divisória lida por página (linha ou retângulo fino; 2008 p. 13 em x 315).
- Saída provisória `data/enem/<ano>/amarela.json` (nome fora do padrão do banco: não entra no banco nem no
  `checar.py`). **Até agora só gravada no rascunho, nada em `data/`.**
- Resultado atual (rascunho): 63/63 questões em todos os anos; 5 alternativas no texto: 1998 61, 1999 54,
  2000 55, 2001 60, 2002 49, 2003 60, 2004 52, 2005 45, 2006 54, 2007 53, 2008 56 (as outras têm imagem
  salva ou precisam de ajuste). Gabarito de `listas/gabaritos_1998_2008.json`.
- 20/12: **texto de apoio antes do número** resolvido em duas regras: (a) 2001, linha sem número na largura
  da coluna abre o bloco da questão seguinte; (b) todos os anos, a 1ª linha depois da alternativa E que volta
  para a margem da letra passa a ser o início da questão seguinte (2ª passada da segmentação). Alternativas E
  suspeitas (muito longas): de 29 para 7 (1999 Q25, Q38; 2000 Q47; 2001 Q29; 2007 Q34, Q40; 2008 Q47), agora
  com o alerta "alternativa E longa ... conferir".
- **Falta:** (2) Olhar as questões sem 5
  alternativas por ano. (3) Textos compartilhados ("Texto para as questões 12 e 13", 2005-2008): só ligados
  por id; montar o texto (passo do `estruturar_questoes.py`, ainda sem suporte aos anos antigos).
  (4) Decisão da Roberta: nome de arquivo e campos do banco para prova sem área nem dia.
- 20/12: **Roberta escolheu a recomendada.** Extração gravada: `data/enem/<ano>/regular_D1_CD1.json` (1998-2008, 63 cada,
  `area: null`, id `<ano>-regular-D1-CD1-Q<nnn>`), imagens em `img/`, habilidade em `data/enem/oficial/<ano>_regular_D1_CD1.json`
  (matriz enem1998; inferidas/duvidosas com `habilidade_conferir`). Fora de `provas_liberadas.txt` (pedido à correção). Teste com
  lista temporária: banco com 693 questões a mais, habilidade enem1998, sem erro (banco e lista desfeitos). Verificador: 823
  pendências (733 antes; as novas são dos anos antigos). Pedido à front em `problemas-front-back.md`.
  Ainda falta (back): montar os textos compartilhados (estruturar) e olhar as questões sem 5 alternativas.
- Pergunta respondida (20/12, ficou registrada): como o banco guarda e mostra a prova de 1998-2008,
  que não tem área nem dia?
  **Recomendação da back:** arquivo `data/enem/<ano>/regular_D1_CD1.json` (a prova amarela é a "Prova 1" de
  um dia só; encaixa no padrão do `gerar_banco.py` sem mudar nada) e id `<ano>-regular-D1-CD1-Q<nnn>`;
  `area: null` (não inventar área: a prova antiga não tinha), com a disciplina vindo da classificação, como
  nos outros anos; habilidade da matriz `enem1998`. Na página (pedido para a front): mostrar "Prova geral
  (1998-2008)" onde hoje aparece a área, e o filtro de área ganhar essa opção.
  Alternativa: atribuir uma área a cada questão pela disciplina (mais fácil para a página, mas não é dado
  oficial e mistura critérios).

## 19/12/2026 (back): provas de 1998-2008 — ETAPA 4a (medição do leiaute) PRONTA, extrator não mudado
- 11 cadernos amarelos baixados com `baixar()` para `.cache/enem/<ano>/` (fora do git).
- Medição em `docs/status/listas/leiaute_1998_2008.md` (script `listas/medir_leiaute_antigo.py`): todos A4,
  63 questões com marca achada em todos os anos, mas **cada ano marca a questão de um jeito** (fonte, corpo,
  "8888", "4.", número ao lado do comando em 1998); 1998, 1999, 2003-2005 têm 1 coluna; 2000-2001 2 colunas;
  2002 misto; 2006-2008 iguais ao formato de 2009 ("Questão N", 2 colunas, moldura).
- **Conclusão:** encaixar 1998-2005 nos perfis do `extrair_prova_regular.py` exigiria mudar o reconhecimento
  da questão (hoje só "QUESTÃO N" em negrito), com risco para 2009+. Proposta: extrator à parte para os anos
  antigos (reaproveita funções do atual sem mudá-lo); 2006-2008 talvez sirvam no extrator atual com perfil novo.
- Decisão pendente (Roberta): campos do banco para prova sem área nem dia (ver pergunta na conversa).

## 19/12/2026 (back): várias matrizes de habilidades — ETAPA 3 PRONTA (matriz de 1998-2008)
- `data/matrizes/enem1998.json`: 5 competências (I-V, com nome curto e texto) e 21 habilidades (H1-H21), cada
  uma com a lista das competências a que se liga (`"competencias": ["I", "II", "III"]`). `por_area: false`.
- Fonte: Relatório Pedagógico ENEM 2008 (`.cache/enem/2008/microdados/`, baixado do pacote do INEP como fez a
  download): competências na pág. 52-53, habilidades na seção 5.2 (pág. 142-145, grafia revisada), ligação na
  tabela da pág. 146 (pág. 148 do PDF). Tabela lida por posição das colunas e **conferida na imagem da página,
  21/21**. No PDF a 5ª competência sai como "VI" (erro de digitação): gravada como V.
- Limite: a ligação habilidade-competência foi conferida só no relatório de 2008 (os de 1998-2007 não foram lidos).
- `gerar_banco.py`: `montar_habilidade()` leva para o banco `competencias` (lista com número, romano, nome e
  texto) quando a matriz tem essa ligação; para a enem2009 nada muda. Banco gerado idêntico ao da etapa 2 (ainda
  não há questão de 1998-2008). Verificador: nada novo.
- Para a importação de 1998-2008: `docs/status/listas/habilidades_1998_2008.json` (da download) guarda o número
  (1-21); no banco vira "H<n>". 1998-2000 ainda sem habilidade por questão; 2004 Q22 sem habilidade.
- **Próximo:** provas de 1998-2008 (perfil de página A4, extração de 63 questões, nome de arquivo e campos do
  banco para prova sem área nem dia). Antes de mexer no extrator: aviso no status da download e comparação
  antes/depois nos anos já importados.

## 19/12/2026 (back): várias matrizes de habilidades — ETAPA 2 PRONTA (pasta de matrizes e campo `matriz`)
- `data/enem/matriz_referencia.json` → `data/matrizes/enem2009.json` (git mv), com `id`, `nome`, `fonte`,
  `por_area: true` e as habilidades em `"areas"`. Matriz nova = arquivo novo na pasta (sem área: `por_area:
  false` e `"habilidades": {código: {texto, competencia}}`).
- `scripts/gerar_banco.py`: `carregar_matrizes()`, `matriz_da_prova(ano)` (<= 2008 → enem1998, senão
  enem2009) e `montar_habilidade()`; a habilidade ganha `matriz`. Para enem2009 a `chave` continua "CN H17";
  outras matrizes usam "<matriz> H<n>". Autorais: `"matriz"` na questão ou na coleção (padrão enem2009).
  Matriz ou código inexistente vira aviso.
- `scripts/importar_microdados.py`: grava em `data/matrizes/enem2009.json`, trocando só `"areas"` (não
  testado com download real: o container não baixa os pacotes do INEP agora; lógica simples).
- **Comparação:** banco gerado com o código antigo × novo, mesmas fichas: 6305 questões nas duas; 5194 com
  habilidade só ganharam `matriz: "enem2009"`; 1111 idênticas; resto do arquivo igual; nenhum aviso novo.
  Banco salvo não foi regerado (fica para o fechamento da revisão).
- Pedidos: revisão (`auditar_habilidade.py` lê o caminho antigo), fichas (`comentarios_enem.md` cita o
  caminho antigo), front (`problemas-front-back.md`, só quando houver outra matriz).
- **Próximo (etapa 3):** criar `data/matrizes/enem1998.json` a partir do documento oficial da matriz de
  1998-2008 (5 competências, 21 habilidades); verificar o formato dos códigos no documento.

## 19/12/2026 (back): várias matrizes de habilidades — ETAPA 1 (levantamento) PRONTA, nada mudado
Pedido da Roberta (18-19/12): o sistema de habilidades precisa aceitar outras matrizes (1998-2008, outras
fontes, as dela). Começo por aqui, antes das provas de 1998-2008.

**O que hoje supõe a matriz atual (ENEM 2009+, 4 áreas, H1-H30):**
- `data/enem/matriz_referencia.json`: só uma matriz, `{área: {"H1": {texto, competencia}}}`.
- `scripts/importar_microdados.py`: lê o PDF da matriz e exige 30 habilidades por área; grava
  `habilidade: "H<n>"` a partir de `CO_HABILIDADE` (não existe para 1998-2008).
- `scripts/gerar_banco.py` (2 lugares: provas e autorais): monta `habilidade = {codigo, chave: "<área> H<n>",
  texto, competencia}` buscando na matriz única pela sigla da área.
- `scripts/comentarios.py` (aviso da regra 10) e `scripts/fichas_enem/regra10.py`: procuram "H<n>" na
  análise. Só dependem do número; servem para qualquer matriz com códigos "H<n>".
- `scripts/fichas_enem/auditar_habilidade.py`: compara com as outras habilidades da mesma área na matriz
  única (área revisão; quebraria em matriz sem área).
- `questoes.html` (área front, não mexo): filtro "Habilidade (Matriz de Referência)", área deduzida da
  `chave` ("CN H17".split(" ")[0]), editor com lista H1-H30 da área, ordenação por número.
- Não dependem: os lotes `r20*_lote*.py` (só texto das fichas antigas), `taxonomia.py` (conteúdos, não
  habilidades), `fichas_enem/base.py` e `fichas_banco200/base.py` (só o nome do arquivo da regra 10).

**Proposta (a mais simples, sem quebrar nada do que existe):**
1. Pasta `data/matrizes/`, um arquivo por matriz: `enem2009.json` (o conteúdo atual, movido; o caminho
   antigo some), depois `enem1998.json` e as da Roberta. Cada arquivo diz nome, fonte e se tem áreas.
2. No banco, `habilidade` ganha o campo `matriz` (ex.: "enem2009"). `codigo`, `chave`, `texto` e
   `competencia` continuam iguais para a matriz atual: a página segue funcionando sem mudança.
3. Qual matriz: provas do INEP pelo ano (2009+ → enem2009; 1998-2008 → enem1998); questões autorais
   aceitam `"matriz"` no JSON (sem ele, enem2009).
4. Regra 10 e `comentarios.py`: sem mudança (já só usam o número). `auditar_habilidade.py`: passar a
   olhar a matriz certa (pedido para a área revisão, dona do script).
5. Página: pedido para a front em `problemas-front-back.md` (filtro e editor por matriz), só quando
   entrar a primeira questão de outra matriz.
Teste de cada etapa: banco gerado igual ao atual, exceto o campo novo `matriz`.

## 18/12/2026 (back): lista de provas liberadas no banco — PRONTO (pedido da Roberta)
- `scripts/gerar_banco.py` só inclui as provas listadas em `data/enem/provas_liberadas.txt`
  (uma por linha, `<ano>/<arquivo sem .json>`; textos-base seguem a mesma lista). Provas extraídas
  fora da lista saem como "fora do banco" na saída do script; linha sem arquivo vira aviso.
- Lista inicial: 62 provas (2011 regular, 2012-2026), sem 2009, 2010, 2011 2ª aplicação e 2014 3ª
  aplicação. Banco gerado: 5935 questões, idêntico ao atual (0 questões diferentes). Arquivo do
  banco não mudou. `manutencao.py --so-verificar`: nada novo (as 733 pendências são da extração,
  inclusive dos anos não liberados).
- Quem atualiza a lista: a correção, ao liberar uma prova (pedido anotado em `correcao.md`). Não é
  mais preciso gerar o banco numa cópia sem as pastas.

## 18/12/2026 (back): rodapé de 2011-2015 — PRONTO (perfis novos, comparado e aplicado)
- Medido nos 18 cadernos: a linha do rodapé fica em 763,8 (2011) e em 769,7-772,0 (2012-2015),
  todas acima da BASE 773 do perfil "2016"; o texto da prova termina em 761,2 (2011) e até 769,9
  (2012-2015). 2014 regular D1 (639,4 pt): linha em 775,4, texto até 772,7, BASE era 778,7.
- `scripts/extrair_prova_regular.py`: perfis "2015" (BASE 769,5, `ate_ano` 2015) e "2011" (BASE
  762,5, `ate_ano` 2011); perfil "2014" com BASE 774. "2016" não mudou (2016+ não usa os novos).
  A 2011 2ª aplicação D2 (628,1 pt, ainda não importada) passa a usar o "2011".
- Comparação (`comparar_extracao`, 18 cadernos): 737 questões mudaram; 644 só na imagem da questão
  inteira (sem a linha do rodapé). As 93 com conteúdo: alternativa E que era imagem com a linha
  virou texto (33, todas 2011), questões só texto sem a "figura" falsa e sem o texto do rodapé
  ("CH - 1º dia | Caderno 1 ..."), 9 avisos "fórmula recortada como imagem" e 1 "alternativa
  continua em outra coluna" que eram o rodapé saíram. Conferido à vista: as 63 figuras que sumiram
  são lixo do rodapé ou alternativas-imagem; as 11 recortadas de novo (Guernica, tabela das urnas,
  globo da morte, etc.) ficaram inteiras. Borda de baixo da imagem com tinta: 0 piores, 467 melhores.
  Nenhum aviso novo de revisar. **Nenhuma questão piorou.**
- Aplicado em `data/enem/2011-2015`: 38 JSON mudaram; 575 só o arquivo da imagem da questão (295
  delas têm edição em `edicoes.json`, que não foi tocada); +104 só a imagem, em questões corrigidas
  direto no JSON cuja imagem era idêntica à da extração antiga (campos do JSON não mudaram). 20
  figuras-lixo apagadas. As 74 questões com conteúdo novo não aplicado já estão corrigidas por
  `edicoes.json` (alternativas/blocos digitados) ou à mão (só texto, `texto_fiel: true`).
  `checar.py` 2011-2015: mesmos avisos de antes. Listas: `docs/status/listas/rodape_2011_2015.md`.
- **Fica como estava:** 9 questões cuja imagem da questão alguém já tinha trocado (não mexi);
  alternativas-imagem com linha em 2012 reaplicação D1 Q006, Q053, Q090 e 2012 regular D1 Q042
  (defeito anterior, de outra causa no extrator; as 4 já estão corrigidas em `edicoes.json`).
- **Para a revisão:** o banco (`gerar_banco.py`) e os recortes ainda não foram regerados com essas
  imagens; entram no próximo fechamento.

## 18/12/2026 (back): colunas da 2010 2ª aplicação — PRONTO (pedido da download de 16/12)
- **Causa:** a moldura da página (curva 29-567 x 83-789, em todas as páginas deste caderno)
  (a) fazia `atravessa()` recusar a linha divisória parcial (D1 p. 19, D2 p. 11) e (b) bloqueava
  o corredor vazio em `zonas_por_corredor()`; a p. 12 do D2 não tem linha divisória e virava 1 zona.
- **Conserto em `extrair_prova_regular.py`:** `eh_moldura()` (passa das margens da área de texto
  dos dois lados e ocupa >= 90% da altura) é ignorada nos dois lugares. Primeira versão (>= 60% da
  altura, >= 90% da largura) partia figuras de largura total em 2 colunas (2024 PPL D1 Q39,
  2025 Belém D2 Q105): descartada. Hoje só 2009 D2 (1 pág.), 2010 regular D2 (1), 2010 2ª aplicação
  e 2011 têm moldura. Opção nova de perfil `CORREDOR_SEM_LINHA` (só "2010r"): página sem linha
  divisória é lida pelo corredor, se houver um trecho de 2 colunas com >= 40% da altura (senão
  fica inteira: D1 p. 17, tabela e alternativas curtas).
- **Comparação** (todos os 8 cadernos de 2009-2011 + os 6 com desenho de página inteira em
  2020-2025): só 11 questões mudaram, nenhuma piorou. 2010 2ª aplicação: D1 Q58 (0 → 5 alternativas),
  Q59, D2 Q108, Q112, Q114 sem mistura de colunas e sem aviso; Q109 (0 → 4) e Q111 (0 → 5);
  Q107 e Q57 só a imagem. 2011 D2 Q94 inglês: poema em 2 colunas sem linhas intercaladas (tem
  edição manual; não aplicada). Aplicadas 8 (Q57 e Q113 puladas: repositório já corrigido à mão).
  `checar.py` 2010: saem 2 avisos (Q59, Q108), entram 2 (Q58 "borda f0": texto vira figura sob a
  faixa do cabeçalho; Q111, ver abaixo).
- **Fica para depois:**
  1. **Coletânea no formato antigo** ("Texto para as questões 112 e 113."): 12 ocorrências em 4
     cadernos (2009 D2: 8; 2010 regular D2: 2; 2010 2ª aplicação D2: 1; 2011 D2: 1). O extrator só
     reconhece "Texto para as Questões de X a Y" (2025+); o texto cai na questão anterior. Na 2010
     2ª aplicação foi parar na alternativa E da Q111. RESOLVIDO em 18/12 (entrada acima).
  2. D1 Q58 e D2 Q111: parte do texto guardada como figura (legível, não pesquisável).
  3. D1 Q10: fonte sem mapa de caracteres; só com OCR.

## 18/12/2026 (back): coletânea no formato antigo (2009-2011) — PRONTO
- "Texto para as questões 112 e 113." / "Textos para as questões 107 e 108" agora vira texto-base,
  como o "Texto para as Questões de 06 a 10" de 2025+: `_titulos_por_linhas` acha o título em
  qualquer ponto da linha; o estruturador tira o título antes de conferir com o PDF (antes as
  letras dele davam "sobram"). Texto-base dentro da parte de língua leva a língua da questão
  seguinte (id `...-T92-espanhol`, 2010 regular D2): `segmentar` calcula, `id_texto_base()` monta.
- Comparação (2009-2011 D2 + 2025-2026 todos): 12 questões mudaram (a anterior a cada coletânea
  deixa de levar o texto dela), nenhuma piorou; 11 avisos de revisar saíram; 2025/2026 idênticos.
- Aplicado: 12 coletâneas em `data/enem/{2009,2010,2011}/*_textos_base.json` (2009 D2: 8; 2010
  regular D2: 2; 2010 2ª aplicação D2: 1; 2011 D2: 1), 24 questões com `texto_base`. 11 questões
  pelo `aplicar.py`; 2011 D2 Q121 à mão só enunciado/blocos/imagem (a edição dela é só nas
  alternativas). Nenhuma das 24 tinha a coletânea colada à mão (sem duplicar).
- A alternativa E da 2010 2ª aplicação D2 Q111 saiu limpa: pedido à correção retirado.
- `ferramentas/checar.py` pula `*_textos_base.json` (quebrava em 2025 e agora em 2009-2011).
  2009-2011: mesmos avisos, menos 1 (Q111 "alt E desalinhada").
- **Para a revisão:** banco/recortes ainda não regerados (próximo fechamento).

# Situação: sessão back

- 10/12/2026: **regra 10 no validador (para a sessão 4).** `python scripts/comentarios.py`
  agora mostra um AVISO (não erro; o código de saída não muda) para cada ficha cuja questão
  tem habilidade (INEP em `data/enem/oficial`, ou a da questão autoral) e cuja
  `professor.analise` (ou `analise`, formato antigo) não cita o código ("H23", "H 23" ou
  "habilidade 23") **fora** do parágrafo "**Dados do INEP:**". Esse parágrafo não conta,
  porque a regra pede o argumento, não só o código. Hoje: 3768 avisos (quase todas as fichas
  antigas; 2024_regular_D1 tem 6 e 2025_regular_D1 tem 54). Lista por prova:
  `python scripts/comentarios.py --regra10 2016_regular_D1_CD1`. A checagem só vê o código;
  se o argumento é bom, só a leitura diz. Quando os avisos zerarem, avisem aqui que eu
  transformo em erro.
- 13/12/2026: **campo `fonte` de 2016-2019 corrigido** (tarefa 3). Os links reais de cada
  prova e gabarito estão em `URLS_ATE_2019` (`scripts/comum.py`), tirados da página do INEP
  de cada ano; `extrair_prova_regular.urls()` usa a tabela e cai no padrão de 2020+. Só o
  campo `fonte` mudou nos 16 JSON (1475 questões); o banco não usa esse campo, não precisa
  regenerar. **Para a sessão 1 (download):** num ano novo até 2019, acrescente a linha do ano
  em `URLS_ATE_2019` em vez de baixar à mão. Ferramenta nova:
  `python scripts/ferramentas/baixar_provas.py [ano ...]` baixa para `.cache/enem/` os PDFs de
  todas as provas importadas, com o nome que o extrator espera.
- 14/12/2026: **defeitos recorrentes do extrator/estruturador (tarefa 2) e 2016 D1 Q86 (tarefa 4).**
  Código: commits e546b98 e "corrige pioras da absorção". O que mudou:
  íons com índice/carga na ordem certa; circunflexo de ângulo não vira mais ⃗; título da área
  seguinte não entra mais na última alternativa (título de várias linhas); linhas de fração,
  índice e √ viram texto ou fórmula inteira em vez de recorte cortado; menos linhas em branco
  espúrias; recorte de figura apara pela tinta (rótulos de eixo entram mais vezes); pedaços de
  figura lado a lado, separados pelo corredor da coluna, viram uma imagem só (era a causa de
  2016 D1 Q86). `gerar_banco.py`: a edição `imagem` agora vale também para questões com
  `blocos` (hoje nenhuma edição usa isso; banco gerado ficou idêntico byte a byte).
  **Contagem:** comparação antes/depois nas 44 provas importadas (PDFs do `.cache`): 0 falhas,
  208 questões mudaram; pioras achadas na revisão foram corrigidas antes de aplicar.
  **Aplicadas aos dados: 73** (66 inteiras, 7 só a imagem da questão inteira). **Puladas:
  121** porque têm edição manual em `edicoes.json` (os `campos` editados escondem a melhoria) e
  **14** porque o dado no repositório já difere do que o extrator gerava (alguém mexeu).
  **Não resolvido:** defeito 7 (alternativa-imagem com título deslocado) não investigado;
  defeito 6 (rótulo de eixo fora da figura) só em parte.
  **Para a sessão 2/4:** regenerem o banco (`python scripts/gerar_banco.py`); dados e
  `gerar_banco.py` mudaram. **Para a sessão de edições:** as 121 questões editadas podem
  ganhar com uma revisão contra a extração nova (lista em
  `docs/status/questoes-editadas-a-mao.md`). **Para quem cuida da página:** `questoes.html` linha ~1246 tem a mesma
  restrição `!o.blocos` que tirei do `gerar_banco`.
- 14/12/2026: **Decisão (14/12/2026): o nível de dificuldade é calculado no final.**
  1) Ninguém recalcula nem corrige o nível das fichas até entrarem os anos que faltam
     (2014, 2011, 2010 e 2009). As outras partes das fichas seguem normalmente.
  2) Com o banco completo, `calibrar()` (`scripts/gerar_banco.py`) roda uma vez e os cortes
     das 7 faixas são gravados num arquivo fixo do repositório. Daí em diante `nivel()` usa
     esses cortes fixos e não recalcula a régua, nem para anos novos.
  3) Só então o parágrafo de nível das fichas ("Dados do INEP") é gerado, uma vez.
  (registro em `docs/plano.md`, seção 4).

## Pendências da sessão back (estado em 14/12/2026)
- **Defeito 6 (rótulo de eixo fora da figura):** só em parte. Uma versão intermediária
  (absorver linhas miúdas em figuras) resolvia estes casos, mas cortava outras figuras e foi
  retirada: 2021 reapl D2 Q136, 2019 reapl D2 Q138, 2023 reg D1 Q076, 2017 reg D2 Q119
  (Lapachol), 2018 reapl D2 Q171. Bom ponto de partida para retomar.
- **Defeito 7 (alternativa-imagem com título deslocado):** não investigado.
- **Reconstrução do banco:** `data/banco_questoes.js` ainda não foi regenerado depois das
  mudanças de 14/12 (código e 73 questões). Pedido às sessões 2/4; o teste local gerou sem erro.
- **14 questões com conflito** (o dado no repositório já era diferente da extração antiga;
  a melhoria não foi aplicada, conferir à mão): 2023-reaplicacao-D2-CD7-Q127,
  2023-regular-D2-CD7-Q110, 2023-regular-D2-CD7-Q145, 2024-reaplicacao-D2-CD7-Q152,
  2024-reaplicacao-D2-CD7-Q166, 2024-regular-D2-CD7-Q119, 2024-regular-D2-CD7-Q128,
  2024-regular-D2-CD7-Q131, 2024-regular-D2-CD7-Q132, 2024-regular-D2-CD7-Q148,
  2025-reaplicacao-D2-CD7-Q121, 2025-regular-D2-CD7-Q130, 2026-regular-D2-CD7-Q104,
  2026-regular-D2-CD7-Q142.
- **121 questões editadas à mão** fora da melhoria: `docs/status/questoes-editadas-a-mao.md`.
- **Página:** `questoes.html` ~linha 1246 ainda tem `!o.blocos` (área front).
- **Regra 10:** virar erro quando os avisos zerarem (a sessão de fichas avisa aqui).
- **Nível de dificuldade:** cortes fixos depois de 2014/2011/2010/2009 (decisão acima).
- **Ferramentas de comparação antes/depois** guardadas em
  `scripts/ferramentas/comparar_extracao/` (ver `LEIAME.md` lá). Use-as antes de aplicar
  qualquer nova correção do extrator.

## Pedido da sessão download (14/12/2026): importar 2011 2ª aplicação, 2010 e 2009
Detalhes, links do INEP e como foi conferido: `docs/status/download.md` (itens de 14/12/2026).
1. **Gabarito pelos microdados.** Nesses três anos não há gabarito em tabela de texto que
   `ler_gabarito` leia (2010: só "com_gab" marcado no caderno; 2009: 4 cadernos lado a lado;
   2011 2ª aplicação: sem gabarito publicado). O `ITENS_PROVA_<ano>.csv` traz o gabarito por
   posição (`CO_POSICAO`, `TX_GABARITO`; "X" = anulada). Pedido: o importador usar essa tabela
   como fonte do gabarito quando o PDF não existir. Códigos `CO_PROVA`:
   - 2011 2ª aplicação: 134 CH e 133 CN (Branco, D1 CD3), 135 LC e 136 MT (Cinza, D2 CD6).
     O dicionário de 2011 não lista esses códigos: conferir algumas questões ao importar.
   - 2010: regular 85-100, 2ª aplicação 101-116 (4 cores por área; casar cor com caderno
     CD1-CD8 pela capa do PDF).
   - 2009: regular 49-64 (conferida: 45/45 contra o gabarito oficial). 2ª aplicação (65-80)
     sem PDF publicado: não importar.
2. **Perfis de página novos:** 2010 (608,9 e 655,9 pt) e 2011 2ª aplicação D1 (623,1 pt,
   hoje cairia no perfil "2018a" sem medir).
3. **Ordem das áreas em 2009:** 1º dia CN (1-45) e CH (46-90), o contrário de 2010-2016; LC
   com 45 itens e sem língua estrangeira. `area_da_questao`/`questao_de_lingua` precisam
   tratar esse ano.
Quando estiver pronto, anote aqui; a sessão download baixa os PDFs e roda a importação.
- **14/12/2026 (back): item 1 pronto.** `gabarito_dos_itens()` em `scripts/importar_microdados.py`
  (tabela `PROVAS_ITENS` com os códigos acima). Como usar: em `URLS_ATE_2019` (`scripts/comum.py`)
  ponha `None` no lugar do gabarito, ex. `(2011, "reaplicacao", 1, 3): ("educacao_basica/enem/ppl/2011/PPL_ENEM_2011_03_BRANCO.pdf", None)`.
  O extrator então lê a cor na capa do PDF, pega a prova dessa cor no ITENS_PROVA e grava o
  link dos microdados em `fonte.gabarito`. Se a cor não estiver na capa, para com erro.
  Conferido: 2011 regular D1/D2 dá o mesmo gabarito do PDF (185/185, línguas incluídas);
  2009 reg, 2010 reg e 2011 2ª aplic. saem com 90/90 (D2: 85 + 5 de língua; 2009 D2: 90, Q101
  anulada). Não conferido: 2010 2ª aplicação (depende da cor de cada caderno) e se os códigos
  133-136 são mesmo a 2ª aplicação de 2011 (conferir 2 ou 3 questões ao importar).
- **14/12/2026 (back): item 3 pronto.** `extrair_prova_regular.py`: tabela `AREAS_2009` (D1 CN
  1-45, CH 46-90), `questao_de_lingua` falsa em 2009, contagem esperada de 90 no D2 de 2009.
  `importar_microdados.posicoes_por_area`: 2009 não é mais confundido com o formato de 2016
  (só converte se LC vai até 50). Conferido: as 1440 linhas do ITENS_PROVA 2009 caem na área
  certa pela tabela; posições de 2009-2011 não mudam; 2016 converte como antes.
  2009 já pode ser tentado (perfil de página de 2009 não medido: se o extrator reclamar, anote aqui).
- **15/12/2026 (back): perfis de página de 2010 prontos** (item 2, parte de 2010; falta 2011 PPL D1).
  `PERFIS` em `extrair_prova_regular.py`: "2010a" (regular D1, 608,9 pt), "2010b" (regular D2,
  613,9 pt), "2010r" (2ª aplicação, A4 595 pt); todos com `ate_ano` 2010, então nenhum ano já
  importado muda. Links de 2010 (azul) em `URLS_ATE_2019` com gabarito `None` (microdados).
  **Cor do caderno:** com gabarito pelos microdados, a cor agora vem de "CADERNO n COR" na capa
  (a capa da 2ª aplicação de 2010 cita "azul" nas instruções; a busca antiga daria azul para o
  caderno amarelo e o gabarito errado). Outros anos: nada muda (a cor só aparece no log).
  **Teste** (extração gravada em `.cache/enem/teste_saida/`, fora do git):
  - todas as questões achadas: regular D1 90/90, D2 95/95; 2ª aplicação D1 90/90, D2 96 (1 a mais);
  - 2ª aplicação: 89/90 e 86/95 com as 5 alternativas; gabarito conferido no conteúdo (Q1, Q9, Q46 D1);
    defeitos: D1 Q58 vazia; D2 "Q9" falsa (não existe no 2º dia), Q109 e Q111 vazias, 10 com 0-2 alternativas.
  - **regular: 0 alternativas em todas as 185.** As letras A-E são bolinhas desenhadas (vetor 7x7),
    não texto; e a faixa cinza de "Questão n" conta como figura em todas. Precisa de código novo
    no extrator (próxima tarefa da back). **Não importar 2010 regular antes disso.**
  - Caderno 4 (rosa) da 2ª aplicação tem 568,4 pt e cairia no perfil 2023; não usado (só azul).

## Pedido da sessão download (14/12/2026): 2014 3ª aplicação
- A 3ª aplicação de 2014 (`2014_PV_terceira_aplicacao_D1_CD3` / `..._D2_CD6`, com gabarito
  publicado) usa os mesmos números de caderno da 2ª aplicação (PPL), já importada em
  `data/enem/2014/reaplicacao_D1_CD3.json` e `reaplicacao_D2_CD6.json`. Com o código de hoje
  (`APLICACOES` em `scripts/extrair_prova_regular.py`: regular, reaplicacao, belem) a
  importação sobrescreveria a PPL já corrigida.
- Pedido: um tipo de aplicação novo (ex.: `terceira`, rótulo "3ª aplicação") com nome de
  arquivo próprio, e as linhas de 2014 em `URLS_ATE_2019` (`scripts/comum.py`). Para a
  página, o rótulo é pedido da área front (já há nota parecida para 2016 em
  `docs/status/front.md`).
- Microdados: `ITENS_PROVA_2014` tem vários conjuntos extras Branco/Cinza (códigos 211-230,
  além das 16 regulares 195-210); qual deles é a 3ª aplicação não foi conferido (a associação por
  conteúdo do importador deve resolver).
Quando estiver pronto, anote aqui; a sessão download baixa os PDFs e importa.

## Pedido da sessão download (15/12/2026): perfil de página de 2009
- 2009 regular tentado com os links novos em `URLS_ATE_2019` (gabarito `None`).
  D1 CD1: parou com "Formato de página desconhecido (largura 595.0)".
- D2 CD7 **não parou, mas saiu errado** (46/90 questões, todas sem alternativas): a
  detecção usa a largura da 2ª página (`pdf.pages[1]`, linha ~85 de
  `extrair_prova_regular.py`), e no D2 de 2009 só essa página tem 566,0 x 765,0 pt, então
  caiu no perfil "2023". Saída apagada (não foi para o git).
- Medidas: D1 = 30 páginas 595,0 x 842,0 (A4) + 2 de 765,4 x 1048,8; D2 = 29 de 595,0 x 842,0
  + 2 de 765,4 x 1048,8 + 1 de 566,0 x 765,0.
- Pedido: (1) perfil "2009" para 595,0 pt; (2) escolher o perfil pela largura mais comum
  das páginas, para uma página fora do padrão não enganar a detecção.
Quando estiver pronto, anote aqui; a sessão download roda de novo.
- **15/12/2026 (back): pronto.** (1) Perfil "2009" (A4 595 pt, sem linha entre colunas,
  corredor em x = 288-307, texto 43-736, rodapé 746; `ate_ano` 2009, tem prioridade sobre o
  "2010r" de mesma largura). (2) `configurar_geometria` usa a largura mais comum das páginas.
  Conferido em 74 PDFs (2009-2026, todos os do cache, inclusive 2011-2015 baixados para isso):
  só os 2 de 2009 mudaram de perfil. (3) Capa do D2 de 2009 diz "Caderno AZUL" sem número:
  a busca da cor aceita isso.
  **Teste** (`.cache/enem/teste_saida/`, fora do git): D1 90/90 (CN 1-45, CH 46-90), D2 90/90
  (LC, MT), gabarito em todas (Q101 anulada), Q4 D1 conferida no conteúdo (B).
  **Mas 2009 regular ainda NÃO deve ser importado:** 0 alternativas em todas as questões. Mesmo
  leiaute de 2010 regular: letras A-E são bolinhas desenhadas e a moldura de "Questão n" vira
  "tabela"/figura. Próxima tarefa da back (resolve 2009 e 2010 regular juntos).

## 15/12/2026 (back): alternativas de 2009 e 2010 regular — PRONTO
- 2009: letras A-E em fonte "Circled-Letters", agora reconhecida (`fonte_de_alternativa()` em
  `extrair_prova_regular.py`, usada também pelo estruturador).
- 2010 regular: letra da alternativa desenhada (disco preto com a letra vazada). `trocar_bolinhas`
  reconhece a letra pela forma das curvas brancas (90/95 de cada letra nos 2 cadernos) e põe um
  caractere no lugar; também tira o fundo de página tamanho folha. Só nos perfis 2010a/2010b
  (`BOLINHAS`).
- Moldura do "Questão n" de 2009: a borda da caixa do cabeçalho seguinte caía no fim da questão
  anterior e virava "fórmula"/"tabela". `faixas_de_cabecalho()` (extrator e estruturador) conta
  também os cabeçalhos das outras questões da página, só na coluna deles.
- **Teste** (extrator + estruturador em `.cache/enem/teste_saida/`, fora do git):
  | caderno | 5 alternativas | revisar | só texto |
  | 2009 D1 | 87/90 | 16 | 29 |
  | 2009 D2 | 90/90 | 9 | 31 |
  | 2010 D1 | 90/90 | 16 | 46 |
  | 2010 D2 | 95/95 | 19 | 28 |
- **Comparação antes/depois:** 62 cadernos já importados (2011-2026), 5735 questões: **0 mudaram**
  (texto, alternativas, blocos, imagens por hash, elementos visuais, gabarito, área).
- **Para a sessão download:** 2009 regular e 2010 regular (e a 2ª aplicação de 2010) podem ser
  importados. 2010 2ª aplicação ainda tem defeitos pontuais (ver acima: D1 Q58 vazia; D2 "Q9"
  falsa, Q109 e Q111 vazias).
- **Para a sessão de correção (edição pontual):** 2009 D1 Q42, Q45 e Q73 saem sem alternativas
  completas: páginas 16 e 25 têm um elemento que cruza as duas colunas e o corte em colunas
  falha. 3 questões em 2 páginas: corrigir em `edicoes.json`.
- Ainda falta na back: 2014 3ª aplicação.

## 16/12/2026 (back): 2011 2ª aplicação — PRONTO para a sessão download
- Perfil "2011r" (D1 CD3, 623,1 pt): o leiaute do "2016" deslocado -2,5 pt, com topo 90 e base 759
  (fora da área: linha decorativa em 68,7 e rodapé em 761,3). Antes caía no "2018a" sem medir,
  com 32 alertas de rodapé cortado. `ate_ano` 2011; nos 76 PDFs do cache só este caderno mudou.
- D2 CD6 (628,1 pt) usa o perfil "2016", como 2011 regular; sem mudança.
- Links em `URLS_ATE_2019` com gabarito `None` (ITENS_PROVA, códigos 133-136). **Códigos
  confirmados:** D2 Q140 (9 bi × 53% ÷ 12 mil = 397 500 = B) bate com o gabarito; D1 Q2 e D2
  Q100 coerentes.
- Teste (extrator + estruturador, `.cache/enem/teste_saida/`): D1 90/90, 89 com 5 alternativas
  (falta Q85), 65 só texto, 4 para revisar. D2 95/95, 91 com 5 alternativas (faltam Q153, Q163,
  Q167, Q180), 38 para revisar.
- **Defeito recorrente achado (RESOLVIDO em 18/12/2026, ver entrada do topo):** no perfil "2016" a base (773)
  fica abaixo do rodapé de 2011-2015 (linha em 763,8): a linha e o canto do rodapé entram na
  questão do pé da coluna e ela ganha "figura/gráfico" falso (2011 PPL D2: 34 com figura, só 18
  só texto; 2011 regular já importado: 33 e 37 com figura). Em 2016 o rodapé fica em 778 e não
  acontece. Corrigir pede perfil próprio de 2011-2015 e comparação antes/depois nos 18 cadernos
  já importados (os dados mudariam).

## Pedido da sessão download (16/12/2026): 2010 2ª aplicação (já importada)
- `estruturar_questoes.py` marca "texto difere do PDF" em 106 questões só por ligadura (PDF
  "ﬁ/ﬂ", texto "fi/fl"): a comparação devia desfazer as ligaduras antes de comparar. Em
  várias aparece também "faltam: Ra" (provavelmente texto da página, ex. "Rascunho").
- Perda real de texto em 6 questões: D1 Q10 e Q59; D2 Q108, Q112, Q113, Q114
  (`data/enem/2010/reaplicacao_D*.json`). Mais de 3: ver se é um defeito só no script.
- Já conhecidos: D1 Q58 vazia; D2 "Q9" falsa, Q109 e Q111 vazias.

## 16/12/2026 (back): 2014 3ª aplicação — PRONTO para a sessão download
- Aplicação nova `terceira` (rótulo "3ª aplicação"; arquivos `data/enem/2014/terceira_D1_CD3.json` e
  `terceira_D2_CD6.json`, sem colidir com a PPL). `prova.reaplicacao` = true. As regex de
  `aplicar_edicoes`, `empacotar_recortes`, `gerar_banco`, `importar_microdados` e
  `ferramentas/baixar_provas` aceitam "terceira". Comando: `--aplicacao terceira`.
- Links tirados da página do INEP de 2014 (lida em 16/12) em `URLS_ATE_2019`, com gabarito em PDF.
- Perfil "2014t" (A4 595 pt, `ate_ano` 2014; 2009 e 2010r têm prioridade nos anos deles). Páginas
  de 1 coluna (sem linha divisória) viram uma zona só, como já acontecia.
- Microdados: a 3ª aplicação bate 100% com os códigos 223-230; a PPL com 211-222.
- Teste (extrator + estruturador, `.cache/enem/teste_saida/`): D1 90/90 com 5 alternativas, 2 para
  revisar, 61 só texto; D2 95 questões, 93 com 5 alternativas (Q99, Q100 não), 8 para revisar.
  9 questões com "(cid:" (setas, sinais) como na PPL: conferir na correção.
- **Duas correções gerais no caminho:**
  1. Conferência do estruturador desfaz ligaduras do PDF ("faltam: ﬁ; sobram: fi" era alarme falso;
     935 deles nos dados atuais; somem quando cada prova for reestruturada).
  2. Separador de fim de questão de 2013-2014 (linha longa + 3 traços curtos empilhados) não vira
     mais "fórmula" (`separadores()`). Exige a linha longa: os 3 traços sozinhos aparecem em figuras
     (2014 regular D1, 2022 D1), que não mudam.
- **Comparação antes/depois** (commit 24d69cd x atual, 8 provas: 2013 ×4, 2012 PPL D2, 2016 reg D1,
  2017 PPL D1, 2020 reg D1): fora de 2013, só o campo `revisar` mudou (ligaduras). Em 2013, 90
  questões melhoram (a alternativa E deixava de ser recorte de imagem com texto vazio: 194 → 104
  alternativas em imagem). As 90 já têm edição manual em `edicoes.json`, então nada a reaplicar.
  Varredura de `separadores()` em todos os 76 PDFs do cache: só 2013 e 2014 3ª aplicação.
- **Para o front (anotado em front.md):** a página só acha imagens de "regular|reaplicacao|belem".
- **18/12/2026 (download):** `importar_microdados.py` linha ~398: `r["TP_LINGUA"]` → `r.get("TP_LINGUA")` (2009 não tem a coluna; dava KeyError). Mudança mínima, autorizada pela usuária; 2009 importado com ela.

### Nota da sessão download (18/12/2026): `amostra_dirigida` aceita arquivo pela metade
- Em `scripts/importar_microdados.py`, `amostra_dirigida()` grava o cache `amostra_codigos_*.csv` enquanto lê e, na próxima vez, aceita qualquer arquivo com tamanho > 0. Se o processo for interrompido (aconteceu com `timeout 2400` em 2011 e 2014), sobra um arquivo incompleto que é reaproveitado como se estivesse completo.
- Sugestão: gravar num arquivo temporário e renomear só no fim.
- A leitura pela rede do arquivo de resultados é lenta: 40 minutos não bastaram para achar 40 candidatos dos códigos 133-136 (2011) e 223-230 (2014). Apaguei os dois caches parciais e rodei de novo com limite de cerca de 2 h.

## Pedido da sessão correção (18/12/2026): linha de texto no topo da figura (defeito recorrente)
- Em 10 questões publicadas o recorte da figura começava com a última linha do texto anterior (2ª linha de um título
  centralizado, ou o fim de uma frase antes de tabela): 2021 reg D1 Q014; 2021 reap D2 Q110, Q124, Q166, Q169;
  2022 reg D1 Q078; 2022 reap D1 Q061, Q082; 2026 reg D2 Q173 (corrigidas à mão em `edicoes.json`).
  Sinal no banco: bloco de texto antes da figura termina em "de/da/no/em..." ou a figura tem texto do corpo no topo.
- Os recortes novos pegavam a linha vertical entre colunas quando a palavra começa perto do meio da página
  (2021: x0=289 com meio em ~297); vale conferir no extrator.
- `scripts/ferramentas/checar.py` para com KeyError em `*_textos_base.json` (2025, 2026): o glob `*_D*_CD*.json` pega
  esses arquivos.

## 18/12/2026: resumo da sessão back de 14-16/12 (encerrada; pode dar /clear)
- Feito e registrado acima: gabarito pelo ITENS_PROVA (`gabarito_dos_itens`), ordem das áreas de
  2009, perfis 2009/2010a/2010b/2010r/2011r/2014t, perfil pela largura mais comum, cor do caderno
  lida em "CADERNO n COR", alternativas de 2009 (Circled-Letters) e de 2010 regular (bolinhas),
  moldura do cabeçalho de 2009, aplicação `terceira` (2014), ligaduras na conferência do
  estruturador, separador de fim de questão de 2013-2014. Todas comparadas antes/depois.
- O pedido da download sobre ligaduras na 2010 2ª aplicação (seção de 16/12) já está resolvido no
  código (commit b41510d): os avisos somem quando a prova for reestruturada. Continuam abertos
  ali as 6 questões com perda real de texto e D1 Q58 / D2 "Q9", Q109, Q111.
- O rodapé de 2011-2015 foi feito pela sessão seguinte (seção de 18/12 acima).
- Sugestões que ficaram:
  1. Reestruturar as provas já importadas para limpar os ~935 avisos falsos de ligadura do campo
     `revisar` (só muda avisos; comparar antes com `comparar_extracao`).
  2. 2009 D1 Q42, Q45, Q73 (páginas 16 e 25 sem corredor entre colunas): edição pontual (correção).
  3. Front: aceitar "terceira" na regex de imagens e mostrar `rotulo_aplicacao` (pedido em front.md).
  4. Regra 10 virar erro quando os avisos zerarem; nível de dificuldade só no final (plano, seção 4).

## 19/12/2026 · recado da download para a importação de 1998-2008 (nada a fazer agora)
- Provas: `.cache/enem/<ano>/<ano>_amarela.pdf` (1 caderno por ano, A4 595 x 842, texto selecionável, 63 questões
  num dia + redação no mesmo caderno). Refaz-se com `baixar()`; links em `docs/status/download.md`.
- Gabarito: `docs/status/listas/gabaritos_1998_2008.json` (63 por ano, conferido 63/63 com `TX_GABARITO_OBJETIVA`
  dos microdados). Não precisa ler os PDFs de gabarito (cada ano tem um formato; 2008 é imagem).
- Habilidade: `docs/status/listas/habilidades_1998_2008.json` (chave "duvidosos" = esperar a revisão).

## 19/12/2026 · pedido da download: aplicação nova para 2016 2ª aplicação (dez./2016, escolas ocupadas)
- Mesmo caso da `terceira` de 2014: um tipo de aplicação novo, por exemplo `segunda` com rótulo "2ª aplicação",
  aceito nas mesmas regex (aplicar_edicoes, empacotar_recortes, extrair_prova_regular, gerar_banco,
  importar_microdados, ferramentas/baixar_provas) e no front (regex de imagens e rótulo).
- Cadernos: D1 CD2 amarelo e D2 CD7 azul (PDFs e gabaritos em `.cache/enem/2016/segunda/`; links em
  `docs/status/download.md`). Página 628,1 pt, igual a 2016 regular. Não colide com a PPL 2016 (CD9/CD13).
- Microdados: códigos 332/337/341/346 (e o grupo 352/357/361/366, mesmas questões); `ITENS_PROVA_2016` usa
  posições LC 1-45, CH 46-90, CN 91-135, MT 136-180.
- `ler_gabarito` no gabarito do D2 (`GAB_ENEM_2016_DIA_2_07_AZUL_2.pdf`) devolve uma entrada falsa `2: "A"` em
  "comum" (o resto bate). Só aviso; a download ignora ao conferir.

## Pedido da sessão correção (19/12/2026): 2010 — defeitos recorrentes no extrator (correção de 2010 PARADA)
Regra do CLAUDE.md: defeito em 3+ questões se conserta no script, não à mão. Levantamento por varredura do texto
guardado (`data/enem/2010/*.json`), antes de qualquer correção; nada foi editado nessas provas.
1. **Alternativa desalinhada:** a 2ª linha de uma alternativa vai para o começo da alternativa seguinte (ex.: regular
   D2 Q091-espanhol A "consultar as autoridades para verificar a possibilidade" / B "de viagem. ter um certificado...").
   Regular D1 Q019 Q043 Q048 Q053 Q062 Q067 Q069 Q071 Q074 Q082; regular D2 Q091-espanhol Q095-ingles Q118 Q119 Q123 Q124
   Q125 Q135 Q150 Q151; 2ª apl. D1 Q011 Q013 Q019 Q039 Q040 Q051 Q063 Q065 Q072 Q080 Q081 Q082 Q083 Q089; 2ª apl. D2
   Q091-espanhol Q091-ingles Q094-ingles Q095-ingles Q103 Q104 Q108 Q115 Q117 Q127 Q135 Q166 Q168 Q176 Q180.
2. **"Rascunho" da página entra na alternativa E** (sai "ascunho" ou "Rascunho Rascunho"): regular D1 Q019 Q043 Q045 Q048
   Q053 Q062 Q067 Q068 Q069 Q070 Q071 Q074 Q081 Q085 Q090; regular D2 Q093-espanhol Q094-espanhol Q145; 2ª apl. D2 Q091-espanhol.
3. **Texto com "_" intercalado** (linha sublinhada/de resposta do caderno misturada às letras: "pe_lo__h_á_b_it_o",
   "__O_ _S_a_lt_o_ T_r_ip_lo_") e linhas "_____" no texto ou na alternativa: regular D2 Q096 Q101 Q104 Q106 Q120 Q122
   Q123 Q136 Q138 Q152 Q154 Q161 Q162 Q164 Q165 Q169 Q177 Q178 Q179 (regular D1 Q041 é URL, falso).
4. **Rodapé/cabeçalho e números soltos da página no texto** ("MT - PROVA I", "45", "30"): regular D2 Q146 Q152 Q177 Q179
   (rodapé); Q105 Q106 Q122 Q155 Q176 Q177 Q179 (números); 2ª apl. D2 Q147 Q153 Q175.
5. Menos frequentes (corrijo à mão depois): alternativa vazia (regular D1 Q084; D2 Q138 Q142 Q165; 2ª apl. D1 Q011 Q039
   Q056 Q065 Q073 Q084; D2 Q104 Q109 Q155 Q166 Q179), hífen partido, 2ª apl. D2 "Q9" falsa e Q121 com "(cid:".
Comparação texto × PDF (`docs/status/listas/comparar_pdf.py`) da regular: 17 avisos, salvos na cópia de trabalho; não pega
os itens 1-4 porque as palavras existem no PDF. Quando a back reextrair, marcar aqui "pronto para correção" e a correção
retoma (figuras: 167 questões a conferir à vista).
- **PRONTO PARA CORREÇÃO (back, 20/12/2026):** 2010 reextraído (4 cadernos) com os itens 1-4 consertados no script;
  detalhes e o que sobra para conferir à mão na entrada "20/12/2026 (back): 2010 reextraído".

## Pedido da sessão correção (20/12/2026): 2009 regular D1 — 2 páginas lidas como 1 coluna
- `dia1_caderno1_azul.pdf`, páginas 16 (Q42-Q45) e 25 (Q73-Q75): as duas colunas saem misturadas linha a linha.
  Q42 e Q73 ficaram sem texto e sem alternativas; Q43, Q44, Q45 e Q75 têm o texto entrelaçado com o da vizinha
  (alternativas de uma dentro do enunciado da outra); Q74 provavelmente perdeu texto. Mesmo tipo da pendência 1
  ("divisória recusada"). 7 questões → script (regra do CLAUDE.md).
- A correção segue com as outras questões de 2009 (edições em `edicoes.json` por id). Ao reextrair, por favor
  mantenha os nomes das figuras das outras questões (as edições apontam para elas) ou avise aqui o que mudou.
- Marque aqui "2009 D1 pág. 16 e 25 pronto" quando terminar; a correção confere essas 7 e libera 2009.
- **Acréscimo (20/12): faixa "Questão N" do cabeçalho guardada como 1º bloco figura** (pendência 3 da back) em 53 das
  180 questões de 2009: D1 Q001 Q002 Q007 Q011 Q013 Q018 Q026 Q036 Q037 Q038 Q047 Q049 Q052 Q053 Q055 Q056 Q057 Q058
  Q061 Q068 Q076 Q078 Q080 Q081 Q082 Q089; D2 Q100 Q101 Q110 Q116 Q117 Q128 Q133 Q136 Q137 Q140 Q141 Q146 Q148 Q151 Q152
  Q153 Q154 Q155 Q156 Q157 Q164 Q167 Q170 Q172 Q175 Q177 Q178 (sinal: 1º bloco figura com largura/altura > 2,5 e
  altura < 120 px). Com isso a correção de 2009 também fica PARADA até a reextração (para não editar duas vezes).
  Vistos também: D1 Q013 figura cortada em cima; D1 Q014 figura com texto de outra questão (página larga).
- **2009 D1 pág. 16 e 25 pronto (back, 20/12/2026).** Também a faixa "Questão N" (54 questões, nenhuma sobrou) e a
  pág. 5 (Q12-Q14, mesmo defeito). D1 Q013 agora é só texto (sem figura). D1 Q014 e Q083: o texto começa com
  "Questão 14"/"Questão 83" (corrigir à mão; ver pendência 6 da back). Nomes de
  figura mudaram onde a faixa era a f1; detalhes na entrada "20/12/2026 (back): 2009 reextraído".

