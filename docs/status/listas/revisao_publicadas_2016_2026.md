# Revisão das questões publicadas (2016-2026), sessão de correção

Ordem da dona (18/12/2026): rever as publicadas antes de corrigir 2009/2010.
Nada vai para a página sem a revisão completa e o sim da dona.

## Método
1. `scripts/ferramentas/checar.py <ano>` em 2016-2026 → `checar_2016_2026.txt` (262 linhas; em 2025/2026 rodado
   numa cópia que pula `*_textos_base.json`, porque o script original para com KeyError nesses arquivos).
2. `comparar_pdf.py` (nesta pasta): texto do banco final × texto do PDF de cada questão → `comparar_pdf_2016_2026.tsv`.
   PDFs em `.cache/enem/<ano>/` (baixados com `baixar()`). Colunas: sobra ausente do PDF; sobra fora do trecho
   (palavra que existe em outra parte do PDF); falta (6+ palavras seguidas do PDF que não estão no banco).
   Resultado (600 linhas): 22 com sobra ausente; 71 com sobra fora do trecho; 103 só-texto com falta;
   403 com figura e falta (quase sempre texto de dentro da figura); 13 sem cabeçalho achado (2026).
3. Conferir as suspeitas ao lado da prova; corrigir em `edicoes.json` com `editar.py`.

## Andamento (18/12/2026)
Ferramentas nesta pasta: `comparar_pdf.py` (texto × PDF), `ocr_figuras.py` (tesseract, filtra faltas que estão
dentro das figuras; precisa de `apt-get install tesseract-ocr tesseract-ocr-por`), `folha_figuras.py` (folhas de
contato), `ver_pdf.py` (imagem da coluna da questão no PDF), `editar.py` (grava em edicoes.json).
Resultado final da comparação (`comparar_pdf_2016_2026.tsv`, 291 linhas): sobra ausente 30; falta em questão só
de texto 39; falta em questão com figura 142 (43 depois do OCR: `ocr_figuras_restantes.tsv`). Questões vizinhas
contam como "presentes" na falta (a continuação de coluna cai no trecho da questão seguinte).

- [x] Sobra ausente do PDF (30): notação partida no PDF (fórmulas, índices, expoentes, ângulos, ligadura "ff") ou
  palavra que está no PDF fora do trecho. **Defeito real: 2020 regular D1 Q006 e 2020 reaplicação D1 Q006** (enunciado
  começava com "QQuueessttõãoes 6 d e 0 6 a 45"): **corrigido** em edicoes.json. Conferidas à vista e certas: 2026 reg D2 Q117; 2022 reap D2 Q155.
- [x] Letras dobradas no banco inteiro: lixo de figura só no campo `enunciado` de questões com blocos (a página não
  mostra; não corrigido): 2016 reap D1 Q031; 2021 reap D1 Q003-espanhol, Q058; 2022 reg D1 Q009, Q082; 2023 reap D2 Q097.
- [x] Falta em questões só de texto (39): 27 são a última questão do bloco (Q45/Q90/Q180: redação, rascunho,
  contracapa); 11 conferidas no banco (texto e alternativas completos; o trecho era figura/tabela de questão vizinha);
  2026 D2 Q145 é o cabeçalho espaçado. Nenhum defeito.
- [x] Falta em questões com figura (142 → 43 após OCR): rótulos de gráfico/fórmula/mapa que o OCR não lê e fim de
  bloco. Conferidas 2021 reg D2 Q107 e 2021 reap D2 Q147 (texto completo). Nenhum defeito.
- [x] Texto repetido entre questões da mesma prova (12 palavras seguidas): só referências bibliográficas. Nenhum defeito.
- [x] 2026 sem cabeçalho "QUESTÃO" (D1 Q9-15; D2 Q91-92, Q144-147): o script agora reconhece o número pela fonte.
- [x] checar.py "linha duplicada" (5): refrões; a repetição está no PDF. Nenhum defeito.
- [x] **Imagem quebrada já publicada: 2021 regular D2 Q157** (edição de 08/12 com caminho relativo "img/blocos/..."; as
  edições entram depois do prefixo `data/enem/<ano>/`, então todo caminho de figura dentro de uma edição tem de ser
  completo). Corrigido. Checagem "toda imagem citada no banco existe": no publicado só essa; em 2011 (não publicado)
  21 imagens de questão citadas pelo banco antigo foram apagadas na reextração da back (1fd587a) — conferir depois de regerar.
- [x] 2024 reg D2 Q132: linha-fórmula como figura com meia linha seguinte embaixo; imagem cortada (`_f1_ed1.png`).
  (Q131 conferida: estava certa.)
- [x] checar.py "borda" (50 figuras): todas vistas. **Corrigidos na folha 6 (2023 regular):**
  D1 Q076 (eixo do gráfico tinha caído no texto); D2 Q133 (fórmula partida em 2 figuras); D2 Q136 (desenho partido em 3
  figuras, cota "6 cm" cortada). Ferramenta: `recortar_entre()` em `refazer_figura.py`.
- [x] **Linha de texto no topo da figura** (título partido ou fim de frase dentro do recorte). Achados pela folha de
  contato e pela busca "texto antes de figura termina em de/da/no/em...". **Corrigidos (10)**, figura recortada de novo
  (`*_ed1.png`, `refazer_figura.py` + `limpar_bordas`) e a linha passada para o texto: 2022 reap D1 Q061, Q082;
  2022 reg D1 Q078; 2021 reg D1 Q014; 2026 reg D2 Q173; 2021 reap D2 Q110, Q124, Q166, Q169.
  Fica (cosmético): 2024 reg D2 Q132 e Q131 (linha-fórmula como figura com meia linha seguinte na borda de baixo);
  2021 reg D2 Q146 (lasca da linha anterior no topo).
- [x] checar.py "figuras seguidas" (43 questões, 11 folhas): todas vistas. **Corrigidos:** 2023 reap D2
  Q157 (desenho V partido; rótulos "O"/"V" no texto); 2023 reg D2 Q176 (sequência de pentágonos em 4 pedaços fora de
  ordem); figura/tabela da largura da página partida pela linha entre colunas: 2024 reg D2 Q169, 2025 reap D2 Q126 e
  Q164, Q165 (`recortar_largo()`); 2026 reg D2 Q142 (acento da linha seguinte na imagem).
- [x] Rótulos vazados (texto curto logo antes/depois de figura, busca no banco): só 2023 reap D2 Q157, 2023 reg D1 Q076 (já
  corrigidas) e **2019 reg D2 Q126** ("10 Ω" duplicado no texto depois de uma edição antiga; tirado).
- [x] checar.py "rótulo?" (166): coberto pela busca de rótulos vazados no banco (texto curto antes/depois de figura).
- [x] Banco regerado (18/12/2026) numa cópia **sem** 2009, 2010, 2011 2ª aplicação e 2014 3ª aplicação (não corrigidos;
  `gerar_banco.py` pega toda pasta/arquivo de `data/enem/`): 5935 questões. Em 2016-2026 só mudaram as 26 questões
  corrigidas (blocos/enunciado); dificuldade e classificação iguais. Todas as imagens citadas existem (as 21 de 2011
  também). Comparação com o PDF refeita: nenhum alerta novo; os das Q006 de 2020 sumiram.

## Resumo
26 questões publicadas corrigidas em `edicoes.json`: 2019 reg D2 Q126; 2020 reg D1 Q006, reap D1 Q006; 2021 reg D1 Q014,
reg D2 Q157, reap D2 Q110, Q124, Q166, Q169; 2022 reg D1 Q078, reap D1 Q061, Q082; 2023 reg D1 Q076, reg D2 Q133, Q136,
Q176, reap D2 Q157; 2024 reg D2 Q132, Q169; 2025 reap D2 Q126, Q164, Q165; 2026 reg D2 Q142, Q173.
Nada publicado: a página só muda depois da revisão completa e do sim da dona.
- Para a sessão back: `checar.py` para com KeyError em `*_textos_base.json` (2025, 2026); a cópia usada pula esses arquivos.
