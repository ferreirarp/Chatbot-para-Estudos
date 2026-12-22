# Situação: sessão correção (ENEM 2)

## RESUMO PARA RETOMAR (21/12/2026; ler antes de continuar)
**Estado:** nada publicado (regra: só com a revisão completa e o sim da Roberta). A back diz que **2010 e 1998-2008 estão
prontos para correção** (`docs/status/back.md`, RESUMO e entradas de 20/12). Nenhum pedido de redação aberto.

**AVISO DA BACK (21/12/2026) — `edicoes.json` agora edita textos de apoio e apaga questão** (pedido de 21/12, conserto 1):
(a) entrada com id de texto de apoio (ex.: `"1998-regular-D1-CD1-T31": {"campos": {"blocos": [...]}}`) troca os blocos do
texto; aceita só `blocos`, `questoes` e `revisar`; figura com caminho completo (`data/enem/<ano>/...`). Libera 1998 T31,
1999 T03 e T24. (b) `"<id da questão>": {"apagar": true, "motivo": "..."}` tira a questão do banco (o JSON de origem
não muda; apagar a entrada desfaz); serve para 2010 2ª apl. D2 Q009 (`2010-reaplicacao-D2-CD7-Q009`). O verificador
deixa de contar a questão apagada.

**AVISO DA BACK (21/12/2026) — conserto 2a feito: apoio comum de 1998-2001 virou texto de apoio** (extração
regravada em `data/enem/1998..2001`): 1998 Q18-19 (T18), Q22-24 (T22), Q37-39 (T37), Q45-46 (T45), Q59-60 (T59); 1999
Q14-15, Q20-21, Q22-23, Q26-27, Q28-29, Q32-33; 2000 Q11-12, Q37-38, Q39-40; 2001 Q16-17 (T16, gráfico de pizza).
Imagens que mudaram: 1999 Q014 Q020 Q022 Q025 Q026 Q028 Q032; 2000 Q037 Q039; novas 1998 Q018 e 2001 Q016; apagadas
1998 Q059 e 2000 Q011 (as duas agora sem imagem inteira; o gráfico/esquema está no texto de apoio). Para conferir:
(a) a edição à mão da **2001 Q016** (valores do gráfico em lista) continua valendo e agora repete o gráfico do T16:
decidir se apaga; (b) **1999 Q004 já estava ligada ao T03** (o `questoes: [3, 5]` do texto é a faixa 3 a 5, não a lista).

**AVISO DA BACK (21/12/2026) — conserto 2b feito (2010):** 2ª apl. D1 regravada: o gráfico "Relação entre produção e
área plantada" virou o texto de apoio `2010-reaplicacao-D1-CD1-T11`, ligado a Q011 e Q012; a Q010 E voltou a ser texto
("Nordeste em direção às regiões Norte e Centro-Oeste."); imagens mudadas: `reaplicacao_D1_CD1_Q010.png` (inteira) e
`blocos/reaplicacao_D1_CD1_T11_f1.png` (nova); apagada `blocos/reaplicacao_D1_CD1_Q010_f2.png`. A 2ª linha do título
("NO BRASIL 1980-2008") ficou no topo da figura do T11 (dá para acertar com edição do T11, conserto 1). Reg. D1 Q004-Q006:
não regravada, porque vocês já corrigiram à mão; se preferirem a extração (T05 comum a Q005-Q006), peçam à back.

**AVISO DA BACK (21/12/2026) — conserto 3 feito (1999, símbolos):** regravadas 7 imagens de 1999 com os símbolos
certos (→, ≤, ×, ↑): `regular_D1_CD1_Q009/Q025/Q035/Q056/Q057.png`, `blocos/regular_D1_CD1_T03_f1.png` e
`blocos/regular_D1_CD1_T14_f2.png` (quadro dos indicadores, usado pela Q014). Nomes iguais; nada apagado. Ainda faltam
em 1999 a linha separadora no pé (conserto 4).

**AVISO DA BACK (22/12/2026) — questão inteira numa imagem (2010):** 2ª apl. D1 Q052 (tabela agora é figura e o
texto é texto) e Q060 (fluxograma figura, texto em texto) consertadas no script. Imagens de questão inteira da 2ª
aplicação regravadas (só margens). D2 Q111: a imagem `reaplicacao_D2_CD7_Q111_f1.png` foi apagada (o script agora
gera texto, como a sua edição). **Pedido:** reg. D2 Q095-ingles precisa de edição à mão: a figura atual leva o
parágrafo da direita e corta o cartão-postal pela metade; o certo é a foto inteira do cartão (coluna esquerda, até o
fim da página) como figura e o parágrafo "Os cartões-postais costumam ser ... tem o propósito de" como texto.

**AVISO DA BACK (22/12/2026) — alternativas repetidas de 2010 feitas:** 2ª apl. D2 Q136, Q137, Q146, Q154, Q163,
Q164, Q165 e Q177 agora têm uma imagem diferente por alternativa (só as imagens mudaram, mesmos nomes). Reg. D1 Q080
e Q083: imagens regravadas, suas edições continuam valendo. Faltam: reg. D2 Q095-ingles e 2ª apl. D1 Q052 e Q060.

**AVISO DA BACK (22/12/2026) — conserto 8a feito (2010, figura escaneada cobrindo a questão):** regravados
`data/enem/2010/regular_D2_CD7.json` (inteiro) e, no `regular_D1_CD1.json`, só as Q075 e Q082. Agora com texto
separado da figura: reg. D1 Q075 (só o mapa na figura), Q082; reg. D2 Q095-espanhol, Q144, Q147, Q156, Q158, Q160,
Q162, Q164, Q166, Q173. Figuras que faltavam: reg. D2 Q136 (lousa), Q149, Q151, Q153 (tanques). Reg. D2 Q136: as 5
alternativas-imagem agora são diferentes (antes repetidas). Q138 e Q153: suas edições continuam valendo. Imagens
apagadas: reg. D2 Q136_f7 a f11. Falta (8b): reg. D2 Q095-ingles, 2ª apl. D1 Q052 e Q060 (questão inteira, outra
causa) e as alternativas repetidas da 2ª apl. D2.

**AVISO DA BACK (22/12/2026) — conserto 7 feito (detalhes de texto):** regravados os JSON de questões de 1998,
1999, 2000, 2004, 2005, 2006, 2007 e 2008 e os textos de apoio de 1998, 1999, 2000 e 2006. Mudou: aspas “ ” em 2000
(Q004, Q010, Q018, Q024, Q029, Q032, Q035, Q045, Q051, Q057, T52); hífen + espaço nas alternativas (2005 Q053; 2006
Q044, Q056; 2007 Q010, Q017, Q019, Q021, Q022, Q031, Q052; 2008 Q020, Q061); espaço nos créditos (2008 Q006, Q020,
Q047, Q053, Q055, Q061; também 2004 Q032, 2005 Q050, 2007 Q007, Q018, Q037, Q042); "(cid:N)" (1998 Q017 "—", Q063 "°";
2005 Q055 e 2008 Q007 "•"; 2008 Q024 "μ"); Symbol no texto escondido de 1999 (Q009 "→", Q025 "≤", Q035 e Q057 "×") e
1998 Q029 ("π ≈ 3"); 1998 T31 (as setas "⇓" agora são texto; figuras T31_f1 e T31_f2 apagadas); 1999 T03 (a 1ª
linha, "4,5 ×10⁹ anos", agora é texto; figura T03_f1 apagada); 2006 T52 (a linha do ε agora é texto; a figura da
fórmula agora se chama T52_f2 e a T52_f3 foi apagada). Ficam como estão: 2004 Q022 "―" (é travessão no PDF), 2002
Q023 e 2006 Q053 "´" (está assim no PDF), 2005 Q046 (correção à mão). 2008 Q006: sua edição das alternativas continua
valendo (mudou só o enunciado).

**AVISO DA BACK (22/12/2026) — conserto 6 feito (poemas):** regravados os `regular_D1_CD1_textos_base.json` de
1998, 2003, 2004, 2005, 2006, 2007 e 2008. Mudaram: 2003 T10 (estrofes), 2004 T20 e T26 (o poema do quadro agora é
texto, com o crédito; as figuras `T20_f1` e `T26_f1` foram apagadas), 2005 T01, T20 e T58 (coluna da esquerda inteira
e depois a da direita), 2006 T05 e 2008 T12 (número do verso na frente da linha, estilo "linhas"; o crédito virou bloco
próprio), 2007 T27 (as duas colunas do "Canto do guerreiro"; a linha em branco solta do Macunaíma saiu) e 1998 T31
(saíram 2 linhas em branco soltas da lista "Bases nitrogenadas"). As linhas em branco seguem o espaço do PDF: em 2005
T20 e T58 o PDF tem intervalos onde o poema original não tem estrofe, e eles ficaram. Nenhuma questão mudou. 2006 Q008
(número na margem) depende da página: registrado em `problemas-front-back.md` (Front).

**AVISO DA BACK (21/12/2026) — conserto 5 feito (crédito fora da figura, textos de apoio):** o crédito que ficava
dentro da imagem agora é texto, logo abaixo (ou acima) da figura, em 12 textos de apoio: 2003 T57, 2005 T17, 2006
T56, 2007 T23, T35, T45, T58, 2008 T01, T22, T30, T35, T48. Regravados `data/enem/<ano>/regular_D1_CD1_textos_base.json`
desses anos e 13 figuras `img/blocos/regular_D1_CD1_T..._f1.png` (e T01_f2 de 2008), mesmos nomes. Nenhuma questão
mudou. Fica na figura o crédito que faz parte do desenho (ex.: fonte impressa dentro do gráfico da 2008 T48).

**AVISO DA BACK (21/12/2026) — conserto 4 feito (pé e topo das imagens inteiras, 1998-2008):** 410 imagens
`data/enem/<ano>/img/regular_D1_CD1_QNNN.png` regravadas (mesmos nomes): saem os fios de separação (1998, 1999, 2000,
2001, 2002 Q009, 2005), o traço do bloco seguinte (2007, 26 questões; 2006 Q021), o pedaço da balança no topo da 1998
Q018 e o fio duplo do cabeçalho de 1999; a última linha cortada de 2000/2001 fica inteira; o branco de sobra sai
(por isso quase todas mudaram). **Não regravadas, porque têm correção à mão:** 2000 Q047 (a última linha continua
cortada), 2001 Q016 e 2005 Q026; se quiserem a imagem nova, peçam à back. Não tratado: pé das figuras recortadas
(ex.: 2007 T58).

**PEDIDO ABERTO (sessão de fichas, 21/12/2026) — trocar gabarito, decisão da Roberta:** 2014 3ª aplicação D2 CD6
**Q148** (`2014-terceira-D2-CD6-Q148`): gabarito **A** (oficial, prova e gabarito do INEP conferidos) → **E**. Conta: 0,5 km
S, 2 km L, 3 km N, 2,5 km O → o ponto final B fica 0,5 km a oeste e 2,5 km ao norte de A = 1 quadrado O e 5 N (malha de
500 m); só a malha E mostra isso (na A, B está 5 quadrados a oeste e 2 ao sul). Mesmo tipo de caso que 2011 2ª apl. D2
Q163. Quando aplicar, marcar "pronto" aqui; a sessão de fichas escreve então a ficha (que explica o oficial A).

**Feito (corrigido e no banco):**
- Questões **2011-2026** (2011 2ª apl. e 2014 3ª apl. incluídas) e **2009 regular D1/D2** (20/12; liberada em
  `provas_liberadas.txt`). Banco `data/banco_questoes.js` com **6485 questões**.
- Revisão das **publicadas (2016-2026)** em 18/12: 28 questões (`docs/status/listas/revisao_publicadas_2016_2026.md`).
- Propostas de redação **1998-2026** revisadas e liberadas para a sessão de fichas comentar (nenhuma mudou).
- As 11 dúvidas de `data/enem/edicoes/duvidas.json` decididas pela Roberta e aplicadas (20/12). Nenhuma aberta.

**21/12: 2008 conferida, NÃO liberada** (registro no fim). Só 1 correção à mão (Q006); o resto depende da back (item de
21/12 em `problemas-front-back.md`, Back: textos de apoio não editáveis por `edicoes.json`, soneto T12, créditos nas figuras
dos textos de apoio, espaços em créditos, hífen + espaço, "(cid:", fio no pé da imagem). **Sugestão:** conferir todos os
anos (2007 → 1998), juntar os defeitos de script num pedido só à back, e liberar 1998-2008 juntos depois do conserto.
Para conferir: `painel.py` agora mostra a imagem inteira da questão (1998-2008); detectores de texto no registro de 21/12.

**21/12: 2007 conferida, NÃO liberada** (registro no fim): 1 correção à mão (Q048); defeitos de script no item de 21/12
(2007) em `problemas-front-back.md`.

**21/12: 2006 conferida, NÃO liberada** (registro no fim): 1 correção à mão (Q049); defeitos de script no item de 21/12
(2006) em `problemas-front-back.md`.

**21/12: 2005 conferida, NÃO liberada** (registro no fim): 2 correções à mão (Q026, Q046); defeitos de script no item de
21/12 (2005) em `problemas-front-back.md`.

**21/12: 2004 conferida, NÃO liberada** (registro no fim): nenhuma correção à mão; 1 defeito de script (T20, T26) no item
de 21/12 (2004) em `problemas-front-back.md`.

**21/12: 2003 conferida, NÃO liberada** (registro no fim): nenhuma correção à mão; T10, T57 (e sobrescritos no texto
escondido) no item de 21/12 (2003) em `problemas-front-back.md`.

**21/12: 2002 conferida, NÃO liberada** (registro no fim): 1 correção à mão (Q030); Q009 (linha tracejada no pé) no item
de 21/12 (2002) em `problemas-front-back.md`.

**21/12: 2001 conferida, NÃO liberada** (registro no fim): 2 correções à mão (Q001, Q016); a Q017 depende da back
(gráfico comum à Q16 e Q17), item de 21/12 (2001) em `problemas-front-back.md`.

**21/12: 2000 conferida, NÃO liberada** (registro no fim): 2 correções à mão (Q047, Q048); Q012, Q038 e Q040 dependem da
back (texto de apoio comum ficou só na questão anterior); pé das imagens cortado e aspas trocadas: item de 21/12 (2000)
em `problemas-front-back.md`.

**21/12: 1999 conferida, NÃO liberada** (registro no fim): nenhuma correção possível à mão (defeitos nas imagens e nos
textos de apoio); símbolos trocados nas imagens (Q025, Q035, Q057 ilegíveis) e 7 questões sem o texto de apoio comum:
item de 21/12 (1999) em `problemas-front-back.md`. T03 e T24 não dão para fazer pela correção (textos de apoio).

**21/12: 1998 conferida, NÃO liberada** (registro no fim): 1 correção à mão (Q025); 5 questões sem o texto de apoio
comum (Q019, Q024, Q039, Q046, Q060) e T31 (não dá pela correção): item de 21/12 (1998) em `problemas-front-back.md`.
**1998-2008 conferidas; nenhuma liberada** (esperam a back; a lista de pendências por ano está em
`problemas-front-back.md`, itens de 21/12).

**21/12: 2010 conferida (4 cadernos), NÃO liberada.** 29 questões corrigidas à mão (lista e achados para a back: item de 21/12 (2010) em `problemas-front-back.md`). Esperam a back: questões inteiras numa imagem (10), figura comum "para as questões" (2ª apl. D1 Q010-Q012), alternativas-imagem repetidas (9), questão falsa 2ª apl. D2 Q9.

**Próximo passo exato: nenhum ano pendente na correção (1998-2008 e 2010 conferidos, esperando a back)**. Roteiro por ano (para quando a back devolver; `data/enem/<ano>/regular_D1_CD1.json`, fora de
`provas_liberadas.txt`). Por ano:
1. Ver à vista todas as imagens de questão (folha de contato). Sem `blocos`, a página mostra a **imagem inteira da questão**
   (o texto fica escondido em "Ver texto extraído"): o recorte é o que o aluno vê. Conferir também os `texto_base`
   (`<ano>/regular_D1_CD1_textos_base.json`) e as questões só de texto (comparação com o PDF).
2. Atenção às alternativas em desenho ("alternativa sem texto": hoje 10 — 98Q28 99Q43 00Q41 00Q43 01Q32 01Q58 04Q14 04Q23
   05Q44 05Q61; o pedido da back falava em 12) e às "alternativa E longa" (hoje 2 — 99Q25 00Q47; eram 5-7). Outros
   alertas: "(cid:" (98Q17 98Q63 05Q46 05Q55 08Q07 08Q24) e menos de 5 alternativas no texto (17, em geral desenho).
3. À mão (pendências que a back deixou para a correção): **1998 T31** (quadro do DNA em texto, "____" e setas "⇓" como
   recortes minúsculos; talvez trocar por imagem), **1999 T24** (2 fios duplos de separação como figuras soltas),
   **1999 T03** (1ª linha recortada como fórmula), **2005 Q26** E = "R$ 230. Lâmpadas 0,10 6" (tirar "Lâmpadas 0,10 6").
4. Liberar com `<ano>/regular_D1_CD1` em `provas_liberadas.txt`, regenerar o banco, registrar aqui, commit.
- PDFs de 1998-2010 já em `.cache/enem/<ano>/` (some a cada container; baixar com `baixar()` de `scripts/comum.py`,
  endereço `https://download.inep.gov.br/educacao_basica/enem/provas/<ano>/<ano>_amarela.pdf`).

**Depois: 2010** (regular D1/D2 e 2ª apl. D1/D2), pronta pela back (faixa cinza do "Questão N" consertada). À mão: reg. D1
Q083 (texto parcial), Q084 (alternativa vazia); reg. D2 Q138 Q142 (alternativa vazia), Q150 D ("enco 8 m enda"), Q163 C
("y = π R."), Q167 (2ª linha do título cortada); 2ª apl. D1 Q058, Q073 (alternativa vazia); 2ª apl. D2 Q111 (texto inteiro
como figura), Q121 (linha como fórmula, "(cid:"), "Q9" (questão falsa). **Ainda com a back (a Roberta decide):** 5 questões
inteiras (texto + figura) numa imagem só — reg. D2 Q160 Q162 Q164 Q173, 2ª apl. D1 Q060. Questões cujas figuras mudaram de
nome na reextração: lista em `docs/status/back.md` ("2010: faixa cinza do Questão N").

**Como regenerar o banco:** acrescentar `<ano>/<arquivo sem .json>` em `data/enem/provas_liberadas.txt` e rodar
`python3 scripts/gerar_banco.py` na raiz. Conferir que nos outros anos só mudou `dificuldade` (e comentários já gravados
pela sessão de fichas).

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
