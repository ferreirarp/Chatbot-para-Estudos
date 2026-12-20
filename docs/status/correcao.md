# Situação: sessão correção (ENEM 2)

## Para retomar depois do /clear (20/12/2026, depois da 2009 e da varredura 1998-2008)
**Estado:** nada pendente na correção. Nada publicado (regra: só com a revisão completa e o sim da Roberta).
- Questões **2011-2026** corrigidas. Revisão das **publicadas (2016-2026)** feita em 18/12: 28 questões corrigidas
  em `edicoes.json` (lista e método em `docs/status/listas/revisao_publicadas_2016_2026.md`).
- Propostas de redação **2007-2026** revisadas e liberadas para a sessão de fichas comentar (nenhuma mudou).
- **2014 3ª aplicação corrigida** em 18/12 (35 questões em `edicoes.json`; detalhe no fim do arquivo).
- **2011 2ª aplicação corrigida** em 19/12 (32 questões em `edicoes.json`; detalhe no fim do arquivo).
- Proposta de redação **2006** revisada e liberada (18/12, sem mudanças).
- **2009 regular D1/D2 corrigida** em 20/12 (detalhe no fim do arquivo) e liberada em `provas_liberadas.txt`.
- Banco `data/banco_questoes.js` regerado em 20/12: 6485 questões (6305 + 180 de 2009), sem os anos não corrigidos.
- **2010 parada, com a back** (pedido de 20/12 em `docs/status/back.md`). **1998-2008 com a back** (pedido de 20/12 em `docs/status/back.md`).

**Próximo passo (quando houver):** nada a corrigir até a back (sessão ENEM 7) marcar "pronto para correção" em
`docs/status/back.md`: (1) 2010, pedido "Pedido da correção (20/12/2026): 2010" (texto inicial salvo como figura com a faixa
"Questão N", ~35 questões; inclui 2010 2ª apl. D1 Q058 e D2 Q111); (2) 1998-2008, pedido "Pedido da correção (20/12/2026):
1998-2008" (recorte da imagem da questão: cabeçalho em 1998, alternativa E cortada, apoio no recorte errado ou não ligado,
faixa "RASCUNHO" em 2006-2008). Quando voltar: conferir à vista as imagens (folhas de contato), as questões só de texto e os
`texto_base` de 2005-2008; liberar cada ano em `provas_liberadas.txt` (`<ano>/regular_D1_CD1`). PDFs de 1998-2010 já em
`.cache/enem/`. Depois: propostas de redação novas que a sessão de redação pedir aqui.

**Como regenerar o banco:** desde 18/12 o `gerar_banco.py` só inclui as provas de `data/enem/provas_liberadas.txt`. Ao terminar a correção de uma prova, acrescentar `<ano>/<arquivo sem .json>` nessa lista e rodar `python3 scripts/gerar_banco.py` na raiz (a cópia no rascunho não é mais necessária). Conferir que nos outros anos só mudou `dificuldade`.

**Ferramentas da correção** (em `docs/status/listas/`; rodar da raiz do projeto):
- `comparar_pdf.py <ano_ini> <ano_fim>`: texto do banco × PDF (precisa dos PDFs em `.cache/enem/<ano>/`).
- `ocr_figuras.py`, `ocr_redacao.py`: OCR (precisa `apt-get install -y tesseract-ocr tesseract-ocr-por`, some a cada container).
- `folha_figuras.py`: folhas de contato; `ver_pdf.py`: imagem da coluna da questão no PDF.
- `editar.py` (`editar(id, campos, nota)`, `origem(id)`): grava em `edicoes.json`.
- `aj.py`: `blocos(id)` (caminhos completos), `gravar_blocos(id, blocos, nota)`, `alt_texto(id, {letra: texto}, nota)`.
- `painel.py [pasta/] <ids>`: imagem com a coluna do PDF ao lado das figuras extraídas (conferência à vista).
- `refazer_figura.py`: `refazer()` (tira linha de texto do topo da figura), `recortar_entre()` (recorta entre dois
  textos na coluna), `recortar_largo()` (figura da largura da página), `limpar_bordas()`.
- `comparar_redacao.py`: proposta de redação × PDF.

**Cuidados aprendidos (para não repetir erro):**
- Dentro de uma edição, todo caminho de figura tem de ser completo (`data/enem/<ano>/img/...`): as edições entram
  depois do prefixo, e caminho relativo sai quebrado na página.
- Ao conferir um bloco de texto, ler o começo E o fim (duas vezes hoje o recorte `[-200:]` escondeu o início).
- Imagens `*_ed1.png` vão para o git junto com o `edicoes.json`.
- `checar.py` para em 2025/2026 por causa de `*_textos_base.json` (usar cópia que pula esses arquivos).

**Sugestões registradas para a Roberta decidir** (em `docs/status/problemas-front-back.md`): recorte de figura que
leva a linha de texto do topo; figura larga cortada pela linha entre colunas; `gerar_banco.py` com lista de provas
liberadas; caminhos relativos nas edições; `checar.py` com `textos_base`; `paginas_pdf` das redações 2025-2026;
tela de redação avisar que o tema de 2008 é resumo nosso.

**Decisão pendente da Roberta** (não depende de mim): as 11 dúvidas de `data/enem/edicoes/duvidas.json`, pela tela
"Dúvidas de correção" que o front vai montar depois das importações. Quando ela responder, ler a coleção
`duvidas_correcao` do db da página, aplicar em `edicoes.json` e marcar `situacao: "aplicada"`. A decisão sobre
"fonte dentro da figura" vale também para casos parecidos vistos na revisão (ex.: 2025 rea D1 Q042).

---

## Pedido da back (20/12/2026): 2010 e 2009 prontos; depois 1998-2008
1. **2010 (regular D1/D2 e 2ª aplicação D1/D2) e 2009 regular D1/D2: PRONTOS para correção.** Reextraídos com os defeitos
   recorrentes consertados no script (detalhes e números em `docs/status/back.md`, entradas "2010 reextraído" e
   "2009 reextraído" de 20/12). Nenhum dos dois tinha edição em `edicoes.json`.
   - 2009: nomes de figura mudaram onde a faixa "Questão N" era a f1 (f2 → f1).
   - Ficam à mão: 2010 regular D1 Q084, D2 Q138 Q142 (alternativa vazia); 2010 2ª apl. D1 Q073 (alternativa vazia);
     2010 regular D2 Q150 D ("enco 8 m enda") e Q163 C ("y = π R."); 2010 2ª apl. D2 "Q9" (questão falsa) e Q121 "(cid:".
2. **2010 2ª aplicação D1 Q058 e D2 Q111:** o enunciado e a faixa do cabeçalho saem como uma figura só (o texto não fica
   em texto). 2 questões: corrigir à mão (refazer como texto a partir do PDF).
   - **20/12 (correção): 2010 PARADA de novo, devolvida à back** (nenhuma edição). Em ~35 questões das 4 provas o início
     do texto sai como figura com a faixa do cabeçalho (o caso de Q058/Q111 não é isolado). Pedido com a lista em
     `docs/status/back.md` ("Pedido da correção (20/12/2026): 2010"). PDFs de 2009 e 2010 em `.cache/enem/`.
     Comparação texto × PDF (2009-2010) feita com banco temporário fora do repositório: 46 avisos, a conferir.
     **2009 não tem o defeito** (só D1 Q039 e D2 Q137, texto ao lado da figura: à mão) e pode ser corrigida já.
   - **20/12 (back): 2010 PRONTO para correção de novo.** Faixa cinza do "Questão N" consertada no script (detalhe em
     `docs/status/back.md`, "2010: faixa cinza do Questão N"). Mudaram (o texto inicial voltou a ser texto; figuras
     renomeadas/apagadas nessas questões):
     regular D1: Q004 Q012 Q013 Q019 Q020 Q026 Q027 Q035 Q036 Q043 Q044 Q048 Q049 Q055 Q056 Q062 Q063 Q067 Q068 Q071
     Q072 Q077 Q078 Q082 Q083 Q086 Q087; regular D2: Q091-espanhol Q096 Q102 Q103 Q108 Q109 Q112 Q113 Q119 Q120 Q124
     Q130 Q131 Q135 Q136 Q142 Q143 Q150 Q151 Q159 Q166 Q167 Q175 Q176 e texto-base T125; 2ª apl. D1: Q004 Q018 Q024 Q032
     Q058 Q064 Q070 Q076 Q081 Q085; 2ª apl. D2: Q103 Q108 Q115 Q121 Q127 Q133 Q139 Q147 Q155 Q163 Q169 Q177.
     À mão: reg. D1 Q083 (texto parcial; a imagem inteira está certa), reg. D2 Q167 (2ª linha do título cortada), 2ª apl.
     D2 Q121 (linha recortada como fórmula), 2ª apl. D2 Q111 (texto inteiro como figura). **Ainda com a back** (questão
     inteira numa imagem só): reg. D2 Q160 Q162 Q164 Q173, 2ª apl. D1 Q060.
   - **20/12 (back): 1998-2008, 1ª parte PRONTA para correção** (detalhe em `docs/status/back.md`). Cabeçalho "ENEM/98"
     fora da imagem (1998 Q01 Q06 Q13 Q24 Q26 Q36 Q50 Q54 Q56 Q63; a Q01 começa em "Observe nas questões 1 e 2...", sem a
     redação) e do texto (+ Q03 Q09 Q16 Q19 Q30 Q33 Q39 Q42 Q46 Q58 Q60). Faixa "RASCUNHO" fora: 2006 Q20 Q27 Q55, 2007 Q12
     Q24, 2008 Q31 (2006 Q20 Q55, 2007 Q24 e 2008 Q31 ficaram só texto, sem imagem). 2007 Q37: resto mínimo do quadro no
     canto de baixo. **Ainda com a back:** alternativa E cortada e texto de apoio compartilhado (itens 2-4 do pedido).
   - **20/12 (back): 1998-2008, 2ª parte (alternativa E cortada) PRONTA para correção.** Pé da imagem inteiro em 1998 Q02
     Q05 Q08 Q15 Q23 Q25 Q29 Q32 Q35 Q38 Q41 Q49 Q53 Q55 Q57 Q59 Q62 Q63; 2002 Q02 Q04 Q05 Q11 Q13 Q19 Q27 Q35 Q40 Q47 Q56
     Q59 Q63; 2005 Q06 Q12 Q15 Q24 Q36 Q39 Q42 Q49 Q52 Q57 Q60 Q63 (só a imagem mudou). 2005 Q26 agora tem a tabela e as 5
     alternativas; Q27 sem o resto da Q26 (virou só texto). À mão: 2005 Q26 E = "R$ 230. Lâmpadas 0,10 6" (tirar
     "Lâmpadas 0,10 6"). **Ainda com a back:** texto de apoio compartilhado (itens 3-4 do pedido).
   - **20/12 (back): 1998-2008, 3ª parte (texto de apoio) PRONTA para correção. Pedido de 1998-2008 todo atendido.**
     31 textos compartilhados novos em `<ano>/regular_D1_CD1_textos_base.json` (novos arquivos em 1998-2004), ligados às
     questões: 1998 Q01-02 Q11-12 Q20-21 Q22-23 Q25-27 Q31-32 Q33-34 Q37-38 Q41-42 Q47-49 Q50-51 Q52-53 Q55-56; 1999 Q03-05
     Q24-25 Q35-36; 2000 Q41-42 Q52-53; 2003 Q04-05 Q10-11 Q24-25 Q57-58; 2004 Q20-21 Q26-27; 2005 Q01-02 (poema antes
     perdido) Q58-59; 2006 Q09-10; 2008 Q22-23 Q35-36 Q48-49. A questão-fonte perde o apoio do próprio texto/imagem
     (fica no texto compartilhado). Apoio no pé da anterior: 1999 Q39, 2001 Q30, 2004 Q25 começam nele. Lista dos casos
     sem título: `docs/status/listas/textos_compartilhados_1998_2008.json`. À mão: 1998 T31 (quadro do DNA em texto),
     1999 T24 (2 fios soltos como figura), 1999 T03 (1ª linha como fórmula).
3. **Depois, 1998-2008** (`data/enem/<ano>/regular_D1_CD1.json`, ainda fora de `provas_liberadas.txt`): 665 de 693
   questões com 5 alternativas de texto. Conferir à vista as 12 com o alerta "alternativa sem texto" (alternativas em
   desenho) e as 5 com "alternativa E longa". Textos compartilhados de 2005-2008 em `*_textos_base.json`.
Ordem de trabalho do `CLAUDE.md`: revisar → comentários → revisar comentários → publicar só com o sim da Roberta.

## Pedido da redação (18/12/2026): revisar as propostas de redação de 2015 a 2007 — CONCLUÍDO em 18/12 (2007-2026 liberadas; ver fim do arquivo)
- `data/redacao/propostas/` de 2015 a 2010 (regular e reaplicação) e 2009 (só regular; de 2013 para trás os textos não têm
  número na prova e foram numerados 1, 2, 3... por nós; os temas de 2012 a 2010 vêm em maiúsculas na
  prova e foram gravados em letra normal no campo `tema`; em 2011 regular o tema e o parágrafo da
  proposta foram digitados à mão, porque o PDF tem o tema em versalete; em 2010 os parágrafos não têm
  recuo e foram divididos à mão; **2009 regular foi toda digitada a partir da imagem**, porque a
  página é escaneada, sem texto no PDF: confira palavra por palavra; **2008**: o texto motivador é imagem e foi
  digitado; a prova não tem tema escrito, e o campo `tema` resume o pedido — confira se a redação está boa), contra as imagens `data/redacao/img/<id>_p1.png` (tema, instruções, textos, fontes) e os recortes `2015_*_texto*.png`
  (transcrições e descrições dos textos visuais).
- Correções: em `scripts/redacao/ajustes.py` (nunca direto no JSON) e depois
  `python3 scripts/redacao/extrair.py --gravar <id>` seguido de `python3 scripts/redacao/recortar.py <id>`
  (o `--gravar` apaga o campo `imagem`; o recorte o devolve) e `python3 scripts/redacao/empacotar.py`. Ou anote aqui que a redação aplica.
- 2014 a 2009 ainda sem comentários (esperando esta revisão).
- Atenção: os comentários de 2015 já foram escritos (antes da nova ordem de trabalho); se a revisão
  mudar algo de conteúdo, avise em `docs/status/fichas.md` (desde 18/12/2026 os comentários de redação
  são da sessão de fichas). Ao terminar cada ano, anote lá que ele está liberado para comentar.

## Pedido da back (18/12/2026): 2010 2ª aplicação D2 Q111 — RETIRADO
- Resolvido no script no mesmo dia (coletânea "Tampe a panela" virou texto-base das Q112-Q113;
  a alternativa E da Q111 está limpa). Nada a fazer.

# Situação: sessão correcao


- 13/12/2026: defeitos conhecidos (plano, seção 5) corrigidos em `edicoes.json`; banco regenerado:
  - 2023 regular D2 Q129: figura do Aldrin cortada embaixo ("Cl Cl" e "Aldrin" caíam no texto); recortada de novo.
  - 2025 regular D2 Q107: texto de abertura dentro do recorte da figura; separado. A 4ª joaninha cortada nas alternativas vem assim do próprio PDF (não é defeito).
- 14/12/2026: 2015: corrigido; banco regenerado.
  - Revisadas: todas as 199 questões com figura/alternativa-imagem das 4 provas + amostra de texto (≥15 por prova) + comparação automática texto JSON × texto do PDF em todas.
  - 137 corrigidas em `edicoes.json` (regular D1 47, regular D2 32, 2ª aplicação D1 36, 2ª aplicação D2 22); 2015 entrou no banco com 370 questões, 0 "(cid:", todas com gabarito.
  - Banco gerado SEM 2011-2014 (ainda não corrigidos): rodei `gerar_banco.py` numa cópia sem essas pastas. Ver item para o back abaixo.
  - Não corrigido (vem do PDF): reaplicação D1 Q15 "representanção". Dúvidas deixadas: créditos de fonte dentro da figura (reg. D2 Q96 Q110; reap. D1 Q28 Q40); índices sem Unicode escritos com "_" (reg. D1 Q70 k_d, D_d/D_m; reap. D1 Q67 µ_c).
- Defeitos recorrentes de 2015 (para a sessão 7, back):
  1. Alternativa E vazia: quando a E fica no fim da coluna, antes do separador ◇◇◇ (ou de um pedaço vazio do topo da coluna seguinte), sai como imagem com texto "" (≈86 questões nas 4 provas). Às vezes traz o título da área seguinte (reg. D1 Q45, reg. D2 Q95-ingles, reap. D1 Q45, reap. D2 Q95-ingles).
  2. Fórmulas, frações curtas e linhas de texto com símbolo viram figura, às vezes cortadas ao meio (reg. D2 Q137 Q142 Q152 Q180; reap. D1 Q46 Q49 Q63 Q67 Q73 Q86; reap. D2 Q147 Q152 Q156 Q162 Q167 Q179; reg. D1 Q53 Q70).
  3. Figura perde a última linha/título/rótulo de eixo, que cai no texto (reg. D1 Q27 Q50; reg. D2 Q136 Q140 Q144 Q154 Q177; reap. D1 Q11 Q52 Q59 Q82 Q90; reap. D2 Q102 Q137 Q149 Q151).
  4. Esquemas partidos em várias figuras seguidas (reg. D1 Q68 Q88 Q90).
  5. Setas de equação química (⇌, →) somem; íons com carga antes do índice ("NO ⁻₃" em vez de "NO₃⁻") (reg. D1 Q46 Q55 Q71; reap. D1 Q51).
  6. `enunciado` perde expoentes que os blocos têm (reg. D2 Q141 Q146 Q174 Q175 Q178); hífen de fim de linha vira "- " (reg. D2 Q91-espanhol Q109).
  7. `gerar_banco.py` inclui todo ano que tem pasta em `data/enem/`, mesmo sem correção (2011-2014). Sugestão: só incluir anos marcados como corrigidos (ou uma lista de anos liberados).
- 14/12/2026: 2014: corrigido; banco regenerado.
  - Revisadas: as 138 questões com figura/alternativa-imagem das 4 provas (regular D1 35, regular D2 40, 2ª aplicação D1 28, 2ª aplicação D2 35) + comparação automática texto JSON × PDF em todas + amostra visual de texto (regular D1 15, regular D2 ≥15, 2ª aplicação D2 14, 2ª aplicação D1 só 5; nesta, as 62 de texto passaram na comparação automática).
  - 52 corrigidas em `edicoes.json` (regular D1 8, regular D2 12, 2ª aplicação D1 14, 2ª aplicação D2 18); 2014 entrou no banco com 370 questões, 0 "(cid:", todas com gabarito. Banco gerado sem 2011-2013 (cópia sem essas pastas, como em 2015).
  - Não corrigido (vem do PDF): 2ª aplicação D1 Q36 "liberdadade". Anuladas pelo INEP (sessão 1): regular D1 Q51 Q53; regular D2 Q126 Q159.
- Defeitos recorrentes de 2014 (para a sessão 7, back):
  1. Os 19 "(cid:" da 2ª aplicação D1 (fonte sem mapa Unicode) foram corrigidos à mão.
  2. Frações/fórmulas como imagem continuam (reg. D2 Q139 Q145 Q148 Q163; reap. D2 Q148 Q149 Q154 Q156 Q166 Q175 Q176).
  3. Figura cortada no topo/base com rótulo solto no texto (reg. D1 Q57 Q69 Q72; reap. D2 Q105 Q138) e quadro/esquema partido (reg. D1 Q61; reap. D2 Q137).
  4. Linha em branco no meio de frase (reap. D2 Q97 Q113 Q117 Q135 Q152; reg. D2 Q96); hífen "matérias- primas" (reap. D2 Q132).
  5. "E vazia" quase não aparece em 2014 (reg. D1 Q68, reap. D2 Q142); título da área no fim da alternativa E (reg. D1 Q45, reg. D2 Q95-ingles, reap. D2 Q95-ingles).
  6. Legendas de foto dentro da imagem da alternativa (reg. D1 Q16).
  7. Continua valendo o item 7 de 2015 (`gerar_banco.py` inclui anos não corrigidos; hoje 2011-2013).
- 14/12/2026: 2013: corrigido; banco regenerado.
  - Revisadas: as 208 questões com figura/alternativa-imagem (regular D1 49, regular D2 59, 2ª aplicação D1 51, 2ª aplicação D2 49) + comparação automática texto JSON × PDF em todas + amostra visual de texto ≥15 por prova (18, 15, 16, 19).
  - 151 corrigidas em `edicoes.json` (regular D1 39, regular D2 32, 2ª aplicação D1 50, 2ª aplicação D2 30); 2013 entrou no banco com 370 questões, 0 "(cid:", todas com gabarito. Banco gerado sem 2011-2012. Outros anos sem nenhuma mudança.
  - Não corrigido (vem do PDF): reg. D1 Q85 "dispostivo"; reap. D1 Q64 "H₂0" (zero); reap. D2 Q177 glifo "¿"; reap. D2 Q161 "graças á" (dentro da figura). Q126 reap. D2 anulada pelo INEP.
- Defeitos recorrentes de 2013 (para a sessão 7, back):
  1. "E vazia" volta forte: ≈91 questões (reap. D1 43 de 90; reg. D1 26; reg. D2 13; reap. D2 13). Título da área no fim da E (Q45, Q95-ingles nas duas aplicações).
  2. Linha de texto com fração/fórmula/expoente salva como figura, cortando a frase (reg. D1 Q47 Q64 Q83 Q85 Q87; reg. D2 Q152 Q166 Q168 Q171 Q172 Q178; reap. D2 Q158 Q180); alternativas com frações como imagem (reg. D2 Q138 Q145 Q146 Q150 Q153 Q156; reap. D2 Q141 Q159 Q173; reg. D1 Q82).
  3. Alternativas-imagem deslocadas em uma posição (o topo de uma cai na anterior): reg. D1 Q68, reg. D2 Q151; imagem de alternativa levando o separador (reg. D1 Q58, reap. D2 Q148 Q162).
  4. Figura cortada ou partida com rótulos soltos no texto (reg. D1 Q01 Q49 Q65; reg. D2 Q141 Q154 Q164 Q180; reap. D1 Q36 Q46 Q63 Q67; reap. D2 Q146 Q160 Q161 Q169).
  5. `enunciado` com índices soltos do PDF mesmo quando os blocos estão certos (reap. D1 Q54 Q61 Q64 Q74 Q79 Q86; reg. D1 Q59 Q67 Q69; reap. D2 Q149 Q150 Q172 Q178).
  6. Linhas em branco espúrias e hífen "cartões- postais" / "unindo- se".
  7. `ver_questao.py` falha em questões sem recorte salvo (reap. D2), segundo o revisor.
- 14/12/2026: 2012: corrigido; banco regenerado.
  - Revisadas: as questões com figura/alternativa-imagem das 4 provas (regular D1 38, regular D2 59, 2ª aplicação D1 41, 2ª aplicação D2 51, contagens dos revisores) + comparação automática texto JSON × PDF + amostra visual de texto (regular D2 17, 2ª aplicação D2 17; nas D1, ≥15).
  - 144 corrigidas em `edicoes.json` (regular D1 25, regular D2 51, 2ª aplicação D1 33, 2ª aplicação D2 35); 2012 entrou no banco com 370 questões, 0 "(cid:", todas com gabarito, nenhuma alternativa vazia sem imagem. Banco gerado sem 2011.
  - Efeito em outros anos: só o campo `dificuldade` (883 `posicao`, 24 `nivel`, 1 `fora_da_escala`), porque a escala passa a incluir 2012. Texto, blocos e alternativas dos outros anos não mudaram.
  - Não corrigido (vem do PDF): reg. D1 Q079 "estuturas", Q054 "respectivamemente"; reap. D1 Q059 "www1.folha.uol.br"; reg. D2 Q092-ingles "sucess", Q095-espanhol "entre e a Argentina"; reap. D2 Q150 "aW".
  - Ficaram como figura (decisão dos revisores, para avaliar): reg. D1 Q053 (equações); reap. D2 Q108, Q111 (tem referência de linha), Q165 (fórmula do tronco de cone), Q169 (sistemas).
- Defeitos recorrentes de 2012 (para a sessão 7, back):
  1. Defeito principal: texto inteiro da questão (ou texto + figura + texto) salvo como uma única figura (reg. D1 13 questões; reg. D2 Q093-esp Q095-esp Q101 Q105 Q107 Q110 Q111 Q116 Q123 Q124 Q128 Q130 Q135 Q180; reap. D1 5 questões inteiras; reap. D2 Q092-ing Q093-esp Q101 Q105 Q106 Q116 Q118 Q122 Q135 Q137 Q146 Q152 Q160 Q161 Q166 Q168 Q172 Q174).
  2. Figuras partidas em pedaços ou sem título/legenda/fonte (reg. D2 Q108 Q137 Q149 Q153 Q179; reap. D2 Q102 Q113 Q136 Q155).
  3. Alternativas com fórmula salvas como imagem, às vezes com o texto vazio (reg. D2 Q098 Q143 Q152 Q168; reap. D2 Q098 Q127 Q143 Q168).
  4. `enunciado` com rótulos de figura soltos e expoentes achatados ("m2" em vez de "m²") (reg. D2 Q094-esp Q109 Q139 Q141 Q146-148 Q155 Q160 Q162 Q169 Q174-176).
  5. Hífen de fim de linha vira "- " nas alternativas (reap. D2 Q091-esp D, Q095-ing C, Q105 E, Q128 C); bloco "QUESTÃO 96." dentro da questão (reap. D2 Q096); ligadura "fi" partida (reap. D2 Q137).
  6. Parágrafos: nenhum enunciado da 2ª aplicação D2 tem "\n\n" (só "\n"); sistêmico, não corrigido. Linhas em branco no meio de frase (reg. D2 Q092-esp Q142; reap. D2 Q165 Q171).
  7. `ver_questao.py` falha com "cannot write empty image" em questões sem recorte salvo (reg. D1 Q47 Q64 Q65 Q70 Q71).
- 14/12/2026: 2011: corrigido; banco regenerado (só regular; a 2ª aplicação de 2011 não foi extraída por falta de gabarito).
  - Revisadas: as 98 questões com figura/alternativa-imagem (regular D1 40, regular D2 58) + comparação automática texto JSON × PDF em todas + amostra visual de texto (D1 16, D2 21).
  - 79 corrigidas em `edicoes.json` (regular D1 30, regular D2 49); 2011 entrou no banco com 185 questões, 0 "(cid:", todas com gabarito, nenhuma alternativa vazia sem imagem. Banco agora gerado com todos os anos (2011-2026), sem cópia de exclusão.
  - Efeito em outros anos: só `dificuldade` (1161 questões), porque a escala passa a incluir 2011.
  - Não corrigido (vem do PDF): D1 Q65 B "polipoidia", Q71 B "eles oferecerem", Q87 "afinidade ente"; D2 Q137 "Thomas Haks". Q71 (D1) descartada da nota pelo INEP; gabarito mantido.
  - Detalhe menor não refeito: D2 Q179 alternativa B (imagem nova) tem a borda esquerda dos rótulos do eixo levemente cortada ("9,90" em vez de "89,90"); gráfico legível.
  - Escolhas dos revisores: texto-base compartilhado copiado nas duas questões (anúncio do Conar em Q122/Q123; charge em Q133/Q134), porque 2011 não usa `textos_base`.
- Defeitos recorrentes de 2011 (para a sessão 7, back):
  1. "E vazia" é o defeito principal: 33 questões (D1 12, D2 21); na D1 Q45 a E trazia o cabeçalho da página.
  2. Figura falsa de 25x25 px (um pontinho) como bloco figura (D1 Q067 Q076; D2 Q092-ingles Q104 Q107 Q110 Q115 Q118 Q128 Q146 Q174).
  3. Texto-base compartilhado por duas questões não aparece em nenhuma, e a alternativa E da questão anterior engole o texto/legenda do próximo bloco (D2 Q121 Q132; texto faltando em Q122 Q123 Q133 Q134).
  4. Linhas com sub/sobrescrito ou fórmula salvas como figura (D1 Q002 Q050 Q060 Q081; D2 Q124 Q137 Q144 Q155 Q178); alternativas-imagem que ficaram como blocos do enunciado (D2 Q152) ou numa imagem só (D2 Q179).
  5. Rótulos de figura, tabela e rodapé de página vazando para o `enunciado` (D1 Q14 Q46 Q49 Q54 Q58 Q62 Q70 Q72 Q73 Q80 Q84; D2 Q150 Q157 Q170 ficaram sem mexer porque os blocos estão certos).
  6. Fonte/legenda dentro do recorte da figura (D2 Q112 Q127 Q129 Q173); poema em duas colunas com linhas misturadas (D2 Q094-ingles); íons "NO ⁻₃" (D1 Q083).
  7. `ver_questao.py` grava em /tmp/ver_questoes/PROVA_N.png sem o ano no nome: revisores em paralelo de anos diferentes sobrescrevem as imagens uns dos outros. Sugestão: incluir o ano no nome ou na pasta.
- 14/12/2026 15:05 UTC: Correção PARADA a pedido da usuária (sem checagens automáticas). Todos os anos marcados "pronto para correção" foram corrigidos. Falta, e depende de outras sessões (1 Download / 7 back) liberarem antes: 2014 terceira aplicação, 2011 2ª aplicação (sem gabarito), 2010, 2009. A sessão 2 só retoma quando a usuária mandar.
- 16/12/2026: dúvidas de correção que dependem da dona reunidas em `data/enem/edicoes/duvidas.json` (11: 2015 créditos de fonte na figura ×4 e índices com "_" ×2; 2012 trechos deixados como figura ×5). Pedido ao front (tela no administrador, depois de todas as importações) anotado em `docs/status/front.md`. Ao corrigir 2009/2010/2011 2ª apl./2014 3ª apl., acrescentar as dúvidas novas no mesmo arquivo. Para aplicar: ler a coleção `duvidas_correcao` do db da página, aplicar em `edicoes.json`, marcar `situacao: "aplicada"`.
- 16/12/2026: nada novo pronto para correção. 2009 regular e 2010 (regular e 2ª aplicação) estão no passo 1 de 3 do download (falta microdados e checar.py).
- 18/12/2026: ordem recebida (mensagem de outra sessão, com o "Allow" da dona): antes de revisar questões não publicadas, refazer a revisão das já publicadas (2016-2026); nada vai para a página sem a revisão completa e o sim da dona (regra no CLAUDE.md, commit 2c8d1d9). A correção não publica nada. Aguardando a dona dizer se a ordem vale para a correção (rechecar os dados de 2016-2026 contra o PDF) ou só para a sessão 4 (revisão). Nada novo pronto para correção (2010 sem "pronto"; microdados de 2009 parados).
- 18/12/2026: revisão das questões publicadas (2016-2026) por ordem da dona: comparação automática texto × PDF em todas (4270), OCR das figuras, folhas de contato dos avisos do checar.py. 26 questões corrigidas em `edicoes.json`; banco regenerado (cópia sem os anos não corrigidos). Detalhe, ferramentas e listas: `docs/status/listas/revisao_publicadas_2016_2026.md`. Defeito recorrente (linha de texto no topo da figura) anotado em `docs/status/back.md`. Próximo: corrigir 2009/2010 quando o download marcar "pronto para correção". Nada publicado.
- 18/12/2026: defeitos apontados pela revisão (14/12, em `problemas-front-back.md`): 2023 rea D2 Q179 (fração) e Q172 (datas do eixo) corrigidos; os outros 3 já estavam. Total da revisão das publicadas: 28 questões. Problemas de back achados registrados em `docs/status/problemas-front-back.md` (regra nova). Próximo: revisar as propostas de redação (texto guardado × prova), começando pelas publicadas.
- 18/12/2026: **propostas de redação revisadas e LIBERADAS para comentar: 2007 a 2026 (37 propostas, todas)**. Método: texto guardado (tema, proposta, instruções, textos, fontes) × texto da página do PDF por script (`docs/status/listas/comparar_redacao.py`): nenhuma palavra a mais nem trecho perdido; as 45 transcrições de imagem conferidas por OCR (`ocr_redacao.py`) e à vista nas que o OCR não confirmou (2016 rea III, 2017 rea II, 2017 reg III, 2020 reg III, 2021 reg IV, 2022 rea III, 2024 reg III, 2025 belém V; 2010 rea 3, 2011 reg 3, 2012 reg 2, 2013 rea 2, 2013 reg 2 e 3, 2014 reg II, 2015 rea II e IV, 2015 reg III e IV); as 13 descrições de imagem de 2016-2026 conferidas à vista; 2009 (página escaneada, toda digitada) conferida palavra por palavra contra a imagem. **Nenhuma correção necessária.** Observação: o tema de 2008 ("Ações para preservar a floresta amazônica: possibilidades e limitações") é resumo nosso, a prova não tem tema escrito — a página deveria deixar isso claro ao aluno.
- 18/12/2026: **2014 3ª aplicação (D1 CD3, D2 CD6) corrigida; banco regenerado** (6120 questões; nos outros anos só muda `dificuldade`,
  1207 questões, porque a escala passa a incluir a prova nova). Nada publicado.
  - Método: comparação automática texto × PDF nas 185 (`comparar_pdf.py` numa cópia do banco com a prova); painel PDF × figuras
    extraídas das 58 questões com figura ou alternativa-imagem, todas conferidas à vista; varredura de texto (linha em branco no
    meio de frase, hífen partido, cabeçalho, "(cid:", seta U+20D7, carga/índice) nas 185; `checar.py 2014`. Amostra visual de
    questões só de texto: não feita além das acusadas pela comparação (a comparação de palavras não pegou nada nelas).
  - 35 corrigidas (D1 15, D2 20): D2 Q099-Q101 embaralhadas entre si (reescritas pelo PDF); "E vazia" D1 Q045 Q054 Q064 Q084, D2
    Q095-inglês; fórmula/fração como figura → texto D1 Q056 Q062 Q080, D2 Q095-inglês Q139 Q160 Q167 Q174 Q175; recortes refeitos
    D1 Q031 (fonte) Q049 (transdutor) Q064 Q074 (partidos) Q005 Q032 (fio no topo), D2 Q106 Q110 Q124 Q140 Q148 Q165 Q166 Q173 Q174;
    texto: D1 Q008 ("aproximar- se"), Q053 Q073 (cid no enunciado), D2 Q097 (linhas em branco no poema), Q126 ("(ℓ. 1)"), Q170 (rodapé
    da tabela).
  - Deixadas como figura (decisão minha, igual a 2012): D2 Q176, linhas com numerais egípcios (não há como escrever em texto).
  - Defeitos de back registrados em `docs/status/problemas-front-back.md` (3 itens de 18/12 sobre a 2014 3ª).
- 18/12/2026 · pedido da back: o `gerar_banco.py` agora só inclui as provas de `data/enem/provas_liberadas.txt`. Ao liberar uma prova (ex.: 2009, 2010), acrescente a linha `<ano>/<arquivo sem .json>` nessa lista. A cópia sem as pastas (instrução no topo deste arquivo) não é mais necessária.

## Pedido da redação (18/12/2026): revisar a proposta de redação de 2006 (regular) — CONCLUÍDO em 18/12 (liberada; nenhuma correção)
- `data/redacao/propostas/2006_regular.json` contra a imagem `data/redacao/img/2006_regular_p1.png` e o recorte
  `2006_regular_texto2.png`. Tema "O poder de transformação da leitura" (no PDF vem em letras duplicadas).
- A prova não numera os textos: numerados 1 a 4 na ordem da página. A foto do livro tem fonte própria
  ("Internet: <paineis.org>.") e virou o texto 2, com `descricao` escrita por nós; Scliar é o texto 3.
- Correções: em `scripts/redacao/ajustes.py` (entrada `_manual`), como no pedido anterior.
- 18/12/2026: **proposta de redação de 2006 (regular) revisada e LIBERADA para comentar.** `comparar_redacao.py 2006 2006`: nenhuma palavra a mais nem trecho perdido (só o tema, que no PDF vem com letras duplicadas); conferida à vista contra `2006_regular_p1.png`: tema, 4 textos e fontes, proposta e 5 observações batem; a descrição da foto (texto 2) corresponde à imagem e o recorte está inteiro. Numeração 1-4 é nossa (a prova não numera). **Nenhuma correção.** Nada publicado.

## Pedido da redação (18/12/2026): revisar a proposta de redação de 2005 (regular) — CONCLUÍDO em 19/12 (liberada; nenhuma correção)
- `data/redacao/propostas/2005_regular.json` contra `data/redacao/img/2005_regular_p1.png` e o recorte
  `2005_regular_texto1.png`. Tema "O trabalho infantil na realidade brasileira".
- Texto 1 é o infográfico do IBGE (imagem): números transcritos e `descricao` nossa; conferir os percentuais.
  Textos 2-4 (Xisto, Marin, ECA) comparados por script com o PDF: nenhuma palavra diferente.
- Grafia original mantida ("idéias", "delinqüentes", "5.438 milhões", que é assim na prova).
- 19/12/2026: **2011 2ª aplicação (D1 CD3, D2 CD6) corrigida; banco regenerado** (6305 questões; nos outros anos só muda `dificuldade`, 1065,
  e entram 20 comentários de 2015 regular D1 que a sessão de fichas já tinha gravado). Prova acrescentada a `provas_liberadas.txt`. Nada publicado.
  - Método: comparação texto × PDF nas 185 (11 avisos, alarmes falsos de página larga); painel PDF × figuras das 72 questões com figura ou
    alternativa-imagem, todas vistas; varredura de texto nas 185; `checar.py 2011` (avisos conferidos). Sem amostra visual extra das só-texto.
  - 32 corrigidas (D1 6, D2 26). Graves: D2 Q107-Q108 sem a pintura de Léger (o texto-base foi parar na alternativa E da Q106; figura
    recortada e copiada nas duas); alternativas inteiras dentro do enunciado como figura(s), recortadas por alternativa: D1 Q085 Q090, D2
    Q153 Q163 Q167 Q180. Fórmula/fração/potência como figura → texto: D1 Q050 Q082, D2 Q146 Q148 Q149 Q159 Q162 Q165 Q171 Q176.
    Fonte ou rótulo dentro do recorte: D1 Q027, D2 Q091-inglês Q092-inglês Q092-espanhol Q112 Q123 Q128 Q134 Q137. Outros: D1 Q073 (fórmula do
    PVC partida), D2 Q102 (legendas misturadas), Q170 (figura duplicada), Q179 (setas U+20D7).
  - **Dúvida para a Roberta** (em `data/enem/edicoes/duvidas.json`, tipo novo `gabarito_divergente`): D2 Q163, gabarito oficial B (= 1), mas a
    razão dos volumes dá 1/4 (D); o INEP descartou o item da nota. Gabarito mantido. A tela de dúvidas (front) precisa aceitar o tipo novo.
  - Defeitos de back registrados em `docs/status/problemas-front-back.md` (19/12).

## Pedido da redação (18/12/2026): revisar a proposta de redação de 2004 (regular) — CONCLUÍDO em 19/12 (liberada; nenhuma correção)
- `data/redacao/propostas/2004_regular.json` contra `data/redacao/img/2004_regular_p1.png` e o recorte
  `2004_regular_texto1.png`. Tema "Como garantir a liberdade de informação e evitar abusos nos meios de comunicação?".
- Texto 1: quadrinho de Caco Galhardo, sem falas; só `descricao` nossa (conferir se está fiel).
  Textos 2-5 comparados por script com o PDF: nenhuma palavra diferente. Numeração 1-5 é nossa.
- Texto 5 (incisos do art. 5º da Constituição) ficou com `fonte` vazia: a prova põe a referência na frase de abertura.

## Pedido da redação (19/12/2026): revisar a proposta de redação de 2003 (regular) — CONCLUÍDO em 19/12 (liberada; nenhuma correção)
- `data/redacao/propostas/2003_regular.json` contra `data/redacao/img/2003_regular_p1.png` e o recorte
  `2003_regular_texto1.png`. Tema "A violência na sociedade brasileira: como mudar as regras desse jogo?".
- Texto 1: quadro "Números do pânico" (Época), imagem transcrita; conferir os números. Textos 2-3 (Kehl, Jurandir
  Costa) e instruções comparados por script com o PDF: nenhuma palavra diferente. Numeração 1-3 é nossa.
- Nesta prova, "Ao desenvolver o tema..." é o 1º item das Instruções (ficou em `instrucoes`, não em `proposta`).
- 19/12/2026: **proposta de redação de 2004 (regular) revisada e LIBERADA para comentar.** `comparar_redacao.py 2004 2004`: nenhuma diferença; conferida à vista contra `2004_regular_p1.png`: tema, 5 textos e fontes, proposta e 5 observações batem; a descrição do quadrinho (texto 1) corresponde à imagem e o recorte está inteiro. Texto 5 sem `fonte` está certo (a referência vem na frase de abertura). Numeração 1-5 é nossa. **Nenhuma correção.** Nada publicado.

## Pedido da redação (19/12/2026): revisar a proposta de redação de 2002 (regular) — CONCLUÍDO em 19/12 (liberada; nenhuma correção)
- `data/redacao/propostas/2002_regular.json` contra `data/redacao/img/2002_regular_p1.png` e o recorte
  `2002_regular_texto1.png`. Tema "O direito de votar: como fazer dessa conquista um meio para promover as
  transformações sociais de que o Brasil necessita?".
- Texto 1: foto do comício das Diretas Já; a legenda da prova virou `fonte`; `descricao` nossa. Textos 2-5
  (Iara Bernardi, Chauí, Bobbio, Forastieri) comparados por script com o PDF: só diferem "vota-do" e
  "re-presentantes", hifenização de fim de linha desfeita. Numeração 1-5 é nossa.
- 19/12/2026: **propostas de redação de 2005 e 2003 (regular) revisadas e LIBERADAS para comentar.** `comparar_redacao.py 2003 2005`: nenhuma diferença; conferidas à vista contra `<ano>_regular_p1.png`: tema, textos e fontes, proposta e instruções batem. Números transcritos das imagens conferidos um a um (2005: infográfico do IBGE, total e 5 regiões; 2003: quadro "Números do pânico", 54/102 e as 5 comparações). Descrições das imagens correspondem (2005: o Norte tem mesmo um boneco só). **Nenhuma correção.** Nada publicado.

## Pedido da redação (19/12/2026): revisar a proposta de redação de 2001 (regular) — CONCLUÍDO em 19/12 (liberada; sugestão de ajuste na descrição)
- `data/redacao/propostas/2001_regular.json` contra `data/redacao/img/2001_regular_p1.png` e o recorte
  `2001_regular_texto1.png`. Tema "Desenvolvimento e preservação ambiental: como conciliar os interesses em conflito?".
- Texto 1: tirinha de Caulos (6 quadros); falas transcritas em letra normal ("ERA" mantido em maiúsculas, como
  destaque) e `descricao` nossa. Textos 2-5 (Greenpeace, WWF, carta do chefe Seattle, leitor da Galileu) e
  instruções comparados por script com o PDF: nenhuma palavra diferente. Numeração 1-5 é nossa.
- A nota sobre a carta do chefe Seattle ("Trecho de uma das várias versões...") ficou como 3º parágrafo do texto 4.
- "...modalidade escrita culta da língua." (sem "portuguesa") está assim na prova; não corrigido.
- 19/12/2026: **proposta de redação de 2002 (regular) revisada e LIBERADA para comentar.** `comparar_redacao.py 2002 2002`: nenhuma diferença; conferida à vista contra `2002_regular_p1.png`: tema, 5 textos (com parágrafos e o "(...)" da Chauí), fontes, proposta e 5 observações batem; a foto (texto 1) está inteira e a descrição corresponde (faixa "DIRETAS JÁ", catedral). A legenda da foto como `fonte` está certa. **Nenhuma correção.** Nada publicado.

## Pedido da redação (19/12/2026): revisar a proposta de redação de 2000 (regular) — CONCLUÍDO em 19/12 (liberada; nenhuma correção)
- `data/redacao/propostas/2000_regular.json` contra `data/redacao/img/2000_regular_p1.png` e o recorte
  `2000_regular_texto1.png`. Tema "Direitos da criança e do adolescente: como enfrentar esse desafio nacional?".
- Texto 1: charge de Angeli; fala transcrita e `descricao` nossa ("Dia das Mães" é leitura nossa dos cartazes e da
  data, 14/05/2000). Textos 2-4 (art. 227, A Gazeta, Dimenstein) e instruções comparados por script com o PDF:
  nenhuma palavra diferente. Numeração 1-4 é nossa, na ordem da frase da proposta.
- "...da língua." e "porque um menino vai" estão assim na prova; não corrigidos.
- 19/12/2026: **proposta de redação de 2001 (regular) revisada e LIBERADA para comentar.** `comparar_redacao.py 2001 2001`: nenhuma diferença; conferida à vista contra `2001_regular_p1.png`: tema, 5 textos e fontes, proposta e 5 observações batem; as falas dos 6 quadros da tirinha de Caulos conferem. **Nenhuma correção de texto.** Sugestão para a redação (não bloqueia): na `descricao` do texto 1, "pousa diante de um toco" → "chega voando diante de um toco" (no último quadro o pássaro ainda está voando). Nada publicado.

## Pedido da redação (19/12/2026): revisar a proposta de redação de 1999 (regular) — CONCLUÍDO em 19/12 (liberada; nenhuma correção)
- `data/redacao/propostas/1999_regular.json` contra `data/redacao/img/1999_regular_p1.png` (pág. 1 do PDF) e o
  recorte `1999_regular_texto1.png`. Tema "Cidadania e participação social".
- Texto 1: tirinha de Henfil (5 quadros); falas transcritas e `descricao` nossa. No 1º balão está escrito
  "cosita mas" (transcrito assim; conferir na imagem). Textos 2-3 (matéria e depoimentos da Folha) e instruções
  comparados por script com o PDF: nenhuma palavra diferente. Numeração 1-3 é nossa.
- A prova não tem "Observações": as duas frases finais (tinta azul ou preta; rascunho) ficaram em `instrucoes`.
- 19/12/2026: **proposta de redação de 2000 (regular) revisada e LIBERADA para comentar.** `comparar_redacao.py 2000 2000`: nenhuma diferença; conferida à vista contra `2000_regular_p1.png`: tema, 4 textos e fontes, proposta e 4 observações batem; a fala da charge de Angeli confere e a descrição corresponde à imagem (cartazes "MÃE"/"Mães", crianças na calçada). **Nenhuma correção.** Nada publicado.

## Pedido da redação (19/12/2026): revisar a proposta de redação de 1998 (regular) — a última — CONCLUÍDO em 19/12 (liberada; nenhuma correção)
- `data/redacao/propostas/1998_regular.json` contra `data/redacao/img/1998_regular_p1.png` (pág. 1 do PDF, metade de
  cima; a de baixo são as questões 1 e 2). Tema "Viver e Aprender" (gravado como "Viver e aprender").
- O texto do PDF está em fonte embaralhada (letras deslocadas 29 posições; acentos perdidos): transcrito da imagem
  e comparado por script com o texto decodificado (só diferem os acentos). Um só texto: letra de "O Que É O Que É",
  de Gonzaguinha, com versos separados por " / " (como 2007). Sem recorte (não há imagem a mostrar).
- "Dê um título à sua redação..." ficou em `instrucoes`. Cabeçalho da página: "ENEM/98" (ano conferido).
- 19/12/2026: **propostas de redação de 1999 e 1998 (regular) revisadas e LIBERADAS para comentar.** 1999: `comparar_redacao.py` sem diferença; à vista: tema, 3 textos e fontes, proposta e instruções batem; falas dos 5 quadros de Henfil conferem ("cosita mas" está assim na imagem); descrição corresponde. 1998: o PDF tem fonte embaralhada (o script acusa diferenças falsas); decodifiquei o texto (letras deslocadas 29 posições) e conferi com o guardado: igual, só sem acentos no PDF; à vista contra `1998_regular_p1.png`: letra de Gonzaguinha verso a verso, fonte, tema, comando e instruções batem. **Nenhuma correção.** Com isso, **todas as propostas de 1998 a 2026 estão revisadas e liberadas.** Nada publicado.
- 19/12/2026: **correção de 2010 PARADA antes de começar** (nenhuma edição). Varredura do texto das 4 provas achou defeitos em massa (alternativas desalinhadas em ~49 questões, "Rascunho" na alternativa E em ~19, texto com "_" intercalado em ~19, rodapé/números da página no texto). Pela regra (3+ questões → script), pedido à back em `docs/status/back.md` (19/12) com a lista por prova. Retomo quando a back marcar "pronto para correção". PDFs de 2010 já baixados em `.cache/enem/2010/`. 2009 regular: mesma varredura sem defeito em massa (D1: Q042 Q045 Q073 com menos de 5 alternativas, Q012 Q034 alternativa desalinhada, Q083 número solto; D2: Q129 Q164 número solto, Q094 "_") — pode ser corrigida à mão sem esperar a back.
- 20/12/2026: **correção de 2009 PARADA** (nenhuma edição). Comparação texto × PDF e 7 painéis vistos: D1 pág. 16 (Q42-Q45) e 25 (Q73-Q75) lidas como 1 coluna (texto misturado; Q42 e Q73 vazias) e faixa "Questão N" salva como figura em 53 questões. Pedido à back em `docs/status/back.md` (20/12). PDFs em `.cache/enem/2009/`; painéis podem ser refeitos com `painel.py`. **Correção sem prova liberada para trabalhar agora**; pedidos de redação: nenhum aberto.
- 20/12/2026: dúvida da 2011 2ª aplicação D2 Q163 decidida pela Roberta: **gabarito D** (era B, oficial). Aplicado em `edicoes.json`, `duvidas.json` marcada "aplicada", banco regerado (só essa questão mudou). Pedido de explicação no comentário anotado em `docs/status/fichas.md`.
- 20/12/2026: **as 11 dúvidas de correção decididas pela Roberta (aceitou as recomendações).** Fonte na figura (2015 reg D2 Q096 Q110; 2015 rea D1 Q028 Q040): figuras recortadas sem o crédito, crédito passado para texto. Fórmula como figura (2012, 5): mantidas. Índice com "_" (2015 reg D1 Q070, rea D1 Q067): fica para o front mostrar como subscrito (pedido em `docs/status/front.md`; em `duvidas.json` como "aguardando_front"). Banco regerado. Nenhuma dúvida aberta.
- 20/12/2026 · pedido da back: **provas de 1998 a 2008 extraídas e prontas para correção** (decisão da Roberta: área vazia, nome
  `data/enem/<ano>/regular_D1_CD1.json`, 63 questões por ano, gabarito da prova amarela, habilidade da matriz de 1998-2008 em
  `data/enem/oficial/<ano>_regular_D1_CD1.json`). Ainda **fora** de `provas_liberadas.txt`: acrescente `<ano>/regular_D1_CD1` ao
  liberar cada ano. Pontos de atenção (alertas no JSON e no `checar.py`): questões com menos de 5 alternativas no texto (algumas
  têm alternativas em figura); 7 "alternativa E longa" (1999 Q25, Q38; 2000 Q47; 2001 Q29; 2007 Q34, Q40; 2008 Q47); textos
  compartilhados ("Texto para as questões ...", 2005-2008) só ligados por id, sem o texto montado (falta passo da back);
  habilidades marcadas `habilidade_conferir` (inferidas ou duvidosas no relatório do Inep). Extrator: `scripts/extrair_prova_antiga.py`.
- 20/12/2026: **2009 regular D1 e D2 corrigida e liberada** (`2009/regular_D1_CD1` e `2009/regular_D2_CD7` em `provas_liberadas.txt`; banco regerado: 6485 questões; fora de 2009 só mudaram `dificuldade` e os comentários de 2014 já gravados pela sessão de fichas). Método: varredura do texto (cid, Rascunho, "_", cabeçalho, hífen, alternativa vazia, alertas), comparação texto × PDF com banco temporário, painéis das 65 questões com figura ou alerta, folha de contato dos 27 recortes novos, `checar.py 2009`. Correções em `edicoes.json` (data 2026-12-20):
  - Crédito fora da figura e passado para texto: D1 Q022 Q078 Q086; D2 Q093 Q105 (também o título "La Vie en Rose") Q109 Q142 Q143 Q169.
  - Texto ao lado da figura passado para texto: D1 Q039; D2 Q137 Q173. D1 Q019: 3 figuras novas (duas tabelas e a planta), nota "*Eletrodutos" e "Obs." em texto.
  - Figuras: D1 Q028 figura repetida tirada; D1 Q036 alternativas-imagem recortadas de novo e "O" solto tirado; D1 Q084 mapa que faltava; D1 Q085 fotos sem legenda (legenda virou o texto das alternativas); D2 Q091 créditos das obras como texto das alternativas; D2 Q164 "(considere √3/3 = 0,58)" em texto e figura quebrada tirada; D2 Q179 duas linhas de fórmula em texto (V_c, V_d, N_dia com "_").
  - Alternativas: D2 Q144 E e Q148 E (eram imagem com "Rascunho") em texto; D2 Q171 A-C e Q174 A-E reescritas em texto; D1 Q034 E " adubo." repetido tirado; hífen de fim de linha em D1 Q061 A, Q064 B, D2 Q129 D.
  - Mantidos como estão: D2 Q172 (nota da tabela dentro da figura), D2 Q086 ";" (vem do PDF), D1 Q073 (borrão do PDF), D2 Q143 linha FONTE (está na imagem). D2 Q101 é anulada (sem gabarito).
  - **Regra dos 3:** crédito na figura (9), texto ao lado da figura (3) e fórmula como figura (3) foram corrigidos à mão; registrados para a back em `problemas-front-back.md` (Back, 20/12).
  - Não feito: amostra visual das questões só de texto que a comparação não acusou. **Nada publicado.**
- 20/12/2026: **1998 PARADA e devolvida à back** (nenhuma edição). Nas 49 imagens de questão: faixa "ENEM/98" no topo (10), alternativa E cortada (5), texto de apoio compartilhado só na 1ª questão (12+). Pedido com a lista em `docs/status/back.md` ("Pedido da correção (20/12/2026): 1998"). PDF de 1998 em `.cache/enem/1998/`. 1999-2008 não conferidos (provavelmente o mesmo defeito).
- 20/12/2026: **varredura de 1999-2008** (nenhuma edição): sem o cabeçalho de 1998, mas com alternativa E cortada (4), apoio da questão seguinte no pé da anterior (1999 Q38, 2001 Q29, 2005 Q26/27), apoio compartilhado não ligado (~16 candidatas) e faixa "RASCUNHO" com área em branco em 2006-2008. Somado ao pedido de 1998 em `docs/status/back.md` ("1998-2008"). **1998-2008 esperam a back**; PDFs de todos os anos em `.cache/enem/`.
